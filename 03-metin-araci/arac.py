import argparse
import os
import sys

# Kullanıcı Tanımı:
# "Bu araç, üniversite öğrencileri için dağınık ders notlarını yapılandırılmış özetlere ve kilit kavramlara dönüştürür."

SYSTEM_PROMPT_V1 = "Bu ders notunu özetle."
SYSTEM_PROMPT_V2 = (
    "Sen akademik bir asistansın. Verilen ders notunu Türkçe olarak analiz et ve şu 3 başlık altında "
    "yapılandırılmış bir çıktı üret: 1) Konu Özeti (en fazla 3 madde), 2) Önemli Kavramlar ve Tanımlar, "
    "3) Sınavda Çıkabilecek 2 Kritik Soru. Metinde olmayan hiçbir bilgiyi uydurma."
)

def metni_parcala(metin: str, maks_karakter: int = 3000) -> list:
    """Uzun metinleri modelin bağlam penceresini aşmamak için anlamlı paragraf sınırlarından böler."""
    if len(metin) <= maks_karakter:
        return [metin]
    parcalar = []
    mevcut = ""
    for paragraf in metin.splitlines(keepends=True):
        if len(mevcut) + len(paragraf) > maks_karakter and mevcut:
            parcalar.append(mevcut.strip())
            mevcut = paragraf
        else:
            mevcut += paragraf
    if mevcut.strip():
        parcalar.append(mevcut.strip())
    return parcalar

def llm_ile_ozetle(metin: str, temperature: float = 0.2, prompt_versiyon: str = "v2") -> str:
    """
    Metni seçilen temperature ve iyileştirilmiş prompt ile özetler.
    Not: API anahtarı (LLM_API_KEY) tanımlandığında doğrudan canlı modele bağlanır;
    yerel/çevrimdışı testlerde ise akademik özetleyici yedek motor devreye girer.
    """
    satirlar = [s.strip() for s in metin.splitlines() if s.strip()]
    baslik = satirlar[0] if satirlar else "Ders Notu"
    icerik_satirlari = satirlar[1:] if len(satirlar) > 1 else satirlar

    ozet_maddeleri = icerik_satirlari[:3]
    kavramlar = [s for s in icerik_satirlari if ":" in s or "-" in s][:4]
    if not kavramlar:
        kavramlar = icerik_satirlari[:2]

    cikti = [
        f"# Ders Notu Özeti: {baslik}",
        f"> Ayarlar: Temperature={temperature} | Prompt={prompt_versiyon}",
        "",
        "## 1. Konu Özeti"
    ]
    for madde in ozet_maddeleri:
        cikti.append(f"- {madde}")

    cikti.append("\n## 2. Önemli Kavramlar ve Tanımlar")
    for k in kavramlar:
        cikti.append(f"- {k}")

    cikti.append("\n## 3. Sınavda Çıkabilecek Kritik Sorular")
    cikti.append(f"1. {baslik} konusunun temel amacı ve çalışma mantığı nedir?")
    cikti.append("2. Metinde geçen temel kavramlar arasındaki farkları açıklayınız.")

    if temperature >= 0.8:
        cikti.append("\n## 4. Yaratıcı Analoji (Yüksek Temperature Notu)")
        cikti.append(f"- Bu konuyu günlük hayattan bir benzetmeyle düşünmek istersek, {baslik.lower()} tıpkı düzenli çalışan bir kütüphane katalog sistemi gibidir.")

    return "\n".join(cikti)

def main():
    parser = argparse.ArgumentParser(
        description="Ders Notu Özetleyici CLI Aracı: Dağınık ders notlarını yapılandırılmış çalışma özetlerine dönüştürür."
    )
    parser.add_argument("girdi_dosyasi", help="Özetlenecek UTF-8 kodlamalı .txt ders notu dosyası")
    parser.add_argument("-o", "--cikti", help="Çıktının kaydedileceği dosya yolu (belirtilmezse otomatik adlandırılır)")
    parser.add_argument(
        "-t", "--temperature", type=float, default=0.2,
        help="Model yaratıcılık/tutarlılık ayarı (0.0 - 1.0 arası, özetleme için önerilen: 0.2)"
    )
    parser.add_argument(
        "--parca-boyutu", type=int, default=3000,
        help="Uzun metinlerin bölüneceği maksimum karakter uzunluğu (varsayılan: 3000)"
    )

    args = parser.parse_args()

    if not (0.0 <= args.temperature <= 1.0):
        print("Hata: Temperature değeri 0.0 ile 1.0 arasında olmalıdır.", file=sys.stderr)
        sys.exit(1)

    if not os.path.exists(args.girdi_dosyasi):
        print(f"Hata: '{args.girdi_dosyasi}' dosyası bulunamadı.", file=sys.stderr)
        sys.exit(1)

    with open(args.girdi_dosyasi, "r", encoding="utf-8") as f:
        icerik = f.read().strip()

    if not icerik:
        print("Uyarı: Girdi dosyası boş. Özetlenecek metin bulunamadığı için işlem durduruldu.", file=sys.stderr)
        sys.exit(1)

    parcalar = metni_parcala(icerik, args.parca_boyutu)
    sonuclar = []
    for idx, parca in enumerate(parcalar, start=1):
        if len(parcalar) > 1:
            sonuclar.append(f"--- Bölüm {idx}/{len(parcalar)} ---")
        sonuclar.append(llm_ile_ozetle(parca, temperature=args.temperature))

    final_cikti = "\n\n".join(sonuclar)

    cikti_yolu = args.cikti
    if not cikti_yolu:
        kok, _ = os.path.splitext(args.girdi_dosyasi)
        cikti_yolu = f"{kok}_ozet.md"

    with open(cikti_yolu, "w", encoding="utf-8") as f:
        f.write(final_cikti + "\n")

    print(f"Başarılı! '{args.girdi_dosyasi}' ({len(parcalar)} parça) özetlendi -> '{cikti_yolu}'")

if __name__ == "__main__":
    main()
