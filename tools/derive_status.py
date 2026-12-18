#!/usr/bin/env python3
"""Validates the example files, derives verification states, checks engine support.

Usage: python3 tools/derive_status.py [--release]
Exit code 1 if a file is invalid or a case disagrees with its expectation.
With --release it also fails while any release blocker is open (a design can be
ready to receive data long before a dataset is ready to be published).
"""
import copy
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "examples"
SEASONS = {"spring_equinox", "summer_solstice", "autumn_equinox", "winter_solstice"}
AXIS_OF = {"astronomical": "calculation", "official": "official", "local_mosque": "local"}
TYPES = set(AXIS_OF) | {"secondary_comparison", "regression_baseline"}
MIN_DAYS = {"official": 28, "local_mosque": 28}
MODELS = {"angle_based", "interval_based", "seasonal_formula", "correction_table", "hybrid"}
TIMES = ["fajr", "sunrise", "dhuhr", "asr", "maghrib", "isha"]
PERIOD_BASES = {"umm_al_qura_calendar", "hijri_calendar", "official_observation",
                "explicit_date_range", "unresolved"}
SCOPE_DOCUMENTED_BY = {"method_source", "independent_test"}  # never "a nearby city worked"


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


# ── Evidence ────────────────────────────────────────────────────────────────

def validate_evidence(e, reference_ids=None):
    """Rules 1-3: a real record has a source, a licence, a date, a period, a
    profile and a place. Fixtures never belong in the dataset."""
    errors = []
    if e.get("fixture"):
        errors.append("fixture evidence must not be in the dataset")
    for key in ("id", "type", "profile", "location", "period", "source", "result", "reviewed_on"):
        if not e.get(key):
            errors.append(f"missing {key}")
    if e.get("type") not in TYPES:
        errors.append(f"unknown type {e.get('type')}")
    if e.get("type") in ("secondary_comparison", "regression_baseline"):
        errors.append(f"{e.get('type')} results belong in verification/reports, not in the dataset")
    if e.get("result") not in ("pass", "fail"):
        errors.append("result must be pass or fail")
    source = e.get("source") or {}
    for key in ("name", "license", "retrieved_on"):
        if not source.get(key):
            errors.append(f"missing source.{key}")
    if reference_ids is not None and source.get("reference_id") not in reference_ids:
        errors.append("source.reference_id does not match any reference")
    loc = e.get("location") or {}
    for key in ("name", "lat", "lng"):
        if loc.get(key) is None:
            errors.append(f"missing location.{key}")
    period = e.get("period") or {}
    for key in ("from", "to"):
        if not period.get(key):
            errors.append(f"missing period.{key}")
    if e.get("type") in ("official", "local_mosque") and not e.get("valid_until"):
        errors.append("missing valid_until")
    if e.get("type") == "astronomical" and not (e.get("engine") or {}).get("version"):
        errors.append("missing engine.version")
    return errors


def stale(e, today, engines):
    """Rule 4: evidence does not keep a state for ever."""
    if e.get("valid_until") and e["valid_until"] < today:
        return True
    eng = e.get("engine")
    if e.get("type") == "astronomical" and eng and engines.get(eng["name"]) != eng["version"]:
        return True
    return False


def covers(e, ev_type):
    if ev_type == "astronomical":
        return SEASONS <= set(e.get("seasons", []))
    return e.get("days", 0) >= MIN_DAYS[ev_type]


def _state(records, ev_type, today, engines):
    fresh = [e for e in records if not stale(e, today, engines)]
    if any(e["result"] == "fail" for e in fresh):
        return "failed"
    passing = [e for e in records if e["result"] == "pass" and covers(e, ev_type)]
    if not passing:
        return "none"
    if all(stale(e, today, engines) for e in passing):
        return "needs_review"
    return "checked"


def derive_per_time(evidence, profile, today, engines):
    """{axis: {time: state}}. Evidence counts only for its profile and for the
    prayers it compared (`prayers_covered`, default all). `secondary_comparison`
    and `regression_baseline` never count."""
    mine = [e for e in evidence if e.get("profile", profile) == profile]
    out = {}
    for ev_type, axis in AXIS_OF.items():
        out[axis] = {}
        for t in TIMES:
            records = [e for e in mine if e.get("type") == ev_type and t in e.get("prayers_covered", TIMES)]
            out[axis][t] = _state(records, ev_type, today, engines)
    return out


def combine(states):
    states = list(states)
    if "failed" in states:
        return "failed"
    if all(x == "checked" for x in states):
        return "checked"
    if all(x == "none" for x in states):
        return "none"
    if "checked" in states:
        return "partial"
    return "needs_review"


def derive(evidence, profile, today, engines, blockers=()):
    """{axis: state}. The only place a state is produced. While the method has
    open blockers (an unresolved definition, an unverified scope), a claim of
    match with a published schedule is refused: those axes read `blocked`."""
    per = derive_per_time(evidence, profile, today, engines)
    out = {axis: combine(times.values()) for axis, times in per.items()}
    if blockers:
        for axis in ("official", "local"):
            if out[axis] != "none":
                out[axis] = "blocked"
    return out


# ── Scope, period definitions, per-prayer sources ───────────────────────────

def scope_state(scope, lat, lng):
    """Where a method's correction applies. Never widened because a nearby
    place worked: only `documented` scopes can say `corrected`."""
    if scope is None:
        return "applies"
    if scope.get("status") != "documented":
        return "unsupported_or_unverified"
    if scope.get("kind") == "latitude_band":
        # A whole method limited by latitude (no correction): it applies or not.
        lo, hi = scope["abs_lat"]
        m = scope.get("edge_margin_degrees", 0)
        a = abs(lat)
        if m and (abs(a - lo) <= m or abs(a - hi) <= m):
            return "unsupported_or_unverified"
        return "applies" if lo <= a <= hi else "outside_scope"
    (lat0, lat1), (lng0, lng1) = scope["lat"], scope["lng"]
    inside = lat0 <= lat <= lat1 and lng0 <= lng <= lng1
    m = scope.get("edge_margin_degrees", 0)
    near_edge = (min(abs(lat - lat0), abs(lat - lat1)) <= m and lng0 - m <= lng <= lng1 + m) or \
                (min(abs(lng - lng0), abs(lng - lng1)) <= m and lat0 - m <= lat <= lat1 + m)
    if near_edge:
        return "unsupported_or_unverified"
    return "corrected" if inside else "base_method_only"


def prayer_sources(method, madhab):
    """Which times come from the method's correction and which from the base
    engine, and whether the result may be described as the full method."""
    corr = next((c for c in method["parameters"].get("components", []) if c.get("role") == "correction"), None)
    if corr is None:
        return None
    sources = {}
    for t in TIMES:
        src = corr["prayer_sources"][t]
        sources[t] = src[madhab] if isinstance(src, dict) else src
    return {"sources": sources, "full_method": all(v == "correction" for v in sources.values())}


def method_blockers(method):
    """Open questions that stop a claim of official match."""
    out = []
    for key, d in (method["parameters"].get("period_definitions") or {}).items():
        if d["basis"] == "unresolved":
            out.append(f"{key} period definition unresolved")
    has_correction = any(c.get("role") == "correction" for c in method["parameters"].get("components", []))
    scope = method.get("geographic_scope")
    if has_correction and (scope is None or scope.get("status") != "documented"):
        out.append("correction scope not documented")
    return out


# ── Dataset validation ──────────────────────────────────────────────────────

def validate_method(m):
    errors = []
    mid = m.get("id", "?")
    if m.get("calculation_model") not in MODELS:
        errors.append(f"method {mid}: unknown calculation_model")
    for key in ("version", "parameters", "parameter_source", "compatible_engines", "geographic_scope", "effective"):
        if key not in m:
            errors.append(f"method {mid}: missing {key}")
    if not (m.get("parameter_source") or {}).get("name"):
        errors.append(f"method {mid}: parameter_source.name is empty")
    if m.get("calculation_model") == "hybrid" and not (m.get("parameters") or {}).get("components"):
        errors.append(f"method {mid}: hybrid needs components")
    if m.get("calculation_model") == "seasonal_formula" and not (m.get("parameters") or {}).get("formula_id"):
        errors.append(f"method {mid}: seasonal_formula needs formula_id")
    source = m.get("parameter_source") or {}
    origins = (source.get("origin") or {}).values()
    for o in origins:
        if o not in ORIGINS:
            errors.append(f"method {mid}: unknown origin {o}")
    if "officially_confirmed" in origins and not source.get("reviewed_against_authority"):
        errors.append(f"method {mid}: officially_confirmed needs reviewed_against_authority")
    if source.get("reviewed_against_authority") and any(o.startswith("inferred_") or o in ("not_stated", "secondary_report") for o in origins):
        errors.append(f"method {mid}: reviewed_against_authority with an inferred or unstated value")
    status = m.get("compatibility_status")
    if status is None:
        errors.append(f"method {mid}: missing compatibility_status")
    elif status not in COMPATIBILITY_STATUSES:
        errors.append(f"method {mid}: unknown compatibility_status {status}")
    elif status != "assumed_not_tested" and not m.get("compatibility_report"):
        errors.append(f"method {mid}: {status} needs a compatibility_report")
    params = m.get("parameters") or {}
    parts = params.get("components") or [params]
    for part in parts:
        if "interval_minutes_in_ramadan" in (part.get("isha") or {}):
            d = (params.get("period_definitions") or {}).get("ramadan")
            if not d or d.get("basis") not in PERIOD_BASES:
                errors.append(f"method {mid}: a Ramadan rule needs period_definitions.ramadan with a known basis")
            elif d["basis"] == "explicit_date_range" and not d.get("ranges"):
                errors.append(f"method {mid}: explicit_date_range needs ranges")
            elif d["basis"] != "unresolved" and not (d.get("source") or {}):
                errors.append(f"method {mid}: a resolved period definition needs a source")
        if part.get("role") == "correction":
            ps = part.get("prayer_sources") or {}
            if set(ps) != set(TIMES):
                errors.append(f"method {mid}: correction needs prayer_sources for all six times")
    errors += validate_scope(m.get("geographic_scope"), f"method {mid}")
    return errors


def validate_scope(scope, tag):
    if scope is None:
        return []
    errors = []
    if scope.get("status") not in ("documented", "unverified"):
        errors.append(f"{tag}: scope.status must be documented or unverified")
    if scope.get("status") == "documented":
        by = scope.get("documented_by") or {}
        if by.get("type") not in SCOPE_DOCUMENTED_BY:
            errors.append(f"{tag}: a documented scope needs documented_by of type method_source or independent_test")
        if not by.get("reference"):
            errors.append(f"{tag}: documented_by.reference is empty")
    return errors


def normalize_reference_params(params):
    """Reads another source's method parameters without guessing.
    A bare number is an angle; "N min" is minutes (an interval after Maghrib for
    Isha, an offset for Maghrib); an absent key is `not_stated`, which is NOT zero
    and does not mean the source applies no correction. Anything else raises."""
    out = {}
    for key in ("fajr", "isha", "maghrib"):
        raw = next((v for k, v in params.items() if k.lower() == key), None)
        if raw is None and not any(k.lower() == key for k in params):
            out[key] = {"not_stated": True}
        elif isinstance(raw, (int, float)) and not isinstance(raw, bool):
            out[key] = {"angle": raw}
        elif isinstance(raw, str) and (m := re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*min\s*", raw)):
            n = float(m.group(1)); n = int(n) if n == int(n) else n
            out[key] = {"offset_minutes": n} if key == "maghrib" else (
                {"interval_minutes": n} if key == "isha" else None)
            if out[key] is None:
                raise ValueError(f"{key}: minutes are not meaningful here ({raw!r})")
        else:
            raise ValueError(f"{key}: cannot read {raw!r}")
    return out


REFERENCE_ROLES = {"secondary", "official"}


def validate_references(references):
    errors = []
    for r in references["references"]:
        tag = f"reference {r['id']}"
        for key in ("role", "usage", "verification_authority", "redistribution"):
            if not r.get(key):
                errors.append(f"{tag}: missing {key}")
        if r.get("role") not in REFERENCE_ROLES:
            errors.append(f"{tag}: unknown role")
        if r.get("role") == "secondary" and r.get("verification_authority") != "none":
            errors.append(f"{tag}: a secondary reference cannot hold verification authority")
        if r.get("may_store_values_in_dataset") is not False:
            errors.append(f"{tag}: may_store_values_in_dataset must be false until terms are reviewed")
    return errors


def validate(methods, high_lat, countries, references):
    errors = []
    reference_ids = {r["id"] for r in references["references"]}
    errors += validate_references(references)
    by_id = {m["id"]: m for m in methods["methods"]}
    rule_ids = {r["id"] for r in high_lat["rules"]}
    for m in methods["methods"]:
        errors += validate_method(m)
    for r in high_lat["rules"]:
        if "state" not in r.get("review", {}):
            errors.append(f"high latitude rule {r['id']}: missing review.state")
    for c in countries["countries"]:
        code = c["code"]
        if c["default_profile"] not in c["profiles"]:
            errors.append(f"{code}: default_profile not in profiles")
        for pid, p in c["profiles"].items():
            tag = f"{code}/{pid}"
            method = p.get("method")
            if method is None:
                if p.get("provisional_method") not in by_id:
                    errors.append(f"{tag}: method is null and provisional_method is unknown")
            elif method not in by_id:
                errors.append(f"{tag}: unknown method {method}")
            elif p.get("method_version") != by_id[method]["version"]:
                errors.append(f"{tag}: method_version {p.get('method_version')} != {by_id[method]['version']}")
            if p["high_latitude"]["rule"] not in rule_ids:
                errors.append(f"{tag}: unknown high latitude rule")
            for key in ("extra_adjustments", "geographic_scope", "effective"):
                if key not in p:
                    errors.append(f"{tag}: {key} must be present (null = not determined)")
        for d in c["known_disagreements"]:
            if not d.get("description"):
                errors.append(f"{code}: a disagreement without a description")
        for e in c["evidence"]:
            errors += [f"{code}/{e.get('id', '?')}: {x}" for x in validate_evidence(e, reference_ids)]
            if e.get("profile") not in c["profiles"]:
                errors.append(f"{code}/{e.get('id', '?')}: profile not in this country")
    return errors


# ── Engine contract ─────────────────────────────────────────────────────────

COMPATIBILITY_STATUSES = ("assumed_not_tested", "tested", "cannot_run_exactly")

# Where a parameter came from, weakest last. `stated_by_authority` is the
# authority's own published text; `officially_confirmed` is its answer to us
# about our record. An inference from published times never raises confidence.
ORIGINS = ("officially_confirmed", "stated_by_authority", "quoted_from_authority_letter",
           "copied_from_authority_paper", "secondary_report", "engine_preset",
           "inferred_from_published_times", "not_stated")


def engine_support(method, engine_name, engines):
    """Returns None when the engine can run the method exactly, else the reason.
    An engine must refuse a method it cannot run, never approximate it."""
    eng = engines.get(engine_name)
    if eng is None:
        return "unknown engine"
    if engine_name not in method["compatible_engines"]:
        return "engine not listed as compatible"
    parts = method["parameters"].get("components") or [method]
    if method.get("compatibility_status") == "cannot_run_exactly":
        return "recorded as cannot run exactly"
    unknown = sorted(t for t, v in (method["parameters"].get("fixed_adjustments") or {}).items() if v is None)
    if unknown:
        return f"{', '.join(unknown)} minutes undetermined"
    for part in parts:
        model = part.get("calculation_model", method["calculation_model"])
        if model not in eng["calculation_models"]:
            return f"model {model} not supported"
        formula = part.get("formula_id") or part.get("parameters", {}).get("formula_id") \
            or method["parameters"].get("formula_id")
        if method["calculation_model"] == "seasonal_formula" and formula not in eng["formulas"]:
            return f"formula {formula} not supported"
        ref = part.get("reference_id")
        if ref and ref not in eng["correction_references"]:
            return f"correction {ref} not supported"
    return None


def in_release(country):
    return country["release_scope"]["status"] == "included"


def release_blockers(methods, engines_doc, tolerances, references, countries):
    """{"release": [...], "research": [...]}. Only blockers that concern what is
    in the first release stop it; the excluded countries keep theirs visible."""
    by_id = {m["id"]: m for m in methods["methods"]}
    out = {"release": [], "research": []}
    used = set()
    for c in countries["countries"]:
        bucket = out["release"] if in_release(c) else out["research"]
        for pid, p in c["profiles"].items():
            mid = p.get("method") or p.get("provisional_method")
            if in_release(c):
                used.add(mid)
            if mid in by_id and p.get("method"):
                bucket += [f"{c['code']}/{pid}: {x}" for x in method_blockers(by_id[mid])]
        if not c["evidence"]:
            bucket.append(f"{c['code']}: no evidence yet (candidate)")
    if tolerances["status"] != "adopted":
        out["release"].append("tolerances are not adopted (nothing measured against real references)")
    engines = engines_doc["engines"]
    for name in sorted({e for mid in used if mid in by_id for e in by_id[mid]["compatible_engines"]}):
        if engines.get(name, {}).get("compatibility", {}).get("status") != "tested":
            out["release"].append(f"engine {name}: compatibility assumed, not tested")
    for mid in sorted(used):
        m = by_id[mid]
        status = m["compatibility_status"]
        if status == "assumed_not_tested":
            out["release"].append(f"method {mid}: compatibility assumed, not tested")
        elif status != "tested":
            out["release"].append(f"method {mid}: {status.replace('_', ' ')} ({m.get('compatibility_note', 'see its report')})")
        if not m["parameter_source"].get("reviewed_against_authority"):
            out["release"].append(f"method {mid}: parameters not reviewed against the authority")
    for m in methods["methods"]:
        if m["id"] not in used and not m["parameter_source"].get("reviewed_against_authority"):
            out["research"].append(f"method {m['id']} ({m['maturity']}): not used by any included country; parameters not reviewed")
    for r in references["references"]:
        if not r.get("terms_reviewed_on"):
            bucket = out["research"] if r.get("scope") == "saudi_research" else out["release"]
            bucket.append(f"reference {r['id']}: terms of use not reviewed")
    return out


def main():
    release = "--release" in sys.argv
    methods, high_lat, countries = load("methods.json"), load("high_latitude.json"), load("countries.json")
    engines_doc, hyp = load("engines.json"), load("hypothetical_evidence.json")
    references, tolerances = load("references.json"), load("tolerances.json")
    engines = engines_doc["engines"]
    problems = validate(methods, high_lat, countries, references)
    by_id = {m["id"]: m for m in methods["methods"]}
    today, current = hyp["today"], countries["current_engines"]

    print("Dataset entries (per profile)")
    print(f"  {'':32}{'calculation':13}{'official':10}{'local':9}{'release':10}notes")
    for c in countries["countries"]:
        for pid, p in c["profiles"].items():
            m = by_id.get(p.get("method") or p.get("provisional_method"))
            blockers = method_blockers(m) if m and p.get("method") else []
            s = derive(c["evidence"], pid, today, current, blockers)
            notes = []
            if p.get("method") is None:
                notes.append("method undetermined")
            if c["known_disagreements"]:
                notes.append(f"{len(c['known_disagreements'])} disagreement(s)")
            notes += blockers
            print(f"  {c['code'] + '/' + pid:32}{s['calculation']:13}{s['official']:10}{s['local']:9}{c['release_scope']['status']:10}{'; '.join(notes)}")

    print("\nPer-prayer sources of hybrid methods (a result is the full method only if every time comes from the correction)")
    for m in methods["methods"]:
        for madhab in ("shafi", "hanafi"):
            ps = prayer_sources(m, madhab)
            if ps:
                row = " ".join(f"{t}:{ps['sources'][t]}" for t in TIMES)
                print(f"  {m['id']}/{madhab:7} full_method={ps['full_method']!s:5} {row}")

    print("\nEngine support (an engine must refuse what it cannot run exactly)")
    for engine in engines:
        print(f"  {engine}")
        for c in countries["countries"]:
            for pid, p in c["profiles"].items():
                m = by_id.get(p.get("method"))
                if not in_release(c):
                    print(f"    {c['code'] + '/' + pid:32}not offered (excluded from the release)")
                    continue
                if m is None:
                    print(f"    {c['code'] + '/' + pid:32}REJECT  method undetermined")
                    continue
                why = engine_support(m, engine, engines)
                print(f"    {c['code'] + '/' + pid:32}{'ok' if why is None else 'REJECT  ' + why}")

    print("\nScope of the correction at some places (current data)")
    sa = by_id["umm_al_qura"]["geographic_scope"]
    for name, lat, lng in (("Makkah", 21.42, 39.83), ("Riyadh", 24.71, 46.68), ("Cairo", 30.04, 31.24)):
        print(f"  {name:8}{scope_state(sa, lat, lng)}")

    print("\nDerivation rules against invented cases")
    for case in hyp["cases"]:
        for e in case["evidence"]:
            e.setdefault("profile", "p")
        got = derive(case["evidence"], "p", today, hyp["current_engines"], case.get("blockers", []))
        ok = got == case["expect"]
        print(f"  {'ok  ' if ok else 'FAIL'} {case['name']}")
        if not ok:
            problems.append(f"case '{case['name']}': expected {case['expect']}, got {got}")

    print("\nEvidence record rules against invented records")
    ref_ids = {r["id"] for r in references["references"]}
    for case in hyp["invalid_records"]:
        errs = validate_evidence(case["record"], ref_ids)
        want = case["expect_error"]
        ok = (not errs) if want is None else any(want in x for x in errs)
        print(f"  {'ok  ' if ok else 'FAIL'} {case['name']}")
        if not ok:
            problems.append(f"record case '{case['name']}': expected {want}, got {errs}")

    print("\nScope rules against invented scopes")
    for case in hyp["scope_cases"]:
        errs = validate_scope(case["scope"], "case")
        if "expect_error" in case:
            ok = any(case["expect_error"] in x for x in errs)
            print(f"  {'ok  ' if ok else 'FAIL'} {case['name']}")
            if not ok:
                problems.append(f"scope case '{case['name']}': expected {case['expect_error']}, got {errs}")
            continue
        for pt in case["points"]:
            got = scope_state(case["scope"], pt["lat"], pt["lng"])
            ok = not errs and got == pt["expect"]
            print(f"  {'ok  ' if ok else 'FAIL'} {case['name']}: {pt['name']} -> {got}")
            if not ok:
                problems.append(f"scope case '{case['name']}/{pt['name']}': expected {pt['expect']}, got {got}")

    print("\nReference method metadata (read without guessing)")
    for case in hyp["reference_method_cases"]:
        try:
            got, err = normalize_reference_params(case["params"]), None
        except ValueError as ex:
            got, err = None, str(ex)
        if "expect_error" in case:
            ok = err is not None and case["expect_error"] in err
        else:
            ok = err is None and got == case["expect"]
        print(f"  {'ok  ' if ok else 'FAIL'} {case['name']}")
        if not ok:
            problems.append(f"reference case '{case['name']}': got {got or err}")
    bad = {"id": "x", "role": "secondary", "usage": "u", "verification_authority": "official_equivalent",
           "redistribution": "r", "may_store_values_in_dataset": False}
    ok = any("cannot hold" in e for e in validate_references({"references": [bad]}))
    print(f"  {'ok  ' if ok else 'FAIL'} a secondary reference cannot hold verification authority")
    if not ok:
        problems.append("secondary reference with authority was accepted")

    print("\nEngine contract and confidence guards")
    base = copy.deepcopy(by_id["muslim_world_league"])
    guards = []
    m = copy.deepcopy(base); m["parameters"]["fixed_adjustments"]["dhuhr"] = None
    guards.append(("an engine refuses a method with undetermined minutes",
                   engine_support(m, "adhan", engines) is not None))
    m = copy.deepcopy(base); m["compatibility_status"] = "cannot_run_exactly"; m["compatibility_report"] = "r"
    guards.append(("an engine refuses a method recorded as cannot run exactly",
                   engine_support(m, "adhan", engines) is not None))
    fake = {"methods": [m if x["id"] == base["id"] else x for x in methods["methods"]]}
    guards.append(("a method that cannot run exactly blocks the release",
                   any(b.startswith(f"method {base['id']}: cannot run exactly")
                       for b in release_blockers(fake, engines_doc, tolerances, references, countries)["release"])))
    m = copy.deepcopy(base); m["parameter_source"]["origin"] = {"fajr_angle": "inferred_from_published_times"}
    m["parameter_source"]["reviewed_against_authority"] = True
    guards.append(("an inferred value cannot be marked reviewed against the authority",
                   any("inferred or unstated" in e for e in validate_method(m))))
    m = copy.deepcopy(base); m["parameter_source"]["origin"] = {"fajr_angle": "officially_confirmed"}
    guards.append(("officially_confirmed needs the authority's review",
                   any("officially_confirmed needs" in e for e in validate_method(m))))
    m = copy.deepcopy(base); m["compatibility_status"] = "tested"; m.pop("compatibility_report", None)
    guards.append(("tested needs a report", any("needs a compatibility_report" in e for e in validate_method(m))))
    stale_pin = copy.deepcopy(countries)
    for c in stale_pin["countries"]:
        for p in c["profiles"].values():
            if p.get("method") == "egyptian":
                p["method_version"] = "2"
    guards.append(("a profile pinned to an old method version is refused",
                   any("method_version 2 !=" in e for e in validate(methods, high_lat, stale_pin, references))))
    for name, ok in guards:
        print(f"  {'ok  ' if ok else 'FAIL'} {name}")
        if not ok:
            problems.append(f"guard failed: {name}")

    blockers = release_blockers(methods, engines_doc, tolerances, references, countries)
    included = [c["code"] for c in countries["countries"] if in_release(c)]
    excluded = [c["code"] for c in countries["countries"] if not in_release(c)]
    print(f"\nRelease scope: included {included}; excluded {excluded}")
    print(f"Release blockers (stop a release of the included data): {len(blockers['release'])}")
    for b in blockers["release"]:
        print("  -", b)
    print(f"Research blockers (kept visible, do not stop the release): {len(blockers['research'])}")
    for b in blockers["research"]:
        print("  -", b)
    if release and blockers["release"]:
        problems.append(f"{len(blockers['release'])} release blocker(s) open")

    # An excluded country must not leak into the data a release would carry.
    for c in countries["countries"]:
        if not in_release(c) and any(e for e in c["evidence"]):
            problems.append(f"{c['code']}: excluded from the release but holds evidence")
        if not in_release(c) and not c["release_scope"].get("reason"):
            problems.append(f"{c['code']}: excluded without a reason")

    for x in problems:
        print("PROBLEM:", x)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
