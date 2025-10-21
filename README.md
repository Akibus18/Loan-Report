# Bank Loan Analysis Report - Interactive Dashboard

A comprehensive analysis and interactive dashboard for monitoring bank lending activities, portfolio performance, and key metrics. This project provides data-driven insights to support strategic decision-making in loan portfolio management.

## 📊 Project Overview

This repository contains a complete analysis of a financial loan dataset with:

- **KPI Calculations**: Summary, MTD, and MoM metrics for loan applications, funded amounts, and received amounts
- **Good Loan vs Bad Loan Analysis**: Detailed breakdown of loan performance by status
- **Interactive Dashboard**: HTML-based dashboard for visualizing key metrics and trends
- **Data Visualizations**: 6 comprehensive charts covering monthly trends, regional analysis, loan terms, employment length, loan purpose, and home ownership
- **Data Model Schema**: Visual representation of the underlying data structure
- **Comprehensive Report**: Detailed analytical report with insights and recommendations

## 📁 Repository Structure

```
financial_loan_report_github/
├── index.html                              # Main interactive dashboard (START HERE)
├── README.md                               # This file
├── Bank_Loan_Analysis_Report.md            # Comprehensive analytical report
├── kpis_summary.md                         # KPI calculations and summaries
├── loan_status_grid.csv                    # Loan status breakdown data
├── processed_financial_loan_data.csv       # Processed dataset
├── data_model_schema.mmd                   # Data model diagram (Mermaid format)
├── data_model_schema.png                   # Data model visualization
├── monthly_trends.png                      # Monthly trends chart
├── regional_analysis.png                   # Regional analysis chart
├── loan_term_analysis.png                  # Loan term distribution chart
├── employee_length_analysis.png            # Employment length analysis chart
├── loan_purpose_breakdown.png              # Loan purpose breakdown chart
├── home_ownership_analysis.png             # Home ownership analysis chart
├── kpi_calculation.py                      # Python script for KPI calculations
├── generate_visualizations.py              # Python script for generating charts
├── financial_loan_excel.xlsx               # Original dataset
└── ProblemStatement.docx                   # Project requirements document
```

## 🚀 Quick Start

### Option 1: View on GitHub Pages (Recommended)

1. **Fork or Clone this repository** to your GitHub account
2. **Enable GitHub Pages** in your repository settings:
   - Go to Settings → Pages
   - Select "Deploy from a branch"
   - Choose "main" branch and "/root" folder
   - Click Save
3. **Access your live dashboard** at: `https://yourusername.github.io/financial_loan_report_github/`

### Option 2: Local Deployment

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/financial_loan_report_github.git
   cd financial_loan_report_github
   ```

2. **Open the dashboard locally**:
   - Double-click `index.html` to open in your default browser
   - Or use a local server:
     ```bash
     python -m http.server 8000
     ```
   - Then navigate to `http://localhost:8000` in your browser

## 📊 Key Performance Indicators

### Summary KPIs
- **Total Loan Applications**: 38,576
- **Total Funded Amount**: $435.8M
- **Total Amount Received**: $473.1M
- **Average Interest Rate**: 0.12%
- **Average DTI**: 0.13

### Good Loan vs Bad Loan
- **Good Loans**: 33,243 applications (86.18%)
  - Funded Amount: $370.2M
  - Amount Received: $435.8M
- **Bad Loans**: 5,333 applications (13.82%)
  - Funded Amount: $65.5M
  - Amount Received: $37.3M

### Month-over-Month Growth
- Loan Applications: +6.91%
- Funded Amount: +13.04%
- Amount Received: +15.84%

## 📈 Visualizations Included

1. **Monthly Trends by Issue Date** - Line chart showing trends in applications, funded amounts, and received amounts
2. **Regional Analysis by State** - Bar charts of top-performing states
3. **Loan Term Analysis** - Donut charts showing distribution across loan terms
4. **Employee Length Analysis** - Bar charts of metrics by employment history
5. **Loan Purpose Breakdown** - Bar charts of metrics by loan purpose
6. **Home Ownership Analysis** - Bar charts of metrics by home ownership status

## 🔍 Data Model Schema

The dataset is organized into four main categories:

```
Loan Application
├── id
├── application_type
├── issue_date
├── loan_status
├── purpose
└── term

Loan Details
├── loan_amount
├── int_rate
├── installment
├── total_payment
├── last_payment_date
└── next_payment_date

Borrower Details
├── member_id
├── emp_length
├── emp_title
├── home_ownership
├── annual_income
├── dti
├── address_state
├── verification_status
└── total_acc

Financial Details
├── grade
├── sub_grade
└── last_credit_pull_date
```

## 📄 Documentation Files

- **Bank_Loan_Analysis_Report.md** - Comprehensive report with detailed analysis, insights, and business recommendations
- **kpis_summary.md** - Summary of all calculated KPIs
- **loan_status_grid.csv** - Detailed breakdown of metrics by loan status

## 🛠️ Technical Stack

- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Data Processing**: Python (Pandas, Matplotlib, Seaborn)
- **Data Format**: CSV, Excel, Markdown
- **Hosting**: GitHub Pages

## 📊 How to Use the Dashboard

1. **Summary Section**: View all key KPIs at a glance
2. **Loan Status Grid**: Analyze performance by loan status (Fully Paid, Current, Charged Off)
3. **Overview Tabs**: Click through different visualizations to explore trends
4. **Data Model**: Understand the structure of the underlying data
5. **Insights Section**: Read key findings and recommendations

## 🔄 Regenerating Analysis

To regenerate the analysis with updated data:

1. **Update the dataset**:
   - Replace `financial_loan_excel.xlsx` with your new data

2. **Run KPI calculations**:
   ```bash
   python3 kpi_calculation.py
   ```

3. **Generate visualizations**:
   ```bash
   python3 generate_visualizations.py
   ```

4. **Update the HTML dashboard**:
   - Edit `index.html` with new KPI values if needed
   - The visualizations will automatically update

## 📋 Requirements for Running Python Scripts

```
pandas
openpyxl
matplotlib
seaborn
```

Install with:
```bash
pip install pandas openpyxl matplotlib seaborn
```

## 🎯 Business Insights

### Portfolio Health
- 86.18% of loans are performing well (Fully Paid or Current)
- 13.82% of loans are charged off, representing potential losses

### Growth Trends
- Strong month-over-month growth across all key metrics
- Funded amount growing faster than applications (+13.04% vs +6.91%)

### Risk Management
- Average DTI of 0.13 indicates moderate borrower debt levels
- Interest rates stable at 0.12% average

### Regional Opportunities
- Significant variation in lending activity across states
- Opportunity for targeted expansion in underperforming regions

## 🚀 Deployment to GitHub Pages

### Step-by-Step Guide

1. **Create a GitHub account** if you don't have one (github.com)

2. **Create a new repository**:
   - Click "New" on your GitHub profile
   - Name it `financial_loan_report` (or your preferred name)
   - Add a description
   - Make it Public
   - Click "Create repository"

3. **Upload files to GitHub**:
   - Click "Add file" → "Upload files"
   - Select all files from this repository
   - Commit the changes

4. **Enable GitHub Pages**:
   - Go to Settings → Pages
   - Source: Deploy from a branch
   - Branch: main, folder: / (root)
   - Click Save

5. **Access your live site**:
   - Wait 1-2 minutes for GitHub to build the site
   - Your dashboard will be live at: `https://yourusername.github.io/financial_loan_report/`

## 🔐 Privacy & Security

- All analysis is performed locally
- No data is sent to external services
- The HTML dashboard is static and runs entirely in the browser
- Suitable for internal team sharing via GitHub

## 📞 Support & Feedback

For questions or issues:
1. Check the comprehensive report: `Bank_Loan_Analysis_Report.md`
2. Review the KPI summary: `kpis_summary.md`
3. Examine the data files for detailed breakdowns

## 📝 License

This project is provided as-is for analytical and business intelligence purposes.

## 👥 Author

Generated by Akibu Sofiu Olawale - Comprehensive Financial Analysis Platform

---

**Last Updated**: October 2024

**Dataset Records**: 38,576 loan applications

**Analysis Period**: Full dataset with Month-to-Date and Month-over-Month comparisons

