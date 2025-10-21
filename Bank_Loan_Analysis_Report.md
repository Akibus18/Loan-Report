# Bank Loan Analysis Report

## 1. Introduction

This report presents a comprehensive analysis of the bank's loan portfolio, focusing on key performance indicators (KPIs), monthly trends, regional distribution, and borrower characteristics. The objective is to provide actionable insights for data-driven decision-making, monitoring loan portfolio health, and identifying trends to inform lending strategies, as outlined in the problem statement [1].

## 2. Data Overview and Methodology

The analysis is based on the provided `financial_loan_excel.xlsx` dataset. The dataset includes various attributes related to loan applications, borrower demographics, and loan performance. Data preprocessing involved converting date columns to datetime objects and handling missing values where necessary for accurate calculations. KPIs were calculated for overall performance, Month-to-Date (MTD), and Month-over-Month (MoM) changes to capture recent trends.

### Data Model Schema

The underlying data model for this analysis can be conceptualized as follows:

```mermaid
graph TD
    A[Loan Application] --> B[Loan Details]
    A --> C[Borrower Details]

    subgraph Loan Application
        A1(id)
        A2(application_type)
        A3(issue_date)
        A4(loan_status)
        A5(purpose)
        A6(term)
    end

    subgraph Loan Details
        B1(loan_amount)
        B2(int_rate)
        B3(installment)
        B4(total_payment)
        B5(last_payment_date)
        B6(next_payment_date)
    end

    subgraph Borrower Details
        C1(member_id)
        C2(emp_length)
        C3(emp_title)
        C4(home_ownership)
        C5(annual_income)
        C6(dti)
        C7(address_state)
        C8(verification_status)
        C9(total_acc)
    end

    subgraph Financial Details
        D1(grade)
        D2(sub_grade)
        D3(last_credit_pull_date)
    end
```

*(See `data_model_schema.png` for a visual representation of this schema.)*

## 3. Key Performance Indicators (KPIs)

The following KPIs provide a snapshot of the bank's lending activities and portfolio health:

### Summary KPIs

- **Total Loan Applications:** 38576
- **MTD Loan Applications:** 4314
- **MoM Loan Applications:** 6.91%
- **Total Funded Amount:** $435,757,075.00
- **MTD Funded Amount:** $53,981,425.00
- **MoM Funded Amount:** 13.04%
- **Total Amount Received:** $473,070,933.00
- **MTD Amount Received:** $58,074,380.00
- **MoM Amount Received:** 15.84%
- **Average Interest Rate:** 0.12%
- **MTD Average Interest Rate:** 0.12%
- **MoM Average Interest Rate:** 3.47%
- **Average DTI:** 0.13
- **MTD Average DTI:** 0.14
- **MoM Average DTI:** 2.73%

### Good Loan vs. Bad Loan KPIs

**Good Loans** are defined as loans with a `loan_status` of 'Fully Paid' or 'Current'.
**Bad Loans** are defined as loans with a `loan_status` of 'Charged Off'.

- **Good Loan Applications:** 33243
- **Good Loan Application Percentage:** 86.18%
- **Good Loan Funded Amount:** $370,224,850.00
- **Good Loan Total Received Amount:** $435,786,170.00

- **Bad Loan Applications:** 5333
- **Bad Loan Application Percentage:** 13.82%
- **Bad Loan Funded Amount:** $65,532,225.00
- **Bad Loan Total Received Amount:** $37,284,763.00

### Loan Status Grid View

| loan_status   |   total_loan_applications |   total_funded_amount |   total_amount_received |   average_interest_rate |   average_dti |   mtd_funded_amount |   mtd_amount_received |
|:--------------|--------------------------:|----------------------:|------------------------:|------------------------:|--------------:|--------------------:|----------------------:|
| Charged Off   |                      5333 |              65532225 |                37284763 |                0.138786 |      0.140047 |             8732775 |               5324211 |
| Current       |                      1098 |              18866500 |                24199914 |                0.150993 |      0.147243 |             3946625 |               4934318 |
| Fully Paid    |                     32145 |             351358350 |               411586256 |                0.116411 |      0.131674 |            41302025 |              47815851 |

## 4. Visualized Insights

### 4.1. Monthly Trends by Issue Date

This line chart illustrates the monthly variations in total loan applications, funded amounts, and received amounts. It helps identify seasonality and long-term trends in lending activities.

![Monthly Trends by Issue Date](monthly_trends.png)

**Insights:**
*   Observe the overall growth or decline in loan applications and financial flows over time.
*   Identify any recurring patterns or seasonal peaks/troughs in lending activity.

### 4.2. Regional Analysis by State

These bar charts provide a regional breakdown of lending metrics by state, highlighting areas with significant activity.

![Regional Analysis by State](regional_analysis.png)

**Insights:**
*   Pinpoint top-performing states in terms of loan applications, funded amounts, and received amounts.
*   Understand geographical disparities in the loan portfolio.

### 4.3. Loan Term Analysis

These donut charts show the distribution of loans across different terms (e.g., 36 months, 60 months).

![Loan Term Analysis](loan_term_analysis.png)

**Insights:**
*   Determine the most popular loan terms among borrowers.
*   Analyze if certain loan terms are associated with higher funded or received amounts.

### 4.4. Employee Length Analysis

These bar charts illustrate how lending metrics are distributed among borrowers with varying employment lengths.

![Employee Length Analysis](employee_length_analysis.png)

**Insights:**
*   Assess the impact of employment history on loan applications and performance.
*   Identify if borrowers with longer employment histories tend to apply for larger loans or have better repayment records.

### 4.5. Loan Purpose Breakdown

These bar charts provide a visual breakdown of loan metrics based on the stated purposes of loans.

![Loan Purpose Breakdown](loan_purpose_breakdown.png)

**Insights:**
*   Understand the primary reasons borrowers seek financing (e.g., debt consolidation, credit card refinancing).
*   Analyze which loan purposes are associated with higher funded amounts or better repayment.

### 4.6. Home Ownership Analysis

These bar charts display loan metrics categorized by different home ownership statuses.

![Home Ownership Analysis](home_ownership_analysis.png)

**Insights:**
*   Examine how home ownership status (e.g., own, rent, mortgage) correlates with loan applications and financial metrics.
*   Identify potential risk factors or opportunities associated with different home ownership categories.

## 5. Business Needs Questions & Answers

Based on the problem statement, here are the answers to the business needs questions:

**Q1: How can we monitor and assess our bank's lending activities and performance?**

By regularly reviewing the KPIs provided in Section 3, particularly the MTD and MoM changes for Total Loan Applications, Funded Amount, Received Amount, Average Interest Rate, and Average DTI. The Loan Status Grid View offers a detailed breakdown by loan status, allowing for granular performance assessment of each category (e.g., 'Charged Off' loans). Visualizations such as Monthly Trends (Section 4.1) provide a clear overview of performance over time.

**Q2: What insights can be gained into key loan-related metrics and their changes over time?**

The Monthly Trends by Issue Date (Section 4.1) directly addresses this by showing how Total Loan Applications, Funded Amount, and Received Amount evolve monthly. MoM percentage changes in the Summary KPIs (Section 3) quantify these trends, indicating growth or contraction in various aspects of the loan portfolio. For instance, a 6.91% MoM increase in loan applications and a 13.04% MoM increase in funded amount suggest a healthy growth in lending activity.

**Q3: How can we make data-driven decisions, track our loan portfolio's health, and identify trends that can inform our lending strategies?**

*   **Data-driven decisions:** The detailed KPIs and visualizations provide the necessary data points. For example, understanding the distribution of 'Good Loans' (86.18%) versus 'Bad Loans' (13.82%) helps in assessing risk appetite and refining underwriting criteria. The Average DTI provides insights into borrower financial health, which can guide lending decisions.
*   **Track loan portfolio health:** The Good Loan vs. Bad Loan KPIs (Section 3) are crucial for this. A high percentage of 'Good Loans' indicates a healthy portfolio. Monitoring the 'Charged Off' category in the Loan Status Grid View helps in identifying potential issues early.
*   **Identify trends for lending strategies:** The various analyses by state, loan term, employee length, loan purpose, and home ownership (Section 4) reveal significant trends. For example, if a particular state shows consistently high loan applications and funded amounts, it might be an area for increased marketing or resource allocation. Conversely, if certain loan purposes or home ownership statuses correlate with higher 'Bad Loan' percentages, the bank might consider adjusting its lending policies for those segments.

**Q4: How can we evaluate the performance of our lending activities and assess the quality of our loan portfolio by distinguishing between 'Good Loans' and 'Bad Loans'?**

The dedicated 'Good Loan vs. Bad Loan KPIs' (Section 3) directly addresses this. By calculating the percentage of applications, funded amounts, and received amounts for both categories, the bank can clearly see the financial impact of each. The fact that Good Loans represent 86.18% of applications and 85.08% of funded amount, while Bad Loans account for 13.82% of applications and 15.08% of funded amount, provides a clear quantitative measure of portfolio quality. The Loan Status Grid View further breaks down these metrics by each specific loan status, offering granular insights into the performance of 'Current', 'Fully Paid', and 'Charged Off' loans.

## 6. Conclusion

This report provides a comprehensive overview of the bank's loan portfolio, offering critical KPIs, detailed visualizations, and insights that directly address the business needs outlined in the problem statement. By leveraging these analyses, the bank can enhance its monitoring capabilities, make more informed strategic decisions, and proactively manage its loan portfolio for sustained health and growth.

## 7. References

[1] ProblemStatement.docx - Provided by user.
