# Module 2 Assignment 2 - Flask API

## Description

This project is a basic Flask application that returns JSON responses. It demonstrates Python functions, control flow, lists, dictionaries, and error handling.

## API Endpoints

### GET /hello

Returns a JSON greeting using an optional name.

Example:

http://127.0.0.1:5000/hello?name=DAndre

Expected response:

{"message": "Hello, DAndre!"}

### POST /sum

Accepts a JSON list of numbers and returns their sum.

Example input:

{"numbers": [1, 2, 3]}

Expected response:

{"sum": 6}

## Setup Instructions

1. Open the project folder in VS Code.

2. Create a virtual environment:

   python3 -m venv .venv

3. Activate the virtual environment on macOS:

   source .venv/bin/activate

4. Install dependencies:

   python -m pip install flask pytest

## Run the Application

Run:

python app.py

The application starts locally on port 5000.

## Testing

Run automated tests using:

python -m pytest test_app.py -v

## Test Results

Four automated tests passed:

- GET /hello: Passed

- POST /sum: Passed

- Missing numbers: Passed

- Invalid numbers: Passed

## Error Handling

The application returns HTTP 400 for missing or invalid number inputs.