from pathlib import Path

# Dosya yolu bu dosyanın klasörüne sabit, nereden çalıştırırsanız çalıştırın
DOSYA_ADI = Path(__file__).parent / "rehber.txt"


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
        # Program ilk kez çalışıyorsa dosya henüz yoktur
        # Hata verip çökmek yerine boş rehberle devam ederiz
        pass
    return rehber  # Doldurulan listeyi çağıran yere ver


def rehberi_kaydet(rehber):
    # "w" = yazma modu. Dosyayı sıfırlar ve tüm listeyi baştan yazar
    with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
        for kisi in rehber:
            # Her kişiyi bir satıra, aralarına ";" koyarak yazarız
            dosya.write(f"{kisi['isim']};{kisi['numara']};{kisi['grup']}\n")
