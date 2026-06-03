#!/bin/bash

# Install Python packages using pip
echo "Installing pdfkit..."
pip install pdfkit

echo "Installing BeautifulSoup4..."
pip install beautifulsoup4

echo "Installing tqdm..."
pip install tqdm

# Check and install wkhtmltopdf based on the OS
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "Installing wkhtmltopdf for Linux..."
    sudo apt-get update
    sudo apt-get install -y wkhtmltopdf
elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "Installing wkhtmltopdf for macOS..."
    brew install wkhtmltopdf
elif [[ "$OSTYPE" == "msys" ]]; then
    echo "Please install wkhtmltopdf manually for Windows from https://wkhtmltopdf.org/"
else
    echo "Unsupported OS. Please install wkhtmltopdf manually from https://wkhtmltopdf.org/"
fi

echo "Installation completed."