def kullanicidan_tarih_al():
    while True:
        try:
            t1 = input("Başlangıç tarihini giriniz (Gün.Ay.Yıl): ")
            t2 = input("Bitiş tarihini giriniz (Gün.Ay.Yıl): ")
            
            gun1, ay1, yil1 = map(int, t1.split('.'))
            gun2, ay2, yil2 = map(int, t2.split('.'))

            if (yil1, ay1, gun1) > (yil2, ay2, gun2):
                print("Hata: Başlangıç tarihi, bitiş tarihinden büyük olamaz! Tekrar giriniz.")
            else:
                return gun1, ay1, yil1, gun2, ay2, yil2
        except ValueError:
            print("Hata: Lütfen tarihi Gün.Ay.Yıl formatında giriniz!")

def artir_tarih(gun, ay, yil):
    ay_gunleri = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]  
    if yil % 4 == 0 and (yil % 100 != 0 or yil % 400 == 0):  
        ay_gunleri[1] = 29  

    gun += 1
    if gun > ay_gunleri[ay - 1]:  
        gun = 1
        ay += 1
        if ay > 12:  
            ay = 1
            yil += 1
    return gun, ay, yil

def tariholustur(gun1, ay1, yil1, gun2, ay2, yil2):
    kategoriler = ['saglik', 'dunya', 'teknoloji']
    gazeteler = ['sabah']
    
    gun, ay, yil = gun1, ay1, yil1
    while (yil, ay, gun) <= (yil2, ay2, gun2):
        gun_str = f"{gun:02d}"  
        ay_str = f"{ay:02d}"  
        
        for gazete in gazeteler:
            gaste = f"www.{gazete}.com.tr"
            for kategori in kategoriler:
                print(f"{gaste}/{kategori}/{yil}-{ay_str}-{gun_str}")

        gun, ay, yil = artir_tarih(gun, ay, yil)  


gun1, ay1, yil1, gun2, ay2, yil2 = kullanicidan_tarih_al()

tariholustur(gun1, ay1, yil1, gun2, ay2, yil2)
