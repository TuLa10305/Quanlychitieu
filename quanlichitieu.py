# quanlychitieu_tiengviet.py
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
from datetime import datetime

DATA_FILE = "dulieu_chitieu.json"

def khoi_tao_du_lieu():
    if not os.path.exists(DATA_FILE):
        dulieu = {
            "giaodich": [],
            "danhmuc": ["An uong", "Di lai", "Mua sam", "Giai tri", "Hoa don", "Suc khoe", "Hoc tap", "Khac"]
        }
        luu_du_lieu(dulieu)

def doc_du_lieu():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def luu_du_lieu(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

class AppQuanLyChiTieu:
    def __init__(self, root):
        self.root = root
        self.root.title("QUAN LY CHI TIEU CA NHAN")
        self.root.geometry("950x650")
        self.root.resizable(True, True)

        khoi_tao_du_lieu()
        self.data = doc_du_lieu()

        self.tao_giao_dien()

    def tao_giao_dien(self):
        # === PHAN NHAP GIAO DICH ===
        frame_nhap = tk.LabelFrame(self.root, text="THEM GIAO DICH MOI", font=("Arial", 11, "bold"), padx=10, pady=10)
        frame_nhap.pack(fill="x", padx=10, pady=8)

        # Ngay
        tk.Label(frame_nhap, text="Ngay (dd/mm/yyyy):").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_ngay = tk.Entry(frame_nhap, width=15, font=("Arial", 10))
        self.entry_ngay.grid(row=0, column=1, padx=5)
        self.entry_ngay.insert(0, datetime.now().strftime("%d/%m/%Y"))

        # Loai
        tk.Label(frame_nhap, text="Loai:").grid(row=0, column=2, sticky="w", padx=(40,0))
        self.loai_var = tk.StringVar(value="Chi")
        tk.Radiobutton(frame_nhap, text="Chi tieu", variable=self.loai_var, value="Chi").grid(row=0, column=3)
        tk.Radiobutton(frame_nhap, text="Thu nhap", variable=self.loai_var, value="Thu").grid(row=0, column=4)

        # So tien
        tk.Label(frame_nhap, text="So tien:").grid(row=1, column=0, sticky="w", pady=5)
        self.entry_tien = tk.Entry(frame_nhap, width=20, font=("Arial", 10))
        self.entry_tien.grid(row=1, column=1, padx=5)

        # Danh muc
        tk.Label(frame_nhap, text="Danh muc:").grid(row=1, column=2, sticky="w", padx=(40,0))
        self.combo_dm = ttk.Combobox(frame_nhap, values=self.data["danhmuc"], width=18)
        self.combo_dm.grid(row=1, column=3, columnspan=2, sticky="w", padx=5)
        if self.data["danhmuc"]:
            self.combo_dm.current(0)

        # Ghi chu
        tk.Label(frame_nhap, text="Ghi chu:").grid(row=2, column=0, sticky="w", pady=5)
        self.entry_ghichu = tk.Entry(frame_nhap, width=60, font=("Arial", 10))
        self.entry_ghichu.grid(row=2, column=1, columnspan=4, padx=5, sticky="w")

        # Nut them
        btn_them = tk.Button(frame_nhap, text="THEM GIAO DICH", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), width=20, command=self.them_giao_dich)
        btn_them.grid(row=3, column=0, columnspan=5, pady=12)

        # === BANG HIEN THI ===
        frame_bang = tk.Frame(self.root)
        frame_bang.pack(fill="both", expand=True, padx=10, pady=5)

        columns = ("STT", "Ngay", "Loai", "So tien", "Danh muc", "Ghi chu")
        self.tree = ttk.Treeview(frame_bang, columns=columns, show="headings", height=18)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center" if col in ["STT", "So tien"] else "w", width=120)
        self.tree.column("Ghi chu", width=300)

        scrollbar = ttk.Scrollbar(frame_bang, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # === THONG KE ===
        frame_tk = tk.LabelFrame(self.root, text="TONG KET", font=("Arial", 11, "bold"), padx=15, pady=10)
        frame_tk.pack(fill="x", padx=10, pady=8)

        self.lbl_thu = tk.Label(frame_tk, text="Tong thu: 0 dong", fg="green", font=("Arial", 12, "bold"))
        self.lbl_thu.grid(row=0, column=0, padx=40)

        self.lbl_chi = tk.Label(frame_tk, text="Tong chi: 0 dong", fg="red", font=("Arial", 12, "bold"))
        self.lbl_chi.grid(row=0, column=1, padx=40)

        self.lbl_con = tk.Label(frame_tk, text="Con lai: 0 dong", fg="blue", font=("Arial", 14, "bold"))
        self.lbl_con.grid(row=0, column=2, padx=40)

        # === CAC NUT CHUC NANG ===
        frame_nut = tk.Frame(self.root)
        frame_nut.pack(pady=10)

        tk.Button(frame_nut, text="LAM MOI", width=12, font=("Arial", 10, "bold"), command=self.lam_moi).pack(side="left", padx=8)
        tk.Button(frame_nut, text="XOA GIAO DICH", bg="#f44336", fg="white", width=15, font=("Arial", 10, "bold"), command=self.xoa_giao_dich).pack(side="left", padx=8)
        tk.Button(frame_nut, text="XUAT BAO CAO CSV", width=18, font=("Arial", 10, "bold"), command=self.xuat_csv).pack(side="left", padx=8)

        self.lam_moi()

    def them_giao_dich(self):
        try:
            ngay = self.entry_ngay.get().strip()
            loai = self.loai_var.get()
            tien = float(self.entry_tien.get().replace(",", "").replace(".", ""))
            if tien <= 0:
                raise ValueError

            danhmuc = self.combo_dm.get().strip()
            if not danhmuc:
                messagebox.showerror("LOI", "Vui long chon hoac nhap danh muc")
                return

            ghichu = self.entry_ghichu.get()

            gd = {
                "ngay": ngay,
                "loai": loai,
                "tien": tien,
                "danhmuc": danhmuc,
                "ghichu": ghichu,
                "thoigian": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            self.data["giaodich"].append(gd)
            luu_du_lieu(self.data)

            self.entry_tien.delete(0, tk.END)
            self.entry_ghichu.delete(0, tk.END)

            self.cap_nhat_bang()
            self.cap_nhat_thong_ke()
            messagebox.showinfo("THANH CONG", "Da them giao dich moi!")

        except ValueError:
            messagebox.showerror("LOI", "So tien phai la so duong")
        except Exception as e:
            messagebox.showerror("LOI", f"Co loi xay ra: {e}")

    def cap_nhat_bang(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        sapxep = sorted(self.data["giaodich"], key=lambda x: x["thoigian"], reverse=True)

        for i, gd in enumerate(sapxep, 1):
            self.tree.insert("", "end", values=(
                i,
                gd["ngay"],
                gd["loai"],
                f"{gd['tien']:,.0f}",
                gd["danhmuc"],
                gd["ghichu"]
            ))

    def cap_nhat_thong_ke(self):
        thu = sum(gd["tien"] for gd in self.data["giaodich"] if gd["loai"] == "Thu")
        chi = sum(gd["tien"] for gd in self.data["giaodich"] if gd["loai"] == "Chi")
        con = thu - chi

        self.lbl_thu.config(text=f"Tong thu: {thu:,.0f} dong")
        self.lbl_chi.config(text=f"Tong chi: {chi:,.0f} dong")
        self.lbl_con.config(
            text=f"Con lai: {con:,.0f} dong",
            fg="green" if con >= 0 else "red"
        )

    def lam_moi(self):
        self.data = doc_du_lieu()
        self.combo_dm['values'] = self.data["danhmuc"]
        self.cap_nhat_bang()
        self.cap_nhat_thong_ke()

    def xoa_giao_dich(self):
        chon = self.tree.selection()
        if not chon:
            messagebox.showwarning("CANH BAO", "Vui long chon giao dich can xoa")
            return

        if messagebox.askyesno("XAC NHAN", "Ban co chac muon xoa cac giao dich da chon?"):
            thoigian_xoa = []
            for item in chon:
                values = self.tree.item(item)['values']
                ghichu = values[5]
                tien = float(values[3].replace(",", ""))
                for gd in self.data["giaodich"]:
                    if gd["ghichu"] == ghichu and gd["tien"] == tien:
                        thoigian_xoa.append(gd["thoigian"])
                        break

            self.data["giaodich"] = [gd for gd in self.data["giaodich"] if gd["thoigian"] not in thoigian_xoa]
            luu_du_lieu(self.data)
            self.lam_moi()
            messagebox.showinfo("THANH CONG", "Da xoa giao dich")

    def xuat_csv(self):
        duongdan = filedialog.asksaveasfilename(
            title="Luu bao cao CSV",
            defaultextension=".csv",
            filetypes=[("File CSV", "*.csv")]
        )
        if not duongdan:
            return

        try:
            with open(duongdan, "w", encoding="utf-8-sig") as f:
                f.write("STT,Ngay,Loai,So tien,Danh muc,Ghi chu\n")
                for i, gd in enumerate(sorted(self.data["giaodich"], key=lambda x: x["thoigian"], reverse=True), 1):
                    f.write(f"{i},{gd['ngay']},{gd['loai']},{gd['tien']},{gd['danhmuc']},\"{gd['ghichu']}\"\n")
            messagebox.showinfo("THANH CONG", f"Da luu bao cao tai:\n{duongdan}")
        except:
            messagebox.showerror("LOI", "Khong the luu file")

# === CHAY UNG DUNG ===
if __name__ == "__main__":
    root = tk.Tk()
    app = AppQuanLyChiTieu(root)
    root.mainloop()