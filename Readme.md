# Calculator

A simple command-line calculator program that performs basic arithmetic operations.

## Features

- **Addition**: Add two numbers
- **Subtraction**: Subtract one number from another
- **Multiplication**: Multiply two numbers
- **Division**: Divide two numbers

## Requirements

- Python 3.x

## Installation

1. Clone or download this repository
2. Ensure Python is installed on your system
3. No external dependencies required

## Usage

Run the program by executing:

```bash
python calculator.py
```

## How to Use

1. The program will display a menu with the following options:
   - Press `1` for Addition
   - Press `2` for Subtraction
   - Press `3` for Multiplication
   - Press `4` for Division
   - Press `5` to Exit

2. Enter the number corresponding to your desired operation
3. Enter two numbers when prompted
4. The result will be displayed
5. The program will loop and allow you to perform another calculation
6. Press `5` to exit the program gracefully

## Example

```
Press 1 For addition: 
press 2 for subtraction
press 3 for multiplication
press 4 for division
press 5 to exit
enter your number: 1
enter your first number 10
enter your second number 20
Sum of given two number is : 30
```

## Features & Error Handling

- **Graceful Exit**: Press `5` to exit the program safely
- **Input Validation**: Handles invalid integer input with error messages
- **Division by Zero Protection**: Prevents crashes when attempting to divide by zero
- **User-Friendly Messages**: Provides clear feedback for all operations and errors
- **Integer Support**: All calculations use integer inputs

## Potential Enhancements

- Add support for floating-point numbers
- Implement more operations (exponentiation, square root, modulo, etc.)
- Create a graphical user interface (GUI)
- Add calculation history feature
- Support for more than two operands
