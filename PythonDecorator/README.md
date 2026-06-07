# Python Decorator - Log Message

A Python decorator implementation that logs function return values to a file.

## Overview

The `log_message` decorator captures the return value of any decorated function and writes it to a log file (`/tmp/decorator_logs.txt`) on a new line. This is useful for tracking function outputs and debugging.

## Features

- **Simple to use**: Just add `@log_message` decorator to any function
- **Non-intrusive**: Functions return their values normally
- **Append mode**: Logs are appended to the file, preserving previous entries
- **Metadata preservation**: Uses `functools.wraps` to maintain function metadata

## Usage

```python
from decorator import log_message

@log_message
def my_function():
    return "Hello, World!"

# Call the function
my_function()  # Returns "Hello, World!" and logs it to /tmp/decorator_logs.txt
```

## Decorated Functions

### 1. `a_function_that_returns_a_string()`
Returns a simple string: `"A string"`

### 2. `a_function_that_returns_a_string_with_newline(s)`
Returns a formatted string with a newline character.
- **Parameter**: `s` - String to format
- **Returns**: Formatted string with newline

### 3. `a_function_that_returns_another_string(string="")`
Returns a fixed string with an optional parameter.
- **Parameter**: `string` - Optional parameter (not used in return value)
- **Returns**: `"Another string"`

## Log File

All decorated function returns are written to: `/tmp/decorator_logs.txt`

Each return value is written on a new line.

## Execution Steps

### Prerequisites
- Python 3.6 or higher installed
- PowerShell or command line terminal

### Step 1: Navigate to Project Directory
```bash
cd d:\python_practice\1\PythonDecorator
```

### Step 2: Run the Demo
Execute the decorator demo to see all decorated functions in action:

```bash
python decorator.py
```

**Expected Output:**
- Debug messages showing function calls and return values
- Log file path location
- All three decorated functions executing
- Log file contents displayed

### Step 3: Run the Unit Tests
Execute all test cases with verbose output:

```bash
python -m unittest test_decorator.py -v
```

**Expected Output:**
- 4 tests passing with "ok" status
- Debug information for each test
- Summary: `Ran 4 tests in X.XXXs OK`

### Step 4: Verify Log File
Check the generated log file (created during execution):

```bash
# Windows
type "%TEMP%\decorator_logs.txt"

# Linux/macOS
cat /tmp/decorator_logs.txt
```

## Testing

Run the test suite:

```bash
python -m unittest test_decorator.py
```

### Test Coverage

- `test_a_function_that_returns_a_string`: Verifies basic string return and logging
- `test_a_function_that_returns_a_string_with_newline`: Tests function with newline in return value
- `test_a_function_that_returns_another_string`: Tests function with optional parameter
- `test_multiple_function_calls_append_to_log`: Verifies multiple calls append correctly to the log file

## Implementation Details

The decorator uses:
- **`functools.wraps`**: Preserves original function metadata (name, docstring, etc.)
- **File append mode**: Opens the log file in append mode to accumulate logs
- **Exception handling**: Compatible with functions that accept any arguments (`*args`, `**kwargs`)

## Example Output

When running the decorated functions:

```
# /tmp/decorator_logs.txt content:
A string
Another string
Test message
```

## Requirements

- Python 3.6+
- No external dependencies

## File Structure

```
decorator.py          - Decorator implementation and decorated functions
test_decorator.py     - Unit tests
README.md            - Documentation
.gitignore           - Git ignore patterns
```
