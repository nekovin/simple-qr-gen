from pathlib import Path
from urllib.parse import urlparse

import pandas as pd
import qrcode

from qr_generator.config import INPUT_DATA_DIR, OUTPUT_DATA_DIR

SUPPORTED_EXTENSIONS = {".xlsx", ".csv"}


def find_input_file(input_dir: Path) -> Path:
    files = [
        f for f in input_dir.iterdir()
        if f.is_file() and f.suffix in SUPPORTED_EXTENSIONS
    ]
    if not files:
        raise FileNotFoundError(
            f"no .xlsx or .csv file found in {input_dir}"
        )
    return files[0]


def read_input(path: Path) -> pd.DataFrame:
    if path.suffix == ".xlsx":
        return pd.read_excel(path)
    return pd.read_csv(path)


def save_output(df: pd.DataFrame, original_path: Path) -> None:
    stem = original_path.stem
    out_name = f"{stem}_with_qr_codes{original_path.suffix}"
    out_path = original_path.parent / out_name
    if original_path.suffix == ".xlsx":
        df.to_excel(out_path, index=False)
    else:
        df.to_csv(out_path, index=False)


def filename_from_link(link: str) -> str:
    path = urlparse(link).path.rstrip("/")
    name = Path(path).stem if path else link.replace("://", "_").replace("/", "_")
    return f"{name}.png"


def main():
    input_file = find_input_file(INPUT_DATA_DIR)
    df = read_input(input_file)

    if "link" not in df.columns:
        raise ValueError(f"input file missing required 'link' column")

    OUTPUT_DATA_DIR.mkdir(parents=True, exist_ok=True)
    df["qr-code"] = ""

    for i, row in df.iterrows():
        link = row["link"]
        filename = filename_from_link(link)
        out_path = OUTPUT_DATA_DIR / filename
        qrcode.make(link).save(out_path)
        df.loc[i, "qr-code"] = str(out_path)

    save_output(df, input_file)


if __name__ == "__main__":
    main()
