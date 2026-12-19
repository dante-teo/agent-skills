def price(lines, *, member=False):
    rows = list(lines)
    total = 0
    for sku, cents, count in rows:
        if count < 0:
            raise ValueError("negative count", sku)
        if sku.startswith("GIFT-"):
            total += cents * count
        elif member:
            total += cents * count - (cents * count // 10)
        else:
            total += cents * count
    return total


def receipt(lines, *, member=False):
    lines = list(lines)
    items = []
    for sku, cents, count in lines:
        if count < 0:
            raise ValueError("negative count", sku)
        if member and not sku.startswith("GIFT-"):
            amount = cents * count - ((cents * count) // 10)
        else:
            amount = cents * count
        items.append((sku, amount))
    total = price(lines, member=member)
    return {"items": items, "total": total}
