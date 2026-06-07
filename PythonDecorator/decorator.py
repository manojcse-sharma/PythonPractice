import functools
import os
import tempfile

# Cross-platform log file path
LOG_FILE = os.path.join(tempfile.gettempdir(), 'decorator_logs.txt')
print(f"[DEBUG] Log file path: {LOG_FILE}")


def log_message(func):
    """Decorator that logs the return value of a function to a file."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[DEBUG] Calling function: {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[DEBUG] Function {func.__name__} returned: {repr(result)}")
        print(f"[DEBUG] Writing to log file: {LOG_FILE}")
        with open(LOG_FILE, 'a') as f:
            f.write(result + '\n')
        print(f"[DEBUG] Successfully logged to file")
        return result
    return wrapper


@log_message
def a_function_that_returns_a_string():
    return "A string"


@log_message
def a_function_that_returns_a_string_with_newline(s):
    return "{}\n".format(s)


@log_message
def a_function_that_returns_another_string(string=""):
    return "Another string"


if __name__ == '__main__':
    print("\n=== Python Decorator Demo ===")
    print(f"Log file location: {LOG_FILE}\n")
    
    # Clear the log file at start
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)
        print(f"[DEBUG] Cleared existing log file\n")
    
    # Call the decorated functions
    print("Calling a_function_that_returns_a_string():")
    a_function_that_returns_a_string()
    
    print("\nCalling a_function_that_returns_a_string_with_newline('Test'):")
    a_function_that_returns_a_string_with_newline('Test')
    
    print("\nCalling a_function_that_returns_another_string():")
    a_function_that_returns_another_string()
    
    # Display log file contents
    print("\n=== Log File Contents ===")
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'r') as f:
            print(f.read())
    else:
        print("Log file not found!")
    
    print("=== Demo Complete ===")
