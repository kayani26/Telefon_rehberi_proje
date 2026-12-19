from pathlib import Path

DOSYA_ADI = Path(__file__).parent / "rehber.txt"


def rehberi_yukle():
    rehber = [] 
    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            for satir in dosya:  
                if len(parcalar) == 3:  
                    rehber.append({"isim": parcalar[0],
                                   "numara": parcalar[1],
                                   "grup": parcalar[2]})
    except FileNotFoundError:
        print("Rehber dosyası bulunamadı, yeni oluşturulacak.")
        # dosya henüz oluşturulmadıysa bu mesajı verir 

def rehberi_kaydet(rehber):
    # "w" = yazma modu. Dosyayı sıfırlar ve tüm listeyi baştan yazar
    with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
        for kisi in rehber:
            dosya.write(f"{kisi['isim']},{kisi['numara']},{kisi['grup']}")
