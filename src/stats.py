def column_stats(rows: list[dict], column: str) -> dict:
    nums = []
    for r in rows:
        if column in r:
            try:
                nums.append(float(r[column]))
            except ValueError:
                pass

    if not nums:
        raise ValueError("Нет числовых данных в этой колонке.")

    return {
        "sum": sum(nums),
        "avg": sum(nums) / len(nums),
        "min": min(nums),
        "max": max(nums),
        "count": len(nums)
    }
