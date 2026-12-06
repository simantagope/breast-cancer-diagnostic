# Breast Cancer Diagnostic – Educational Demo

A small beginner-friendly Python project demonstrating how numeric breast-tumor
features can be passed through simple conditional rules.

## Important medical disclaimer

**This project is for programming education only. It is not a medical device,
validated diagnostic model, screening tool, or source of medical advice.**
Its example measurements and thresholds are invented for demonstration.
The output cannot diagnose, rule out, or estimate an individual's chance of
having breast cancer. Do not enter real patient data or use the output for
healthcare decisions. Medical concerns should be discussed with a qualified
healthcare professional.

## Features
- Demonstrates a simple function that accepts three numeric features.
- Uses clearly commented `if/else` rules.
- Shows two fictional examples in the terminal.
- Includes input validation and unit tests.
- Requires no external dataset or third-party packages.

## Requirements
- Python 3.9 or newer
- No additional packages

## Run the program
Open a terminal in this folder and run:

```bash
python src/main.py
```

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Folder structure

```text
breast_cancer_diagnostic/
├── src/
│   ├── __init__.py
│   ├── diagnostic_demo.py
│   └── main.py
├── tests/
│   └── test_diagnostic_demo.py
├── README.md
├── requirements.txt
└── .gitignore
```

## How it works
The program uses three invented numeric example features: mean radius,
mean texture, and mean perimeter. It compares them with arbitrary teaching
thresholds and prints one of two demo categories. These thresholds have no
clinical meaning and are not based on patient data or medical research.

## Learning objectives
- Understand Python functions and return values.
- Practice numeric input validation.
- Use conditional statements.
- Organize a small Python project.
- Write and run unit tests.
