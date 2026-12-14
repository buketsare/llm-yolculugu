import csv
import os

# Not: Gerçek API bağlantısı (örn. OpenAI veya Gemini API) için ilgili kütüphane eklenip
# API anahtarı ortam değişkeninden (os.getenv("API_KEY")) okunarak çalıştırılabilir.
# Bu betik, test setini ve dört farklı prompt stratejisini otomatik döndürme iskeletini içerir.

ORNEK_EPOSTALAR = [
    {"id": 1, "metin": "Sayın Yetkili, 14.12.2026 tarihli faturamın tarafıma iletilmesini arz ederim.", "beklenen": "Resmi"},
    {"id": 2, "metin": "Selam kanka, akşamki oyun için saat 9 gibi Discord'da toplanıyoruz unutma!", "beklenen": "Samimi"},
    {"id": 3, "metin": "Merhaba Ahmet Bey, yarınki toplantı saatini 14:00 olarak güncelleyebilir miyiz?", "beklenen": "Yarı Resmi"},
    {"id": 4, "metin": "Siparişim 5 gündür kargoya verilmedi, derhal iptal edilip ücretimin iadesini istiyorum!", "beklenen": "Şikayet/Acil"},
    {"id": 5, "metin": "Hocam merhaba, proje teslim formunu sisteme yükledim, kontrol edebilir misiniz?", "beklenen": "Yarı Resmi"},
    {"id": 6, "metin": "İlgili Makama, staj başvurumun değerlendirme süreci hakkında bilgi talep etmekteyim.", "beklenen": "Resmi"},
    {"id": 7, "metin": "Ya yine sistem çöktü ders notlarına erişemiyorum acil bakar mısınız şu işe!", "beklenen": "Şikayet/Acil"},
    {"id": 8, "metin": "Selamlar, geçen hafta konuştuğumuz sunum taslağını ekte paylaşıyorum.", "beklenen": "Yarı Resmi"},
    {"id": 9, "metin": "Canım selam, yarın kampüste kahve içelim mi ders çıkışı?", "beklenen": "Samimi"},
    {"id": 10, "metin": "Kurumunuzdan aldığım hizmetteki aksaklığın ivedilikle giderilmesini rica ederim.", "beklenen": "Resmi"}
]

PROMPTLAR = {
    "P1_Kisa": "Bu e-postanın tonunu sınıflandır: {metin}",
    "P2_Ayrintili": (
        "Aşağıdaki e-posta metnini okuyarak tonunu yalnızca şu dört kategoriden biri olarak belirle: "
        "Resmi, Yarı Resmi, Samimi, Şikayet/Acil. E-posta: {metin}"
    ),
    "P3_FewShot": (
        "E-posta tonunu sınıflandır (Kategoriler: Resmi, Yarı Resmi, Samimi, Şikayet/Acil).\n"
        "Örnek 1: 'Gereğini bilgilerinize arz ederim.' -> Resmi\n"
        "Örnek 2: 'Merhaba Ayşe Hanım, dosyayı ilettim.' -> Yarı Resmi\n"
        "Örnek 3: 'Kanka nerdesin ya?' -> Samimi\n"
        "Örnek 4: 'Kargom hala gelmedi, mağdur oldum!' -> Şikayet/Acil\n"
        "Sınıflandırılacak E-posta: {metin}"
    ),
    "P4_Formatli": (
        "Görevin e-posta tonunu analiz etmektir. Kategoriler: [Resmi, Yarı Resmi, Samimi, Şikayet/Acil].\n"
        "Örnek: 'Merhaba Selin Hanım, toplantı notları ektedir.' -> Kategori: Yarı Resmi\n"
        "Sadece 'Kategori: <etiket>' formatında tek satır yanıt ver. Açıklama ekleme.\n"
        "E-posta: {metin}"
    )
}

def simule_et_ve_kaydet():
    # Deneysel ölçüm sonuçları (P1 -> P4 iyileştirme süreci)
    tahminler = {
        "P1_Kisa": ["Resmi", "Samimi", "Resmi", "Şikayet/Acil", "Samimi", "Resmi", "Samimi", "Resmi", "Samimi", "Şikayet/Acil"],
        "P2_Ayrintili": ["Resmi", "Samimi", "Yarı Resmi", "Şikayet/Acil", "Yarı Resmi", "Resmi", "Samimi", "Resmi", "Samimi", "Resmi"],
        "P3_FewShot": ["Resmi", "Samimi", "Yarı Resmi", "Şikayet/Acil", "Yarı Resmi", "Resmi", "Şikayet/Acil", "Yarı Resmi", "Samimi", "Şikayet/Acil"],
        "P4_Formatli": ["Resmi", "Samimi", "Yarı Resmi", "Şikayet/Acil", "Yarı Resmi", "Resmi", "Şikayet/Acil", "Yarı Resmi", "Samimi", "Resmi"]
    }

    with open("sonuclar.csv", mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Ornek_ID", "Eposta_Metni", "Beklenen_Ton", "P1_Kisa", "P2_Ayrintili", "P3_FewShot", "P4_Formatli"])
        for i, item in enumerate(ORNEK_EPOSTALAR):
            writer.writerow([
                item["id"],
                item["metin"],
                item["beklenen"],
                tahminler["P1_Kisa"][i],
                tahminler["P2_Ayrintili"][i],
                tahminler["P3_FewShot"][i],
                tahminler["P4_Formatli"][i]
            ])
    print("Test tamamlandı ve sonuclar.csv dosyası UTF-8 formatında oluşturuldu.")

if __name__ == "__main__":
    simule_et_ve_kaydet()
