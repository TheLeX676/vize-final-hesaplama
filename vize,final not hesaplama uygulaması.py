import tkinter as tk
from tkinter import messagebox

# -----------------------------TheLeX-----------------------------

def hesapla():
    try:
        vize_text = vize_entry.get()
        final_text = final_entry.get()

        if vize_text == "":
            messagebox.showerror("Hata", "Vize notu giriniz.")
            return

        vize = float(vize_text)

        if vize < 0 or vize > 100:
            messagebox.showerror("Hata", "Vize notu 0-100 arasında olmalıdır.")
            return

        # Gerekli final hesabı
        gerekli_final = (60 - (vize * 0.40)) / 0.60

        if gerekli_final > 100:
            sonuc_label.config(
                text="❌ Bu vize notu ile geçmek mümkün değil.",
                fg="red"
            )
        else:
            sonuc_label.config(
                text=f"✅ Geçmek için finalden en az: {gerekli_final:.2f}",
                fg="green"
            )

        # Final girilmişse ortalama hesapla
        if final_text != "":
            final = float(final_text)

            if final < 0 or final > 100:
                messagebox.showerror("Hata", "Final notu 0-100 arasında olmalıdır.")
                return

            ortalama = vize * 0.40 + final * 0.60

            if ortalama >= 60:
                durum = "GEÇTİ"
                renk = "green"
            else:
                durum = "KALDI"
                renk = "red"

            ortalama_label.config(
                text=f"Ortalama: {ortalama:.2f} | Durum: {durum}",
                fg=renk
            )
        else:
            ortalama_label.config(text="")

    except ValueError:
        messagebox.showerror("Hata", "Lütfen geçerli bir sayı giriniz.")


#  PENCERE 
pencere = tk.Tk()
pencere.title("Vize - Final Hesaplama")
pencere.geometry("420x300")
pencere.resizable(False, False)

# BAŞLIK 
baslik = tk.Label(
    pencere,
    text="VİZE - FİNAL HESAPLAMA SİSTEMİ",
    font=("Arial", 14, "bold")
)
baslik.pack(pady=10)

#  GİRİŞ ALANI 
frame = tk.Frame(pencere)
frame.pack(pady=15)

tk.Label(frame, text="Vize (%40):", font=("Arial", 11)).grid(row=0, column=0, pady=5, sticky="e")
vize_entry = tk.Entry(frame, width=15)
vize_entry.grid(row=0, column=1, pady=5)

tk.Label(frame, text="Final (%60):", font=("Arial", 11)).grid(row=1, column=0, pady=5, sticky="e")
final_entry = tk.Entry(frame, width=15)
final_entry.grid(row=1, column=1, pady=5)

#  BUTON 
hesapla_btn = tk.Button(
    pencere,
    text="HESAPLA",
    font=("Arial", 11, "bold"),
    width=20,
    bg="#2ecc71",
    fg="white",
    command=hesapla
)
hesapla_btn.pack(pady=10)

#  SONUÇ ALANI 
sonuc_label = tk.Label(pencere, text="", font=("Arial", 10))
sonuc_label.pack()

ortalama_label = tk.Label(pencere, text="", font=("Arial", 11, "bold"))
ortalama_label.pack(pady=5)

pencere.mainloop()
