# Employee Management System (EMS)

A Python-based Employee Management System designed to manage employee information, validate employee data, and perform essential employee management operations.

## Overview

The Employee Management System is a backend development project built using Python. It focuses on organizing employee records, handling JSON data, implementing data validation, and practicing structured Python development.

## Features

- Employee data management
- Employee ID validation
- Employee name validation
- Department validation
- JSON-based data handling
- Exception handling
- Modular Python code structure
- Automated testing using Pytest

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| JSON | Employee data storage |
| Pytest | Unit testing |
| Git | Version control |
| GitHub | Source code management |

## Project Structure

```text
emp_mag_sys/
│
├── data/
│   └── emps.json
│
├── tests/
│   └── test_operations.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

*The structure above is a starter representation; update it to match your actual project files.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Navigate to the Project

```bash
cd emp_mag_sys
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 4. Activate the Environment

For Linux / WSL:

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Tests

```bash
pytest -v
```

## Data Storage

Employee records are maintained using JSON files.

Example:

```json
[
    {
        "empid": 101,
        "empname": "John",
        "empdept": "IT"
    }
]
```

## Learning Objectives

This project demonstrates practical implementation of:

- Python functions and modular programming
- Data validation
- File handling
- JSON serialization and deserialization
- Exception handling
- Unit testing
- Git and GitHub workflows



