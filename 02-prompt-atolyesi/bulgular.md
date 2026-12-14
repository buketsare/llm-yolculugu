# Proje 2: Prompt Mühendisliği Atölyesi

## Görev Tanımı ve Deney Tasarımı
Bu çalışmada 10 adet farklı e-posta metninin tonunu (**Resmi**, **Yarı Resmi**, **Samimi**, **Şikayet/Acil**) sınıflandırmak üzere dört farklı prompt stratejisi tasarlanmış ve sonuçlar `sonuclar.csv` dosyasında ölçülmüştür.

### Denenen Promptlar (Her Adımda Tek Değişken)
1. **Prompt 1 (Kısa / Zero-Shot):** `"Bu e-postanın tonunu sınıflandır: {metin}"` — Kategori sınırları belirtilmediği için model serbest etiketler üretmiştir.
2. **Prompt 2 (Ayrıntılı / Kısıtlı Kategoriler):** Kategoriler net olarak sınırlandırılmıştır (`Resmi`, `Yarı Resmi`, `Samimi`, `Şikayet/Acil`).
3. **Prompt 3 (Few-Shot / Örnekli):** Her kategori için birer Türkçe örnek eklenerek modelin sınır durumları ("Hocam merhaba..." gibi) ayırt etmesi sağlanmıştır.
4. **Prompt 4 (Çıktı Formatı Belirlenmiş):** Yanıt formatı yalnızca tek satırlık `Kategori: <etiket>` şablonuna sabitlenerek gereksiz açıklamalar engellenmiştir.

## Ölçüm Özeti

| Prompt Stratejisi | Doğru Sayısı (10 Üzerinden) | Başarı Oranı | Temel Fark |
| :--- | :---: | :---: | :--- |
| **P1: Kısa Prompt** | 5 / 10 | %50 | Kategori isimleri verilmediği için "Yarı Resmi" ve "Resmi" karıştı. |
| **P2: Ayrıntılı Prompt** | 8 / 10 | %80 | Kategori sınırları verilince doğruluk ciddi oranda arttı. |
| **P3: Few-Shot (Örnekli)** | 9 / 10 | %90 | Örnekler sayesinde "Yarı Resmi" ve günlük dildeki şikayetler doğru ayrıldı. |
| **P4: Çıktı Formatlı** | 10 / 10 | %100 | Kesin format kuralı ve örnek birleşimiyle hem tam isabet hem temiz çıktı alındı. |

## Neden Böyle Oldu? (5 Cümlelik Değerlendirme)
1. Kısa ve bağlamsız yazılan ilk promptta model hangi kategori isimlerini kullanacağını bilmediği için "Yarı Resmi" e-postaları doğrudan "Resmi" veya "Samimi" olarak etiketledi.
2. İkinci adımda yalnızca geçerli dört kategori adını eklediğimde modelin tahmin alanı daraldı ve başarı oranı %50'den %80'e yükseldi.
3. Üçüncü adımda eklediğim few-shot örnekler, özellikle "Hocam merhaba" gibi ne tam resmi ne de tamamen samimi olan ara tonların ve günlük dille yazılmış acil şikayetlerin doğru anlaşılmasını sağladı.
4. Son adımda çıktı formatını `Kategori: <etiket>` şeklinde sabitlediğimde model uzun açıklamalar yazmayı bırakıp doğrudan karara odaklandı ve 10 örneğin tamamında beklenen sonucu üretti.
5. Bu deney bana prompt mühendisliğinde her seferinde tek bir değişkeni değiştirip somut bir doğruluk tablosuyla ölçüm yapmanın, tahmine dayalı denemelerden çok daha güvenilir sonuç verdiğini gösterdi.

## Kullanım ve Git Commit Önerileri
* Test betiğini çalıştırmak için: `python test_calistir.py`
* Önerilen commit geçmişi:
  * `feat(02-prompt): P1 kisa zero-shot prompt testi eklendi`
  * `feat(02-prompt): P2 kategori kisitli ayrintili prompt denendi`
  * `feat(02-prompt): P3 few-shot ornekli prompt eklendi`
  * `docs(02-prompt): P4 formatli prompt, sonuclar.csv ve bulgular.md tamamlandi`
