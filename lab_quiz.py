
# Adım1.1
branslar = ("Yazılım", "Tasarım", "Pazarlama")
#Adım1.2
tum_ogrenciler = []

# Adım 2
ogrenci1 = ["  Ahmet Yılmaz  ".strip(), ["Yazılım"]]
ogrenci2 = ["  Ayşe Zengin  ".strip(), ["Tasarım", "Pazarlama"]]
ogrenci3 = ["  Mehmet Kaya  ".strip(), ["Pazarlama", "Yazılım"]]

tum_ogrenciler.append(ogrenci1)
tum_ogrenciler.append(ogrenci2)
tum_ogrenciler.append(ogrenci3)

print("İlk kayıtlar:", tum_ogrenciler)

# Adım 3
baskan = ["Zeynep Yüksel", ["Yazılım"]]
tum_ogrenciler.insert(0, baskan)

print("Toplam Kayıtlı Öğrenci Sayısı:", len(tum_ogrenciler))

# Adım 4
tum_ogrenciler.remove(["Ayşe Zengin", ["Tasarım", "Pazarlama"]])

son_ogrenci = tum_ogrenciler.pop()
print("Sistemden en son çıkan öğrenci:", son_ogrenci[0])

# Adım 5.1
tum_ogrenciler.append(["Burak Tan", ["Tasarım"]])
#adım 5.2
gecici_liste = sorted(tum_ogrenciler)
print("Alfabetik geçici liste:", gecici_liste)

print("Orijinal liste:", tum_ogrenciler)
# Adım 5.3
tum_ogrenciler.sort()
print("Kalıcı alfabetik liste:", tum_ogrenciler)
