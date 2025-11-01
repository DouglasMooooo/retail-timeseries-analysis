#!/bin/bash
# GitHub Setup Script for Retail Time Series Analysis Project

# This script initializes git, creates initial commit, and prepares for GitHub push
# Usage: bash github_setup.sh

echo "=========================================="
echo "Retail Time Series Analysis - GitHub Setup"
echo "=========================================="
echo ""

# Initialize git repository
echo "1. Initializing git repository..."
git init
git config user.name "Retail Analysis Team"
git config user.email "team@analysis.local"

echo ""
echo "2. Adding all files..."
git add .

echo ""
echo "3. Creating initial commit..."
git commit -m "Initial commit: Retail time series analysis project with three case studies

- Project 1: Rossmann store sales forecasting (SARIMAX/Prophet)
- Project 2: Online Retail revenue forecasting (Weekly aggregation)
- Project 3: Google Trends & Sales correlation analysis

Includes complete Jupyter notebooks, Python scripts, comprehensive English and Chinese reports, and detailed project structure documentation."

echo ""
echo "=========================================="
echo "✅ Local repository initialized!"
echo "=========================================="
echo ""
echo "NEXT STEPS:"
echo ""
echo "1. Create a new repository on GitHub:"
echo "   - Go to https://github.com/new"
echo "   - Repository name: retail-timeseries-analysis"
echo "   - Description: Complete retail time series analysis (Rossmann, Online Retail, Google Trends)"
echo "   - Do NOT initialize with README, .gitignore, or license"
echo "   - Click 'Create repository'"
echo ""
echo "2. Add remote and push:"
echo "   git remote add origin https://github.com/YOUR_USERNAME/retail-timeseries-analysis.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "3. Replace YOUR_USERNAME with your actual GitHub username"
echo ""
