"""Ortak ivmeölçer CSV biçiminde zaman ve sayısal değer kontrolü."""

import argparse
import csv
import math
import statistics
import sys
from pathlib import Path


def inspect(path):
    required = ("t_s", "ax_m_s2", "ay_m_s2", "az_m_s2")
    times = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = set(required) - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Eksik sütunlar: " + ", ".join(sorted(missing)))
        for number, row in enumerate(reader, start=2):
            try:
                values = [float(row[key]) for key in required]
            except (ValueError, TypeError) as exc:
                raise ValueError(f"Satır {number}: sayısal olmayan veya eksik değer") from exc
            if not all(math.isfinite(value) for value in values):
                raise ValueError(f"Satır {number}: sonlu olmayan değer")
            times.append(values[0])
    if len(times) < 2:
        raise ValueError("En az iki gerçek ölçüm gerekli; boş şablon kayıt değildir.")
    intervals = [right - left for left, right in zip(times, times[1:])]
    if any(delta <= 0 for delta in intervals):
        raise ValueError("Zaman kesin artmalı; tekrar veya ters sıralama var.")
    median = statistics.median(intervals)
    print(f"Ölçüm sayısı: {len(times)}")
    print(f"Süre: {times[-1] - times[0]:.3f} s")
    print(f"Ortalama örnekleme sıklığı: {(len(times)-1)/(times[-1]-times[0]):.2f} Hz")
    print(f"Ortanca aralıktan sıklık: {1/median:.2f} Hz")
    print(f"En büyük zaman aralığı: {max(intervals):.4f} s")
    print(f"Ortanca aralığın 3 katını aşan boşluk: {sum(d > 3*median for d in intervals)}")
    print("Bu kontrol sensör birimlerini, etiketleri veya zaman eşleşmesini doğrulamaz.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    args = parser.parse_args()
    try:
        inspect(args.csv_path)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Kontrol başarısız: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
