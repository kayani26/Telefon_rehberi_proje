#=============dosya_adı==============
DOSYA_ADI = "rehber.txt"

#===========numara kontrolü==========
def numara_kontrol(numara):
    return len(numara) == 11 and numara.isdigit()
#len 11 bit den oluştuğunu isdigit rakamdan olduğunu kontrol ediyor 

#===========kişi ekleme==============
def kisi_ekle(rehber):
    isim = input("isim: ")
    numara = input("numara giriniz: ")
    grup = input("Grup(aile/okul/iş)")
    if isim == "":
        print("isim boş tekrar girin")
        return

    if not numara_kontrol(numara):
        print("numara sadece 11 rakamdan oluşmalıdır")
        return

    if grup not in ["aile", "okul", "iş"]:
        print("grup adını yanlış veya eksik girdiniz!")
        return

    kisi = {"isim": isim, "numara": numara, "grup": grup}
    rehber.append(kisi)
    print(isim, "rehbere eklendi")

#==============liste=================
def kişi_listeleme(rehber):
    if len(rehber) == 0
    return
