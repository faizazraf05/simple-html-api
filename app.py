# Nama : FAIZ AZRAF
# NIM : L0123050

from flask import Flask, send_from_directory
import os

app = Flask(__name__)
HTML_DIR = "html_files"  # folder untuk simpan file html

@app.route("/")
def home():
    return "<h1>Simple HTML API</h1><p>Gunakan /file/10kb, /file/100kb, /file/1mb, /file/5mb, /file/10mb</p>"

@app.route("/file/<size>")
def serve_file(size):
    filename = f"file_{size}.html"
    filepath = os.path.join(HTML_DIR, filename)
    if os.path.exists(filepath):
        return send_from_directory(HTML_DIR, filename)
    return f"File {size} tidak ditemukan", 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
