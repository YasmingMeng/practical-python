headers: list[str] = [
    "agent",
    "tokens",
    "status"
]

rows: list[dict[str, str]] = [
    {
        "agent": "support",
        "tokens": "1200",
        "status": "success"
    },
    {
        "agent": "search",
        "tokens": "800",
        "status": ""
    },
    {
        "agent": "support",
        "tokens": "",
        "status": "failed"
    },
    {
        "agent": "summary",
        "tokens": "600",
        "status": "success"
    }
]

print("=== Analysis CLI ===")
print(f"Headers: {headers}")
print(f"Rows Count: {len(rows)}")
print(f"Column Count: {len(headers)}")

for header in headers:
  print(header)

missing_counts:dict[str, int] = {}

for header in headers:
  missing_counts[header] = 0

  for row in rows:
    value:str = row.get(header,"")
    if value == "":
      missing_counts[header] = missing_counts[header] + 1

print(missing_counts)

headers2 = ["agent", "status","tokens","agent", "status", "agent"]
has_duplicates = len(headers2) != len(set(headers2))

for i in range(len(headers2)):
    has_seen:bool = False

    for k in range(i):
      if headers2[i] == headers2[k]:
          has_seen = True
          break
    if has_seen:
          continue
      
    for j in range(i+1, len(headers2)):
       if headers2[i] == headers2[j]:
           print(f"Duplicate Headers: {headers2[j]}")
           break

