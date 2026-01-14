"""
1-100 arası sayı tutacak bilgisayar
10 tahmin hakkı var kullanıcının
tahminde:
-doğru mu oyun biter
-tahmin tutulan sayıdan büyüksa yanlış daha küçük
- küçükse yanlış daha büyük
- tahmin hakkı biterse game over... sayı x yazacak
"""
import random
import json
import datetime
import sys
#skor kaydetme:
def skor_kaydet(isim,skor,zorluk):
    "Skoru json dosyasına kaydedip yüksek skor sistemi kurma"
    yeni_skor={ #skorun hangi formatta kaydedileceği yazıldı
        "isim":isim,
        "skor":skor,
        "zorluk":zorluk,
        "tarih":datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S") #bugünü tarih saat olarak alır, saat yoksa now değil date
    }
    try:
        with open("skorlar.json","r",encoding="utf-8") as f: # dosyayı açmayı dene "r" reading yani okumak için
            tum_skorlar = json.load(f) #tüm skorları göndermesi için yazdık
    except FileNotFoundError: #eğer dosya yoksa, boşsa
            tum_skorlar = [] # tüm skorlar listesi boş kalsın dedik
    mevcut_skorlar = tum_skorlar + [yeni_skor]
    mevcut_skorlar.sort(key=lambda x: (x["tarih"])) #tarihe göre sıralamak için
    mevcut_skorlar.sort(key=lambda x: (x["skor"]), reverse=True) # puana göre sıralamak için
    en_iyi_bes = mevcut_skorlar[:5] # tüm skorlardan en büyük 5 (ilk 5'i) yeni bir parametre ile yakaladık
    with open("skorlar.json", "w", encoding="utf-8") as f: #dosyayı açmak için yazdık yine ama bu sefer "w" yani write için
        json.dump(en_iyi_bes, f, ensure_ascii=False, indent=2) # en iyi beş skoru kaydettik ensure ascii false: ingilizce karakter kullanma kapalı
        print("Skorun Kaydedildi!")

#skor gösterme
def skorlari_goster():
    """skorları göstermeyi kodlama"""
    try:
        with open("skorlar.json", "r", encoding="utf-8") as f: #r okumak için
            skorlar=json.load(f) #dosyayı yükle dedik
        print(f"\n"+"="*50)
        print(f"En iyi 5 skor:")
        for i, skor in enumerate(skorlar,1):
            print(f"{i}. {skor['isim']:10} {skor['skor']:4} puan {skor['zorluk']:4} ({skor['tarih']})")
        print("="*50)
    except FileNotFoundError:
        print("Kayıtlı skor bulunamadı!")

tutulanSayi = 0
print(f"Hoş geldiniz! 1'den 3'e kadar bir zorluk seviyesi seçin:\n1- Kolay 1-50\n2- Orta 1-100\n3- Zor 1-150\n ")

print('='*100)
while True:
    try:
        zorlukSeviyesi = int(input())
        if zorlukSeviyesi==1:
            tutulanSayi = random.randint(1,50)
            print(f"Tamamdır. Hadi başlayalım!")
            print('=' * 30)
            print(f"Merhaba! Bilgisayar 1'den 50'ye kadar bir sayı tuttu tahmin et!\n Tahmin hakkın 10")
            break
        elif zorlukSeviyesi==2:
            tutulanSayi = random.randint(1,100)
            print(f"Tamamdır. Hadi başlayalım!")
            print(f"Merhaba! Bilgisayar 1'den 100'e kadar bir sayı tuttu tahmin et!\n Tahmin hakkın 10")
            break
        elif zorlukSeviyesi==3:
            tutulanSayi = random.randint(1,150)
            print(f"Tamamdır. Hadi başlayalım!")
            print(f"Merhaba! Bilgisayar 1'den 150'ye kadar bir sayı tuttu tahmin et!\n Tahmin hakkın 10")
            break
        else:
            print(f"Geçerli bir zorluk seviyesi girmediniz! Tekrar Deneyin: ")
    except ValueError:
        print(f"Geçerli bir sayı girin!")


tahminHakki= 10
skor =0
while tahminHakki > 0:
    try:
        tahmin = int(input())
        print(tahmin)
    except ValueError:
        print(f"Lütfen geçerli bir sayı girin!")
        continue

    if tahmin == tutulanSayi:
        #puantaj
        if zorlukSeviyesi==1:
            skor= tahminHakki*10
            zorluk_adi= "Kolay"
        elif zorlukSeviyesi==2:
            skor= tahminHakki*20
            zorluk_adi= "Orta"
        elif zorlukSeviyesi==3:
            zorluk_adi= "Zor"
            skor= tahminHakki*30
        print(f"Tebrikler! Doğru bildiniz. Sayı: ",tutulanSayi)
        print(f"Skorunuz{skor}")
        print(f"Skorunuzu kaydetmek için isminizi girin:")
        isim = input()
        if not isim:
            isim = "Misafir"
        skor_kaydet(isim,skor,zorluk_adi)
        print(F"OYNADIĞINIZ İÇİN TEŞEKKÜRLER \n SKORLARI GÖRMEK İÇİN 1'E BASINIZ")
        tercih = int(input())
        if tercih==1:
            skorlari_goster()
        else:
            print("Geçerli bir seçim yapmadınız! İyi günler!")
        break
    elif tahmin<tutulanSayi:
         tahminHakki = tahminHakki - 1
         print(f'Yanlış tahmin! Daha büyük bir sayı...\n Kalan tahmin hakkı: ',tahminHakki)

    elif tahmin>tutulanSayi:
         tahminHakki = tahminHakki - 1
         print(f'Yanlış tahmin! Daha küçük bir sayı...\n Kalan tahmin hakkı:  ',tahminHakki)

    if tahminHakki==0:
         print(f"Game Over! Sayı: ",tutulanSayi)
         break

if sys.platform=="win32":
    input("\n⏎ Çıkış yapmak için ENTER'a basın...")