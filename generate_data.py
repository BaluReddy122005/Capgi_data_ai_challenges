import os
import pandas as pd
import random

os.makedirs("bulk_data", exist_ok=True)

for i in range(1, 201):   # 200 files

    rows = []

    for j in range(1000):   # 1000 rows per file

        rows.append({
            "studentId": j,
            "marks": random.randint(0, 100),
            "attendance": random.randint(50, 100)
        })

    df = pd.DataFrame(rows)

    df.to_csv(f"bulk_data/file_{i}.csv", index=False)

print("200 CSV files created")