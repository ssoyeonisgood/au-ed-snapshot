from pathlib import Path
import re

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "data" / "raw" / "emergency-department-care-2024-25.xlsx"
TABLES_CONFIG = ROOT / "data" / "reference" / "ahs_tables.csv"
OUT_DIR = ROOT / "data" / "processed"
REPORT_YEAR = "2024-25"

SHEET_SPECS = {
    "Table 3.3": {
        "id_cols": ["Triage category", "Measure"],
        "var_name": "remoteness",
        "renames": {"Triage category": "triage_category", "Measure": "measure"},
    },
    "Table 5.4": {
        "id_cols": ["Triage category"],
        "var_name": "remoteness",
        "measure": "Median waiting time (minutes)",
        "renames": {"Triage category": "triage_category"},
    },
    "Table 4.4": {
        "id_cols": ["Time of presentation", "Measure"],
        "var_name": "day_of_week",
        "renames": {"Time of presentation": "time_of_presentation", "Measure": "measure"},
    },
    "Table 3.1": {
        "id_cols": ["Sex", "Age group"],
        "var_name": "state",
        "measure": "Presentations",
        "renames": {"Sex": "sex", "Age group": "age_group"},
    },
    "Table 4.13": {
        "id_cols": ["Episode end status"],
        "var_name": "state",
        "measure": "Presentations",
        "renames": {"Episode end status": "episode_end_status"},
    },
}


def load_table_config() -> pd.DataFrame:
    return pd.read_csv(TABLES_CONFIG)


def clean_label(value: object) -> object:
    if pd.isna(value):
        return value

    label = re.sub(r"\s+", " ", str(value).strip())
    return re.sub(r"\([a-z]\)$", "", label)


def read_sheet_table(sheet_name: str, id_cols: list[str]) -> pd.DataFrame:
    df = pd.read_excel(RAW_PATH, sheet_name=sheet_name, header=1)
    df = df.rename(columns={column: clean_label(column) for column in df.columns})
    df = df.dropna(how="all")

    missing_cols = [column for column in id_cols if column not in df.columns]
    if missing_cols:
        raise ValueError(f"{sheet_name}: missing expected columns {missing_cols}")

    value_cols = [column for column in df.columns if column not in id_cols]
    numeric_values = df[value_cols].apply(pd.to_numeric, errors="coerce")

    data = df.loc[numeric_values.notna().any(axis=1), id_cols + value_cols].copy()
    data[value_cols] = numeric_values.loc[data.index]

    for column in id_cols:
        data[column] = data[column].map(clean_label)

    return data


def extract_sheet(sheet_name: str) -> pd.DataFrame:
    if sheet_name not in SHEET_SPECS:
        raise ValueError(f"No extraction spec configured for {sheet_name}")

    spec = SHEET_SPECS[sheet_name]
    id_cols = spec["id_cols"]
    var_name = spec["var_name"]
    df = read_sheet_table(sheet_name, id_cols)

    long_df = df.melt(
        id_vars=id_cols,
        var_name=var_name,
        value_name="value",
    ).dropna(subset=["value"])

    if "measure" in spec:
        long_df["measure"] = spec["measure"]

    long_df = long_df.rename(columns=spec["renames"])
    long_df[var_name] = long_df[var_name].map(clean_label)

    preferred_order = [
        column
        for column in [
            "triage_category",
            "remoteness",
            "time_of_presentation",
            "day_of_week",
            "sex",
            "age_group",
            "episode_end_status",
            "state",
            "measure",
            "value",
        ]
        if column in long_df.columns
    ]

    return long_df[preferred_order]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    if not RAW_PATH.exists():
        print(f"Copy the Excel file first: {RAW_PATH}")
        print("Source: https://www.aihw.gov.au/reports-data/myhospitals/content/data-downloads")
        return

    config = load_table_config()
    for _, row in config.iterrows():
        sheet = row["sheet_name"]
        out = OUT_DIR / row["output_file"]
        df = extract_sheet(sheet)
        df["report_year"] = REPORT_YEAR
        df["table_id"] = row["table_id"]
        df["scope"] = row["scope"]
        df.to_csv(out, index=False)
        print(f"Saved {sheet} -> {out}")

    print("Done.")


if __name__ == "__main__":
    main()
