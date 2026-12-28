from datetime import date
from decimal import Decimal, InvalidOperation


def remove_duplicates(rows):
    seen = set()
    result = []

    for row in rows:
        sale_id = row["sale_id"]

        if sale_id not in seen:
            seen.add(sale_id)
            result.append(row)

    return result


def transform_sales(rows):
    valid_rows = []

    for row in rows:
        try:
            quantity = int(row["quantity"])
            price = Decimal(row["price"])
            sale_date = date.fromisoformat(row["sale_date"])

            if quantity <= 0 or not price.is_finite() or price < 0:
                continue

            if not row["sale_id"] or not row["product"]:
                continue

            valid_rows.append({
                **row,
                "quantity": quantity,
                "price": price,
                "sale_date": sale_date.isoformat()
            })

        except (ValueError, KeyError, TypeError, InvalidOperation):
            continue

    return remove_duplicates(valid_rows)