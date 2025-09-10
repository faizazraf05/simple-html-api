# Nama : FAIZ AZRAF
# NIM : L0123050

import os

# Pastikan folder html_files ada
os.makedirs("html_files", exist_ok=True)

# Daftar file dan ukurannya (dalam byte)
sizes = {
    "file_10kb.html": 10 * 1024,
    "file_100kb.html": 100 * 1024,
    "file_1mb.html": 1 * 1024 * 1024,
    "file_5mb.html": 5 * 1024 * 1024,
    "file_10mb.html": 10 * 1024 * 1024,
}

for filename, size in sizes.items():
    # Isi file: <html><body> + banyak huruf A + </body></html>
    content = "<html><body>" + ("A" * (size - 26)) + "</body></html>"
    with open(f"html_files/{filename}", "w") as f:
        f.write(content)
    print(f"✅ {filename} berhasil dibuat ({size/1024:.2f} KB)")

print("Semua file HTML selesai dibuat!")
