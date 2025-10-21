import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the processed data
df = pd.read_csv("processed_financial_loan_data.csv")
df["issue_date"] = pd.to_datetime(df["issue_date"])

# Set style for plots
sns.set_style("whitegrid")

# 1. Monthly Trends by Issue Date (Line Chart)
def plot_monthly_trends(df):
    df["issue_month"] = df["issue_date"].dt.to_period("M")
    monthly_data = df.groupby("issue_month").agg(
        total_loan_applications=("id", "count"),
        total_funded_amount=("loan_amount", "sum"),
        total_amount_received=("total_payment", "sum"),
    ).reset_index()
    monthly_data["issue_month"] = monthly_data["issue_month"].astype(str)

    plt.figure(figsize=(15, 7))
    sns.lineplot(x="issue_month", y="total_loan_applications", data=monthly_data, label="Total Loan Applications")
    sns.lineplot(x="issue_month", y="total_funded_amount", data=monthly_data, label="Total Funded Amount")
    sns.lineplot(x="issue_month", y="total_amount_received", data=monthly_data, label="Total Amount Received")
    plt.title("Monthly Trends by Issue Date")
    plt.xlabel("Issue Month")
    plt.ylabel("Amount / Count")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig("monthly_trends.png")
    plt.close()

# 2. Regional Analysis by State (Bar Chart - as filled map is complex without geopandas)
def plot_regional_analysis(df):
    state_data = df.groupby("address_state").agg(
        total_loan_applications=("id", "count"),
        total_funded_amount=("loan_amount", "sum"),
        total_amount_received=("total_payment", "sum"),
    ).reset_index().sort_values(by="total_loan_applications", ascending=False)

    fig, axes = plt.subplots(3, 1, figsize=(15, 20))
    sns.barplot(x="address_state", y="total_loan_applications", data=state_data.head(15), ax=axes[0])
    axes[0].set_title("Top 15 States by Total Loan Applications")
    axes[0].set_xlabel("State")
    axes[0].set_ylabel("Total Loan Applications")
    axes[0].tick_params(axis="x", rotation=45)

    sns.barplot(x="address_state", y="total_funded_amount", data=state_data.head(15), ax=axes[1])
    axes[1].set_title("Top 15 States by Total Funded Amount")
    axes[1].set_xlabel("State")
    axes[1].set_ylabel("Total Funded Amount")
    axes[1].tick_params(axis="x", rotation=45)

    sns.barplot(x="address_state", y="total_amount_received", data=state_data.head(15), ax=axes[2])
    axes[2].set_title("Top 15 States by Total Amount Received")
    axes[2].set_xlabel("State")
    axes[2].set_ylabel("Total Amount Received")
    axes[2].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.savefig("regional_analysis.png")
    plt.close()

# 3. Loan Term Analysis (Donut Chart)
def plot_loan_term_analysis(df):
    term_data = df.groupby("term").agg(
        total_loan_applications=("id", "count"),
        total_funded_amount=("loan_amount", "sum"),
        total_amount_received=("total_payment", "sum"),
    ).reset_index()

    fig, axes = plt.subplots(1, 3, figsize=(20, 7))

    # Total Loan Applications
    axes[0].pie(term_data["total_loan_applications"], labels=term_data["term"], autopct="%1.1f%%", startangle=90, wedgeprops=dict(width=0.3))
    axes[0].set_title("Loan Applications by Term")

    # Total Funded Amount
    axes[1].pie(term_data["total_funded_amount"], labels=term_data["term"], autopct="%1.1f%%", startangle=90, wedgeprops=dict(width=0.3))
    axes[1].set_title("Funded Amount by Term")

    # Total Amount Received
    axes[2].pie(term_data["total_amount_received"], labels=term_data["term"], autopct="%1.1f%%", startangle=90, wedgeprops=dict(width=0.3))
    axes[2].set_title("Amount Received by Term")

    plt.tight_layout()
    plt.savefig("loan_term_analysis.png")
    plt.close()

# 4. Employee Length Analysis (Bar Chart)
def plot_emp_length_analysis(df):
    emp_length_order = ["< 1 year", "1 year", "2 years", "3 years", "4 years", "5 years", "6 years", "7 years", "8 years", "9 years", "10+ years"]
    df["emp_length"] = pd.Categorical(df["emp_length"], categories=emp_length_order, ordered=True)
    emp_length_data = df.groupby("emp_length").agg(
        total_loan_applications=("id", "count"),
        total_funded_amount=("loan_amount", "sum"),
        total_amount_received=("total_payment", "sum"),
    ).reset_index()

    fig, axes = plt.subplots(3, 1, figsize=(15, 20))
    sns.barplot(x="emp_length", y="total_loan_applications", data=emp_length_data, ax=axes[0])
    axes[0].set_title("Loan Applications by Employee Length")
    axes[0].set_xlabel("Employee Length")
    axes[0].set_ylabel("Total Loan Applications")
    axes[0].tick_params(axis="x", rotation=45)

    sns.barplot(x="emp_length", y="total_funded_amount", data=emp_length_data, ax=axes[1])
    axes[1].set_title("Funded Amount by Employee Length")
    axes[1].set_xlabel("Employee Length")
    axes[1].set_ylabel("Total Funded Amount")
    axes[1].tick_params(axis="x", rotation=45)

    sns.barplot(x="emp_length", y="total_amount_received", data=emp_length_data, ax=axes[2])
    axes[2].set_title("Amount Received by Employee Length")
    axes[2].set_xlabel("Employee Length")
    axes[2].set_ylabel("Total Amount Received")
    axes[2].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.savefig("employee_length_analysis.png")
    plt.close()

# 5. Loan Purpose Breakdown (Bar Chart)
def plot_loan_purpose_breakdown(df):
    purpose_data = df.groupby("purpose").agg(
        total_loan_applications=("id", "count"),
        total_funded_amount=("loan_amount", "sum"),
        total_amount_received=("total_payment", "sum"),
    ).reset_index().sort_values(by="total_loan_applications", ascending=False)

    fig, axes = plt.subplots(3, 1, figsize=(15, 20))
    sns.barplot(x="purpose", y="total_loan_applications", data=purpose_data, ax=axes[0])
    axes[0].set_title("Loan Applications by Purpose")
    axes[0].set_xlabel("Loan Purpose")
    axes[0].set_ylabel("Total Loan Applications")
    axes[0].tick_params(axis="x", rotation=45)

    sns.barplot(x="purpose", y="total_funded_amount", data=purpose_data, ax=axes[1])
    axes[1].set_title("Funded Amount by Purpose")
    axes[1].set_xlabel("Loan Purpose")
    axes[1].set_ylabel("Total Funded Amount")
    axes[1].tick_params(axis="x", rotation=45)

    sns.barplot(x="purpose", y="total_amount_received", data=purpose_data, ax=axes[2])
    axes[2].set_title("Amount Received by Purpose")
    axes[2].set_xlabel("Loan Purpose")
    axes[2].set_ylabel("Total Amount Received")
    axes[2].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.savefig("loan_purpose_breakdown.png")
    plt.close()

# 6. Home Ownership Analysis (Bar Chart - as treemap is complex)
def plot_home_ownership_analysis(df):
    home_ownership_data = df.groupby("home_ownership").agg(
        total_loan_applications=("id", "count"),
        total_funded_amount=("loan_amount", "sum"),
        total_amount_received=("total_payment", "sum"),
    ).reset_index().sort_values(by="total_loan_applications", ascending=False)

    fig, axes = plt.subplots(3, 1, figsize=(15, 20))
    sns.barplot(x="home_ownership", y="total_loan_applications", data=home_ownership_data, ax=axes[0])
    axes[0].set_title("Loan Applications by Home Ownership")
    axes[0].set_xlabel("Home Ownership")
    axes[0].set_ylabel("Total Loan Applications")
    axes[0].tick_params(axis="x", rotation=45)

    sns.barplot(x="home_ownership", y="total_funded_amount", data=home_ownership_data, ax=axes[1])
    axes[1].set_title("Funded Amount by Home Ownership")
    axes[1].set_xlabel("Home Ownership")
    axes[1].set_ylabel("Total Funded Amount")
    axes[1].tick_params(axis="x", rotation=45)

    sns.barplot(x="home_ownership", y="total_amount_received", data=home_ownership_data, ax=axes[2])
    axes[2].set_title("Amount Received by Home Ownership")
    axes[2].set_xlabel("Home Ownership")
    axes[2].set_ylabel("Total Amount Received")
    axes[2].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.savefig("home_ownership_analysis.png")
    plt.close()

# Call all plotting functions
plot_monthly_trends(df)
plot_regional_analysis(df)
plot_loan_term_analysis(df)
plot_emp_length_analysis(df)
plot_loan_purpose_breakdown(df)
plot_home_ownership_analysis(df)

print("All visualizations generated and saved as PNG files.")

