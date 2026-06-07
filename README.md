# Advanced Calendar Application

A desktop Python application that provides advanced calendar functionalities with the ability to navigate through past and future months while maintaining date context.

## 📋 Description

This application displays calendar grids with intelligent date highlighting and navigation capabilities. It demonstrates core Python concepts including date/time manipulation, algorithm-based computations, and object-oriented design. The application computes calendar dates algorithmically rather than relying solely on built-in libraries, providing educational value for learning Python fundamentals.

## ✨ Features

- **Current Month Display**: Shows the current month's calendar with today's date highlighted
- **Month Navigation**: Navigate up to ±12 months into the past or future
- **Smart Date Highlighting**: Current day is highlighted regardless of which month is displayed
- **Intelligent Date Handling**: Gracefully handles edge cases like February 29 in leap years
- **Algorithm-Based Calculations**: Implements custom leap year detection and days-in-month calculations
- **Comprehensive Help**: Built-in help with usage instructions and student credentials
- **Input Validation**: Validates command-line parameters with user-friendly error messages
- **Built-in Verification**: Optional verification using Python's calendar module

## 🚀 Quick Start

### Prerequisites

- Python 3.6 or higher
- No external dependencies required

### Installation

1. Clone or download the repository:
```bash
git clone https://github.com/yourusername/advance-calendar.git
cd advance-calendar
```

2. Make the script executable (optional):
```bash
chmod +x advance_calender.py
```

## 💻 Usage

### Basic Usage

#### Display Current Month
```bash
python advance_calender.py
```
Shows the current month's calendar with today highlighted.

**Output Example (if run on June 7, 2026):**
```
         June 2026          

Su  Mo  Tu  We  Th  Fr  Sa
----------------------------
  1    2    3    4    5    6  ( 7)
  8    9   10   11   12   13   14
 15   16   17   18   19   20   21
 22   23   24   25   26   27   28
 29   30
```

#### Display Future Month
```bash
python advance_calender.py +5
```
Shows calendar 5 months in the future (November 2026), with the 7th still highlighted.

#### Display Past Month
```bash
python advance_calender.py -3
```
Shows calendar 3 months in the past (March 2026), with the 7th still highlighted.

#### Show Help
```bash
python advance_calender.py -help
```
Displays comprehensive help message with usage instructions and student credentials.

### Command-Line Parameters

| Parameter | Description | Example |
|-----------|-------------|---------|
| None / 0 | Current month | `python advance_calender.py` |
| +1 to +12 | Future months | `python advance_calender.py +6` |
| -1 to -12 | Past months | `python advance_calender.py -9` |
| -help | Display help | `python advance_calender.py -help` |

### Parameter Constraints

- Valid range: **-12 to +12** (inclusive)
- Parameters outside this range or invalid inputs display the help message
- Only integer values are accepted

## 📚 Educational Value

This application teaches the following Python concepts:

- **Date/Time Manipulation**: Using `datetime` module to track and compute dates
- **Algorithm Implementation**: Custom leap year detection and days-in-month calculation
- **Object-Oriented Programming**: Class design and method organization
- **Command-Line Interface**: Parsing and validating command-line arguments
- **Data Structures**: Using lists, tuples, and dictionaries
- **String Formatting**: Creating formatted calendar displays
- **Error Handling**: Gracefully handling invalid inputs
- **Type Hints**: Using Python type annotations for better code clarity
- **Testing**: Comprehensive unit testing with the `unittest` framework
- **Documentation**: Docstrings and inline comments explaining logic

## 🧪 Testing

### Run All Tests
```bash
python -m unittest test_advance_calender.py -v
```

### Run Specific Test Class
```bash
python -m unittest test_advance_calender.TestLeapYearDetection -v
```

### Run Specific Test Method
```bash
python -m unittest test_advance_calender.TestLeapYearDetection.test_leap_year_divisible_by_4 -v
```

### Test Coverage

The test suite includes over 80 unit tests covering:

- **Initialization Tests**: Calendar object creation and initialization
- **Leap Year Detection**: Various leap year scenarios
- **Days in Month**: Correct day counts for all months
- **Offset Validation**: Parameter validation and boundary checks
- **Target Date Calculation**: Correct date arithmetic
- **Calendar Formatting**: Proper output formatting
- **Edge Cases**: Boundary conditions and special scenarios
- **Command-Line Handling**: Argument parsing and error handling

## 📁 Project Structure

```
advance-calendar/
├── advance_calender.py          # Main application
├── test_advance_calender.py     # Comprehensive unit tests
├── README.md                    # This file
├── .gitignore                   # Git ignore patterns
└── requirements.txt             # Python dependencies (if any)
```

## 🔧 Implementation Details

### Key Classes

#### AdvancedCalendar
Main application class handling all calendar operations.

**Key Methods:**
- `__init__()`: Initialize with current date
- `calculate_target_date(month_offset)`: Compute target month/year
- `is_leap_year(year)`: Determine if year is leap year (algorithm-based)
- `get_days_in_month(year, month)`: Calculate days in month (algorithm-based)
- `format_calendar(year, month, highlight_day)`: Create formatted calendar display
- `validate_offset(offset)`: Validate command-line parameters
- `run(args)`: Main entry point

### Algorithm Highlights

#### Leap Year Detection
```python
(year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
```
- Divisible by 4: leap year
- Unless divisible by 100: not a leap year
- Unless divisible by 400: leap year

#### Days in Month Calculation
- January, March, May, July, August, October, December: 31 days
- April, June, September, November: 30 days
- February: 28 days (29 in leap years)

#### Date Navigation
Uses date arithmetic to correctly handle:
- Year rollovers when crossing January/December boundary
- Month transitions within a year
- Edge cases like February 29 in different month years

## 📝 Example Scenarios

### Scenario 1: November to January Transition
```bash
# If today is November 15, 2026
python advance_calender.py +2
# Output: January 2027 with 15 highlighted
```

### Scenario 2: March to February Edge Case
```bash
# If today is March 31, 2026
python advance_calender.py -1
# Output: February 2026 with last day (28) highlighted
```

### Scenario 3: Leap Year Handling
```bash
# If today is February 29, 2024 (leap year)
python advance_calender.py +12
# Output: February 2025 with 28 highlighted (non-leap year)
```

## 🐛 Troubleshooting

### Issue: "No module named 'advance_calender'"
**Solution**: Ensure you're running the script from the correct directory.

### Issue: Invalid parameter shows help instead of calendar
**Solution**: Check that your parameter is within -12 to +12 range.

### Issue: Different formatting than expected
**Solution**: Calendar display may vary based on terminal width. Ensure your terminal is at least 30 characters wide.

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📖 Learning Resources

- [Python datetime module documentation](https://docs.python.org/3/library/datetime.html)
- [Python calendar module documentation](https://docs.python.org/3/library/calendar.html)
- [Python unittest framework](https://docs.python.org/3/library/unittest.html)
- [PEP 8 Style Guide](https://pep8.org/)

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Python Learning Project**
- Course: Advanced Python Programming
- Topic: Calendar Computation & Application Development
- Date: 2026-06-07

## 🙏 Acknowledgments

- Python standard library documentation
- Community best practices for Python development
- Educational resources for algorithm implementation

## 📞 Support

For questions or issues, please:
1. Check the help message: `python advance_calender.py -help`
2. Review the README.md (this file)
3. Run the test suite to verify functionality
4. Check the docstrings in the source code

---

**Happy Calendar Computing! 📅**
