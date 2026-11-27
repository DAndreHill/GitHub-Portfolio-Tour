# Python Fundamentals
## Module 2 - Assignment 1

This repository contains four Python programs that demonstrate basic programming concepts, including calculations, loops, string manipulation, input validation, and exception handling.

## Programs Included

### 1. Circle Area Calculator
**File:** `circle_area.py`

Calculates the area of a circle using a radius entered by the user.

**Formula:** Area = pi * radius ** 2

The program uses `strip()`, `upper()`, and `len()` for string manipulation. It also uses `try/except` to handle invalid input and allows users to retry.

### 2. Temperature Converter
**File:** `temperature_converter.py`

Converts Celsius temperatures to Fahrenheit.

**Formula:** Fahrenheit = (Celsius * 9/5) + 32

### 3. Simple Interest Calculator
**File:** `simple_interest.py`

Calculates simple interest using the principal, interest rate, and time.

**Formula:** Interest = (Principal * Rate * Time) / 100

### 4. First Ten U.S. Presidents
**File:** `presidents.py`

Displays the first ten U.S. presidents using `for` and `while` loops and conditional statements.

## How to Run

1. Open the project in VS Code.
2. Open the Terminal.
3. Run the desired Python file.

Example:

```bash
python3 circle_area.py
```

## Testing Results

| Program / Test | Result | Status |
|---|---|---|
| Circle: Radius 5 | Area = 78.54 | Passed |
| Circle: Radius 0 | Area = 0.00 | Passed |
| Circle: Radius 3.5 | Area = 38.48 | Passed |
| Circle: Negative radius | Error displayed | Passed |
| Circle: Empty input | Error displayed | Passed |
| Circle: Letters (abc) | Error displayed | Passed |
| Circle: nan and inf | Rejected | Passed |
| Circle: Retry after errors | Area = 314.16 | Passed |
| Temperature: 25°C | 77°F | Previously documented |
| Simple Interest | $250.00 | Previously documented |
| Presidents | Both loops displayed results | Previously documented |

## Example Terminal Output

```text
Welcome to the Circle Area Calculator!
Enter the radius: -5
Error: Radius cannot be negative.
Enter the radius: abc
Invalid input. Please enter a number.
Enter the radius: 5
Radius: 5
Characters entered: 1
Area of the circle: 78.54
```

## Edge Cases and Error Handling

The Circle Area Calculator rejects empty input, negative numbers, letters, and non-finite values such as `nan` and `inf`. Users can retry without restarting the program.

A radius of zero is accepted. Results are displayed to two decimal places.

## Conclusion

These programs demonstrate Python fundamentals through calculations, loops, string operations, and input validation.