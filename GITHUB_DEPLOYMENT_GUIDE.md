# GitHub Deployment Guide - Bank Loan Analysis Report

This guide provides step-by-step instructions for deploying your interactive Bank Loan Analysis Report to GitHub Pages.

## 📋 Prerequisites

- A GitHub account (free at https://github.com)
- All files from the `financial_loan_report_github` directory
- Basic familiarity with GitHub

## 🚀 Step-by-Step Deployment Instructions

### Step 1: Create a GitHub Repository

1. **Log in to GitHub** at https://github.com
2. **Click the "+" icon** in the top-right corner and select "New repository"
3. **Fill in the repository details**:
   - **Repository name**: `financial_loan_report` (or your preferred name)
   - **Description**: "Interactive Bank Loan Analysis Dashboard"
   - **Visibility**: Select "Public" (required for GitHub Pages)
   - **Initialize repository**: Leave unchecked (we'll upload files manually)
4. **Click "Create repository"**

### Step 2: Upload Files to GitHub

#### Option A: Using GitHub Web Interface (Easiest)

1. **On your new repository page**, click "Add file" → "Upload files"
2. **Drag and drop or select all files** from the `financial_loan_report_github` folder:
   - `index.html` (most important - this is your dashboard)
   - `README.md`
   - `Bank_Loan_Analysis_Report.md`
   - `kpis_summary.md`
   - All PNG image files (visualizations)
   - All CSV data files
   - Python scripts (optional, for reference)
   - Original Excel file (optional, for reference)
   - `.gitignore` file
   - `.github/workflows/` folder (for automated updates)

3. **Add a commit message**: "Initial commit: Bank Loan Analysis Dashboard"
4. **Click "Commit changes"**

#### Option B: Using Git Command Line (Advanced)

```bash
# Clone the repository
git clone https://github.com/yourusername/financial_loan_report.git
cd financial_loan_report

# Copy all files from financial_loan_report_github directory
cp -r ../financial_loan_report_github/* .

# Add all files
git add .

# Commit
git commit -m "Initial commit: Bank Loan Analysis Dashboard"

# Push to GitHub
git push origin main
```

### Step 3: Enable GitHub Pages

1. **Go to your repository** on GitHub
2. **Click "Settings"** (top-right, gear icon)
3. **In the left sidebar**, click "Pages"
4. **Under "Build and deployment"**:
   - **Source**: Select "Deploy from a branch"
   - **Branch**: Select "main"
   - **Folder**: Select "/ (root)"
5. **Click "Save"**

### Step 4: Wait for Deployment

1. **GitHub will automatically build your site** (takes 1-2 minutes)
2. **You'll see a message** like: "Your site is live at https://yourusername.github.io/financial_loan_report/"
3. **Copy this URL** - this is your live dashboard!

### Step 5: Access Your Live Dashboard

1. **Visit your dashboard URL**: `https://yourusername.github.io/financial_loan_report/`
2. **The interactive dashboard should load** with all KPIs, charts, and visualizations
3. **Share this URL** with your team!

## 🔄 Updating Your Dashboard

### When You Have New Data

1. **Update the Excel file** (`financial_loan_excel.xlsx`) with new data
2. **Run the Python scripts locally** to regenerate KPIs and visualizations:
   ```bash
   python3 kpi_calculation.py
   python3 generate_visualizations.py
   ```
3. **Update `index.html`** with new KPI values if needed
4. **Upload the updated files** to GitHub:
   - Use "Add file" → "Upload files" in GitHub web interface
   - Or use `git add`, `git commit`, `git push` if using command line

### Automated Updates (Optional)

The repository includes a GitHub Actions workflow that can automatically regenerate your analysis when you update the Excel file:

1. **The workflow file** is already included: `.github/workflows/update_analysis.yml`
2. **To enable it**:
   - Go to your repository Settings → Actions
   - Ensure Actions are enabled
   - The workflow will run automatically when you push changes to `financial_loan_excel.xlsx`

## 📊 File Structure on GitHub

Your repository should have this structure:

```
financial_loan_report/
├── index.html                              # Your main dashboard
├── README.md                               # Repository information
├── Bank_Loan_Analysis_Report.md            # Full analytical report
├── kpis_summary.md                         # KPI details
├── loan_status_grid.csv                    # Data file
├── processed_financial_loan_data.csv       # Data file
├── data_model_schema.mmd                   # Diagram source
├── data_model_schema.png                   # Data model visualization
├── monthly_trends.png                      # Chart
├── regional_analysis.png                   # Chart
├── loan_term_analysis.png                  # Chart
├── employee_length_analysis.png            # Chart
├── loan_purpose_breakdown.png              # Chart
├── home_ownership_analysis.png             # Chart
├── kpi_calculation.py                      # Python script
├── generate_visualizations.py              # Python script
├── financial_loan_excel.xlsx               # Original data
├── ProblemStatement.docx                   # Requirements
├── .gitignore                              # Git ignore file
└── .github/
    └── workflows/
        └── update_analysis.yml             # GitHub Actions workflow
```

## ✅ Verification Checklist

After deployment, verify everything is working:

- [ ] Repository is created and public
- [ ] All files are uploaded to GitHub
- [ ] GitHub Pages is enabled in Settings
- [ ] Your live URL is accessible (https://yourusername.github.io/financial_loan_report/)
- [ ] The dashboard loads without errors
- [ ] All charts and images display correctly
- [ ] Navigation tabs work (Summary, Overview, Details, Insights)
- [ ] KPI cards show correct values
- [ ] Loan Status Grid table displays data
- [ ] Download links work for reports and data files

## 🎨 Customizing Your Dashboard

### Change the Title and Branding

Edit `index.html` and find these lines:

```html
<a class="navbar-brand" href="#"><i class="fas fa-chart-line"></i> Bank Loan Report</a>
```

Replace "Bank Loan Report" with your preferred title.

### Update KPI Values

In `index.html`, find the KPI cards section and update the values:

```html
<div class="kpi-value">38,576</div>
```

### Change Colors

At the top of `index.html`, modify the CSS variables:

```css
:root {
    --primary-color: #2c3e50;
    --secondary-color: #3498db;
    --success-color: #27ae60;
    --danger-color: #e74c3c;
}
```

## 🔐 Privacy & Security

- Your dashboard is **publicly visible** on the internet
- All data is **static** (no backend server)
- No data is sent to external services
- GitHub Pages uses **HTTPS** by default (secure)
- Consider the sensitivity of your data before publishing

## 🆘 Troubleshooting

### Dashboard Not Loading

1. **Check your URL**: Should be `https://yourusername.github.io/financial_loan_report/`
2. **Wait a few minutes**: GitHub Pages can take 1-2 minutes to deploy
3. **Check GitHub Pages settings**: Settings → Pages should show "Your site is live at..."

### Images Not Displaying

1. **Verify image files are uploaded**: Check repository files list
2. **Check file names**: Image references in HTML must match uploaded file names exactly
3. **Check file paths**: All images should be in the root directory

### Charts Look Wrong

1. **Verify PNG files are uploaded**: All 6 chart PNG files should be present
2. **Regenerate charts**: Run `python3 generate_visualizations.py` locally
3. **Re-upload chart files**: Use GitHub web interface to upload updated PNGs

### GitHub Pages Not Enabled

1. **Go to Settings → Pages**
2. **Ensure "Deploy from a branch" is selected**
3. **Select "main" branch and "/" folder**
4. **Click Save**

## 📞 Support Resources

- **GitHub Pages Documentation**: https://docs.github.com/en/pages
- **GitHub Help**: https://help.github.com
- **Markdown Guide**: https://www.markdownguide.org/

## 🎯 Next Steps

After successful deployment:

1. **Share the URL** with your team
2. **Set up a custom domain** (optional, see GitHub Pages docs)
3. **Enable branch protection** for main branch (Settings → Branches)
4. **Set up automated updates** using GitHub Actions
5. **Monitor analytics** (Settings → Pages shows visitor stats)

## 📝 Notes

- Your dashboard is now **live and accessible 24/7**
- Updates are **instant** when you push changes to GitHub
- GitHub Pages is **free** for public repositories
- Your site will remain live as long as the repository exists

---

**Congratulations!** Your Bank Loan Analysis Report is now live on GitHub Pages! 🎉

For questions or additional customization, refer to the comprehensive documentation in `Bank_Loan_Analysis_Report.md` and `README.md`.

