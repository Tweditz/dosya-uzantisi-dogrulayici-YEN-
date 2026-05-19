import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk

izinli_uzantilar = ['jpg', 'jpeg', 'png', 'gif', 'pdf', 'txt', 'docx', 'xlsx', 'pptx', 'zip', 'rar']

def klasor_sec():
    klasor_yolu = filedialog.askdirectory(title="Klasör Seçin")
    
    if not klasor_yolu:
        return
    
    entry_klasor.delete(0, tk.END)
    entry_klasor.insert(0, klasor_yolu)
    
    dosyalari_listele(klasor_yolu)

def dosyalari_listele(klasor_yolu):
    for item in tree.get_children():
        tree.delete(item)
    
    dosyalar = os.listdir(klasor_yolu)
    
    gecerli_sayisi = 0
    gecersiz_sayisi = 0
    toplam_dosya = 0
    
    for dosya in dosyalar:
        tam_yol = os.path.join(klasor_yolu, dosya)
        
        if os.path.isfile(tam_yol):
            toplam_dosya += 1
            
            if "." not in dosya:
                tree.insert("", "end", values=(dosya, "Uzantı Yok", "❌ Geçersiz"), tags=("gecersiz",))
                gecersiz_sayisi += 1
            else:
                uzanti = dosya.split('.')[-1].lower()
                
                if uzanti in izinli_uzantilar:
                    tree.insert("", "end", values=(dosya, uzanti, "✓ Geçerli"), tags=("gecerli",))
                    gecerli_sayisi += 1
                else:
                    tree.insert("", "end", values=(dosya, uzanti, "✗ Geçersiz"), tags=("gecersiz",))
                    gecersiz_sayisi += 1
    
    tree.tag_configure("gecerli", foreground="green")
    tree.tag_configure("gecersiz", foreground="red")
    
    istatistik_label.config(text=f"Toplam: {toplam_dosya} dosya | Geçerli: {gecerli_sayisi} | Geçersiz: {gecersiz_sayisi}")

def temizle():
    entry_klasor.delete(0, tk.END)
    for item in tree.get_children():
        tree.delete(item)
    istatistik_label.config(text="")

pencere = tk.Tk()
pencere.title("Dosya Uzantısı Doğrulayıcı - Klasör Tarayıcı")
pencere.geometry("700x550")
pencere.resizable(False, False)
pencere.configure(bg="#f0f0f0")

baslik_frame = tk.Frame(pencere, bg="#2c3e50", height=60)
baslik_frame.pack(fill="x")

baslik_label = tk.Label(baslik_frame, text="📁 DOSYA UZANTISI DOĞRULAYICI", 
                        font=("Arial", 16, "bold"), fg="white", bg="#2c3e50")
baslik_label.pack(pady=15)

ust_frame = tk.Frame(pencere, bg="#f0f0f0")
ust_frame.pack(pady=15, padx=20, fill="x")

bilgi_label = tk.Label(ust_frame, text="Kontrol edilecek klasörü seçin:", 
                       font=("Arial", 11), bg="#f0f0f0")
bilgi_label.pack(anchor="w", pady=5)

klasor_frame = tk.Frame(ust_frame, bg="#f0f0f0")
klasor_frame.pack(fill="x")

entry_klasor = tk.Entry(klasor_frame, font=("Arial", 10), bd=2, relief="solid")
entry_klasor.pack(side="left", fill="x", expand=True)

sec_buton = tk.Button(klasor_frame, text="Klasör Seç", command=klasor_sec,
                      bg="#3498db", fg="white", font=("Arial", 10, "bold"),
                      width=12, bd=0, cursor="hand2")
sec_buton.pack(side="left", padx=5)

buton_frame = tk.Frame(ust_frame, bg="#f0f0f0")
buton_frame.pack(pady=10)

temizle_buton = tk.Button(buton_frame, text="Temizle", command=temizle,
                          bg="#95a5a6", fg="white", font=("Arial", 10, "bold"),
                          width=12, bd=0, cursor="hand2")
temizle_buton.pack()

liste_frame = tk.Frame(pencere, bg="#f0f0f0")
liste_frame.pack(pady=10, padx=20, fill="both", expand=True)

liste_baslik = tk.Label(liste_frame, text="Dosya Listesi:", 
                        font=("Arial", 11, "bold"), bg="#f0f0f0")
liste_baslik.pack(anchor="w", pady=5)

tree_frame = tk.Frame(liste_frame)
tree_frame.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(tree_frame)
scrollbar.pack(side="right", fill="y")

tree = ttk.Treeview(tree_frame, columns=("Dosya", "Uzantı", "Durum"), 
                    show="headings", height=12, yscrollcommand=scrollbar.set)

tree.heading("Dosya", text="Dosya Adı")
tree.heading("Uzantı", text="Uzantı")
tree.heading("Durum", text="Durum")

tree.column("Dosya", width=350)
tree.column("Uzantı", width=100)
tree.column("Durum", width=150)

tree.pack(fill="both", expand=True)
scrollbar.config(command=tree.yview)

istatistik_frame = tk.Frame(pencere, bg="#ecf0f1", bd=2, relief="solid")
istatistik_frame.pack(fill="x", padx=20, pady=10)

istatistik_label = tk.Label(istatistik_frame, text="", font=("Arial", 10, "bold"), 
                            bg="#ecf0f1", fg="#2c3e50")
istatistik_label.pack(pady=8)

alt_label = tk.Label(pencere, text="İzinli uzantılar: jpg, jpeg, png, gif, pdf, txt, docx, xlsx, pptx, zip, rar",
                     font=("Arial", 8), fg="#7f8c8d", bg="#f0f0f0")
alt_label.pack(side="bottom", pady=5)

pencere.mainloop()