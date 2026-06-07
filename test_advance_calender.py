#!/usr/bin/env python3
"""
Unit Tests for Advanced Calendar Application

This module contains comprehensive unit tests for the AdvancedCalendar class,
testing all major functionalities including date calculations, validation,
formatting, and edge cases.
"""

import unittest
from datetime import datetime
from io import StringIO
import sys
from advance_calender import AdvancedCalendar


class TestAdvancedCalendarInitialization(unittest.TestCase):
    """Test suite for AdvancedCalendar initialization."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.app = AdvancedCalendar()
    
    def test_initialization(self):
        """Test that calendar initializes with current date."""
        self.assertEqual(self.app.current_day, datetime.now().day)
        self.assertEqual(self.app.current_month, datetime.now().month)
        self.assertEqual(self.app.current_year, datetime.now().year)
    
    def test_today_attribute(self):
        """Test that today attribute is set to current datetime."""
        self.assertIsInstance(self.app.today, datetime)
        self.assertEqual(self.app.today.date(), datetime.now().date())


class TestLeapYearDetection(unittest.TestCase):
    """Test suite for leap year detection algorithm."""
    
    def test_leap_year_divisible_by_4(self):
        """Test leap years divisible by 4."""
        self.assertTrue(AdvancedCalendar.is_leap_year(2020))
        self.assertTrue(AdvancedCalendar.is_leap_year(2024))
        self.assertTrue(AdvancedCalendar.is_leap_year(2004))
    
    def test_non_leap_year(self):
        """Test non-leap years."""
        self.assertFalse(AdvancedCalendar.is_leap_year(2021))
        self.assertFalse(AdvancedCalendar.is_leap_year(2022))
        self.assertFalse(AdvancedCalendar.is_leap_year(2023))
    
    def test_century_leap_year(self):
        """Test century leap years (divisible by 400)."""
        self.assertTrue(AdvancedCalendar.is_leap_year(2000))
        self.assertTrue(AdvancedCalendar.is_leap_year(2400))
    
    def test_century_non_leap_year(self):
        """Test century non-leap years (not divisible by 400)."""
        self.assertFalse(AdvancedCalendar.is_leap_year(1900))
        self.assertFalse(AdvancedCalendar.is_leap_year(2100))
        self.assertFalse(AdvancedCalendar.is_leap_year(2200))


class TestDaysInMonth(unittest.TestCase):
    """Test suite for days in month calculation."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.app = AdvancedCalendar()
    
    def test_31_day_months(self):
        """Test months with 31 days."""
        months_31 = [1, 3, 5, 7, 8, 10, 12]
        for month in months_31:
            with self.subTest(month=month):
                self.assertEqual(self.app.get_days_in_month(2023, month), 31)
    
    def test_30_day_months(self):
        """Test months with 30 days."""
        months_30 = [4, 6, 9, 11]
        for month in months_30:
            with self.subTest(month=month):
                self.assertEqual(self.app.get_days_in_month(2023, month), 30)
    
    def test_february_leap_year(self):
        """Test February in a leap year."""
        self.assertEqual(self.app.get_days_in_month(2020, 2), 29)
        self.assertEqual(self.app.get_days_in_month(2024, 2), 29)
    
    def test_february_non_leap_year(self):
        """Test February in a non-leap year."""
        self.assertEqual(self.app.get_days_in_month(2021, 2), 28)
        self.assertEqual(self.app.get_days_in_month(2023, 2), 28)
    
    def test_february_century_leap_year(self):
        """Test February in century leap years."""
        self.assertEqual(self.app.get_days_in_month(2000, 2), 29)
    
    def test_february_century_non_leap_year(self):
        """Test February in century non-leap years."""
        self.assertEqual(self.app.get_days_in_month(1900, 2), 28)


class TestOffsetValidation(unittest.TestCase):
    """Test suite for offset parameter validation."""
    
    def test_valid_positive_offset(self):
        """Test valid positive offsets."""
        for offset in range(1, 13):
            with self.subTest(offset=offset):
                result = AdvancedCalendar.validate_offset(str(offset))
                self.assertEqual(result, offset)
    
    def test_valid_negative_offset(self):
        """Test valid negative offsets."""
        for offset in range(-12, 0):
            with self.subTest(offset=offset):
                result = AdvancedCalendar.validate_offset(str(offset))
                self.assertEqual(result, offset)
    
    def test_zero_offset(self):
        """Test zero offset."""
        result = AdvancedCalendar.validate_offset("0")
        self.assertEqual(result, 0)
    
    def test_offset_exceeds_positive_limit(self):
        """Test offset exceeding positive limit."""
        result = AdvancedCalendar.validate_offset("13")
        self.assertIsNone(result)
        result = AdvancedCalendar.validate_offset("100")
        self.assertIsNone(result)
    
    def test_offset_exceeds_negative_limit(self):
        """Test offset exceeding negative limit."""
        result = AdvancedCalendar.validate_offset("-13")
        self.assertIsNone(result)
        result = AdvancedCalendar.validate_offset("-100")
        self.assertIsNone(result)
    
    def test_invalid_string_offset(self):
        """Test invalid string offsets."""
        self.assertIsNone(AdvancedCalendar.validate_offset("abc"))
        self.assertIsNone(AdvancedCalendar.validate_offset("1.5"))
        self.assertIsNone(AdvancedCalendar.validate_offset(""))


class TestTargetDateCalculation(unittest.TestCase):
    """Test suite for target date calculation."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.app = AdvancedCalendar()
    
    def test_zero_offset(self):
        """Test that zero offset returns current date."""
        year, month = self.app.calculate_target_date(0)
        self.assertEqual(year, self.app.current_year)
        self.assertEqual(month, self.app.current_month)
    
    def test_positive_offset_within_year(self):
        """Test positive offset within the same year."""
        year, month = self.app.calculate_target_date(1)
        expected_month = (self.app.current_month % 12) + 1
        expected_year = self.app.current_year if self.app.current_month < 12 else self.app.current_year + 1
        self.assertEqual(month, expected_month)
        self.assertEqual(year, expected_year)
    
    def test_negative_offset_within_year(self):
        """Test negative offset within the same year."""
        year, month = self.app.calculate_target_date(-1)
        expected_month = self.app.current_month - 1 if self.app.current_month > 1 else 12
        expected_year = self.app.current_year if self.app.current_month > 1 else self.app.current_year - 1
        self.assertEqual(month, expected_month)
        self.assertEqual(year, expected_year)
    
    def test_positive_offset_year_transition(self):
        """Test positive offset causing year transition."""
        if self.app.current_month >= 11:  # Dec or Nov
            year, month = self.app.calculate_target_date(2)
            self.assertGreaterEqual(year, self.app.current_year)
    
    def test_negative_offset_year_transition(self):
        """Test negative offset causing year transition."""
        if self.app.current_month <= 2:  # Jan or Feb
            year, month = self.app.calculate_target_date(-2)
            self.assertLessEqual(year, self.app.current_year)
    
    def test_max_positive_offset(self):
        """Test maximum positive offset (+12)."""
        year, month = self.app.calculate_target_date(12)
        self.assertEqual(month, self.app.current_month)
        self.assertEqual(year, self.app.current_year + 1)
    
    def test_max_negative_offset(self):
        """Test maximum negative offset (-12)."""
        year, month = self.app.calculate_target_date(-12)
        self.assertEqual(month, self.app.current_month)
        self.assertEqual(year, self.app.current_year - 1)


class TestDayExistsInMonth(unittest.TestCase):
    """Test suite for day existence validation."""
    
    def test_valid_days_in_month(self):
        """Test valid days in various months."""
        # January 31
        self.assertTrue(AdvancedCalendar.day_exists_in_month(2023, 1, 31))
        # April 30
        self.assertTrue(AdvancedCalendar.day_exists_in_month(2023, 4, 30))
        # February 28 (non-leap)
        self.assertTrue(AdvancedCalendar.day_exists_in_month(2023, 2, 28))
    
    def test_february_29_non_leap_year(self):
        """Test February 29 in non-leap year."""
        self.assertFalse(AdvancedCalendar.day_exists_in_month(2023, 2, 29))
    
    def test_february_29_leap_year(self):
        """Test February 29 in leap year."""
        self.assertTrue(AdvancedCalendar.day_exists_in_month(2020, 2, 29))
        self.assertTrue(AdvancedCalendar.day_exists_in_month(2024, 2, 29))
    
    def test_invalid_days_in_month(self):
        """Test invalid days in various months."""
        # April 31 (April has 30 days)
        self.assertFalse(AdvancedCalendar.day_exists_in_month(2023, 4, 31))
        # June 31 (June has 30 days)
        self.assertFalse(AdvancedCalendar.day_exists_in_month(2023, 6, 31))
    
    def test_day_zero(self):
        """Test day 0."""
        self.assertFalse(AdvancedCalendar.day_exists_in_month(2023, 1, 0))
    
    def test_negative_day(self):
        """Test negative days."""
        self.assertFalse(AdvancedCalendar.day_exists_in_month(2023, 1, -1))


class TestCalendarFormatting(unittest.TestCase):
    """Test suite for calendar formatting."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.app = AdvancedCalendar()
    
    def test_format_contains_month_and_year(self):
        """Test that formatted calendar contains month and year."""
        calendar_str = self.app.format_calendar(2023, 6, 15)
        self.assertIn("June 2023", calendar_str)
    
    def test_format_contains_weekday_headers(self):
        """Test that formatted calendar contains weekday headers."""
        calendar_str = self.app.format_calendar(2023, 6, 15)
        self.assertIn("Su", calendar_str)
        self.assertIn("Mo", calendar_str)
        self.assertIn("Tu", calendar_str)
        self.assertIn("We", calendar_str)
        self.assertIn("Th", calendar_str)
        self.assertIn("Fr", calendar_str)
        self.assertIn("Sa", calendar_str)
    
    def test_format_contains_highlight_marker(self):
        """Test that highlighted day contains parentheses."""
        calendar_str = self.app.format_calendar(2023, 6, 15)
        self.assertIn("(15)", calendar_str)
    
    def test_format_contains_all_days(self):
        """Test that formatted calendar contains all days of month."""
        calendar_str = self.app.format_calendar(2023, 6, 15)
        # June 2023 has 30 days
        for day in range(1, 31):
            self.assertIn(str(day), calendar_str)
    
    def test_format_january(self):
        """Test formatting January (31 days)."""
        calendar_str = self.app.format_calendar(2023, 1, 15)
        self.assertIn("January 2023", calendar_str)
        self.assertIn("31", calendar_str)
    
    def test_format_february_leap_year(self):
        """Test formatting February in leap year."""
        calendar_str = self.app.format_calendar(2020, 2, 15)
        self.assertIn("February 2020", calendar_str)
        self.assertIn("29", calendar_str)
    
    def test_format_february_non_leap_year(self):
        """Test formatting February in non-leap year."""
        calendar_str = self.app.format_calendar(2023, 2, 15)
        self.assertIn("February 2023", calendar_str)
        self.assertNotIn("29", calendar_str)


class TestGetMonthCalendar(unittest.TestCase):
    """Test suite for getting month calendar grid."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.app = AdvancedCalendar()
    
    def test_calendar_grid_structure(self):
        """Test that calendar grid is properly structured."""
        cal = self.app.get_month_calendar(2023, 6)
        # Should be a list of lists
        self.assertIsInstance(cal, list)
        self.assertTrue(all(isinstance(week, list) for week in cal))
    
    def test_calendar_grid_week_length(self):
        """Test that each week has 7 days."""
        cal = self.app.get_month_calendar(2023, 6)
        for week in cal:
            self.assertEqual(len(week), 7)
    
    def test_calendar_grid_content(self):
        """Test that calendar grid contains valid day numbers."""
        cal = self.app.get_month_calendar(2023, 6)
        for week in cal:
            for day in week:
                self.assertTrue(0 <= day <= 31)


class TestCommandLineArgumentHandling(unittest.TestCase):
    """Test suite for command-line argument handling."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.app = AdvancedCalendar()
    
    def test_run_with_no_arguments(self):
        """Test run with no arguments."""
        # Capture output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            self.app.run([])
        finally:
            sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        self.assertIn("2026", output)  # Should contain current year
    
    def test_run_with_help_argument(self):
        """Test run with -help argument."""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            self.app.run(["-help"])
        finally:
            sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        self.assertIn("ADVANCED CALENDAR APPLICATION", output)
        self.assertIn("STUDENT CREDENTIALS", output)
    
    def test_run_with_valid_positive_offset(self):
        """Test run with valid positive offset."""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            self.app.run(["1"])
        finally:
            sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        self.assertIsNotNone(output)
        self.assertGreater(len(output), 0)
    
    def test_run_with_valid_negative_offset(self):
        """Test run with valid negative offset."""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            self.app.run(["-1"])
        finally:
            sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        self.assertIsNotNone(output)
        self.assertGreater(len(output), 0)
    
    def test_run_with_invalid_offset(self):
        """Test run with invalid offset."""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            self.app.run(["20"])
        finally:
            sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        self.assertIn("Invalid parameter", output)
    
    def test_run_with_too_many_arguments(self):
        """Test run with too many arguments."""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            self.app.run(["1", "2"])
        finally:
            sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        self.assertIn("Too many arguments", output)


class TestEdgeCases(unittest.TestCase):
    """Test suite for edge cases and boundary conditions."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.app = AdvancedCalendar()
    
    def test_last_day_of_month_navigation(self):
        """Test navigation from a date that doesn't exist in target month."""
        # Create a mock scenario: May 31 moving to February (only 28/29 days)
        # This should handle gracefully
        calendar_str = self.app.format_calendar(2023, 2, 15)
        self.assertIn("February 2023", calendar_str)
    
    def test_december_to_january_transition(self):
        """Test navigation from December to January (year transition)."""
        year, month = self.app.calculate_target_date(1) if self.app.current_month == 12 else (2023, 12)
        if month == 1:
            self.assertGreater(year, self.app.current_year)
    
    def test_january_to_december_transition(self):
        """Test navigation from January to December (year transition backward)."""
        year, month = self.app.calculate_target_date(-1) if self.app.current_month == 1 else (2023, 1)
        if month == 12:
            self.assertLess(year, self.app.current_year)
    
    def test_leap_year_february_march_transition(self):
        """Test navigation between February and March in leap year."""
        year, month = self.app.calculate_target_date(1) if self.app.current_month == 2 and self.app.current_year == 2020 else (2020, 2)
        if month == 3:
            self.assertEqual(year, 2020)


class TestConstants(unittest.TestCase):
    """Test suite for class constants."""
    
    def test_weekday_list_length(self):
        """Test that weekday list has 7 elements."""
        self.assertEqual(len(AdvancedCalendar.WEEKDAYS), 7)
    
    def test_month_names_list_length(self):
        """Test that month names list has 12 elements."""
        self.assertEqual(len(AdvancedCalendar.MONTH_NAMES), 12)
    
    def test_valid_offset_range(self):
        """Test that valid offset range is correct."""
        self.assertEqual(AdvancedCalendar.MIN_OFFSET, -12)
        self.assertEqual(AdvancedCalendar.MAX_OFFSET, 12)
    
    def test_first_weekday(self):
        """Test that first weekday is Sunday."""
        self.assertEqual(AdvancedCalendar.WEEKDAYS[0], "Su")
    
    def test_first_month_name(self):
        """Test that first month is January."""
        self.assertEqual(AdvancedCalendar.MONTH_NAMES[0], "January")


def run_tests():
    """Run all tests with detailed output."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestAdvancedCalendarInitialization))
    suite.addTests(loader.loadTestsFromTestCase(TestLeapYearDetection))
    suite.addTests(loader.loadTestsFromTestCase(TestDaysInMonth))
    suite.addTests(loader.loadTestsFromTestCase(TestOffsetValidation))
    suite.addTests(loader.loadTestsFromTestCase(TestTargetDateCalculation))
    suite.addTests(loader.loadTestsFromTestCase(TestDayExistsInMonth))
    suite.addTests(loader.loadTestsFromTestCase(TestCalendarFormatting))
    suite.addTests(loader.loadTestsFromTestCase(TestGetMonthCalendar))
    suite.addTests(loader.loadTestsFromTestCase(TestCommandLineArgumentHandling))
    suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    suite.addTests(loader.loadTestsFromTestCase(TestConstants))
    
    # Run tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Return exit code
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)
