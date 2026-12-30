import os
from PIL import Image

BANNER = r"""
  _____  _____ _____ ____ _     _____    _    _   _ _____ ____  

 | ____\ \/ /_ _|  ___/ ___| |   | ____|  / \  | \ | | ____|  _ \ 
 |  _|  \  / | || |_ | |   | |   |  _|   / _ \ |  \| |  _| | |_) |
 | |___ /  \ | ||  _|| |___| |___| |___ / ___ \| |\  | |___|  _ < 
 |_____/_/\_\___|_|   \____|_____|_____/_/   \_\_| \_|_____|_| \_\

            Photo Metadata & GPS Stripper | by R3xaul
====================================================================
"""

VALID_EXTS = (".jpg", ".jpeg", ".png", ".webp")

def claen_metadata(filepath):
    if not os.path.isfile(filepath):
        print("[Hata] Belirtilen dosya bulunamadı.")
        return

    if not filepath.lower().endswith(VALID_EXTS):
        print("[Hata] Desteklenmeyen dosya formatı var. Lütfen JPG,PNG veya WEBP dosyası yükleyin.")
        return

    img = Image.open(filepath)
    exif_data = img.getexif()

    if len(exif_data) > 0:
        print(f"[Uyarı] Fotoğrafta {len(exif_data)} adet gizli metadata yani EXIF etiketi bulundu. Temizliyoruz...")
    else:
        print("[Bilgi] Fotoğrafta gizli metadata yani EXIF verisi bulunamadı. Yine de temiz kopya oluşturuluyor...")

    clean_img = Image.new(img.mode, img.size)
    clean_img.putdata(list(img.getdata()))

    new_path = os.path.join(os.path.dirname(filepath), "clean_" + os.path.basename(filepath))
    clean_img.save(new_path)
    print(f"[Temiz] Metadata temizlendi ve yeni dosya kaydedildi: {new_path}")

def main():
    print(BANNER)
    yetkiliabilerkızmasindiyepath = input("Fotoğraf yolunu buraya yaz: ").strip().strip("'\"")
    claen_metadata(yetkiliabilerkızmasindiyepath)

if __name__ == "__main__":
    main()
