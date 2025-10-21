import pandas as pd

file_path = '/home/ubuntu/upload/financial_loan_excel.xlsx'
df = pd.read_excel(file_path)

# Convert 'issue_date' to datetime
df['issue_date'] = pd.to_datetime(df['issue_date'])

# Get current month and previous month for MTD and MoM calculations
current_month = df['issue_date'].max().month
current_year = df['issue_date'].max().year

# Filter for current month data
df_current_month = df[(df['issue_date'].dt.month == current_month) & (df['issue_date'].dt.year == current_year)]

# Filter for previous month data
previous_month_date = df['issue_date'].max() - pd.DateOffset(months=1)
previous_month = previous_month_date.month
previous_year = previous_month_date.year
df_previous_month = df[(df['issue_date'].dt.month == previous_month) & (df['issue_date'].dt.year == previous_year)]

# 1. Total Loan Applications
total_loan_applications = df.shape[0]
mtd_loan_applications = df_current_month.shape[0]
mom_loan_applications = ((mtd_loan_applications - df_previous_month.shape[0]) / df_previous_month.shape[0]) * 100 if df_previous_month.shape[0] != 0 else 0

# 2. Total Funded Amount
total_funded_amount = df['loan_amount'].sum()
mtd_funded_amount = df_current_month['loan_amount'].sum()
mom_funded_amount = ((mtd_funded_amount - df_previous_month['loan_amount'].sum()) / df_previous_month['loan_amount'].sum()) * 100 if df_previous_month['loan_amount'].sum() != 0 else 0

# 3. Total Amount Received
total_amount_received = df['total_payment'].sum()
mtd_amount_received = df_current_month['total_payment'].sum()
mom_amount_received = ((mtd_amount_received - df_previous_month['total_payment'].sum()) / df_previous_month['total_payment'].sum()) * 100 if df_previous_month['total_payment'].sum() != 0 else 0

# 4. Average Interest Rate
average_interest_rate = df['int_rate'].mean()
mtd_average_interest_rate = df_current_month['int_rate'].mean()
mom_average_interest_rate = ((mtd_average_interest_rate - df_previous_month['int_rate'].mean()) / df_previous_month['int_rate'].mean()) * 100 if df_previous_month['int_rate'].mean() != 0 else 0

# 5. Average Debt-to-Income Ratio (DTI)
average_dti = df['dti'].mean()
mtd_average_dti = df_current_month['dti'].mean()
mom_average_dti = ((mtd_average_dti - df_previous_month['dti'].mean()) / df_previous_month['dti'].mean()) * 100 if df_previous_month['dti'].mean() != 0 else 0

# Good Loan vs Bad Loan KPIs
good_loans = df[df['loan_status'].isin(['Fully Paid', 'Current'])]
bad_loans = df[df['loan_status'] == 'Charged Off']

# Good Loan KPIs
good_loan_applications = good_loans.shape[0]
good_loan_application_percentage = (good_loan_applications / total_loan_applications) * 100
good_loan_funded_amount = good_loans['loan_amount'].sum()
good_loan_total_received_amount = good_loans['total_payment'].sum()

# Bad Loan KPIs
bad_loan_applications = bad_loans.shape[0]
bad_loan_application_percentage = (bad_loan_applications / total_loan_applications) * 100
bad_loan_funded_amount = bad_loans['loan_amount'].sum()
bad_loan_total_received_amount = bad_loans['total_payment'].sum()

# Loan Status Grid View
loan_status_kpis = df.groupby('loan_status').agg(
    total_loan_applications=('id', 'count'),
    total_funded_amount=('loan_amount', 'sum'),
    total_amount_received=('total_payment', 'sum'),
    average_interest_rate=('int_rate', 'mean'),
    average_dti=('dti', 'mean')
).reset_index()

# Calculate MTD for Loan Status Grid View
mtd_loan_status_kpis = df_current_month.groupby('loan_status').agg(
    mtd_funded_amount=('loan_amount', 'sum'),
    mtd_amount_received=('total_payment', 'sum')
).reset_index()

loan_status_grid = pd.merge(loan_status_kpis, mtd_loan_status_kpis, on='loan_status', how='left').fillna(0)

# Store KPIs in a dictionary
kpis = {
    "Total Loan Applications": total_loan_applications,
    "MTD Loan Applications": mtd_loan_applications,
    "MoM Loan Applications": mom_loan_applications,
    "Total Funded Amount": total_funded_amount,
    "MTD Funded Amount": mtd_funded_amount,
    "MoM Funded Amount": mom_funded_amount,
    "Total Amount Received": total_amount_received,
    "MTD Amount Received": mtd_amount_received,
    "MoM Amount Received": mom_amount_received,
    "Average Interest Rate": average_interest_rate,
    "MTD Average Interest Rate": mtd_average_interest_rate,
    "MoM Average Interest Rate": mom_average_interest_rate,
    "Average DTI": average_dti,
    "MTD Average DTI": mtd_average_dti,
    "MoM Average DTI": mom_average_dti,
    "Good Loan Applications": good_loan_applications,
    "Good Loan Application Percentage": good_loan_application_percentage,
    "Good Loan Funded Amount": good_loan_funded_amount,
    "Good Loan Total Received Amount": good_loan_total_received_amount,
    "Bad Loan Applications": bad_loan_applications,
    "Bad Loan Application Percentage": bad_loan_application_percentage,
    "Bad Loan Funded Amount": bad_loan_funded_amount,
    "Bad Loan Total Received Amount": bad_loan_total_received_amount,
}

# Save KPIs to a markdown file
with open('kpis_summary.md', 'w') as f:
    f.write("# Bank Loan Report - Summary KPIs\n\n")
    f.write("## Summary KPIs\n")
    f.write(f"- **Total Loan Applications:** {kpis['Total Loan Applications']}\n")
    f.write(f"- **MTD Loan Applications:** {kpis['MTD Loan Applications']}\n")
    f.write(f"- **MoM Loan Applications:** {kpis['MoM Loan Applications']:.2f}%\n")
    f.write(f"- **Total Funded Amount:** ${kpis['Total Funded Amount']:,.2f}\n")
    f.write(f"- **MTD Funded Amount:** ${kpis['MTD Funded Amount']:,.2f}\n")
    f.write(f"- **MoM Funded Amount:** {kpis['MoM Funded Amount']:.2f}%\n")
    f.write(f"- **Total Amount Received:** ${kpis['Total Amount Received']:,.2f}\n")
    f.write(f"- **MTD Amount Received:** ${kpis['MTD Amount Received']:,.2f}\n")
    f.write(f"- **MoM Amount Received:** {kpis['MoM Amount Received']:.2f}%\n")
    f.write(f"- **Average Interest Rate:** {kpis['Average Interest Rate']:.2f}%\n")
    f.write(f"- **MTD Average Interest Rate:** {kpis['MTD Average Interest Rate']:.2f}%\n")
    f.write(f"- **MoM Average Interest Rate:** {kpis['MoM Average Interest Rate']:.2f}%\n")
    f.write(f"- **Average DTI:** {kpis['Average DTI']:.2f}\n")
    f.write(f"- **MTD Average DTI:** {kpis['MTD Average DTI']:.2f}\n")
    f.write(f"- **MoM Average DTI:** {kpis['MoM Average DTI']:.2f}%\n\n")

    f.write("## Good Loan KPIs\n")
    f.write(f"- **Good Loan Applications:** {kpis['Good Loan Applications']}\n")
    f.write(f"- **Good Loan Application Percentage:** {kpis['Good Loan Application Percentage']:.2f}%\n")
    f.write(f"- **Good Loan Funded Amount:** ${kpis['Good Loan Funded Amount']:,.2f}\n")
    f.write(f"- **Good Loan Total Received Amount:** ${kpis['Good Loan Total Received Amount']:,.2f}\n\n")

    f.write("## Bad Loan KPIs\n")
    f.write(f"- **Bad Loan Applications:** {kpis['Bad Loan Applications']}\n")
    f.write(f"- **Bad Loan Application Percentage:** {kpis['Bad Loan Application Percentage']:.2f}%\n")
    f.write(f"- **Bad Loan Funded Amount:** ${kpis['Bad Loan Funded Amount']:,.2f}\n")
    f.write(f"- **Bad Loan Total Received Amount:** ${kpis['Bad Loan Total Received Amount']:,.2f}\n\n")

    f.write("## Loan Status Grid View\n")
    f.write(loan_status_grid.to_markdown(index=False))

# Save loan_status_grid to a CSV for later use
loan_status_grid.to_csv('loan_status_grid.csv', index=False)

# Save the processed dataframe for visualizations
df.to_csv('processed_financial_loan_data.csv', index=False)

print("KPIs calculated and saved to kpis_summary.md, loan_status_grid.csv, and processed_financial_loan_data.csv")

