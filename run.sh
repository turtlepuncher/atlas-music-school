#!/bin/bash

# ATLAS Music School - Quick Start Script
# This script sets up and runs the Streamlit app

set -e

echo "🎵 ATLAS Music School - Streamlit App"
echo "======================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.9 or higher."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"
echo ""

# Check if in the right directory
if [ ! -f "app.py" ]; then
    echo "❌ app.py not found. Please run this script from the project root directory."
    exit 1
fi

echo "📦 Installing dependencies..."
pip install -q -r requirements.txt 2>/dev/null || {
    echo "⚠️  Some dependencies failed to install silently, but proceeding..."
}

echo "✅ Dependencies ready"
echo ""

# Check if Excel file exists
if [ ! -f "Copy of ! ! ALTAS.xlsx" ]; then
    echo "⚠️  Warning: Excel file 'Copy of ! ! ALTAS.xlsx' not found"
    echo "   The app may not work properly without it."
    echo ""
fi

echo "🚀 Launching Streamlit app..."
echo ""
echo "📍 Your app will open at: http://localhost:8501"
echo ""
echo "💡 Tips:"
echo "   - Press 'C' to clear cache"
echo "   - Press 'R' to rerun"
echo "   - Press 'Q' to quit"
echo ""
echo "======================================"
echo ""

# Run Streamlit
python3 -m streamlit run app.py
