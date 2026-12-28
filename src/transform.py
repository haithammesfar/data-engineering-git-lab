def remove_duplicates(rows):
    seen = set()
    result = []

    for row in rows:
        sale_id = row["sale_id"]

        if sale_id not in seen:
            seen.add(sale_id)
            result.append(row)

    return result