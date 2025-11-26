## Yaş-Boy-Kilo-Yil Değerlere Göre Grafik

import matplotlib.pyplot as plt
import pandas
import seaborn

mydata = pandas.read_csv("../data/cleaned_olympics.csv")

def histogram_graphic(basliklar):
    plt.figure()
    plt.hist(mydata[basliklar], bins=80, color="black", orientation="horizontal", range=(25,80)) # histogram: çubuk grafiği oluştur
    # orientation="horizontal", range=(25,80) #Yönlendirme = Başlangıç-bitişe göre aralık belirtir
    plt.ylabel("Sayısal")
    plt.xlabel("YAŞ BİLGİSİ")
    plt.title(basliklar + " Bilgisi Grafiği")
    plt.savefig("../results/histogram_graphic.pdf")

# histogram_graphic("yas")

def hist_2D():
    plt.figure()
    plt.hist2d(mydata["boy"], mydata["kilo"], bins=20, color="gray")
    plt.xlabel("BOY")
    plt.ylabel("KILO")
    plt.title("Boy-Kilo 2D HIST Grafiği")
    plt.savefig("../results/hist_2d_graphic.pdf")

# hist_2D()

### Hepsini Görme
basliklar = ["yil","yas","boy","kilo"]
# for baslik in basliklar : histogram_graphic(baslik)


## MADALYALARA GORE SINIFLANDIRMA
gecici_veri = mydata.copy() # orijinal veri kalsın, kopyasını al
gecici_veri = pandas.get_dummies(gecici_veri, columns=["madalya"])
veri = gecici_veri[["takim",  "madalya_Gold",  "madalya_Silver", "madalya_Bronze"]].groupby(["takim"]).sum().sort_values(by="madalya_Gold", ascending=False)
#print("#### TAKIMLARIN MADALYA ALMA DURUMUNA GÖRE SIRALAMASI ####", veri.head(10))


veri = gecici_veri[["sehir",  "madalya_Gold",  "madalya_Silver", "madalya_Bronze"]].groupby(["sehir"]).sum().sort_values(by="madalya_Gold", ascending=False)
# print("### SEHİRLERİN MADALYA ALMA DURUMUNA GÖRE SIRALAMASI ###", veri.head(10))


# Erkek-Kadın ve Boy-Kilo Saçılım(Scatter) Grafiği
def scatter(erkek,kadin):
    plt.figure()
    plt.scatter(x=erkek.boy, y=erkek.kilo, marker="x", label="Erkek", alpha=0.5, color="blue", edgecolors="yellow")
    plt.scatter(x=kadin.boy, y=kadin.kilo, marker="+", label="Kadın", alpha=0.5, color="red", edgecolors="green")
    plt.grid() # grafiğin arasına ızgara ekler
    plt.legend() # Etiket isimleri ekranın herhangi bir konumnda gösterilsin
    plt.xlabel("Boy Değeri")
    plt.ylabel("Kilo Değeri")
    plt.title("Erkek-Kadın Boy ve kilosuna göre saçılım grafiği oluştur")
    plt.savefig("../results/scatter_graphic.pdf")

erkek = mydata[mydata.cinsiyet == "M"]
kadin = mydata[mydata.cinsiyet == "F"]
# scatter(erkek, kadin) # GRAFİK ÇALIŞTIR



## NOC (ülke) Göre Kişilerin Yaş-Kilo Saçılım Grafiği
def scatter_country(tur,gbr,bra):
    plt.figure()
    plt.scatter(x=gbr.yas, y=gbr.kilo, marker="+", label="Britanya", alpha=0.5, color="blue")
    plt.scatter(x=bra.yas, y=bra.kilo, marker="1", label="Brezilya", alpha=0.5, color="green")
    plt.scatter(x=tur.yas, y=tur.kilo, marker="x", label="Türkiye", alpha=0.5, color="red")
    plt.grid()
    plt.xlabel("YAŞ")
    plt.ylabel("KILO")
    plt.legend()
    plt.title("NOC (ülke kısaltma) göre katılan kişilerin yaş-kilo saçılım grafiği".upper())
    plt.savefig("../results/country_scatter.pdf")

TUR = mydata[mydata.NOC == "TUR"]
GBR = mydata[mydata.NOC == "GBR"]
BRA = mydata[mydata.NOC == "BRA"]

# scatter_country(TUR,GBR,BRA)  # GRAFİK ÇALIŞTIR

### -------------------------------------------------------------

veri = mydata[(mydata.boy >= 170) & (mydata.kilo >= 160) & (mydata.cinsiyet == "M") ]
# print(len(veri))

def sacilim_seaborn():
    seaborn.scatterplot(x="boy", y="kilo", data=veri, hue="Event")
    plt.grid()
    plt.show()
# sacilim_seaborn()  # GRAFİK ÇALIŞTIR

### --------------------------------------------------------------

# Seaborn Çubuk Grafiği (BARPLOT)
def barplot():
    seaborn.barplot(data=veri, x="kilo", y="yas", hue="madalya")
    plt.title("Boy Değerine Göre Kilo Grafiği")
    plt.legend()
    plt.grid()
    plt.savefig("../results/barplot.pdf")
# barplot() # ÇALIŞTIR

### -----------------------------------------------------------------

# Çubuk Grafik (CATPLOT)
def catplot_graphic():
    seaborn.catplot(data=veri, x="madalya", y="yas", hue="cinsiyet", col="Season", kind="bar", aspect=0.7, height=4)
    plt.title("Sezon ve Madalya Değerlerine göre Yaş Grafiği")
    plt.grid()
    plt.legend()
    plt.savefig("../results/catplot.pdf")

# catplot_graphic() # ÇALIŞTIR

### -----------------------------------------------------------------

## Kutu Grafik (BOXPLOT)
def boxplot():
    seaborn.boxplot(data=veri, x="yas", y="sehir", hue="cinsiyet")
    plt.title("Kutu Grafiği 1")
    plt.legend()
    plt.savefig("../results/boxplot.pdf")

# boxplot()

### -----------------------------------------------------------------

# Kutu Grafik 2
def boxplot_2():
    seaborn.catplot(data=veri, y="yas", x="Season", hue="cinsiyet")
    plt.title("3 farklı Madalya Sütununda Cinsiyetin Sezonlara göre Yaş Dağılımı")
    plt.legend()
    plt.savefig("../results/boxplot_2.pdf")

# boxplot_2()

### ------------------------------------------------------------------

### Keman Grafik (VIOLINPLOT)
def violinplot():
    seaborn.violinplot(data=veri, x="yas", y="cinsiyet", hue="madalya")
    plt.title("BAŞLIK")
    plt.grid()
    plt.savefig("../results/violinplot.pdf")

# violinplot() # ÇALIŞTIR

### -------------------------------------------------------------------

## ORTAKLIK GRAFİĞİ
# Farklı Özellikler arasındaki ilişkileri görselleştirmeyi sağlar.
# (Yükselti Eğrilerine benzer grafik yazdırır)
# JOINTPLOT

def jointplot():
    seaborn.jointplot(data=veri, x="yas", y="kilo",hue="cinsiyet",kind="kde")
    plt.grid()
    plt.show()

# jointplot() # ÇALIŞTIR

###-------------------------------------------------------------------------
'''
seaborn.pairplot(data=veri)
plt.show()
'''

### -----------------------------------------------------------------------

# Sayım Grafik COUNTPLOT
def countplot():
    # Sayma Grafiği: Niceliksel Değerler yerine Kategorik Histogramlar oluşturur
    seaborn.countplot(data=veri, x="sehir", hue="madalya")
    plt.xticks(rotation=90)
    plt.title("Hangi Sehirde Kaç Adet Madalya Kazanılmış")
    plt.show()

# countplot() # ÇALIŞTIR










