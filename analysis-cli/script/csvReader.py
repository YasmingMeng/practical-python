import csv
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
file_path = "data/logs1.csv"

def find_repeat_quest_ids(file_path: str) -> None:
    seen: set[str] = set()
    duplicate_ids: set[str] = set()

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)


        for row in reader:
            request_id = row["request_id"]

            if request_id in seen:
                if request_id not in duplicate_ids:
                   print(f"Duplicate request_id: {request_id}")
                   duplicate_ids.add(request_id)
            else:
                seen.add(request_id)
find_repeat_quest_ids("data/logs1.csv")
