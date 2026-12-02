"""Enhance Korea House menu photos: close-up crop + cinematic grade."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = Path(r"c:\Users\Admin\Downloads\files_54c375577276be860485b6e171d71f31")
OUT_DIR = ROOT / "src" / "assets" / "menu" / "enhanced"
UE_DIR = ROOT / "src" / "assets" / "menu" / "ubereats"

OUT_DIR.mkdir(parents=True, exist_ok=True)

# Crop boxes as fractions (left, top, right, bottom) — food-only close-ups
ORIGINAL_JOBS = [
    {
        "file": "KakaoTalk_20261128_151443475.jpg",
        "out": "saeng-galbi.jpg",
        "crop": (0.18, 0.08, 0.82, 0.78),
        "zoom": 1.08,
    },
    {
        "file": "KakaoTalk_20261128_151443475_01.jpg",
        "out": "spicy-baby-back-ribs.jpg",
        "crop": (0.12, 0.05, 0.88, 0.82),
        "zoom": 1.15,
    },
    {
        "file": "KakaoTalk_20261128_151443475_02.jpg",
        "out": "yookhwe.jpg",
        "crop": (0.14, 0.08, 0.86, 0.85),
        "zoom": 1.12,
    },
    {
        "file": "KakaoTalk_20261128_151443475_03.jpg",
        "out": "hanjeongsik-dinner-b.jpg",
        "crop": (0.10, 0.08, 0.88, 0.88),
        "zoom": 1.05,
    },
]

UE_JOBS = [
    ("bulgogi-2.jpg", "bulgogi.jpg", 1.35),
    ("la-galbi-3.jpg", "la-galbi.jpg", 1.28),
    ("spicy-baby-back-ribs-22.jpg", "spicy-baby-back-ribs-ue.jpg", 1.32),
    ("dak-gui-24.jpg", "dak-gui.jpg", 1.28),
    ("pork-belly-slices-4.jpg", "pork-belly.jpg", 1.30),
    ("combo-bulgogi-and-dak-gui-21.jpg", "combo-bulgogi-dak-gui.jpg", 1.25),
    ("bibimbap-1.jpg", "bibimbap.jpg", 1.30),
    ("soondubu-jjigae-0.jpg", "soondubu-jjigae.jpg", 1.28),
    ("japchae-11.jpg", "japchae.jpg", 1.30),
    ("haemul-pajun-12.jpg", "haemul-pajun.jpg", 1.28),
    ("kimchi-jjigae-15.jpg", "kimchi-jjigae.jpg", 1.28),
    ("jang-o-gui-20.jpg", "jang-o-gui.jpg", 1.28),
    ("saba-gui-10.jpg", "saba-gui.jpg", 1.30),
    ("yuk-hwe-bibimbap-19.jpg", "yuk-hwe-bibimbap.jpg", 1.25),
    ("mandu-13.jpg", "mandu.jpg", 1.30),
    ("california-roll-25.jpg", "california-roll.jpg", 1.28),
    ("shrimp-tempura-roll-26.jpg", "shrimp-tempura-roll.jpg", 1.28),
    ("salmon-avocado-roll-30.jpg", "salmon-avocado-roll.jpg", 1.28),
    ("oakey-dokey-roll-29.jpg", "oakey-dokey-roll.jpg", 1.28),
    ("firecracker-roll-27.jpg", "firecracker-roll.jpg", 1.28),
    ("crispy-california-roll-28.jpg", "crispy-california-roll.jpg", 1.28),
    ("chicken-teriyaki-23.jpg", "chicken-teriyaki.jpg", 1.28),
    ("dukbokki-6.jpg", "dukbokki.jpg", 1.30),
    ("duk-mandu-guk-5.jpg", "duk-mandu-guk.jpg", 1.28),
    ("edamame-14.jpg", "edamame.jpg", 1.30),
    ("gae-jang-17.jpg", "gae-jang.jpg", 1.28),
    ("galbisal-gukbap-16.jpg", "galbisal-gukbap.jpg", 1.28),
    ("hwe-deopbap-18.jpg", "hwe-deopbap.jpg", 1.25),
    ("kimch-jaeyook-bokum-8.jpg", "kimch-jaeyook-bokum.jpg", 1.28),
    ("ojinhgo-bokum-9.jpg", "ojinhgo-bokum.jpg", 1.28),
    ("la-galbi-and-bibim-naengmyun-7.jpg", "la-galbi-bibim-naengmyun.jpg", 1.22),
    ("udon-31.jpg", "udon.jpg", 1.28),
    ("bibim-guksu-32.jpg", "bibim-guksu.jpg", 1.28),
]


def enhance_print(im: Image.Image) -> Image.Image:
    im = ImageOps.autocontrast(im, cutoff=1)
    im = ImageEnhance.Color(im).enhance(1.18)
    im = ImageEnhance.Contrast(im).enhance(1.12)
    im = ImageEnhance.Brightness(im).enhance(1.04)
    im = ImageEnhance.Sharpness(im).enhance(1.45)
    r, g, b = im.split()
    r = ImageEnhance.Brightness(r).enhance(1.03)
    b = ImageEnhance.Brightness(b).enhance(0.97)
    im = Image.merge("RGB", (r, g, b))
    return im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=120, threshold=3))


def enhance_ue(im: Image.Image) -> Image.Image:
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im = ImageEnhance.Color(im).enhance(1.22)
    im = ImageEnhance.Contrast(im).enhance(1.15)
    im = ImageEnhance.Brightness(im).enhance(1.05)
    im = ImageEnhance.Sharpness(im).enhance(1.55)
    r, g, b = im.split()
    r = ImageEnhance.Brightness(r).enhance(1.04)
    b = ImageEnhance.Brightness(b).enhance(0.96)
    im = Image.merge("RGB", (r, g, b))
    return im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=140, threshold=2))


def crop_frac(im: Image.Image, frac: tuple[float, float, float, float], zoom: float = 1.0) -> Image.Image:
    w, h = im.size
    left, top, right, bottom = frac
    cropped = im.crop((int(left * w), int(top * h), int(right * w), int(bottom * h)))
    if zoom > 1.0:
        cw, ch = cropped.size
        zw, zh = int(cw / zoom), int(ch / zoom)
        x0 = (cw - zw) // 2
        y0 = (ch - zh) // 2
        cropped = cropped.crop((x0, y0, x0 + zw, y0 + zh))
    return cropped


def resize_to(im: Image.Image, target: int) -> Image.Image:
    cw, ch = im.size
    scale = target / max(cw, ch)
    return im.resize((max(1, int(cw * scale)), max(1, int(ch * scale))), Image.Resampling.LANCZOS)


def main() -> None:
    for job in ORIGINAL_JOBS:
        im = Image.open(SRC_DIR / job["file"]).convert("RGB")
        cropped = crop_frac(im, job["crop"], job.get("zoom", 1.0))
        cropped = resize_to(cropped, 1600)
        out = enhance_print(cropped)
        dest = OUT_DIR / job["out"]
        out.save(dest, "JPEG", quality=92, optimize=True, progressive=True)
        print(f"Wrote {dest.name} {out.size} ({dest.stat().st_size // 1024} KB)")

    for src_name, out_name, zoom in UE_JOBS:
        src = UE_DIR / src_name
        if not src.exists():
            print("missing", src_name)
            continue
        im = Image.open(src).convert("RGB")
        w, h = im.size
        zw, zh = int(w / zoom), int(h / zoom)
        x0 = (w - zw) // 2
        y0 = max(0, (h - zh) // 2 - int(h * 0.02))
        cropped = im.crop((x0, y0, x0 + zw, y0 + zh))
        cropped = resize_to(cropped, 1200)
        out = enhance_ue(cropped)
        dest = OUT_DIR / out_name
        out.save(dest, "JPEG", quality=90, optimize=True, progressive=True)
        print(f"UE {dest.name} {out.size} ({dest.stat().st_size // 1024} KB)")

    print("done")


if __name__ == "__main__":
    main()
