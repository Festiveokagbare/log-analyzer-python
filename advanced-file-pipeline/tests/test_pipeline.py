import json
import os
import subprocess
import time

def test_pipeline():
    # Run entire pipeline
    subprocess.run(["./run.sh"], check=True)

    # Check output file
    output_path = "output/summary.json"
    assert os.path.exists(output_path)

    with open(output_path) as f:
        data = json.load(f)

    assert "total_numbers" in data
    assert "sum" in data
    assert "min" in data
    assert "max" in data
    assert "average" in data

    assert data["total_numbers"] == 500
    assert data["min"] >= 1
    assert data["max"] <= 500
