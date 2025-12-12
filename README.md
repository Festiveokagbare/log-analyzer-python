# Advanced AI Task Portfolio

This repository demonstrates two advanced coding tasks designed for AI evaluation and developer benchmarking. Both tasks showcase expertise in **Python**, **Docker**, **command-line automation**, **task design**, and **automated testing**. These projects mimic real-world AI benchmarking workflows and highlight the ability to create, run, and validate multi-step tasks in a controlled environment.

---

## **Task 1: Dockerized Log Analyzer**

### **Objective**
Design a Python script that reads system log files, analyzes them, and produces a summary of key metrics. The task is designed to run **fully inside a Docker container**, enforcing realistic constraints.

### **Key Features**
- Reads all `.log` files from the `logs/` directory.
- Counts:
  - Total log entries
  - Warnings, Errors, Critical messages
  - Failed login attempts
- Outputs results as JSON to **STDOUT**.
- Includes automated tests to validate the correctness of the solution.

### **Project1 Structure**
```
log-analyzer/
│── task_instructions.md
│── docker/
│ ├── Dockerfile
│ └── requirements.txt
│── logs/
│ ├── auth.log
│ └── system.log
│── src/
│ └── solution.py
│── tests/
│ └── test_solution.py
│── run.sh
```


### **Run the Task**
```bash
chmod +x run.sh
./run.sh

This builds the Docker image, runs the solution, and prints the JSON summary.

Skills Demonstrated
* Python scripting (file handling, regex, JSON)
* Command-line automation
* Docker containerization
* Test-driven validation
* Task design for AI benchmarking


### **Task 2: Multi-Container File Processing Pipeline**
Objective
* Implement a two-step pipeline using separate Docker containers:
* Generator: Creates random numeric text files in a shared data folder.
* Processor: Reads generated files, computes summary statistics, and outputs results in JSON format.

This task mimics a real-world data ingestion and processing pipeline, emphasizing containerized workflows and inter-container communication via shared volumes.

Key Features
* Generates multiple input files with random numbers.
* Computes summary metrics:
    1. Total numbers
    2. Sum, Min, Max, Average

* Produces summary.json output.
* Multi-container workflow with shared host volume for data passing.
* Fully automated with a single run.sh script.

### **Project2 Structure**
```text
advanced-file-pipeline/
│── generator/
│    ├── Dockerfile
│    └── generate.sh
│── processor/
│    ├── Dockerfile
│    ├── process.py
│    └── requirements.txt
│── tests/
│    └── test_processor.py
│── task_instructions.md
│── run.sh
│── data/         <-- shared host folder


Run the Pipeline

chmod +x run.sh
./run.sh


* The generator creates files in data/input.
* The processor reads them, computes stats, and writes data/output/summary.json.
* A copy of the summary is placed in the project root for easy inspection.

Skills Demonstrated
* Multi-container Docker workflows
*Python scripting and data aggregation
*Volume mounting and inter-container communication
*Pipeline design for AI evaluation tasks
*Realistic task constraints and reproducibility


Conclusion
* These projects demonstrate the ability to:
* Design multi-step coding tasks suitable for AI benchmarking.
* Implement containerized workflows for realistic evaluation scenarios.
* Write clean, testable Python code with proper automation.
* Handle file I/O, data aggregation, and JSON output.
* Deliver tasks that are reproducible and production-ready.


How to Use
Clone the repository:
```
git clone https://github.com/Festiveokagbare/log-analyzer-python
cd /log-analyzer-python (for the task1) or cd /advanced-file-pipeline (task2)
```

Make scripts executable:
chmod +x run.sh


Run Task 1 or Task 2:
./run.sh


Portfolio Highlights
* Python scripting: advanced file handling, regex, JSON manipulation
* Docker: container builds, multi-container pipelines, volume mounting
* Task design: realistic AI evaluation tasks
* Testing: automated test cases for solution verification
* Workflow automation: single command execution with reproducible results