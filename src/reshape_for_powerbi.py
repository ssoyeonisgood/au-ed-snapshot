from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"
TABLES_CONFIG = ROOT / "data" / "reference" / "ahs_tables.csv"


def validate_file(path: Path) -> None:
    df = pd.read_csv(path)
    assert len(df) > 0, f"empty: {path}"
    print(f"OK {path.name}: {len(df)} rows, cols={list(df.columns)}")


def main() -> None:
    config = pd.read_csv(TABLES_CONFIG)
    missing = []
    for out_file in config["output_file"]:
        path = PROCESSED / out_file
        if path.exists():
            validate_file(path)
        else:
            missing.append(out_file)

    if missing:
        print("Not yet generated (run extract_ahs_tables.py first):", missing)
    else:
        print("All tables ready — connect data/processed/ in Power BI")


if __name__ == "__main__":
    main()
