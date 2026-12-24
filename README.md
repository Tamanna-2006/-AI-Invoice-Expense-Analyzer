
# 📊 AI Invoice & Expense Analyzer

A Python-based web application that extracts invoice information from PDF files and analyzes business expenses through an interactive dashboard.

## 🚀 Project Overview

Businesses often process multiple invoices manually, which takes time and can lead to errors.

This project simplifies invoice processing by extracting important information from PDF invoices and presenting expense details in an organized dashboard.

## ✨ Features

- Upload multiple PDF invoices.
- Extract invoice numbers.
- Extract vendor names.
- Extract invoice dates.
- Extract total invoice amounts.
- Calculate total expenses.
- Visualize invoice-wise expenses.
- Download expense reports in CSV format.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- PyPDF
- Plotly
- Regular Expressions

## 📂 Project Structure

```text
AI-Invoice-Expense-Analyzer/
│
├── app.py
├── invoice_processor.py
├── expense_analyzer.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Tamanna-2006/-AI-Invoice-Expense-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd -AI-Invoice-Expense-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```
## 🖥️ Application Screenshots

### Expense Dashboard
![Expense Dashboard](screenshots/dashboard.png)

### Extracted Invoice Details
![Invoice Results](screenshots/invoice_results.png)



## 📊 Application Workflow

1. Upload PDF invoices.
2. Extract invoice information.
3. Calculate total expenses.
4. View invoice-wise expense charts.
5. Download the expense report.

## 🔮 Future Improvements

- AI-powered invoice understanding.
- Improved extraction across different invoice formats.
- Duplicate invoice detection.
- Expense categorization.
- Anomaly detection.
- Multi-currency support.

## 👩‍💻 Author

**Tamanna Ahuja**

[GitHub](https://github.com/Tamanna-2006)
