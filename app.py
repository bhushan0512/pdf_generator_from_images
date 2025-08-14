# pip install pillow
from PIL import Image
from pathlib import Path

def images_to_pdf(image_paths, output_pdf="output.pdf"):
    # Ensure we have at least one image
    if not image_paths:
        raise ValueError("No images provided")

    # Open all images, convert to RGB (PDF doesn't support transparency)
    opened = []
    for p in image_paths:
        img = Image.open(p)
        if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
            img = img.convert("RGB")
        elif img.mode != "RGB":
            img = img.convert("RGB")
        opened.append(img)

    # Save first, append the rest
    first, rest = opened[0], opened[1:]
    first.save(output_pdf, save_all=True, append_images=rest, resolution=300)
    print(f"Saved {output_pdf}")

# Example: all PNG/JPG in a folder, sorted by name
folder = Path("./input")
files = sorted([*folder.glob("*.png"), *folder.glob("*.jpg"), *folder.glob("*.jpeg")], key=lambda p: p.name)
images_to_pdf(files, "merged.pdf")
