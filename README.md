# Telefon sensörleriyle yol yüzeyi sınıflandırma

Amaç: İvmeölçer, jiroskop ve hız verileriyle normal yol, çukur, kasis ve bozuk asfalt sınıflarını ayırt etmek.

## İlk hedef

Önce tek telefon, tek araç ve sabit tutucu ile 15–20 dakikalık pilot kayıt. Model eğitiminden önce zaman alanları, sensör birimleri, gerçek örnekleme sıklığı ve etiketlerin doğrulanması gerekiyor. Henüz veri toplanmadı ve model eğitilmedi.

## Başlangıç

Python 3.10 veya sonrası kullanın. Aşağıdaki komutları proje klasöründe çalıştırın:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Standart biçime dönüştürülmüş ilk kaydı kontrol edin; bu komut harici paket gerektirmez:

```sh
python3 scripts/check_recording.py data/raw/ilk_kayit/accelerometer.csv
```

Ham dışa aktarımları değiştirmeden saklayın. Uygulamadan gelen dosyalar farklı başlıklara sahipse ayrı bir dönüştürme adımı hazırlanacak. Şablonlar veri değildir.

## Klasörler

- `docs/`: yol haritası, veri toplama kuralları ve kararlar.
- `data/raw/`: değiştirilmemiş gerçek kayıtlar.
- `data/templates/`: ortak veri biçimi başlıkları.
- `data/processed/`: zaman eşleştirmesi yapılmış veriler ve özellikler.
- `scripts/`: veri kontrolü ve ileride işleme/eğitim komutları.
- `reports/`: deney tabloları ve grafikler.
- `paper/`: IEEE makalesi hazırlıkları.
- `models/`: eğitilmiş modeller; henüz yok.

Yol haritası: [docs/YOL_HARITASI.md](docs/YOL_HARITASI.md). İlk kayıt: [docs/PILOT_KAYIT.md](docs/PILOT_KAYIT.md).
