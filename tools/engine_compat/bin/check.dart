// Runs each method of examples/methods.json, built only from the dataset's
// values, through each engine, and compares every time with the engine's own
// preset for that method. A method passes on an engine when every minute of
// every case agrees. A value the dataset leaves undetermined (null) means the
// method cannot be run exactly: it is reported, and the other times are still
// compared with that value taken from the preset.
//
// Usage: dart run bin/check.dart ../../examples/methods.json
import 'dart:convert';
import 'dart:io';

import 'package:adhan/adhan.dart';
import 'package:global_prayer_times/global_prayer_times.dart';

const presets = {
  'muslim_world_league': CalculationMethod.muslim_world_league,
  'egyptian': CalculationMethod.egyptian,
  'turkey': CalculationMethod.turkey,
  'moon_sighting_committee': CalculationMethod.moon_sighting_committee,
};

/// Values the dataset deliberately sets apart from the engine's preset, each
/// with the decision behind it. The preset is compared with these values put
/// in its place, and the report lists them. Nothing else may differ.
const presetOverrides = {
  // Decision 25: Egypt v3 has Dhuhr +0, inferred from published times; the
  // adhan preset adds 1. With 0, Dhuhr is the engine's solar transit.
  'egyptian': {'dhuhr': 0},
};

/// From the equator to 55°, both hemispheres, with odd longitudes so the
/// rounding is not always the same.
final places = <String, Coordinates>{
  'Quito': Coordinates(-0.18, -78.47),
  'Jakarta': Coordinates(-6.2, 106.85),
  'Johannesburg': Coordinates(-26.2, 28.05),
  'Buenos Aires': Coordinates(-34.6, -58.38),
  'Christchurch': Coordinates(-43.53, 172.64),
  'Makkah': Coordinates(21.42, 39.83),
  'Cairo': Coordinates(30.04, 31.24),
  'Casablanca': Coordinates(33.57, -7.59),
  'Istanbul': Coordinates(41.01, 28.98),
  'Chicago': Coordinates(41.88, -87.63),
  'Paris': Coordinates(48.86, 2.35),
  'London': Coordinates(51.51, -0.13),
  'Edinburgh': Coordinates(55.95, -3.19),
};

const prayers = ['fajr', 'sunrise', 'dhuhr', 'asr', 'maghrib', 'isha'];
const engines = ['adhan 2.0.0+1', 'global_prayer_times 0.1.0'];

Map<String, DateTime> timesOf(PrayerTimes t) => {
      'fajr': t.fajr.toUtc(),
      'sunrise': t.sunrise.toUtc(),
      'dhuhr': t.dhuhr.toUtc(),
      'asr': t.asr.toUtc(),
      'maghrib': t.maghrib.toUtc(),
      'isha': t.isha.toUtc(),
    };

PrayerTimes run(String engine, Coordinates place, DateTime day,
        CalculationParameters params) =>
    engine == engines.first
        ? PrayerTimes(place, DateComponents.from(day), params)
        : prayerTimesFor(place, day, params);

int adjustment(PrayerAdjustments a, String prayer) => switch (prayer) {
      'fajr' => a.fajr,
      'sunrise' => a.sunrise,
      'dhuhr' => a.dhuhr,
      'asr' => a.asr,
      'maghrib' => a.maghrib,
      _ => a.isha,
    };

void main(List<String> args) {
  final doc = jsonDecode(File(args.single).readAsStringSync());
  final report = <String, Object?>{};

  for (final method in doc['methods'] as List) {
    final id = method['id'] as String;
    final preset = presets[id];
    if (preset == null) {
      report[id] = {'skipped': 'no engine preset to compare with'};
      continue;
    }
    final p = method['parameters'] as Map<String, dynamic>;
    final model = method['calculation_model'] as String;
    final overrides = presetOverrides[id] ?? const <String, int>{};
    CalculationParameters presetWithOverrides() {
      final base = preset.getParameters();
      if (overrides.isEmpty) return base;
      int pick(String prayer) =>
          overrides[prayer] ?? adjustment(base.methodAdjustments, prayer);
      return base
        ..methodAdjustments = PrayerAdjustments(
          fajr: pick('fajr'),
          sunrise: pick('sunrise'),
          dhuhr: pick('dhuhr'),
          asr: pick('asr'),
          maghrib: pick('maghrib'),
          isha: pick('isha'),
        );
    }

    final presetParams = presetWithOverrides();

    // Only the dataset's values. Undetermined minutes are listed and borrowed.
    final fixed = (p['fixed_adjustments'] as Map<String, dynamic>?) ?? {};
    final undetermined = [
      for (final e in fixed.entries)
        if (e.value == null) e.key
    ];
    int minutes(String prayer) => fixed.containsKey(prayer)
        ? (fixed[prayer] as int?) ??
            adjustment(presetParams.methodAdjustments, prayer)
        : 0;
    final double fajr;
    final double isha;
    final CalculationMethod as;
    if (model == 'angle_based') {
      fajr = (p['fajr_angle'] as num).toDouble();
      isha = (p['isha']['angle'] as num).toDouble();
      as = CalculationMethod.other;
    } else if (model == 'seasonal_formula' &&
        p['formula_id'] == 'moonsighting_adhan_implementation') {
      fajr = (p['base_fajr_angle'] as num).toDouble();
      isha = (p['base_isha_angle'] as num).toDouble();
      as = CalculationMethod.moon_sighting_committee;
    } else {
      report[id] = {'skipped': 'model $model not handled by this check'};
      continue;
    }
    final adj = PrayerAdjustments(
      fajr: minutes('fajr'),
      sunrise: minutes('sunrise'),
      dhuhr: minutes('dhuhr'),
      asr: minutes('asr'),
      maghrib: minutes('maghrib'),
      isha: minutes('isha'),
    );

    final result = <String, Object?>{
      'dataset_version': method['version'],
      'undetermined': undetermined,
      'preset_overrides': overrides,
    };
    for (final engine in engines) {
      var cases = 0;
      final differences = <String, int>{};
      String? firstDifference;
      for (final MapEntry(key: name, value: place) in places.entries) {
        for (final madhab in Madhab.values) {
          for (var d = 0; d < 365; d += 3) {
            final day = DateTime(2027, 1, 1 + d);
            CalculationParameters params(CalculationParameters base) =>
                base..madhab = madhab;
            final fromDataset = params(
                CalculationParameters(method: as, fajrAngle: fajr, ishaAngle: isha)
                    .withMethodAdjustments(adj));
            final fromPreset = params(presetWithOverrides());
            final a = timesOf(run(engine, place, day, fromDataset));
            final b = timesOf(run(engine, place, day, fromPreset));
            cases++;
            for (final prayer in prayers) {
              if (a[prayer] != b[prayer]) {
                differences[prayer] = (differences[prayer] ?? 0) + 1;
                firstDifference ??=
                    '$name ${day.toIso8601String().substring(0, 10)} ${madhab.name} $prayer: dataset ${a[prayer]} preset ${b[prayer]}';
              }
            }
          }
        }
      }
      result[engine] = {
        'cases': cases,
        'times_compared': cases * prayers.length,
        'differences': differences,
        if (firstDifference != null) 'first_difference': firstDifference,
        'verdict': differences.isNotEmpty
            ? 'differs'
            : undetermined.isNotEmpty
                ? 'cannot_run_exactly'
                : 'exact',
      };
    }

    // The package's own entry point must hand back the same values.
    final viaPackage = prayerParameters(
      method: preset,
      madhab: Madhab.shafi,
      highLatitudeRule: HighLatitudeRule.middle_of_the_night,
    );
    final rawPreset = preset.getParameters();
    result['prayerParameters_matches_preset'] =
        viaPackage.fajrAngle == rawPreset.fajrAngle &&
            viaPackage.ishaAngle == rawPreset.ishaAngle &&
            viaPackage.ishaInterval == rawPreset.ishaInterval &&
            prayers.every((x) =>
                adjustment(viaPackage.methodAdjustments, x) ==
                adjustment(rawPreset.methodAdjustments, x));
    report[id] = result;
  }
  print(const JsonEncoder.withIndent('  ').convert(report));
}
