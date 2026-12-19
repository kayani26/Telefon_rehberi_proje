HARFLER = "qwwertyuıopğüasdfghjklşizxcvbnmöç"

def kisi_ekle(rehber):
    while True:  # İsim doğru girilene kadar sor
        isim = input("İsim: ").strip().lower() # boşluk siler hafleri küçültür
        hatali = False
        for karakter in isim:
            if karakter not in HARFLER:
                hatali = True

        if isim == "":
            print(" İsim boş olamaz.")
        elif hatali:
            print(" İsimde sadece harf olmalı.")
        else:
            break
            
    while True:
        numara = input("Numara: ").strip()
        if not numara.isdigit():
            print(" Lütfen sadece rakam giriniz.")
        elif len(numara) != 11:
            print(" Numara 11 haneli olmalı.")
        else:
            break

    while True:
        grup = input("Grup (aile/okul/iş): ").strip().lower()
        if grup in ("aile", "okul", "iş"):
            break
        print(" Grup aile, okul veya iş olmalı.")

    # kişiyi listeye ekler 
    rehber.append({"isim": isim, "numara": numara, "grup": grup})
    print(f"{isim} rehbere eklendi.")
