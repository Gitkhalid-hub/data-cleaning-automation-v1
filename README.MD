# DATA CLEANING AUTOMATION V1

A Python-based data cleaning pipeline that loads messy CSV data, cleans and standardizes it, validates structural consistency, saves cleaned output, and generates workflow cleaning summaries.

---

# Features

* Loads CSV data using DictReader
* Normalizes column names
* Removes unnecessary whitespace
* Fills missing values
* Removes duplicate rows
* Validates cleaned data consistency
* Saves cleaned CSV output
* Generates workflow cleaning summaries
* Uses modular responsibility separation
* Demonstrates real-world data preparation workflows

---

# Project Structure

```text
DATA_CLEANING_AUTOMATION_V1/
│
├── core/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaner.py
│   ├── data_validator.py
│   └── data_storage.py
│
├── raw_data/
│   └── messy_data.csv
│
├── clean_data/
│   └── cleaned_data.csv
│
├── main.py
├── README.md
├── pseudocode.txt
├── breakdown_engine.md
├── requirements.txt
└── .gitignore
```

---

# Relationship to Previous Projects

This project extends concepts introduced throughout the earlier automation series.

Most closely related:

```text
CSV Data Analyzer V1
```

CSV Data Analyzer focused on:

* reading structured CSV data
* calculating metrics
* generating insights
* performing analytics

Data Cleaning Automation V1 focuses on:

* preparing raw data
* cleaning inconsistencies
* handling missing values
* removing duplicates
* validating structure

Together they form a producer-consumer pipeline:

```text
Data Cleaning Automation
↓
produces cleaned data

CSV Data Analyzer
↓
consumes cleaned data
↓
produces analytics

Notification & Reporting System
↓
consumes analytics
↓
creates reports
```

This demonstrates a multi-stage data processing architecture.

---

# Updated System Flow

```text
messy_data.csv
↓
DataLoader
↓
load raw rows
↓
DataCleaner
    normalize columns
    clean whitespace
    fill missing values
    remove duplicates
↓
DataValidator
↓
DataStorage
↓
cleaned_data.csv
↓
workflow summary generation
```

---

# 🧠 Architecture

The system is built using a layered data-processing architecture with clear responsibility separation.

### Architecture Layers

| Layer               | Responsibility                                                                   |
| ------------------- | -------------------------------------------------------------------------------- |
| data_loader.py      | Loads CSV data into memory                                                       |
| data_cleaner.py     | Performs all cleaning and transformation operations                              |
| data_validator.py   | Validates structural consistency                                                 |
| data_storage.py     | Persists cleaned output                                                          |
| main.py             | Orchestrates workflow execution                                                  |
| pseudocode.txt      | Planning and workflow reasoning                                                  |
| breakdown_engine.md | Deep engineering analysis, debugging cognition, edge cases, and system reasoning |

---

# Sample Input

```csv
 Name , EMAIL , Age
 Khalid , khalid@gmail.com ,25
 Aisha,,22
 Khalid , khalid@gmail.com ,25
 John , john@gmail.com ,
```

---

# Example Cleaned Output

```csv
name,email,age
Khalid,khalid@gmail.com,25
Aisha,N/A,22
John,john@gmail.com,N/A
```

---

# Example Terminal Output

```text
SUCCESSFUL!

=== CLEANING SUMMARY ===

Total rows before cleaning: 4
Total rows after cleaning: 3
Duplicates Removed: 1
Missing Values Handled: 2
Output Path: clean_data\cleaned_data.csv
```

---

# Technologies Used

* Python
* CSV Module
* pathlib
* Object-Oriented Programming (OOP)
* DictReader
* DictWriter
* Data Cleaning Concepts
* Data Validation Concepts
* Responsibility Separation Architecture

---

# Learning Focus

This project was built to practice:

* data cleaning workflows
* ETL-style thinking
* transformation pipelines
* data validation
* workflow orchestration
* duplicate detection
* missing value handling
* responsibility separation
* systems thinking
* data quality engineering

---

# Breakdown Engine

The project includes a dedicated engineering investigation document:

📖 [Breakdown Engine](breakdown_engine.md)

This file dissects the system using a technical detective approach.

It analyzes:

* surface behavior
* line-by-line execution
* variable purpose
* system flow
* edge cases
* structural patterns
* transformation logic
* validation behavior
* workflow reasoning
* complexity analysis
* Cognition and Intelligence Engineering
* Ethics and Safety Considerations

This improves:

* debugging cognition
* architectural understanding
* reasoning transparency
* workflow observability
* system extensibility

---

# Project Status

V1 — CSV Data Cleaning Pipeline

---

# Future Improvements

Potential future upgrades:

* configurable replacement values
* cleaning audit reports
* batch file processing
* Excel support
* pandas integration
* dashboard integration
* CLI arguments
* cleaning statistics exports

---

# Author

Khalid Ishola Abdulkadir
