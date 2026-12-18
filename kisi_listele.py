def kisileri_listele(rehber):
    print(f"--- Rehber ({len(rehber)} kişi) ---")
    # enumerate, listeyi dolaşırken sıra numarasını da verir
    # start=1 ile numaralar 0 yerine 1'den başlar
    for sira, kisi in enumerate(rehber, start=1):
        print(f"{sira}. {kisi['isim']} | {kisi['numara']} | {kisi['grup']}")
