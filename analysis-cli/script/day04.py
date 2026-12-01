'''
Description: 
Date: 2026-11-19 16:35:29
LastEditTime: 2026-11-27 19:43:37
'''
def count_missing_values(
    rows: list[dict[str, str | None]],
    headers: list[str]
) -> dict[str, int]:

    missing_counts: dict[str, int] = {}

    # TODO 1: 遍历每一个 header
    # TODO 2: 将当前 header 的空值计数初始化为 0
    # TODO 3: 遍历 rows
    # TODO 4: 如果当前字段为空或不存在，计数 +1
    for header in headers:
        missing_counts[header] = 0
        for row in rows:
            # has_value: str = row.get(header, "")
            #if has_value == "":
            #   missing_counts[header] = missing_counts.get(header, 0) + 1
            #    continue
            missing_counts[header] += 1 if row.get(header, "") == "" else 0
    return missing_counts

