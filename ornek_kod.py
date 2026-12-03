# Telefon Rehberi - basit sürüm

DOSYA_ADI = "rehber.txt"


def rehberi_yukle(rehber):
    """Dosyadaki kişileri okuyup rehber listesine ekler."""
    dosya = open(DOSYA_ADI, "a", encoding="utf-8")  # dosya yoksa oluşturur
    dosya.close()

    dosya = open(DOSYA_ADI, "r", encoding="utf-8")
    for satir in dosya:
        parcalar = satir.strip().split(";")
        if len(parcalar) == 3:
            kisi = {"isim": parcalar[0], "numara": parcalar[1], "grup": parcalar[2]}
            rehber.append(kisi)
    dosya.close()


def rehberi_kaydet(rehber):
    """Tüm kişileri her satıra isim;numara;grup olarak yazar."""
    dosya = open(DOSYA_ADI, "w", encoding="utf-8")
    for kisi in rehber:
        dosya.write(kisi["isim"] + ";" + kisi["numara"] + ";" + kisi["grup"] + "\n")
    dosya.close()


def kisi_ekle(rehber):
    isim = input("İsim: ").strip()
    numara = input("Numara: ").strip()

    if isim == "":
        print("✘ Hata: İsim boş olamaz.")
    elif len(numara) != 11 or not numara.isdigit():
        print("✘ Hata: Numara 11 haneli ve sadece rakam olmalı.")
    else:
        grup = input("Grup (aile/okul/iş): ").strip().lower()
        if grup == "aile" or grup == "okul" or grup == "iş":
            rehber.append({"isim": isim, "numara": numara, "grup": grup})
            print("✔️ " + isim + " rehbere eklendi.")
        else:
            print("✘ Hata: Grup aile, okul veya iş olmalı.")


def kisi_ara(rehber):
    aranan = input("Aranacak isim: ").strip().lower()
    bulundu = False
    for kisi in rehber:
        if kisi["isim"].lower() == aranan:
            print(kisi["isim"] + " → " + kisi["numara"] + " (" + kisi["grup"] + ")")
            bulundu = True
    if not bulundu:
        print('✘ "' + aranan + '" rehberde bulunamadı.')


def kisileri_listele(rehber):
    print("--- Rehber (" + str(len(rehber)) + " kişi) ---")
    sira = 1
    for kisi in rehber:
        print(str(sira) + ". " + kisi["isim"] + " | " + kisi["numara"] + " | " + kisi["grup"])
        sira = sira + 1


def kisi_sil(rehber):
    silinecek = input("Silinecek isim: ").strip().lower()
    bulundu = False
    for kisi in rehber:
        if kisi["isim"].lower() == silinecek and not bulundu:
            rehber.remove(kisi)
            print("✔️ " + kisi["isim"] + " silindi.")
            bulundu = True
    if not bulundu:
        print('✘ "' + silinecek + '" rehberde bulunamadı.')


# ---- Ana program ----
rehber = []
rehberi_yukle(rehber)

print("=== TELEFON REHBERİ ===")
print("1 - Kişi ekle")
print("2 - Kişi ara")
print("3 - Kişileri listele")
print("4 - Kişi sil")
print("0 - Çıkış")

secim = ""
while secim != "0":
    secim = input("\nSeçiminiz: ").strip()
    if secim == "1":
        kisi_ekle(rehber)
    elif secim == "2":
        kisi_ara(rehber)
    elif secim == "3":
        kisileri_listele(rehber)
    elif secim == "4":
        kisi_sil(rehber)
    elif secim == "0":
        rehberi_kaydet(rehber)
        print("Rehber kaydedildi. Görüşmek üzere!")
    else:
        print("✘ Geçersiz seçim, 0-4 arasında girin.")
