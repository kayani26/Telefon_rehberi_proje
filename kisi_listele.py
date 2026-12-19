def kisileri_listele(rehber):
    print(f"--- Rehber ({len(rehber)} kişi) ---")
    sira = 1 
    for kisi in rehber:
        print(f"{sira}. {kisi['isim']} | {kisi['numara']} | {kisi['grup']}")
        sira += 1
        # kişileri numaralarla listeler
