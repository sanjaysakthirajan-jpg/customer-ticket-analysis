# Customer Ticket Analysis

## Project Overview
This project focuses on analyzing customer support ticket data to evaluate operational efficiency, ticket handling performance, and Service Level Agreement (SLA) compliance. The analysis was performed using Python and data analytics libraries to identify delays, resolution trends, and inefficiencies across different ticket priorities.

The project simulates a real-world operational analytics scenario where support teams need to monitor ticket resolution performance and improve customer service efficiency.

---

## Objectives
The main objectives of this project are:

- Analyze customer support ticket resolution patterns
- Calculate ticket resolution time in hours
- Identify delayed and unresolved tickets
- Measure SLA violations
- Compare performance across ticket priorities
- Visualize operational trends using charts and plots

---

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib

---

## Dataset
The dataset contains customer support ticket information including:
- Date of Purchase
- First Response Time
- Time to Resolution
- Ticket Priority

The data was cleaned and transformed before analysis.

---

## Data Preprocessing
The following preprocessing steps were performed:

- Converted date columns into datetime format
- Calculated resolution time in hours
- Removed invalid negative resolution times
- Handled unresolved tickets using missing values
- Created SLA violation indicators

---

## Analysis Performed

### 1. Resolution Time Analysis
- Distribution of ticket resolution hours
- Identification of delayed tickets
- Average resolution time calculation

### 2. Ticket Priority Analysis
- Comparison of resolution times across priorities
- Boxplot visualization of ticket handling performance
- Detection of outliers and delays

### 3. SLA Violation Analysis
- Created SLA violation metric based on an 8-hour threshold
- Calculated SLA violation percentages
- Compared SLA performance across ticket priorities

---

## Key Findings
- Most tickets were resolved within the first 8 hours
- High-priority tickets showed the highest SLA violation percentage
- Resolution times were relatively similar across priorities
- Several long-delay outliers indicate operational bottlenecks
- Priority handling may require improved escalation mechanisms

---

## Visualizations
The project includes:
- Resolution Hours Histogram
- Resolution Hours vs Ticket Priority Boxplot
- SLA Violation Percentage Bar Chart
- Average Resolution Time by Priority

---

## Project Structure

```text
Customer_ticket_analysis/
│
├── data/
│   └── Data.csv
│
├── plots/
│   ├── resolution_hours.png
│   ├── resolution_priority_boxplot.png
│   ├── sla_violation_priority.png
│   └── avg_resolution_priority.png
│
├── ticket_analysis.py
├── README.md
└── requirements.txt