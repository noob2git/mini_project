import csv, json

def save_csv(records, filename="wifi.csv"):
    if not records:
        return
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)

def save_json(records, filename="wifi.json"):
    if not records:
        return
    with open(filename, "w") as f:
        json.dump(records, f, indent=2)
