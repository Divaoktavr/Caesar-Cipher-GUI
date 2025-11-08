import tkinter as tk
from tkinter import filedialog, messagebox, END
import os

# ===================== Caesar Encrypt / Decrypt ===================== #

def caesar_encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = 65 if ch.isupper() else 97
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

# ===================== File Handler ===================== #

def pilih_file():
    file_path = filedialog.askopenfilename(
        title="Pilih file .txt",
        filetypes=[("Text File", "*.txt")]
    )
    
    if not file_path:
        return
    
    file_label.config(text=f"File dipilih: {os.path.basename(file_path)}")

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    input_box.delete("1.0", END)
    input_box.insert("1.0", content)

def save_result():
    text = output_box.get("1.0", END).strip()
    if not text:
        messagebox.showerror("Error", "Tidak ada hasil untuk disimpan.")
        return
    
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text File", "*.txt")]
    )
    if not file_path:
        return
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)

    messagebox.showinfo("Berhasil", "File berhasil disimpan.")

# ===================== Encrypt / Decrypt Button ===================== #

def proses(mode):
    text = input_box.get("1.0", END).strip()
    if not text:
        messagebox.showerror("Error", "Teks masih kosong.")
        return

    try:
        shift = int(shift_entry.get())
    except:
        messagebox.showerror("Error", "Kunci geseran harus angka.")
        return

    if mode == "encrypt":
        result = caesar_encrypt(text, shift)
    else:
        result = caesar_decrypt(text, shift)

    output_box.delete("1.0", END)
    output_box.insert("1.0", result)

# ===================== GUI ===================== #

root = tk.Tk()
root.title("Kriptografi Caesar Cipher")
root.geometry("700x820")
root.configure(bg="#fdf8f4")

# ---------------- HEADER ---------------- #
header = tk.Frame(root, bg="#d5b1d9", height=60)
header.pack(fill="x")

title = tk.Label(header, text="Kriptografi Caesar Cipher",
                 font=("Poppins", 18, "bold"), bg="#d5b1d9", fg="#4a2c59")
title.pack(pady=15)

# ---------------- Pilih File Section ---------------- #
upload_frame = tk.Frame(root, bg="#fdf8f4")
upload_frame.pack(pady=15)

pilih_btn = tk.Button(upload_frame, text="📁  PILIH FILE (.txt)",
                      font=("Poppins", 11, "bold"),
                      bg="#b28fbf", fg="white",
                      activebackground="#9a78a7",
                      relief="flat", padx=20, pady=8,
                      command=pilih_file)
pilih_btn.pack()

file_label = tk.Label(root, text="File dipilih: Belum ada file",
                      font=("Poppins", 10, "italic"),
                      bg="#fdf8f4", fg="#7a6a75")
file_label.pack()

# ---------------- Input Box ---------------- #
input_frame = tk.Frame(root, bg="#fdf8f4")
input_frame.pack(pady=10)

input_box = tk.Text(input_frame, width=60, height=10,
                    font=("Poppins", 11), relief="solid", bd=1)
input_box.pack()

# ---------------- Shift Entry ---------------- #
shift_entry = tk.Entry(root, font=("Poppins", 12),
                       relief="solid", bd=1, width=25)
shift_entry.insert(0, "Kunci Geseran")
shift_entry.pack(pady=10)

def clear_placeholder(event):
    if shift_entry.get() == "Kunci Geseran":
        shift_entry.delete(0, END)

shift_entry.bind("<FocusIn>", clear_placeholder)

# ---------------- Buttons ---------------- #
btn_frame = tk.Frame(root, bg="#fdf8f4")
btn_frame.pack(pady=15)

encrypt_btn = tk.Button(btn_frame, text="ENKRIPSI", font=("Poppins", 12, "bold"),
                        bg="#c7e7b0", fg="#2b4b17",
                        activebackground="#b0d49a",
                        relief="flat", width=12,
                        command=lambda: proses("encrypt"))
encrypt_btn.grid(row=0, column=0, padx=10)

decrypt_btn = tk.Button(btn_frame, text="DEKRIPSI", font=("Poppins", 12, "bold"),
                        bg="#f3b4b4", fg="#5b1e1e",
                        activebackground="#e8a3a3",
                        relief="flat", width=12,
                        command=lambda: proses("decrypt"))
decrypt_btn.grid(row=0, column=1, padx=10)

# ---------------- Save Button ---------------- #
save_btn = tk.Button(root, text="💾 SIMPAN HASIL ENKRIPSI/DEKRIPSI",
                     font=("Poppins", 12, "bold"),
                     bg="#b28fbf", fg="white",
                     activebackground="#9e79aa",
                     relief="flat", width=40,
                     pady=10, command=save_result)
save_btn.pack(pady=10)

# ---------------- Output ---------------- #
output_title = tk.Label(root, text="HASIL:",
                        font=("Poppins", 13, "bold"),
                        bg="#fdf8f4", fg="#000")
output_title.pack()

output_box = tk.Text(root, width=60, height=10,
                     font=("Poppins", 11), relief="solid", bd=1)
output_box.pack(pady=10)

root.mainloop()
