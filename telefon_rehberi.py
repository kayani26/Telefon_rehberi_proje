# ===================== TELEFON REHBERİ =====================
# Kişileri ekler, arar, listeler, siler ve dosyada saklar.

# Kişilerin kaydedileceği dosyanın adı. Başa yazdık ki
# değiştirmek gerekirse tek yerden değişsin.
DOSYA_ADI = "rehber.txt"


# ---------- 1. Numara kontrolü ----------
def numara_kontrol(numara):
    # Numara tam 11 karakter VE sadece rakamlardan oluşuyorsa True döner.
    # "and" ile bağlandığı için iki şart da doğru olmalı.
    # return, sonucu fonksiyonu çağıran satıra geri gönderir.
    return len(numara) == 11 and numara.isdigit()


# ---------- 2. Dosyadan okuma ----------
def rehberi_yukle():
    # Program açılınca kayıtlı kişileri dosyadan okuyup listeye koyar.
    rehber = []  # Her kişi bir sözlük, hepsi bu listenin içinde duracak
    try:
        # "r" = okuma modu. "with" bloğu bitince dosyayı kendisi kapatır.
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            for satir in dosya:  # Dosyayı satır satır dolaş
                # Satır "isim;numara;grup" biçiminde. strip() sondaki
                # \n karakterini temizler, split(";") parçalara ayırır.
                parcalar = satir.strip().split(";")
                if len(parcalar) == 3:  # Bozuk satırları atla
                    rehber.append({"isim": parcalar[0],
                                   "numara": parcalar[1],
                                   "grup": parcalar[2]})
    except FileNotFoundError:
        # Program ilk kez çalışıyorsa dosya henüz yoktur.
        # Hata verip çökmek yerine boş rehberle devam ederiz.
        pass
    return rehber  # Doldurulan listeyi çağıran yere ver


# ---------- 3. Dosyaya yazma ----------
def rehberi_kaydet(rehber):
    # "w" = yazma modu. Dosyayı sıfırlar ve tüm listeyi baştan yazar.
    with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
        for kisi in rehber:
            # Her kişiyi bir satıra, aralarına ";" koyarak yazarız.
            dosya.write(f"{kisi['isim']};{kisi['numara']};{kisi['grup']}\n")


# ---------- 4. Kişi ekleme ----------
def kisi_ekle(rehber):
    isim = input("İsim: ").strip()
    if isim == "" or ";" in isim:
        # ";" dosyada ayraç olarak kullanıldığı için isimde olamaz.
        print("✘ Hata: İsim boş olamaz ve ';' içeremez.")
        return  # Hata varsa fonksiyondan hemen çık

    numara = input("Numara: ").strip()
    if not numara_kontrol(numara):  # Yukarıdaki fonksiyonu kullanıyoruz
        print("✘ Hata: Numara 11 haneli ve sadece rakam olmalı.")
        return

    # lower() ile "AİLE", "Aile" gibi girişler de kabul edilir.
    grup = input("Grup (aile/okul/iş): ").strip().lower()
    if grup not in ("aile", "okul", "iş"):
        print("✘ Hata: Grup aile, okul veya iş olmalı.")
        return

    # Tüm kontroller geçtiyse kişiyi sözlük olarak listeye ekle.
    rehber.append({"isim": isim, "numara": numara, "grup": grup})
    print(f"✔️ {isim} rehbere eklendi.")


# ---------- 5. Kişi arama ----------
def kisi_ara(rehber):
    # Büyük/küçük harf farkı olmasın diye ikisini de lower() yapıyoruz.
    aranan = input("Aranacak isim: ").strip().lower()
    for kisi in rehber:
        if kisi["isim"].lower() == aranan:
            print(f"{kisi['isim']} → {kisi['numara']} ({kisi['grup']})")
            return  # Bulununca aramayı bitir
    # Döngü bitti ve return'e hiç girilmediyse kişi yoktur.
    print(f'✘ "{aranan}" rehberde bulunamadı.')


# ---------- 6. Listeleme ----------
def kisileri_listele(rehber):
    print(f"--- Rehber ({len(rehber)} kişi) ---")
    # enumerate, listeyi dolaşırken sıra numarasını da verir.
    # start=1 ile numaralar 0 yerine 1'den başlar.
    for sira, kisi in enumerate(rehber, start=1):
        print(f"{sira}. {kisi['isim']} | {kisi['numara']} | {kisi['grup']}")


# ---------- 7. Kişi silme ----------
def kisi_sil(rehber):
    silinecek = input("Silinecek isim: ").strip().lower()
    for kisi in rehber:
        if kisi["isim"].lower() == silinecek:
            rehber.remove(kisi)  # Kişiyi listeden çıkar
            print(f"✔️ {kisi['isim']} silindi.")
            # Önemli: Döngü sürerken listeden eleman silmek sorun çıkarabilir.
            # return ile hemen çıktığımız için döngü devam etmez.
            return
    print(f'✘ "{silinecek}" rehberde bulunamadı.')


# ---------- 8. Ana program ----------
def main():
    rehber = rehberi_yukle()  # Başlarken eski kayıtları getir

    print("=== TELEFON REHBERİ ===")
    print("1 - Kişi ekle")
    print("2 - Kişi ara")
    print("3 - Kişileri listele")
    print("4 - Kişi sil")
    print("0 - Çıkış")

    while True:  # Kullanıcı 0 girene kadar menü tekrar tekrar sorulur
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
            rehberi_kaydet(rehber)  # Çıkmadan önce değişiklikleri dosyaya yaz
            print("Rehber kaydedildi. Görüşmek üzere!")
            break  # Döngüyü bitirir, program sona erer
        else:
            print("✘ Geçersiz seçim, 0-4 arasında girin.")


main()