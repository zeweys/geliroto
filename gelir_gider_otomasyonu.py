import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

DATA_FILE = "gelir_gider_verileri.json"


class GelirGiderOtomasyonu:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Gelir & Gider Hesaplama Otomasyonu")
        self.root.geometry("920x620")
        self.root.minsize(820, 540)

        self.kayitlar = self.verileri_yukle()
        self.stil_ayarla()
        self.arayuz_olustur()
        self.tablo_guncelle()

    def stil_ayarla(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("TFrame", background="#12161f")
        style.configure("Kart.TFrame", background="#1b2230", relief="flat")
        style.configure(
            "Baslik.TLabel",
            background="#12161f",
            foreground="#f1f5f9",
            font=("Segoe UI", 16, "bold"),
        )
        style.configure(
            "Etiket.TLabel",
            background="#1b2230",
            foreground="#cbd5e1",
            font=("Segoe UI", 10),
        )
        style.configure(
            "KartBaslik.TLabel",
            background="#1b2230",
            foreground="#94a3b8",
            font=("Segoe UI", 9, "bold"),
        )
        style.configure(
            "GelirDeger.TLabel",
            background="#1b2230",
            foreground="#22c55e",
            font=("Segoe UI", 14, "bold"),
        )
        style.configure(
            "GiderDeger.TLabel",
            background="#1b2230",
            foreground="#ef4444",
            font=("Segoe UI", 14, "bold"),
        )
        style.configure(
            "BakiyeDeger.TLabel",
            background="#1b2230",
            foreground="#38bdf8",
            font=("Segoe UI", 14, "bold"),
        )
        style.configure(
            "Treeview",
            background="#1b2230",
            foreground="#e2e8f0",
            fieldbackground="#1b2230",
            rowheight=28,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Treeview.Heading",
            background="#252f42",
            foreground="#f8fafc",
            font=("Segoe UI", 10, "bold"),
        )
        style.map("Treeview", background=[("selected", "#2563eb")])

    def verileri_yukle(self) -> list:
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    veri = json.load(f)
                    if isinstance(veri, list):
                        return veri
            except (json.JSONDecodeError, OSError):
                pass
        return []

    def verileri_kaydet(self):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(self.kayitlar, f, ensure_ascii=False, indent=2)
        except OSError as e:
            messagebox.showerror("Kayıt Hatası", f"Veriler kaydedilemedi:
{e}")

    def arayuz_olustur(self):
        ana_cerceve = ttk.Frame(self.root, padding=16)
        ana_cerceve.pack(fill=tk.BOTH, expand=True)

        # Üst Başlık
        ttk.Label(
            ana_cerceve,
            text="Gelir & Gider Hesaplama Otomasyonu",
            style="Baslik.TLabel",
        ).pack(anchor="w", pady=(0, 12))

        # Özet Kartları
        ozet_cerceve = ttk.Frame(ana_cerceve)
        ozet_cerceve.pack(fill=tk.X, pady=(0, 14))
        ozet_cerceve.columnconfigure((0, 1, 2), weight=1, uniform="ozet")

        gelir_kart = ttk.Frame(ozet_cerceve, style="Kart.TFrame", padding=12)
        gelir_kart.grid(row=0, column=0, padx=(0, 6), sticky="nsew")
        ttk.Label(gelir_kart, text="TOPLAM GELİR", style="KartBaslik.TLabel").pack(anchor="w")
        self.lbl_toplam_gelir = ttk.Label(gelir_kart, text="0.00 TL", style="GelirDeger.TLabel")
        self.lbl_toplam_gelir.pack(anchor="w", pady=(4, 0))

        gider_kart = ttk.Frame(ozet_cerceve, style="Kart.TFrame", padding=12)
        gider_kart.grid(row=0, column=1, padx=6, sticky="nsew")
        ttk.Label(gider_kart, text="TOPLAM GİDER", style="KartBaslik.TLabel").pack(anchor="w")
        self.lbl_toplam_gider = ttk.Label(gider_kart, text="0.00 TL", style="GiderDeger.TLabel")
        self.lbl_toplam_gider.pack(anchor="w", pady=(4, 0))

        bakiye_kart = ttk.Frame(ozet_cerceve, style="Kart.TFrame", padding=12)
        bakiye_kart.grid(row=0, column=2, padx=(6, 0), sticky="nsew")
        ttk.Label(bakiye_kart, text="NET BAKİYE", style="KartBaslik.TLabel").pack(anchor="w")
        self.lbl_net_bakiye = ttk.Label(bakiye_kart, text="0.00 TL", style="BakiyeDeger.TLabel")
        self.lbl_net_bakiye.pack(anchor="w", pady=(4, 0))

        # Veri Giriş Paneli
        giris_kart = ttk.Frame(ana_cerceve, style="Kart.TFrame", padding=14)
        giris_kart.pack(fill=tk.X, pady=(0, 14))

        ttk.Label(giris_kart, text="Tür:", style="Etiket.TLabel").grid(row=0, column=0, padx=(0, 6), pady=4, sticky="w")
        self.cmb_tur = ttk.Combobox(giris_kart, values=["Gelir", "Gider"], state="readonly", width=12)
        self.cmb_tur.set("Gelir")
        self.cmb_tur.grid(row=0, column=1, padx=(0, 14), pady=4, sticky="w")

        ttk.Label(giris_kart, text="Kategori:", style="Etiket.TLabel").grid(row=0, column=2, padx=(0, 6), pady=4, sticky="w")
        self.ent_kategori = ttk.Entry(giris_kart, width=18)
        self.ent_kategori.insert(0, "Genel")
        self.ent_kategori.grid(row=0, column=3, padx=(0, 14), pady=4, sticky="w")

        ttk.Label(giris_kart, text="Tutar (TL):", style="Etiket.TLabel").grid(row=0, column=4, padx=(0, 6), pady=4, sticky="w")
        self.ent_tutar = ttk.Entry(giris_kart, width=14)
        self.ent_tutar.grid(row=0, column=5, padx=(0, 14), pady=4, sticky="w")

        ttk.Label(giris_kart, text="Açıklama:", style="Etiket.TLabel").grid(row=1, column=0, padx=(0, 6), pady=6, sticky="w")
        self.ent_aciklama = ttk.Entry(giris_kart, width=48)
        self.ent_aciklama.grid(row=1, column=1, columnspan=3, padx=(0, 14), pady=6, sticky="ew")

        btn_ekle = tk.Button(
            giris_kart,
            text="+ Kayıt Ekle",
            command=self.kayit_ekle,
            bg="#16a34a",
            fg="white",
            activebackground="#15803d",
            activeforeground="white",
            relief="flat",
            padx=14,
            pady=6,
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
        )
        btn_ekle.grid(row=1, column=4, columnspan=2, pady=6, sticky="e")

        # Filtre ve İşlem Butonları
        islem_cerceve = ttk.Frame(ana_cerceve)
        islem_cerceve.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(islem_cerceve, text="Filtre:", style="Etiket.TLabel").pack(side=tk.LEFT, padx=(0, 6))
        self.cmb_filtre = ttk.Combobox(
            islem_cerceve, values=["Tümü", "Gelir", "Gider"], state="readonly", width=12
        )
        self.cmb_filtre.set("Tümü")
        self.cmb_filtre.pack(side=tk.LEFT, padx=(0, 8))
        self.cmb_filtre.bind("<<ComboboxSelected>>", lambda _e: self.tablo_guncelle())

        btn_sil = tk.Button(
            islem_cerceve,
            text="Seçili Kaydı Sil",
            command=self.secili_sil,
            bg="#dc2626",
            fg="white",
            activebackground="#b91c1c",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=4,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
        )
        btn_sil.pack(side=tk.RIGHT, padx=(6, 0))

        btn_temizle = tk.Button(
            islem_cerceve,
            text="Tümünü Temizle",
            command=self.tumunu_temizle,
            bg="#334155",
            fg="white",
            activebackground="#1e293b",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=4,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
        )
        btn_temizle.pack(side=tk.RIGHT)

        # Kayıt Tablosu
        tablo_cerceve = ttk.Frame(ana_cerceve)
        tablo_cerceve.pack(fill=tk.BOTH, expand=True)

        kolonlar = ("tarih", "tur", "kategori", "aciklama", "tutar")
        self.tree = ttk.Treeview(tablo_cerceve, columns=kolonlar, show="headings", selectmode="browse")

        self.tree.heading("tarih", text="Tarih")
        self.tree.heading("tur", text="Tür")
        self.tree.heading("kategori", text="Kategori")
        self.tree.heading("aciklama", text="Açıklama")
        self.tree.heading("tutar", text="Tutar")

        self.tree.column("tarih", width=145, anchor="center")
        self.tree.column("tur", width=90, anchor="center")
        self.tree.column("kategori", width=140, anchor="w")
        self.tree.column("aciklama", width=340, anchor="w")
        self.tree.column("tutar", width=130, anchor="e")

        self.tree.tag_configure("Gelir", foreground="#4ade80")
        self.tree.tag_configure("Gider", foreground="#f87171")

        kaydirma = ttk.Scrollbar(tablo_cerceve, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=kaydirma.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        kaydirma.pack(side=tk.RIGHT, fill=tk.Y)

    def kayit_ekle(self):
        tur = self.cmb_tur.get().strip()
        kategori = self.ent_kategori.get().strip() or "Genel"
        aciklama = self.ent_aciklama.get().strip() or "-"
        tutar_str = self.ent_tutar.get().strip().replace(",", ".")

        try:
            tutar = float(tutar_str)
            if tutar <= 0:
                raise ValueError("Pozitif olmalı")
        except ValueError:
            messagebox.showwarning("Geçersiz Tutar", "Lütfen sıfırdan büyük geçerli bir tutar girin.")
            return

        yeni_kayit = {
            "tarih": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "tur": tur,
            "kategori": kategori,
            "aciklama": aciklama,
            "tutar": round(tutar, 2),
        }

        self.kayitlar.append(yeni_kayit)
        self.verileri_kaydet()
        self.tablo_guncelle()

        self.ent_tutar.delete(0, tk.END)
        self.ent_aciklama.delete(0, tk.END)
        self.ent_tutar.focus_set()

    def secili_sil(self):
        secim = self.tree.selection()
        if not secim:
            messagebox.showinfo("Seçim Yok", "Silmek için tablodan bir kayıt seçin.")
            return

        secili_iid = secim[0]
        try:
            indeks = int(secili_iid)
        except ValueError:
            return

        if 0 <= indeks < len(self.kayitlar):
            del self.kayitlar[indeks]
            self.verileri_kaydet()
            self.tablo_guncelle()

    def tumunu_temizle(self):
        if not self.kayitlar:
            return
        onay = messagebox.askyesno("Onay", "Tüm gelir ve gider kayıtları silinecek. Emin misiniz?")
        if onay:
            self.kayitlar.clear()
            self.verileri_kaydet()
            self.tablo_guncelle()

    def tablo_guncelle(self):
        for satir in self.tree.get_children():
            self.tree.delete(satir)

        filtre = self.cmb_filtre.get()
        toplam_gelir = 0.0
        toplam_gider = 0.0

        for idx, kayit in enumerate(self.kayitlar):
            tutar = float(kayit.get("tutar", 0.0))
            tur = kayit.get("tur", "Gelir")
            if tur == "Gelir":
                toplam_gelir += tutar
            elif tur == "Gider":
                toplam_gider += tutar

            if filtre != "Tümü" and tur != filtre:
                continue

            self.tree.insert(
                "",
                tk.END,
                iid=str(idx),
                values=(
                    kayit.get("tarih", ""),
                    tur,
                    kayit.get("kategori", ""),
                    kayit.get("aciklama", ""),
                    f"{tutar:,.2f} TL",
                ),
                tags=(tur,),
            )

        net_bakiye = toplam_gelir - toplam_gider

        self.lbl_toplam_gelir.config(text=f"{toplam_gelir:,.2f} TL")
        self.lbl_toplam_gider.config(text=f"{toplam_gider:,.2f} TL")
        self.lbl_net_bakiye.config(text=f"{net_bakiye:,.2f} TL")

        if net_bakiye > 0:
            self.lbl_net_bakiye.config(foreground="#22c55e")
        elif net_bakiye < 0:
            self.lbl_net_bakiye.config(foreground="#ef4444")
        else:
            self.lbl_net_bakiye.config(foreground="#38bdf8")


if __name__ == "__main__":
    pencere = tk.Tk()
    uygulama = GelirGiderOtomasyonu(pencere)
    pencere.mainloop()
