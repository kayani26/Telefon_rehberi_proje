def kisi_sil(rehber):
    silinecek = input("Silinecek isim: ").strip().lower()
    for kisi in rehber:
        if kisi["isim"].lower() == silinecek:
            rehber.remove(kisi)  # Kişiyi listeden çıkar
            print(f"{kisi['isim']} silindi.")
            return # döngüyü bitiriyor
    print(f"{silinecek} rehberde bulunamadı.")
