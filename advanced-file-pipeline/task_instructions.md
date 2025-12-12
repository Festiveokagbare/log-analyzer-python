# Task: Multi-Container File Processing Pipeline

## Objective
Design a two-stage processing pipeline using Docker:

### Stage 1 — Data Generation (Container A)
- Generate 5 text files containing random numeric values
- Each file must contain exactly 100 integers, each between 1–500
- Save generated files to `/data/input/`

### Stage 2 — Data Processing (Container B)
Write a Python script (`process.py`) that:
1. Reads all generated files from `/data/input/`
2. Calculates:
   - Total integers processed
   - Sum of all values
   - Maximum value
   - Minimum value
   - Average value
3. Outputs a JSON file called `summary.json` to `/data/output/`

### Constraints
- Must use Docker Compose or a multi-stage execution script
- Containers must communicate via mounted volumes
- Python standard library only in processing container

## Expected Output
A JSON file:

```
{
"total_numbers": 500,
"sum": 125000,
"min": 1,
"max": 500,
"average": 250.0
}
```


## Tests
Tests will validate:
- Files are generated
- Processor reads them correctly
- JSON summary contains required fields
