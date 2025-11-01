# GitHub Setup Script for Retail Time Series Analysis Project (PowerShell)
# Usage: .\github_setup.ps1

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Retail Time Series Analysis - GitHub Setup" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Initialize git repository
Write-Host "1. Initializing git repository..." -ForegroundColor Yellow
git init

Write-Host ""
Write-Host "2. Configuring git user..." -ForegroundColor Yellow
git config user.name "Retail Analysis Team"
git config user.email "team@analysis.local"

Write-Host ""
Write-Host "3. Adding all files..." -ForegroundColor Yellow
git add .

Write-Host ""
Write-Host "4. Creating initial commit..." -ForegroundColor Yellow
git commit -m "Initial commit: Retail time series analysis project with three case studies

- Project 1: Rossmann store sales forecasting (SARIMAX/Prophet)
- Project 2: Online Retail revenue forecasting (Weekly aggregation)
- Project 3: Google Trends & Sales correlation analysis

Includes:
- Complete Jupyter notebooks with detailed analysis
- Production-ready Python scripts with error handling
- Comprehensive English and Chinese reports (70+ pages)
- Detailed project structure documentation
- Self-contained projects with local data management
- Multi-mode execution (simple/offline/online)

Repository contains master copies of all analysis scripts and organized project structure."

Write-Host ""
Write-Host "==========================================" -ForegroundColor Green
Write-Host "✅ Local repository initialized!" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green
Write-Host ""
Write-Host "NEXT STEPS:" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Create a new repository on GitHub:" -ForegroundColor Yellow
Write-Host "   - Visit: https://github.com/new"
Write-Host "   - Repository name: retail-timeseries-analysis"
Write-Host "   - Description: Complete retail time series analysis"
Write-Host "   - Do NOT initialize with README, .gitignore, or license"
Write-Host "   - Click 'Create repository'"
Write-Host ""
Write-Host "2. Connect and push to GitHub:" -ForegroundColor Yellow
Write-Host "   git remote add origin https://github.com/YOUR_USERNAME/retail-timeseries-analysis.git"
Write-Host "   git branch -M main"
Write-Host "   git push -u origin main"
Write-Host ""
Write-Host "3. Replace YOUR_USERNAME with your actual GitHub username" -ForegroundColor Magenta
Write-Host ""
