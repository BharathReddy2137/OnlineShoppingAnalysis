# Online Shopping Customer Behavior Analysis

## Project Information

- **Team Number:** 13
- **Project Number:** 16
- **Project Title:** Online Shopping Customer Behavior Analysis

## Team Members

| S. No. | Role | Student Name | PNR |
|---|---|---|---|
| 1 | Team Leader | Battula Bharath Kumar Reddy | 250200393 |
| 2 | Team Member | Nare Sandhya | 250200468 |
| 3 | Team Member | Bakka Mohith Venkata Ganesh Reddy | 250200159 |
| 4 | Team Member | Tallu Venkata Mohan Reddy | 250200164 |

## Project Overview

This project analyses online shopping customer behaviour using Python, Pandas, Matplotlib, Seaborn, Flask and SQLite.

The main objective is to understand customer purchasing patterns, visitor behaviour, revenue distribution and shopping trends through data analysis and visualizations.

## Dataset

**Dataset:** Online Shoppers Purchasing Intention Dataset

- Original records: 12,330
- Cleaned records: 12,205
- Original features: 18

## Data Preprocessing

- Checked missing values.
- Removed duplicate records.
- Identified outliers.
- Encoded categorical features.
- Saved the cleaned dataset.

## Database

- Database: SQLite
- Database file: `shopping_analysis.db`
- Table: `shopping_customers`
- Five SQL queries executed for customer and purchase analysis.

## Visualizations

1. Revenue Distribution
2. Monthly Visitors
3. Visitor Type Distribution
4. Page Values vs Purchase
5. Weekend Shopping Behaviour

## Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Render

## How to Run the Project Locally

Install the required libraries:

```bash
pip install -r requirements.txt
```

Create the database:

```bash
python database/create_database.py
```

Start the backend:

```bash
python backend/app.py
```

Open the dashboard:

`http://127.0.0.1:5000/dashboard`

## Project Structure

```text
OnlineShoppingAnalysis/
├── backend/
│   └── app.py
├── database/
│   ├── create_database.py
│   ├── run_queries.py
│   └── shopping_analysis.db
├── dataset/
│   ├── online_shoppers_intention.csv
│   └── cleaned_data.csv
├── frontend/
│   └── index.html
├── preprocessing/
│   └── data_cleaning.py
├── visualizations/
│   ├── create_charts.py
│   └── charts/
├── requirements.txt
├── Procfile
└── README.md
```

## Expected Outcome

An interactive dashboard that presents online shopping customer behaviour, purchase statistics, visualizations and meaningful business insights.

## Deployment

The application is prepared for deployment using Render.
