# Task: Analyze System Logs & Produce Security Summary

## Objective
Write a Python script (`solution.py`) that:
1. Reads all `.log` files from the `logs/` directory.
2. Counts:
   - Total number of log entries
   - Number of WARNING messages
   - Number of ERROR messages
   - Number of CRITICAL messages
   - Number of failed login attempts (match "Failed password")
3. Outputs a JSON summary to STDOUT.

## Constraints
- The solution MUST run inside the provided Docker container.
- DO NOT hard–code any filenames.
- Use Python standard library only.
- The output must be valid JSON.

## Expected Output Format
```
{
"total_entries": 1520,
"warnings": 40,
"errors": 9,
"critical": 2,
"failed_logins": 15
}
```


## How To Test
Tests are located in the `tests/` folder and will validate:
- JSON correctness
- Required fields
- Non-zero log entry count
