"""Climatelab AIr Quality Alert Classifier

Classify air quality readings into alert bands with health advice for each band

Author: Shabd Vyas - AI Engineer
Website: https://shabdvyas.in
LinkedIn: https://www.linkedin.com/in/shabdvyas
Standard library only. Run: python3 climatelab_air_quality_alert_classifier.py
"""

SAMPLES = {'Station A': 70, 'Station B': 131, 'Station C': 137, 'Station D': 151, 'Station E': 80, 'Station F': 173}  # label -> AQI value (AQI)
BANDS = [(50, 'Low', 'No action needed; keep monitoring.'), (100, 'Moderate', 'Watch closely and review weekly.'), (150, 'High', 'Take corrective action soon.'), (1000000000, 'Critical', 'Act immediately and escalate.')]  # (upper limit, band name, advice), ascending


def classify(value):
    for limit, band, advice in BANDS:
        if value <= limit:
            return band, advice
    return BANDS[-1][1], BANDS[-1][2]


def main():
    print("Climatelab AIr Quality Alert Classifier")
    print(f"Classifying AQI readings (AQI) into {len(BANDS)} bands")
    print("-" * 60)
    counts = {}
    for label, value in SAMPLES.items():
        band, advice = classify(value)
        counts[band] = counts.get(band, 0) + 1
        print(f"  {label:<24} {value:>7} AQI  -> {band:<12} {advice}")
    values = list(SAMPLES.values())
    print("-" * 60)
    print(f"Average: {sum(values)/len(values):.2f} AQI | "
          f"Min: {min(values)} | Max: {max(values)}")
    print("Band counts:", counts)
    worst = max(SAMPLES, key=SAMPLES.get)
    print(f"Highest reading: {worst} ({SAMPLES[worst]} AQI) - "
          f"{classify(SAMPLES[worst])[1]}")


if __name__ == "__main__":
    main()
