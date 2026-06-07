# Debug Guide - Advanced Calendar Application

## Overview
Comprehensive debug logging has been added to the Advanced Calendar application to trace execution flow, validate calculations, and monitor method calls. All debug output is prefixed with `[DEBUG]` for easy identification.

## Debug Output Categories

### 1. **Initialization Debug**
```
[DEBUG] AdvancedCalendar initialized
[DEBUG] Current date: 2026-06-07
```
- Tracks when the calendar object is created
- Displays the current date in YYYY-MM-DD format

### 2. **Argument Parsing Debug**
```
[DEBUG] run() called with args: None
[DEBUG] Using sys.argv[1:]: []
[DEBUG] No arguments provided - showing current month
```
- Traces command-line argument handling
- Shows parsing decisions
- Identifies error conditions

### 3. **Offset Validation Debug**
```
[DEBUG] validate_offset() called with: '+1'
[DEBUG] Parsed offset as integer: 1
[DEBUG] Offset 1 is within valid range [-12, 12]
```
- Displays parameter validation process
- Shows range checking results
- Reports parsing errors with details

### 4. **Date Calculation Debug**
```
[DEBUG] calculate_target_date() called with offset: 1
[DEBUG] Initial calculation: target_month=7, target_year=2026
[DEBUG] Final target date: 2026-07
```
- Tracks month/year arithmetic
- Shows year rollover adjustments
- Displays final calculated target date

### 5. **Leap Year Detection Debug**
```
[DEBUG] Year 2020 is a leap year
[DEBUG] Year 2021 is NOT a leap year
```
- Verifies leap year determination algorithm

### 6. **Calendar Formatting Debug**
```
[DEBUG] format_calendar() called: year=2026, month=6, highlight_day=7
[DEBUG] Calendar formatting completed
```
- Tracks formatting process
- Shows which day is being highlighted

## Running with Debug Output

### View All Debug Messages
```bash
python advance_calender.py +1
```

### Disable Debug Output
```bash
set CALENDAR_DEBUG=false
python advance_calender.py +1
```

### Filter Debug Messages Only
```bash
python advance_calender.py 2>&1 | findstr "[DEBUG]"
```
