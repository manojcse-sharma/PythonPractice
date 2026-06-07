# DEBUG Features Quick Reference

## Enable/Disable Debug Output

### Enable Debug (Default)
```bash
python advance_calender.py +1
```

### Disable Debug
```bash
set CALENDAR_DEBUG=false
python advance_calender.py +1
```

Or in PowerShell:
```powershell
$env:CALENDAR_DEBUG='false'
python advance_calender.py
```

## Sample Debug Output

### Current Month
```
[DEBUG] AdvancedCalendar initialized
[DEBUG] Current date: 2026-06-07
[DEBUG] run() called with args: None
[DEBUG] No arguments provided - showing current month
[DEBUG] calculate_target_date() called with offset: 0
[DEBUG] Final target date: 2026-06
```

### Future Month Navigation
```
[DEBUG] validate_offset() called with: '+5'
[DEBUG] Offset 5 is within valid range [-12, 12]
[DEBUG] Final target date: 2026-11
```

### Year Transition
```
[DEBUG] calculate_target_date() called with offset: -8
[DEBUG] Adjusted backward: target_month=10, target_year=2025
```

## Running Tests

### With Debug Output
```bash
python -m unittest test_advance_calender.py
```

### Without Debug
```bash
set CALENDAR_DEBUG=false
python -m unittest test_advance_calender.py
```

## Filtering Debug Output

### Show Only Debug (PowerShell)
```powershell
python advance_calender.py 2>&1 | findstr "[DEBUG]"
```

### Show Only Debug (Linux/macOS)
```bash
python advance_calender.py 2>&1 | grep "[DEBUG]"
```

## Debug Configuration

The debug feature uses environment variable:
- `CALENDAR_DEBUG` - Set to 'false' to disable, 'true' to enable
- Default: 'true' (debug enabled)

## Methods with Debug Output

- `__init__()` - Initialization tracking
- `run()` - Main flow execution
- `validate_offset()` - Parameter validation
- `calculate_target_date()` - Date calculations
- `get_month_calendar()` - Calendar grid retrieval
- `get_days_in_month()` - Days calculation
- `is_leap_year()` - Leap year detection
- `day_exists_in_month()` - Day validation
- `format_calendar()` - Calendar formatting
