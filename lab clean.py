"""
Script to clean employee data by:
1. Removing records with missing or empty names.
2. Filling missing salaries with 0.
3. Handling duplicate records.
"""

data = [
    {"name": "Ahmed", "salary": 1000, "city": "Cairo"},
    {"name": None, "salary": 2000, "city": "Alex"},
    {"name": " ", "salary": None, "city": "Cairo"},
    {"name": "Mona", "salary": None, "city": "Cairo"},
    {"name": "Mona", "salary": None, "city": "Cairo"},
    {"name": "Ahmed", "salary": 1000, "city": "Cairo"},
]

cleaned_data = []  #data after cleaning
seen = set()   # for duplicate

for d in data:
    newdic = {}

    if d.get("name") and d.get("name").strip():  # checl if name have "" or none so ignore the line
        newdic["name"] = d["name"]
    else:
        continue

    newdic["salary"] = d.get("salary") if d.get("salary") is not None else 0

    newdic["city"] = d.get("city", "UNKNOWN")

    t = tuple(sorted(newdic.items()))
    if t not in seen:
        seen.add(t)
        cleaned_data.append(newdic)


total_sum = sum(d["salary"] for d in cleaned_data)

print(f"total sum for the  employees: {total_sum}")
print(cleaned_data)

