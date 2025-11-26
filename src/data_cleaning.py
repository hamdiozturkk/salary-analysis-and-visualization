import pandas as pd
import numpy

verikumesi = pd.read_csv("../data/olympics_data.csv")
# columns = dict(Name="isim",Age="yas")

basliklar = {
    "Name":"isim","Sex":"cinsiyet",
    "Age":"yas","Height":"boy",
    "Weight":"kilo","Team":"takim",
    "Games":"oyunlar","Year":"yil",
    "City":"sehir","Medal":"madalya"
}

def boyKiloHesapla(verikumesi):
    # Boy ve Kilo Sütunlarında NaN değerlerini Ortalamaya Göre Düzenle

    benzersiz = pd.unique(verikumesi.Event)
    print("Oynanan Spor Dalları: ", len(benzersiz))

    gecici_veri = verikumesi.copy()  # Orjinal veri sabit kalsın -> kopyasını oluştur
    boy_kilo = ["boy", "kilo"]  # boy ve kilo alanlarını ayrı listede tut

    for spordali in benzersiz:
        sporfiltre = gecici_veri.Event == spordali  # spordali yazılı olanları sporfiltreye ata
        verifiltre = gecici_veri[sporfiltre].copy()

        # boy-kilo işlemi > NaN olup olmadığını kontrol ediyoruz
        for deger in boy_kilo:
            ortalama = numpy.round(numpy.mean(verifiltre[deger]), 2)
            # boy ve kilosu NaN ise çalış:
            if numpy.isnan(ortalama):
                tumVeriOrt = numpy.round(numpy.mean(verikumesi[deger]), 2)
                verifiltre[deger] = verifiltre[deger].fillna(tumVeriOrt)
            else:
                verifiltre[deger] = verifiltre[deger].fillna(ortalama)

        gecici_veri.loc[sporfiltre, :] = verifiltre

    verikumesi = gecici_veri.copy()
    print(verikumesi.head(7))
    return verikumesi


# Verisette Sütun Başlıklarını Türkçeye çeviriyorum.
verikumesi.rename(columns=basliklar, inplace=True) #  inplace=True > Yazmadığım değerleri varsayılan şeklinde getir.
print("### Sütun Başlıkları Türkçe Yapılıyor ###", verikumesi.head(4))  # Sütunu 18. satırda silip gösterdiğim için yorum yazdım

# Kullanılmayan Sütunu Silme İşlemi
verikumesi = verikumesi.drop(columns="ID", axis=1)
print("### Kullanılmayan Sütun Temizlendi ###",verikumesi.head(4))

verikumesi2 = boyKiloHesapla(verikumesi)

# Yaş Sütununda Kayıp Verileri Doldurma İşlemi

yasort = numpy.round(numpy.mean(verikumesi2["yas"]))
print("### Tüm Sporcuların Yaş Ortalaması:", yasort)  # ort=26

# Verisette Yası NaN Olanlara yasort değerini yaz
verikumesi2.yas = verikumesi2.yas.fillna(yasort)


## Madalya Alamayan Sporcuları Kayıtları Silme İşlemi
madalya = verikumesi2.madalya
print("Madalya Alamayan Sporcu Sayısı: ", pd.isnull(madalya).sum() ) # 231333

# Madalya Filtresi (Gold,Silver,Bronze  ayırma işlemi)
madalya_filtresi = ~pd.isnull(madalya) # madalya sütununda içi boş olmayanları değişkene at
verikumesi2 = verikumesi2[madalya_filtresi]
print(verikumesi2.head())

# Dosya Olarak Kaydet
verikumesi2.to_csv("../data/olympics_cleaned.csv") # Temiz Veriyi çıktı olarak ayarladık.

# Alternatif Kaydetme Seçeneği: verikumesi2.to_html("./olympics_cleaned.html")