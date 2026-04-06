#!/bin/bash

# Tic Tac Toe Build Script for macOS

echo "================================"
echo "Building Tic Tac Toe App for macOS"
echo "================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check if we're in the right directory
if [ ! -f "launcher.py" ]; then
    echo "Error: launcher.py not found. Please run this script from the tic_tac directory."
    exit 1
fi

# Clean previous builds
echo -e "${BLUE}Cleaning previous builds...${NC}"
rm -rf build/
rm -rf dist/
rm -f *.spec

echo ""
echo -e "${BLUE}Building Tic Tac Toe app...${NC}"

# Build the app using PyInstaller
pyinstaller \
    --name "Tic Tac Toe" \
    --windowed \
    --onefile \
    --icon=icon.icns 2>/dev/null || \
    pyinstaller \
    --name "Tic Tac Toe" \
    --windowed \
    --onefile \
    launcher.py

# Check if build was successful
if [ -d "dist/Tic Tac Toe.app" ]; then
    echo ""
    echo -e "${GREEN}✓ Build successful!${NC}"
    echo ""
    echo "Your app is ready at:"
    echo -e "${GREEN}dist/Tic Tac Toe.app${NC}"
    echo ""
    echo "To run the app, double-click it or use:"
    echo "open dist/Tic\ Tac\ Toe.app"
    echo ""
else
    echo "Error: Build failed!"
    exit 1
fi
