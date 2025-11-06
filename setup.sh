#!/bin/bash
# PNG to SVG Converter - Installation Script

set -e

echo "==================================="
echo "PNG to SVG Converter - Setup"
echo "==================================="
echo ""

# Check if potrace is installed
if ! command -v potrace &> /dev/null; then
    echo "❌ Potrace not found"
    echo ""
    echo "Please install potrace first:"
    echo ""
    if [[ "$OSTYPE" == "darwin"* ]]; then
        echo "  macOS:"
        echo "    brew install potrace"
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo "  Ubuntu/Debian:"
        echo "    sudo apt-get install potrace"
        echo ""
        echo "  Fedora:"
        echo "    sudo dnf install potrace"
    fi
    echo ""
    exit 1
fi

echo "✓ Potrace found"

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.7+"
    exit 1
fi

echo "✓ Python 3 found"

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

# Activate and install dependencies
echo "Installing dependencies..."
source venv/bin/activate
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt

echo ""
echo "==================================="
echo "✓ Installation complete!"
echo "==================================="
echo ""
echo "To use the converter:"
echo ""
echo "  1. Activate the environment:"
echo "     source venv/bin/activate"
echo ""
echo "  2. Convert an image:"
echo "     python png_to_svg.py your-image.png"
echo ""
echo "  3. For help:"
echo "     python png_to_svg.py --help"
echo ""
