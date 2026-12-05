# GitHub Profile Finder

## Project Overview

GitHub Profile Finder is a Python command-line application that retrieves GitHub profile information using the GitHub API. The user enters a GitHub username, and the program displays the user's name, username, profile URL, number of followers, and public repositories.

## Features

- Validates GitHub usernames before making API requests.
- Retrieves profile information using the GitHub API.
- Handles different errors, such as nonexistent users, connection problems, and timeouts.
- Displays the retrieved profile information in a clear summary.

## Requirements

- Python 3.x
- Requests library

## Installation

1. Make sure Python 3.x is installed.
2. Install the required library:

```bash
python -m pip install -r requirements.txt
```

## How to Run

1. Open the project folder in your terminal.
2. Run:

```bash
python main.py
```

3. Enter a GitHub username when prompted.

## Example Output

Using `octocat` as an example:

```text
GitHub profile
--------------------------------
Username : octocat
Name: The Octocat
Public Repositories : 8
Followers: 25531
Profile URL: https://github.com/octocat
```

*Note: Profile statistics may change over time.*

## Error Handling

The application handles several types of errors:

- **404 – Not Found:** The requested GitHub user does not exist.
- **403 – Forbidden:** Access is forbidden or the API rate limit has been exceeded.
- **500 – Internal Server Error:** An unexpected server-side error occurred.
- **Timeout:** The server takes too long to respond.
- **Connection Error:** A connection to the server cannot be established.
- **Invalid JSON:** The server returns a response that cannot be decoded as JSON.

## Author
Abdullah Amer
