
## Financial Trading Signal Generation using Python & MLOps

A Python-based MLOps batch job designed to process financial market data and generate trading signals using rolling mean analysis. The project includes configuration management, data validation, logging, metrics generation, CLI support, and Docker-based deployment.

---

## Project Overview

This project performs the following tasks:

- Loads configuration values from a YAML file.
- Processes financial data from a CSV file.
- Calculates the rolling mean of the `close` price.
- Generates trading signals based on rolling mean analysis.
- Validates input files and handles errors gracefully.
- Generates execution metrics and detailed logs.
- Supports Dockerized execution for portability and reproducibility.

---

## Features

- Financial Data Processing
- Rolling Mean Calculation
- Trading Signal Generation
- Configuration Management using YAML
- Command Line Interface (CLI) Support
- Robust Error Handling
- Metrics Generation
- Detailed Logging
- Docker Support
- No Hardcoded File Paths
- MLOps Batch Job Implementation

---

## Project Structure

```
Round0_MLOps_Task
│
├── run.py
├── config.yaml
├── data.csv
├── requirements.txt
├── Dockerfile
├── README.md
├── metrics.json
└── run.log
```

---

## Configuration File

### config.yaml

```yaml
seed: 42
window_size: 5
version: v1
```

---

## Input Data Format

### data.csv

```csv
close
100
105
110
115
120
125
130
135
140
145
```

> The CSV file must contain the `close` column. Missing columns or invalid formats are handled through validation mechanisms.

---

## Trading Signal Logic

The trading signal is generated using the following condition:

```
If:

close > rolling_mean

Signal = 1

Else:

Signal = 0
```

---

## Local Execution

Run the batch job using:

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---

## Docker Build

Build the Docker image using:

```bash
docker build -t mlops-task .
```

---

## Docker Execution

Run the Docker container using:

```bash
docker run --rm mlops-task
```

---

## Sample Output

### metrics.json

```json
{
    "version":"v1",
    "rows_processed":10,
    "metric":"signal_rate",
    "value":0.6,
    "latency_ms":3,
    "seed":42,
    "status":"success"
}
```

---

## Logging

The project generates detailed execution logs inside:

```
run.log
```

The logs include:

- Job Start Time
- Configuration Validation
- Dataset Processing
- Rolling Mean Computation
- Signal Generation
- Metrics Creation
- Error Information (if any)
- Job Completion Status

---

## Validation & Error Handling

The application validates:

- Missing Input Files
- Empty CSV Files
- Missing `close` Column
- Invalid Configuration Files
- Incorrect File Formats
- Runtime Exceptions

Even in failure scenarios, the application generates:

```
metrics.json
```

with appropriate error information.

---

## Requirements

Install dependencies using:

```bash
pip install -r requirements.txt
```

### Python Libraries

- pandas
- numpy
- PyYAML

---

## Technologies Used

- Python
- Pandas
- YAML
- Docker
- Command Line Interface (CLI)
- MLOps Concepts
- Financial Data Processing

---

## Output Files

| File Name | Purpose |
|----------|----------|
| metrics.json | Stores execution metrics |
| run.log | Stores detailed execution logs |
| config.yaml | Stores configuration values |
| data.csv | Input financial dataset |
| Dockerfile | Docker configuration |
| run.py | Main execution script |
| README.md | Project documentation |

---

## Assessment Requirements Covered

- Configuration Loading
- Rolling Mean Calculation
- Trading Signal Generation
- Input Validation
- Error Handling
- CLI Support
- Metrics Generation
- Detailed Logging
- Dockerization
- Portable Execution
- No Hardcoded Paths

---

## Author
**Stuti Bisht**

