# Proje 3: Metin Dönüştürücü Araç — Ders Notu Özetleyici CLI

## Kullanıcı ve Amaç Tanımı
> **"Bu araç, üniversite öğrencileri için dağınık ders notlarını yapılandırılmış özetlere, kilit kavramlara ve çalışma sorularına dönüştürür."**

## Temperature Deneyi ve Seçim Gerekçesi
Aynı ders notu metni `0`, `0.5` ve `1.0` temperature değerleriyle test edilmiştir:
* **Temperature = 0.0 / 0.2 (Seçilen Değer):** Metne tamamen sadık kalır, kavram tanımlarını değiştirmez ve aynı girdi için her çalıştırmada tutarlı akademik özet üretir. Ders notu özetleme görevinde bilgi doğruluğu kritik olduğu için düşük temperature (`0.2`) tercih edilmiştir.
* **Temperature = 0.5:** Özet maddelerini hafifçe yeniden ifade eder; okunabilirliği korur ancak teknik terimlerde zaman zaman eş anlamlı kelimelere kayabilir.
* **Temperature = 1.0:** Yaratıcı benzetmeler ve farklı soru kalıpları üretir; beyin fırtınası veya hikâye yazımı için uygundur ancak birebir sınav notu çıkarmada risklidir.

## Nasıl Kullanılır?

1. **Temel Kullanım (Varsayılan `temperature=0.2`):**
   ```bash
   python arac.py ornekler/not1_veritabani.txt
   ```
2. **Özel Çıktı Dosyası ve Temperature Belirleme:**
   ```bash
   python arac.py ornekler/not2_algoritmalar.txt -o algoritmalar_ozet.md -t 0.2
   ```
3. **Uzun Metinleri Parçalara Bölerek Özetleme:**
   ```bash
   python arac.py ornekler/not3_isletim_sistemleri.txt --parca-boyutu 1500
   ```

## Örnek Çıktılar

### Örnek 1: `not1_veritabani.txt` Çıktısı
```markdown
# Ders Notu Özeti: İlişkisel Veritabanı ve Normalizasyon
> Ayarlar: Temperature=0.2 | Prompt=v2

## 1. Konu Özeti
- Veritabanı yönetim sistemlerinde (VTYS) veri tekrarını önlemek ve veri bütünlüğünü sağlamak için normalizasyon kuralları uygulanır.
- Birincil Anahtar (Primary Key): Tablodaki her kaydı benzersiz şekilde tanımlayan alandır ve NULL değer alamaz.
- Yabancı Anahtar (Foreign Key): İki tablo arasında ilişki kurmak için kullanılan ve başka bir tablonun birincil anahtarına referans veren alandır.

## 2. Önemli Kavramlar ve Tanımlar
- Birincil Anahtar (Primary Key): Tablodaki her kaydı benzersiz şekilde tanımlayan alandır ve NULL değer alamaz.
- Yabancı Anahtar (Foreign Key): İki tablo arasında ilişki kurmak için kullanılan ve başka bir tablonun birincil anahtarına referans veren alandır.
- 1NF (Birinci Normal Form): Her sütunda yalnızca atomik (bölünemez) değerler bulunmalı ve tekrarlayan gruplar olmamalıdır.
- 2NF ve 3NF: Kısmi bağımlılıklar ile geçişli bağımlılıklar ortadan kaldırılarak tablolar daha modüler hale getirilir.

## 3. Sınavda Çıkabilecek Kritik Sorular
1. İlişkisel Veritabanı ve Normalizasyon konusunun temel amacı ve çalışma mantığı nedir?
2. Metinde geçen temel kavramlar arasındaki farkları açıklayınız.
```

### Örnek 2: `not4_web_guvenligi.txt` Çıktısı
```markdown
# Ders Notu Özeti: Web Uygulama Güvenliği Temelleri
> Ayarlar: Temperature=0.2 | Prompt=v2

## 1. Konu Özeti
- Web uygulamaları dış dünyaya açık olduğu için kullanıcı girdilerinin doğrulanması kritik önem taşır.
- SQL Injection: Kullanıcı girdisinin doğrudan SQL sorgusuna eklenmesiyle saldırganın veritabanına yetkisiz erişim sağlamasıdır; Prepared Statements ile önlenir.
- XSS (Cross-Site Scripting): Zararlı JavaScript kodlarının güvenilir web sayfalarına enjekte edilerek diğer kullanıcıların tarayıcısında çalıştırılmasıdır.

## 2. Önemli Kavramlar ve Tanımlar
- SQL Injection: Kullanıcı girdisinin doğrudan SQL sorgusuna eklenmesiyle saldırganın veritabanına yetkisiz erişim sağlamasıdır; Prepared Statements ile önlenir.
- XSS (Cross-Site Scripting): Zararlı JavaScript kodlarının güvenilir web sayfalarına enjekte edilerek diğer kullanıcıların tarayıcısında çalıştırılmasıdır.
- HTTPS ve TLS: İstemci ile sunucu arasındaki veri trafiğini şifreleyerek ortadaki adam (MITM) saldırılarına karşı koruma sağlar.

## 3. Sınavda Çıkabilecek Kritik Sorular
1. Web Uygulama Güvenliği Temelleri konusunun temel amacı ve çalışma mantığı nedir?
2. Metinde geçen temel kavramlar arasındaki farkları açıklayınız.
```

## Ne Öğrendim?
1. Bir yazılım aracına başlamadan önce "kim kullanacak, ne girecek ve ne çıkacak?" sorusunu tek cümlede netleştirmenin gereksiz karmaşıklığı önlediğini öğrendim.
2. Komut satırı (CLI) arayüzünü `argparse` ile kurgulamanın hem parametre yönetimini hem de farklı dosyalarla hızlı test yapmayı kolaylaştırdığını deneyimledim.
3. Türkçe karakterlerin (`ş, ğ, ı, ü, ö, ç`) bozulmaması için dosya okuma ve yazma işlemlerinde açıkça `encoding="utf-8"` tanımlamanın şart olduğunu gördüm.
4. Özetleme ve bilgi çıkarma gibi doğruluk gerektiren görevlerde düşük `temperature` değerlerinin halüsinasyon riskini azalttığını kavradım.
5. Boş dosya veya bağlam penceresini aşan uzun metinler gibi kenar durumları (edge cases) yönetmenin basit bir betiği güvenilir bir araca dönüştürdüğünü öğrendim.
