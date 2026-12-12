# Personal Book Manager

A simple Python application for managing personal books.

## Features

- Add multiple books.
- Display all saved books.
- Save books in a JSON file.
- Load saved books when the program starts.
- Set priority levels for books (High, Medium, Low).
- Admin Mode for managing the application.

## Requirements

- Python 3.10 or higher
- python-dotenv

## Installation

1. Clone the repository:

   git clone YOUR_REPOSITORY_URL

2. Enter the project directory:

   cd personal_book_manager

3. Install required packages:

   python -m pip install -r requirements.txt

4. Create a .env file from .env.example.

5. Set your admin password inside .env:

   BOOK_MANAGER_ADMIN_PASSWORD=your_password

## Usage

Run the application:

    python main.py

Follow the instructions displayed in the terminal to manage your books.

## Data Storage

Books are stored in a JSON file named books.json.

The application loads saved books when it starts.

## Security

- Admin password is stored in the .env file.
- The .env file should not be uploaded to GitHub.
- Never share your admin password.

## Latest Update

This project now supports managing books with different priority levels.