import csv
from pathlib import Path


def extract_sales(file_path):
    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


if __name__ == "__main__":
    project_dir = Path(__file__).resolve().parent.parent
    file_path = project_dir / "data" / "sales.csv"

    sales = extract_sales(file_path)

    print(f"Extracted {len(sales)} sales records.")
    for sale in sales:
        print(sale)