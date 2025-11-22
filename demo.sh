#!/bin/bash
# DOMjudge Utils (dju) CLI Demo Script
# This script demonstrates all the features of the dju command-line interface

echo "🎯 DOMjudge Utils (dju) CLI Demo"
echo "================================="
echo ""

# Check if dju is installed
if ! command -v dju &> /dev/null; then
    echo "❌ dju command not found. Please install first:"
    echo "   pip install -e ."
    echo ""
    exit 1
fi

echo "✅ dju is installed and available"
echo ""

# Show version
echo "📋 Version Information:"
echo "----------------------"
dju --version
echo ""

# Show main help
echo "📖 Main Help:"
echo "-------------"
dju --help
echo ""

# Show subcommand help examples
echo "📖 Subcommand Help Examples:"
echo "----------------------------"
echo ""

echo "▶️ Backup commands:"
dju backup --help
echo ""

echo "▶️ Download commands:"
dju download --help
echo ""

echo "▶️ Download submissions options:"
dju download submissions --help
echo ""

echo "▶️ Affiliations commands:"
dju affiliations --help
echo ""

echo "▶️ Teams commands:"
dju teams --help
echo ""

echo "▶️ Users commands:"
dju users --help
echo ""

# Configuration check
echo "🔧 Configuration Check:"
echo "-----------------------"
if [ -f ".env" ]; then
    echo "✅ .env file found"
    echo "📝 Contents (credentials hidden):"
    sed 's/=.*/=***/' .env
else
    echo "⚠️  No .env file found"
    echo "📝 Create one from template:"
    echo "   cp .env.example .env"
    echo "   # Edit .env with your credentials"
fi
echo ""

if [ -f ".env.example" ]; then
    echo "✅ .env.example template found"
    echo "📝 Template contents:"
    cat .env.example
else
    echo "⚠️  No .env.example template found"
fi
echo ""

# File structure
echo "📁 Project Structure:"
echo "--------------------"
echo "Key files in this directory:"
ls -la | grep -E "\.(py|md|txt|json)$|\.env|\.git"
echo ""

# Example commands (without execution to avoid errors)
echo "🚀 Example Usage Commands:"
echo "-------------------------"
echo ""

echo "1️⃣ Backup teams and users:"
echo "   dju backup teams"
echo ""

echo "2️⃣ Download submissions for default contest (20):"
echo "   dju download submissions"
echo ""

echo "3️⃣ Download submissions for specific contest:"
echo "   dju download submissions --contest 25"
echo "   dju download submissions -c 25"
echo ""

echo "4️⃣ Download to custom directory:"
echo "   dju download submissions --contest 25 --output ./my-contest/"
echo "   dju download submissions -c 25 -o ./my-contest/"
echo ""

echo "5️⃣ Add school affiliations (requires schools.txt):"
echo "   dju affiliations add"
echo ""

echo "6️⃣ Remove affiliations (interactive):"
echo "   dju affiliations remove"
echo ""

echo "7️⃣ Remove teams (interactive):"
echo "   dju teams remove"
echo ""

echo "8️⃣ Remove users (interactive):"
echo "   dju users remove"
echo ""

# Setup workflow
echo "⚡ Quick Setup Workflow:"
echo "----------------------"
echo ""
echo "# 1. Copy and configure credentials"
echo "cp .env.example .env"
echo "# Edit .env with your actual username and password"
echo ""
echo "# 2. Backup current state before making changes"
echo "dju backup teams"
echo ""
echo "# 3. Download contest submissions"
echo "dju download submissions --contest 20 --output ./contest-20/"
echo ""
echo "# 4. Add new school affiliations"
echo "echo 'University of Auckland' > schools.txt"
echo "echo 'University of Canterbury' >> schools.txt"
echo "dju affiliations add"
echo ""
echo "# 5. Clean up if needed"
echo "dju teams remove"
echo "dju users remove"
echo ""

# Security reminders
echo "🔒 Security Reminders:"
echo "---------------------"
echo "• Never commit .env file to version control"
echo "• Keep your DOMjudge credentials secure"
echo "• Use HTTPS for all API communication (built-in)"
echo "• Backup important data before bulk operations"
echo ""

# Troubleshooting
echo "🔧 Troubleshooting Tips:"
echo "-----------------------"
echo "• Import errors: Make sure you're in the dj-utils directory or installed via 'pip install -e .'"
echo "• Authentication issues: Check your .env file and credentials"
echo "• Permission errors: Ensure write access to current directory"
echo "• Network issues: Verify access to DOMjudge server"
echo ""

echo "🎉 Demo completed! Try running the commands above."
echo "📚 See README.md for detailed documentation."
echo ""
