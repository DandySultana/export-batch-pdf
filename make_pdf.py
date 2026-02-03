import os
import shutil
from PIL import Image
import tkinter as tk
from tkinter import filedialog, messagebox

def pilih_folder_input():
    folder = filedialog.askdirectory()
    entry_input_folder.delete(0, tk.END)
    entry_input_folder.insert(0, folder)

def pilih_folder_output():
    folder = filedialog.askdirectory()
    entry_output_folder.delete(0, tk.END)
    entry_output_folder.insert(0, folder)

def pilih_folder_output_pdf():
    folder = filedialog.askdirectory()
    entry_output_pdf.delete(0, tk.END)
    entry_output_pdf.insert(0, folder)

def generate_pdf():
    folder = entry_input_folder.get()
    output_folder = entry_output_folder.get()
    output_pdf_folder = entry_output_pdf.get()
    prefix = entry_prefix.get()
    count = entry_count.get()
    mode = mode_var.get()

    # Validasi
    if not folder or not os.path.isdir(folder):
        messagebox.showerror("Error", "Folder input tidak valid")
        return
    
    if not output_folder:
        messagebox.showerror("Error", "Folder output gambar tidak boleh kosong")
        return

    if not output_pdf_folder:
        messagebox.showerror("Error", "Folder output PDF tidak boleh kosong")
        return
    
    if not prefix:
        messagebox.showerror("Error", "Nama PDF tidak boleh kosong")
        return
    
    try:
        start_count = int(count)
    except:
        messagebox.showerror("Error", "Count harus berupa angka")
        return

    os.makedirs(output_folder, exist_ok=True)
    os.makedirs(output_pdf_folder, exist_ok=True)

    files = sorted([f for f in os.listdir(folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])

    current_count = start_count

    # FIX MODE: nama harus sama antara dropdown dan if
    if mode == "Selang SU 1-2,5-6,9-10":
        step = 4
        group = 2
    else:   # "Berurutan 1-2,3-4,5-6"
        step = 2
        group = 2

    # Proses
    for i in range(0, len(files), step):
        batch = files[i:i+group]
        if len(batch) < 1:
            continue

        images = []
        for img_file in batch:
            img_path = os.path.join(folder, img_file)
            img = Image.open(img_path).convert("RGB")
            images.append(img)

        pdf_name = f"{prefix}{current_count}.pdf"
        pdf_path = os.path.join(output_pdf_folder, pdf_name)
        current_count += 1

        # Save PDF
        if len(images) == 1:
            images[0].save(pdf_path)
        else:
            images[0].save(pdf_path, save_all=True, append_images=images[1:])

        # Pindahkan gambar
        for img_file in batch:
            shutil.move(
                os.path.join(folder, img_file),
                os.path.join(output_folder, img_file)
            )

    messagebox.showinfo("Selesai", "PDF berhasil dibuat dan gambar sudah dipindahkan!")


# === GUI ===
root = tk.Tk()
root.title("Batch Image to PDF Generator")

tk.Label(root, text="Folder Input Gambar:").grid(row=0, column=0, sticky="w")
entry_input_folder = tk.Entry(root, width=50)
entry_input_folder.grid(row=0, column=1)
tk.Button(root, text="Browse", command=pilih_folder_input).grid(row=0, column=2)

tk.Label(root, text="Folder Output Gambar:").grid(row=1, column=0, sticky="w")
entry_output_folder = tk.Entry(root, width=50)
entry_output_folder.grid(row=1, column=1)
tk.Button(root, text="Browse", command=pilih_folder_output).grid(row=1, column=2)

tk.Label(root, text="Folder Output PDF:").grid(row=2, column=0, sticky="w")
entry_output_pdf = tk.Entry(root, width=50)
entry_output_pdf.grid(row=2, column=1)
tk.Button(root, text="Browse", command=pilih_folder_output_pdf).grid(row=2, column=2)

tk.Label(root, text="Nama PDF:").grid(row=3, column=0, sticky="w")
entry_prefix = tk.Entry(root, width=50)
entry_prefix.grid(row=3, column=1)

tk.Label(root, text="Nomor Count Awal:").grid(row=4, column=0, sticky="w")
entry_count = tk.Entry(root, width=20)
entry_count.insert(0, "850")
entry_count.grid(row=4, column=1, sticky="w")

# FIX nama mode
tk.Label(root, text="Mode Penggabungan:").grid(row=5, column=0, sticky="w")
mode_var = tk.StringVar()
mode_var.set("Selang SU 1-2,5-6,9-10")
tk.OptionMenu(root, mode_var,
              "Selang SU 1-2,5-6,9-10",
              "Berurutan 1-2,3-4,5-6").grid(row=5, column=1, sticky="w")

tk.Button(root, text="Generate PDF", command=generate_pdf, bg="lightgreen").grid(row=6, column=1, pady=10)

root.mainloop()
