
# Python CSV Data Cleaner

A lightweight Python automation tool that cleans CSV files by removing duplicate records, empty rows, and unnecessary spaces.

## 🚀 Features

- **Duplicate Removal:** Detects and removes duplicate records.
- **Empty Row Removal:** Automatically skips completely empty rows.
- **Whitespace Cleaning:** Removes unnecessary spaces from CSV values.
- **Clean CSV Export:** Generates a new cleaned CSV file.
- **Cleaning Summary:** Displays original rows, empty rows removed, duplicate rows removed, and final row count.
- **Error Handling:** Handles missing files and permission errors.

## 🛠️ Technologies Used

- Python 3
- CSV Module
- File Handling
- Exception Handling

## 📋 Requirements

- Python 3.x
- Windows, Linux, or macOS
- No external Python libraries required.

## 📂 Project Structure

```text
python-csv-data-cleaner/
│
├── main.py
├── sample.csv
├── cleaned_output.csv
└── README.md
```

## ⚙️ Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/mahesh06-ops/python-csv-data-cleaner.git
```

### 2. Open the project folder

```bash
cd python-csv-data-cleaner
```

### 3. Run the program

```bash
python main.py
```

### 4. Enter your CSV filename

```text
Enter CSV file name: sample.csv
```

### 5. Get the cleaned output

The program generates:

```text
cleaned_output.csv
```

## 📊 Example Cleaning Report

```text
========== CSV CLEANING REPORT ==========
Original rows       : 5
Empty rows removed  : 1
Duplicates removed  : 1
Final cleaned rows  : 3
Output file         : cleaned_output.csv
=========================================
```

## 🧪 Testing

Tested successfully with sample CSV data containing:

- Duplicate records
- Empty rows
- Unnecessary spaces

## 🎯 Project Goal

To simplify CSV data cleaning through a simple, reusable Python automation tool.

## 👨‍💻 Author

Mahesh

GitHub: https://github.com/mahesh06-ops

## 📄 License

This project is available for learning and educational purposes.
