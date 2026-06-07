import os
import unittest
import tempfile
from decorator import (
    a_function_that_returns_a_string,
    a_function_that_returns_a_string_with_newline,
    a_function_that_returns_another_string,
    LOG_FILE
)


class TestLogMessageDecorator(unittest.TestCase):
    """Test cases for the log_message decorator."""

    def setUp(self):
        """Set up test fixtures."""
        print(f"\n[DEBUG] Setting up test - clearing log file: {LOG_FILE}")
        # Clear the log file before each test
        if os.path.exists(LOG_FILE):
            os.remove(LOG_FILE)
            print(f"[DEBUG] Log file cleared")

    def tearDown(self):
        """Clean up after tests."""
        print(f"[DEBUG] Tearing down test - cleaning up {LOG_FILE}")
        if os.path.exists(LOG_FILE):
            os.remove(LOG_FILE)
            print(f"[DEBUG] Cleanup complete")

    def test_a_function_that_returns_a_string(self):
        """Test that decorated function returns correct value and logs it."""
        print(f"[DEBUG] Running test_a_function_that_returns_a_string")
        result = a_function_that_returns_a_string()
        self.assertEqual(result, "A string")
        print(f"[DEBUG] Result verified: {result}")
        
        # Verify the log file was created and contains the return value
        self.assertTrue(os.path.exists(LOG_FILE))
        with open(LOG_FILE, 'r') as f:
            content = f.read()
        print(f"[DEBUG] Log file content: {repr(content)}")
        self.assertIn("A string", content)
        print(f"[DEBUG] Test passed")

    def test_a_function_that_returns_a_string_with_newline(self):
        """Test decorated function with string containing newline."""
        print(f"[DEBUG] Running test_a_function_that_returns_a_string_with_newline")
        test_string = "Test message"
        result = a_function_that_returns_a_string_with_newline(test_string)
        self.assertEqual(result, "Test message\n")
        print(f"[DEBUG] Result verified: {repr(result)}")
        
        # Verify the log file contains the logged value
        self.assertTrue(os.path.exists(LOG_FILE))
        with open(LOG_FILE, 'r') as f:
            content = f.read()
        print(f"[DEBUG] Log file content: {repr(content)}")
        self.assertIn(test_string, content)
        print(f"[DEBUG] Test passed")

    def test_a_function_that_returns_another_string(self):
        """Test decorated function with default parameter."""
        print(f"[DEBUG] Running test_a_function_that_returns_another_string")
        result = a_function_that_returns_another_string()
        self.assertEqual(result, "Another string")
        print(f"[DEBUG] Result verified: {result}")
        
        # Verify the log file contains the logged value
        self.assertTrue(os.path.exists(LOG_FILE))
        with open(LOG_FILE, 'r') as f:
            content = f.read()
        print(f"[DEBUG] Log file content: {repr(content)}")
        self.assertIn("Another string", content)
        print(f"[DEBUG] Test passed")

    def test_multiple_function_calls_append_to_log(self):
        """Test that multiple calls append to the log file."""
        print(f"[DEBUG] Running test_multiple_function_calls_append_to_log")
        a_function_that_returns_a_string()
        a_function_that_returns_another_string()
        a_function_that_returns_a_string()
        
        # Verify all three calls are logged
        with open(LOG_FILE, 'r') as f:
            lines = f.readlines()
        
        print(f"[DEBUG] Total lines in log: {len(lines)}")
        print(f"[DEBUG] Log content: {lines}")
        
        self.assertEqual(len(lines), 3)
        self.assertIn("A string", lines[0])
        self.assertIn("Another string", lines[1])
        self.assertIn("A string", lines[2])
        print(f"[DEBUG] Test passed")


if __name__ == '__main__':
    unittest.main()
