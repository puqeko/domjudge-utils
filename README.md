# DOMjudge Utilities (dju)

Command-line utilities for managing DOMjudge competitions via the API.

## Installation

```bash
cd dj-utils
pip install -e .
```

This installs the `dju` command globally and makes it available from anywhere.

## Setup

The first time you run `dju`, it will automatically prompt you for your credentials:

```bash
dju backup teams
```

You'll be prompted to enter:
- DOMjudge Username
- DOMjudge Password
- Base URL (default: https://domserver.csse.canterbury.ac.nz/api/v4)

Your credentials are automatically saved to `~/.config/dju/config` with secure permissions (readable only by you).

### Configuration Management

```bash
# Show current configuration
dju config show

# Reset configuration (prompts for new values)
dju config reset
```

### Local Project Configuration

You can override the global config by creating a local `.env` file in your project directory:

```bash
cp .env.example .env
```

Then edit `.env`:

```
USERNAME=your_project_username
PASSWORD=your_project_password
BASE_URL=https://your-domjudge-instance.com/api/v4
```

**Note:** Local `.env` files take precedence over the global configuration.

## Usage

### General Syntax

```bash
dju <command> <subcommand> [options]
```

### Available Commands

#### Backup Commands

```bash
# Backup teams and users to JSON files
dju backup teams
```

This creates `teams.json` and `users.json` in the current directory.

#### Download Submissions

```bash
# Download submissions for contest 20 (default)
dju download submissions

# Download for specific contest
dju download submissions --contest 25

# Download to specific directory
dju download submissions --contest 25 --output ./contest25/

# Short options
dju download submissions -c 25 -o ./contest25/
```

Downloads are parallelized with 10 worker threads for faster processing.

#### Manage Affiliations

```bash
# Add affiliations from schools.txt
dju affiliations add

# Remove affiliations (interactive)
dju affiliations remove
```

The `add` command reads from a `schools.txt` file in the current directory.

#### Manage Teams

```bash
# Remove teams (interactive)
dju teams remove
```

#### Manage Users

```bash
# Remove users (interactive)
dju users remove
```

### Getting Help

```bash
# General help
dju --help
dju -h

# Command-specific help
dju backup --help
dju download --help
dju affiliations --help
dju teams --help
dju users --help

# Subcommand help
dju download submissions --help
```

### Version Information

```bash
dju --version
dju -v
```

## File Structure

```
dj-utils/
├── .env.example          # Template for credentials
├── .env                  # Your actual credentials (not committed)
├── .gitignore           # Excludes sensitive files
├── README.md            # This file
├── setup.py             # Package installation
├── dju.py               # Main CLI entry point
├── _remove_teams.py     # Backup teams/users functionality
├── add_affiliations.py  # Add affiliations functionality
├── dangoursly_remove_affiliations.py  # Remove affiliations
├── dangoursly_remove_teams.py         # Remove teams
├── dangoursly_remove_users.py         # Remove users
├── download_submissions.py            # Download submissions
└── schools.txt          # Input file for affiliations (create as needed)
```

## Examples

### Complete Workflow Example

```bash
# First run - you'll be prompted for credentials
dju backup teams

# Add new schools
echo -e "University of Auckland\nUniversity of Canterbury\nVictoria University of Wellington" > schools.txt
dju affiliations add

# Download contest submissions
dju download submissions --contest 20 --output ./submissions/

# Clean up if needed
dju teams remove
dju users remove
```

### Contest Management

```bash
# Download multiple contests
dju download submissions -c 20 -o ./contest-20/
dju download submissions -c 21 -o ./contest-21/
dju download submissions -c 22 -o ./contest-22/

# Backup before making changes
dju backup teams
```

## Security Notes

- Global config is stored in `~/.config/dju/config` with file permissions set to `600` (readable only by you)
- Local `.env` files are excluded from git via `.gitignore`
- Use `.env.example` as a template for project-specific configurations
- All API communication uses HTTPS
- Passwords are never displayed in plain text (use `dju config show` to verify)

## API Configuration

The scripts are configured for:
- **Base URL**: https://domserver.csse.canterbury.ac.nz
- **API Version**: v4

To use with a different DOMjudge instance, you'll need to modify the `BASE_URL` in the respective Python files.

## Dependencies

- Python 3.7+
- requests >= 2.25.0
- beautifulsoup4 >= 4.9.0

## Contributing

When adding new functionality:

1. Create a new Python file with a `main()` function
2. Add the import and routing logic to `dju.py`
3. Add the new subcommand to the argument parser
4. Update this README with usage examples

## Troubleshooting

### First Time Setup

On first run, `dju` will automatically prompt you for credentials. If you need to change them later:

```bash
dju config reset
```

### Authentication Issues

- Run `dju config show` to verify your configuration
- Reset credentials with `dju config reset`
- Verify the BASE_URL matches your DOMjudge instance
- For project-specific configs, create a local `.env` file

### Permission Errors

- Ensure you have write permissions in the current directory
- Check that output directories can be created

### Network Issues

- Verify you can access the DOMjudge server from your network
- Check if you need to configure proxy settings