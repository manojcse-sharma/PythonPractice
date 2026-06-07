#!/usr/bin/env python3
"""
Advanced Calendar Application
This application provides advanced calendar functionalities with support for 
navigating between months and highlighting specific dates.

Features:
- Display current month's calendar with highlighted current date
- Navigate to past/future months using command-line parameters
- Display calendar with proper formatting and highlighting
- Comprehensive help and input validation

Author: Python Learner
Date: 2026-06-07
"""

import sys
import os
import calendar
from datetime import datetime, timedelta
from typing import Tuple, Optional, List

# DEBUG flag - set to False to disable debug output
DEBUG = os.getenv('CALENDAR_DEBUG', 'True').lower() in ['true', '1', 'yes']


def debug_print(message: str) -> None:
    """Print debug message if DEBUG is enabled."""
    if DEBUG:
        print(message)


class AdvancedCalendar:
    """
    A calendar application that displays months with highlighted current date.
    Supports navigation to past and future months.
    """
    
    # Class constants
    MIN_OFFSET = -12
    MAX_OFFSET = 12
    WEEKDAYS = ['Su', 'Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa']
    MONTH_NAMES = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ]
    
    def __init__(self):
        """Initialize the calendar with current date information."""
        self.today = datetime.now()
        self.current_day = self.today.day
        self.current_month = self.today.month
        self.current_year = self.today.year
        debug_print(f"[DEBUG] AdvancedCalendar initialized")
        debug_print(f"[DEBUG] Current date: {self.current_year}-{self.current_month:02d}-{self.current_day:02d}")
    
    @staticmethod
    def print_help() -> None:
        """Display help message with usage instructions and student credentials."""
        help_text = """
╔════════════════════════════════════════════════════════════════════════════════╗
║                         ADVANCED CALENDAR APPLICATION                          ║
╠════════════════════════════════════════════════════════════════════════════════╣
║                              USAGE INSTRUCTIONS                                ║
├────────────────────────────────────────────────────────────────────────────────┤
║                                                                                ║
║  This application should be run with the following command line parameters:    ║
║                                                                                ║
║  1. NO PARAMETER (or 0):                                                      ║
║     python advance_calender.py                                                ║
║     Displays the current month's calendar with today highlighted              ║
║                                                                                ║
║  2. POSITIVE INTEGER (1 to 12):                                               ║
║     python advance_calender.py +5                                             ║
║     Displays calendar 5 months in the future                                  ║
║                                                                                ║
║  3. NEGATIVE INTEGER (-1 to -12):                                             ║
║     python advance_calender.py -3                                             ║
║     Displays calendar 3 months in the past                                    ║
║                                                                                ║
║  4. HELP:                                                                      ║
║     python advance_calender.py -help                                          ║
║     Displays this help message                                                ║
║                                                                                ║
├────────────────────────────────────────────────────────────────────────────────┤
║                              IMPORTANT NOTES                                   ║
├────────────────────────────────────────────────────────────────────────────────┤
║                                                                                ║
║  • Valid range: -12 to +12 (inclusive)                                        ║
║  • The current day of the month is highlighted in all calendars shown         ║
║  • Example: If today is May 12, running with -1 shows April with 12 marked   ║
║  • Date verification can be done using Python's built-in calendar module      ║
║  • For parameters outside the valid range, this help message is displayed     ║
║                                                                                ║                                                        ║
╚════════════════════════════════════════════════════════════════════════════════╝
        """
        print(help_text)
    
    @staticmethod
    def validate_offset(offset: str) -> Optional[int]:
        """
        Validate and parse the offset parameter.
        
        Args:
            offset: String representation of the offset
            
        Returns:
            Validated offset as integer, or None if invalid
        """
        debug_print(f"[DEBUG] validate_offset() called with: '{offset}'")
        try:
            offset_int = int(offset)
            debug_print(f"[DEBUG] Parsed offset as integer: {offset_int}")
            if AdvancedCalendar.MIN_OFFSET <= offset_int <= AdvancedCalendar.MAX_OFFSET:
                debug_print(f"[DEBUG] Offset {offset_int} is within valid range [{AdvancedCalendar.MIN_OFFSET}, {AdvancedCalendar.MAX_OFFSET}]")
                return offset_int
            debug_print(f"[DEBUG] Offset {offset_int} is OUT OF RANGE [{AdvancedCalendar.MIN_OFFSET}, {AdvancedCalendar.MAX_OFFSET}]")
            return None
        except ValueError as e:
            debug_print(f"[DEBUG] ValueError: Could not parse '{offset}' as integer - {e}")
            return None
    
    def calculate_target_date(self, month_offset: int) -> Tuple[int, int]:
        """
        Calculate the target month and year based on offset.
        
        Args:
            month_offset: Number of months to offset (positive or negative)
            
        Returns:
            Tuple of (year, month) for the target date
        """
        debug_print(f"[DEBUG] calculate_target_date() called with offset: {month_offset}")
        # Create a date object for the first day of the current month
        current_first_day = datetime(self.current_year, self.current_month, 1)
        debug_print(f"[DEBUG] Current first day: {current_first_day}")
        
        # Calculate the target month and year
        # This algorithm handles year rollover correctly
        target_month = self.current_month + month_offset
        target_year = self.current_year
        debug_print(f"[DEBUG] Initial calculation: target_month={target_month}, target_year={target_year}")
        
        # Adjust year and month for values outside 1-12 range
        while target_month > 12:
            target_month -= 12
            target_year += 1
            debug_print(f"[DEBUG] Adjusted forward: target_month={target_month}, target_year={target_year}")
        
        while target_month < 1:
            target_month += 12
            target_year -= 1
            debug_print(f"[DEBUG] Adjusted backward: target_month={target_month}, target_year={target_year}")
        
        debug_print(f"[DEBUG] Final target date: {target_year}-{target_month:02d}")
        return target_year, target_month
    
    def get_month_calendar(self, year: int, month: int) -> List[List[int]]:
        """
        Get calendar grid for a specific month.
        
        Args:
            year: Target year
            month: Target month (1-12)
            
        Returns:
            List of weeks, where each week is a list of day numbers (0 for other months)
        """
        # Get the calendar grid for the month
        cal = calendar.monthcalendar(year, month)
        debug_print(f"[DEBUG] get_month_calendar() retrieved grid for {year}-{month:02d}: {len(cal)} weeks")
        return cal
    
    def get_days_in_month(self, year: int, month: int) -> int:
        """
        Calculate number of days in a month.
        
        Args:
            year: Target year
            month: Target month (1-12)
            
        Returns:
            Number of days in the month
        """
        debug_print(f"[DEBUG] get_days_in_month() called: year={year}, month={month}")
        # Algorithm to determine days in month
        if month in [1, 3, 5, 7, 8, 10, 12]:
            days = 31
            debug_print(f"[DEBUG] Month {month} has 31 days (31-day month)")
        elif month in [4, 6, 9, 11]:
            days = 30
            debug_print(f"[DEBUG] Month {month} has 30 days (30-day month)")
        elif month == 2:
            # Check for leap year
            if self.is_leap_year(year):
                days = 29
                debug_print(f"[DEBUG] February {year}: 29 days (leap year)")
            else:
                days = 28
                debug_print(f"[DEBUG] February {year}: 28 days (non-leap year)")
        else:
            days = 0
            debug_print(f"[DEBUG] Invalid month: {month}")
        return days
    
    @staticmethod
    def is_leap_year(year: int) -> bool:
        """
        Determine if a year is a leap year.
        
        Args:
            year: Year to check
            
        Returns:
            True if leap year, False otherwise
        """
        is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
        if is_leap:
            debug_print(f"[DEBUG] Year {year} is a leap year")
        else:
            debug_print(f"[DEBUG] Year {year} is NOT a leap year")
        return is_leap
    
    def format_calendar(self, year: int, month: int, highlight_day: int) -> str:
        """
        Format a calendar for display with highlighted date.
        
        Args:
            year: Target year
            month: Target month (1-12)
            highlight_day: Day to highlight (usually current day)
            
        Returns:
            Formatted calendar string
        """
        debug_print(f"[DEBUG] format_calendar() called: year={year}, month={month}, highlight_day={highlight_day}")
        month_name = self.MONTH_NAMES[month - 1]
        
        # Build the calendar display
        lines = []
        
        # Month and Year header
        header = f"{month_name} {year}"
        lines.append(header.center(28))
        lines.append("")
        
        # Weekday headers
        weekday_header = "  ".join(self.WEEKDAYS)
        lines.append(weekday_header)
        lines.append("-" * 28)
        
        # Get the calendar grid
        cal = self.get_month_calendar(year, month)
        debug_print(f"[DEBUG] Calendar grid retrieved for {month_name} {year}")
        
        # Check if highlight_day exists in this month
        day_exists = self.day_exists_in_month(year, month, highlight_day)
        debug_print(f"[DEBUG] Day {highlight_day} exists in {month_name} {year}: {day_exists}")
        
        # Format each week
        for week_num, week in enumerate(cal):
            week_str = ""
            for day_num in week:
                if day_num == 0:
                    # Days from other months
                    week_str += "   "
                elif day_num == highlight_day and day_exists:
                    # Highlight the current day
                    week_str += f"({day_num:2d})"
                    debug_print(f"[DEBUG] Highlighting day {day_num} in week {week_num}")
                else:
                    # Regular days
                    week_str += f" {day_num:2d} "
                week_str += " "
            
            lines.append(week_str.rstrip())
        
        debug_print(f"[DEBUG] Calendar formatting completed")
        return "\n".join(lines)
    
    @staticmethod
    def day_exists_in_month(year: int, month: int, day: int) -> bool:
        """
        Check if a specific day exists in a month (handles Feb 29/30/31 cases).
        
        Args:
            year: Year
            month: Month (1-12)
            day: Day to check
            
        Returns:
            True if day exists in month
        """
        try:
            datetime(year, month, day)
            debug_print(f"[DEBUG] Day {day} exists in {month}/{year}")
            return True
        except ValueError as e:
            debug_print(f"[DEBUG] Day {day} does NOT exist in {month}/{year} - {e}")
            return False
    
    def run(self, args: Optional[List[str]] = None) -> None:
        """
        Main entry point for the application.
        
        Args:
            args: Command-line arguments
        """
        debug_print(f"[DEBUG] run() called with args: {args}")
        if args is None:
            args = sys.argv[1:]
            debug_print(f"[DEBUG] Using sys.argv[1:]: {args}")
        
        # Parse arguments
        if len(args) == 0:
            # No argument: show current month
            debug_print(f"[DEBUG] No arguments provided - showing current month")
            offset = 0
        elif len(args) == 1:
            debug_print(f"[DEBUG] Single argument provided: '{args[0]}'")
            if args[0].lower() in ['-help', '--help', 'help', '-h']:
                debug_print(f"[DEBUG] Help requested")
                self.print_help()
                return
            
            # Try to parse as integer
            offset = self.validate_offset(args[0])
            
            if offset is None:
                debug_print(f"[DEBUG] Invalid offset - showing help")
                print("Error: Invalid parameter.")
                print()
                self.print_help()
                return
        else:
            debug_print(f"[DEBUG] Too many arguments: {len(args)}")
            print("Error: Too many arguments.")
            print()
            self.print_help()
            return
        
        debug_print(f"[DEBUG] Using offset: {offset}")
        
        # Calculate target month and year
        target_year, target_month = self.calculate_target_date(offset)
        debug_print(f"[DEBUG] Target date calculated: {target_year}-{target_month:02d}")
        
        # Check if day exists in target month
        if not self.day_exists_in_month(target_year, target_month, self.current_day):
            # If current day doesn't exist (e.g., Feb 31), use last day of month
            display_day = self.get_days_in_month(target_year, target_month)
            debug_print(f"[DEBUG] Day {self.current_day} doesn't exist in target month - using last day: {display_day}")
        else:
            display_day = self.current_day
            debug_print(f"[DEBUG] Using day {display_day} for display")
        
        # Display the calendar
        debug_print(f"[DEBUG] Generating calendar display...")
        calendar_output = self.format_calendar(target_year, target_month, display_day)
        print()
        print(calendar_output)
        print()
        
        # Optional: Show verification using built-in calendar module
        if offset == 0:
            debug_print(f"[DEBUG] Showing verification with built-in calendar module")
            print("Verification using Python's calendar module:")
            print(calendar.month(self.current_year, self.current_month))


def main():
    """Main entry point."""
    app = AdvancedCalendar()
    app.run()


if __name__ == "__main__":
    main()
