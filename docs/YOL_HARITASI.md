# Çalışma planı

Değerlendirme: makale %40, sunum %30, finalde proje sorusu %30. Son teslim ve sunum tarihi henüz duyurulmadı. Plan altı haftalık başlangıç önerisidir.

1. Kapsam ve pilot: telefon/araç bilgileri, kayıt aracı, zaman eşleştirmesi ve dört sınıfın tanımı. Çıktı: okunabilir ve gözlemle doğrulanmış pilot veri.
2. Veri toplama: farklı günler ve güzergâhlar; olay kimliği ve fiziksel yol kesimi kimliği. Kayıt sayısından ayrı olarak benzersiz çukur/kasis sayısını raporla.
3. Veri işleme: kalite kontrolü, yerçekimi/yönelim, zaman eşleştirmesi, 1 ve 2 saniyelik pencereler, zaman alanı özellikleri.
4. Model karşılaştırması: Lojistik Regresyon, KNN, Karar Ağacı, Random Forest, SVM; çoğunluk sınıfı başlangıç karşılaştırması.
5. Bağımsız değerlendirme: ivme / ivme+jiroskop / ivme+jiroskop+hız; farklı pencere süreleri; görülmemiş güzergâhlarda son test.
6. Makale, sunum ve tekrar edilebilir kayıt gösterimi.

## Deney kuralları

- Son test güzergâhlarını model geliştirmeden önce ayır.
- Aynı fiziksel olayın tekrarlarını eğitim ve teste dağıtma. Sadece sürüş kimliğiyle ayırmak, aynı yoldan farklı günlerde geçildiyse yeterli değildir.
- Örtüşen veya komşu pencereleri rastgele bölme. Yol kesimi/grup ayrımını önce yap.
- Ölçekleme, eksik değer doldurma ve özellik seçimini yalnızca eğitim kısmında öğren; doğrulamada Pipeline kullan.
- Konum ve kimlikleri ilk modelde özellik olarak kullanma.
- Ana ölçüt Macro-F1; sınıf bazlı kesinlik, duyarlılık, F1 ve karışıklık matrisini de raporla.
- Sürekli sürüşte olay tespiti ile önceden seçilmiş pencere sınıflandırmasını ayrı değerlendir.
- Hız, cihaz ve süspansiyon etkilerini sınırlılık olarak tartış. Tek araçtan çok araçlı genelleme iddiası çıkarma.

## Öğretmenden netleştirilecekler

- IEEE biçiminde ders raporu mu, gerçek konferans gönderimi mi?
- Dil, sayfa sınırı, teslim ve sunum süresi?
- Kendi verimizi toplama ve çalışan gösterim beklentisi?

## Başlangıç kaynakları

- Wu ve ark., 2020, An Automated Machine-Learning Approach for Road Pothole Detection Using Smartphone Sensor Data: https://doi.org/10.3390/s20195564
- IEEE konferans şablonları: https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/authoring-tools-and-templates/
- Gruplu doğrulama: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html
- phyphox girdi biçimi: https://phyphox.org/docs/file-format/input/

Her deneyde yazılım sürümleri, rastgelelik tohumu, veri grupları ve model ayarları kaydedilecek. Henüz başarı sonucu yoktur.
