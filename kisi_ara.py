def kisi_ara(rehber):
    # büyük küçük hafleri ve boşlukları temizliyoruz
    aranan = input("Aranacak isim: ").strip().lower()
    for kisi in rehber:
        if kisi["isim"].lower() == aranan:
            print(f"{kisi['isim']} - {kisi['numara']} ({kisi['grup']})")
            return  # Bulununca aramayı bitirir
    print(f'✘ "{aranan}" rehberde bulunamadı.')
