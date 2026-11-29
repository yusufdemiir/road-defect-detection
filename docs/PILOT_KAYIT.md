# Pilot kayıt protokolü

1. Telefon modeli, işletim sistemi, araç ve tutucu yerini kaydet. Telefon eksenlerini aracın eksenleriyle ilişkilendir.
2. İvmeölçer ve jiroskop için yaklaşık 50 Hz başlangıç hedefi kullan; gerçek sıklığı dosyadan ölç. GPS daha düşük sıklıkta olabilir.
3. Ham ivmenin yerçekimi içerip içermediğini ve her kanalın birimini kaydet. Ham veriyi koru.
4. Önce araç dururken 30–60 saniye, ardından 15–20 dakika sürüş kaydet.
5. Sürücü telefonla ilgilenmesin. Yolcu gözlemi veya ayrı sabit video ile olayları işaretle. Tehlikeli olay üretme.
6. Etiket zamanı ile sensör zamanının ortak başlangıcını ve aradaki gecikmeyi doğrula. Kanallar için ayrı zaman sütunlarını koru; yalnızca satır numarasıyla birleştirme.
7. İlk dosyada boşluk, tekrar eden zaman, sıralama ve birimleri incele. Büyük darbeleri otomatik aykırı değer diye silme.

## Sınıflar

- `normal`: gözlemle normal olduğu doğrulanan yol bölümü.
- `pothole`: tekerleğin geçtiği yerel çökme.
- `speed_bump`: bilinen kasisten geçiş.
- `rough_road`: bir süre devam eden bozuk asfalt.
- `uncertain`: belirsiz veya karışık kesit; ilk eğitim dışında.

Fren ve viraj yüzey sınıfı değildir; ayrı not düş. Gözlemlenmemiş her kesiti otomatik normal sayma.

## Ortak dosya biçimi

Şablonlarda `t_s` kayıt başlangıcına göre saniyedir. Konum ve olay zamanlarını aynı başlangıca dönüştür; ham zamanları ayrıca koru. İvme m/s², jiroskop rad/s, hız m/s. Eksik GPS değerini sıfırla doldurma.

Her sürüş için `data/raw/<surus_kimligi>/` altında ham dışa aktarımı ve kayıt notunu sakla. Veri dönüştürülünce ortak başlıkları kullan. Şablon dosyaları gerçek ölçüm içermez.

Konum ve videoları herkese açık depoya ekleme. Kayıt aracı seçildikten sonra dışa aktarım biçimine uygun dönüştürücü hazırlanacak.
