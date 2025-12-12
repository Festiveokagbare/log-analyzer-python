import os
import json

input_dir = "/data/input"
output_dir = "/data/output"

numbers = []

for file in os.listdir(input_dir):
    if file.endswith(".txt"):
        with open(os.path.join(input_dir, file)) as f:
            for line in f:
                numbers.append(int(line.strip()))

summary = {
    "total_numbers": len(numbers),
    "sum": sum(numbers),
    "min": min(numbers),
    "max": max(numbers),
    "average": sum(numbers) / len(numbers),
}

os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "summary.json"), "w") as f:
    json.dump(summary, f)

print(json.dumps(summary))
