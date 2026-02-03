import os
from PIL import Image

def remove_metadata_from_images(folder_path, output_folder=None):
    if output_folder is None:
        output_folder = os.path.join(folder_path, "cleaned_images")

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    supported_formats = (".jpg", ".jpeg", ".png", ".webp", ".tiff", ".bmp")

    for filename in os.listdir(folder_path):
        if filename.lower().endswith(supported_formats):
            input_path = os.path.join(folder_path, filename)
            output_path = os.path.join(output_folder, filename)

            try:
                with Image.open(input_path) as img:
                    if img.mode in ("RGBA", "P"):
                        img = img.convert("RGB")
                    img.save(output_path)  # ✅ Saved without metadata
                print(f"✅ Metadata removed: {filename}")
            except Exception as e:
                print(f"❌ Failed for {filename}: {e}")

    print(f"\nAll cleaned images saved in: {output_folder}")


if __name__ == "__main__":
    folder_path = r"D:\insta_download\downloads"   # ✅ Fixed path
    remove_metadata_from_images(folder_path)
