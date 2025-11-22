# DOMjudge Utilities (dju)

Command-line utilities for managing DOMjudge competitions via the API.

## Installation

```bash
cd domjudge-utils
pip install -e .
```

This installs the `dju` command globally and makes it available from anywhere while domjudge-utils is under development.

## Setup

The first time you run `dju`, it will automatically prompt you for your credentials:

Your credentials are automatically saved to `~/.config/dju/config`.

You can override the global config by creating a local `.env` file in your project directory:

```
USERNAME=your_project_username
PASSWORD=your_project_password
BASE_URL=https://your-domjudge-instance.com/api/v4
```

**Note:** Local `.env` files take precedence over the global configuration.

## Usage

Download all submissions for contest with id `1`.

```
dju download --cid 1 submissions
```

```
dju download teams
dju download users
dju download affiliations
```
