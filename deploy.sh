#!/bin/bash
# Quick deployment script for PythonAnywhere
# Run this in your local terminal before pushing to PythonAnywhere

echo "🚀 JuteBD Deployment Preparation Script"
echo "========================================"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if in correct directory
if [ ! -f "manage.py" ]; then
    echo -e "${RED}❌ Error: manage.py not found. Run this script from project root.${NC}"
    exit 1
fi

echo -e "${YELLOW}📋 Pre-deployment Checklist${NC}"
echo ""

# 1. Check Python version
echo "1. Checking Python version..."
python --version
echo ""

# 2. Check virtual environment
if [[ -z "$VIRTUAL_ENV" ]]; then
    echo -e "${YELLOW}⚠️  Not in a virtual environment. Please activate: source env/bin/activate${NC}"
else
    echo -e "${GREEN}✓ Virtual environment active${NC}"
fi
echo ""

# 3. Update requirements.txt
echo "2. Updating requirements.txt..."
pip freeze > requirements.txt
echo -e "${GREEN}✓ Requirements updated${NC}"
echo ""

# 4. Run migrations
echo "3. Running migrations..."
python manage.py migrate
echo ""

# 5. Collect static files
echo "4. Collecting static files..."
python manage.py collectstatic --noinput
echo -e "${GREEN}✓ Static files collected${NC}"
echo ""

# 6. Check for common issues
echo "5. Running Django checks..."
python manage.py check
echo ""

# 7. Ask about SECRET_KEY
echo "6. Configuration Check"
echo -e "${YELLOW}ℹ️  Make sure to:${NC}"
echo "   - Generate a new SECRET_KEY"
echo "   - Update ALLOWED_HOSTS with your PythonAnywhere domain"
echo "   - Create .env file with necessary variables"
echo ""

# 8. Git preparation
if [ -d ".git" ]; then
    echo "7. Git Status"
    echo -e "${YELLOW}Uncommitted changes:${NC}"
    git status --short
    echo ""
    echo -e "${YELLOW}Ready to commit? (y/n)${NC}"
    read -r response
    if [ "$response" = "y" ]; then
        git add .
        git commit -m "Prepare for PythonAnywhere deployment"
        git push origin main
        echo -e "${GREEN}✓ Changes pushed to remote${NC}"
    fi
else
    echo "7. Not a git repository"
fi

echo ""
echo "✅ Deployment preparation complete!"
echo ""
echo "Next steps:"
echo "1. Visit https://www.pythonanywhere.com"
echo "2. Follow the PYTHONANYWHERE_SETUP.md guide"
echo "3. Check DEPLOYMENT_CHECKLIST.md for detailed steps"
