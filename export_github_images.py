import io
from pathlib import Path

import pandas as pd
from PIL import Image

PARQUET = "data/test-00000-of-00001.parquet"
OUTDIR = Path("data/export_20")
OUTDIR.mkdir(parents=True, exist_ok=True)

MAX_SIDE = 1600  # pixels
JPEG_QUALITY = 85

def decode_image(cell):
    if isinstance(cell, dict) and isinstance(cell.get("bytes"), (bytes, bytearray)):
        b = cell["bytes"]
        try:
            return Image.open(io.BytesIO(b)).convert("RGB")
        except Exception:
            return None
    if isinstance(cell, (bytes, bytearray)):
        try:
            return Image.open(io.BytesIO(cell)).convert("RGB")
        except Exception:
            return None
    return None

def resize_if_needed(img: Image.Image) -> Image.Image:
    w, h = img.size
    m = max(w, h)
    if m <= MAX_SIDE:
        return img
    scale = MAX_SIDE / m
    new_size = (int(w * scale), int(h * scale))
    return img.resize(new_size, Image.LANCZOS)

def main():
    df = pd.read_parquet(PARQUET)
    subset = df.head(20)

    md = ["# Sample images (20 rows)", ""]
    for idx, row in subset.iterrows():
        img = decode_image(row["image"])
        if img is None:
            continue
        img = resize_if_needed(img)
        out_path = OUTDIR / f"row{idx:03d}.jpg"
        img.save(out_path, format="JPEG", quality=JPEG_QUALITY, optimize=True)

        md += [
            f"## Row {idx}",
            f"![Row {idx}]({out_path.as_posix()})",
            "",
            f"- **query:** {row.get('query')}",
            f"- **answer:** {row.get('answer')}",
            f"- **page:** {row.get('page')}",
            f"- **source:** {row.get('source')}",
            ""
        ]

    (OUTDIR / "INDEX.md").write_text("\n".join(md), encoding="utf-8")
    print(f"Wrote images + index to: {OUTDIR.resolve()}")

if __name__ == "__main__":
    main()

