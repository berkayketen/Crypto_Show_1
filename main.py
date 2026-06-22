import yfinance as yf
import time
from tkinter import messagebox, Tk

hedef_fiyat = 10000

print(f"Kütüphane Tabanlı Kripto Alarmı Başlatıldı... Hedef: {hedef_fiyat} USD")

while True:
    try:
        # yfinance kütüphanesi ile Bitcoin verisini çekiyoruz
        ticker = yf.Ticker("BTC-USD")
        veri = ticker.history(period="1d")
        bitcoin_fiyati = round(veri['Close'].iloc[-1], 2)

        print(f"[{time.strftime('%H:%M:%S')}] Güncel Bitcoin: {bitcoin_fiyati} USD")

        # Eğer fiyat bizim belirlediğimiz hedefi geçtiyse
        if bitcoin_fiyati > hedef_fiyat:
            # Pencereleri döngünün içinde sıfırdan oluşturuyoruz (Kapatılsa bile hata vermez)
            pencere = Tk()
            pencere.withdraw()
            pencere.attributes("-topmost", True)  # Her zaman en üstte göster
            pencere.lift()  # Diğer uygulamaların önüne fırlat

            # Mesaj kutusunu gösteriyoruz
            messagebox.showinfo(
                title="🚨 Bitcoin Alarmı!",
                message=f"Bitcoin {hedef_fiyat} USD sınırını geçti!\nGüncel Fiyat: {bitcoin_fiyati} USD"
            )

            # İşimiz bitince bu döngüdeki pencereyi tamamen yok ediyoruz
            pencere.destroy()

        # Pencereleri arka arkaya görebilmek için 3 saniye bekletiyoruz
        time.sleep(10)

    except Exception as hata:
        print("Bir hata oluştu, yeniden deneniyor:", hata)
        time.sleep(5)