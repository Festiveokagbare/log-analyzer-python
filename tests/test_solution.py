import json
import subprocess

def test_solution_output():
    result = subprocess.check_output(["python", "src/solution.py"])
    output = json.loads(result.decode())

    # Check required fields
    assert "total_entries" in output
    assert "warnings" in output
    assert "errors" in output
    assert "critical" in output
    assert "failed_logins" in output

    # Ensure logs are being counted
    assert output["total_entries"] > 0
