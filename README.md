# Lyka Workout Tracker

This project implements a Python application for Lyka, a sporting shoe company, to track user workouts. It provides functionalities for user profile management, daily workout tracking, weekly summaries, monthly aggregations, and overall achievement analysis.

## Features

- **User Profile Management**: Stores and calculates BMI for user profiles (name, age, sex, weight, height, unit system).
- **Daily Workout Tracking**: Records steps, time, distance, speed, and calories burnt for each daily workout.
- **Weekly Summaries**: Generates weekly summaries including average speed, total distance, fastest/slowest metrics, and a "7/7 award" for full workout weeks.
- **Monthly Aggregations**: Consolidates weekly data into monthly summaries, including monthly awards based on "7/7 award" weeks.
- **Overall Achievements**: Identifies the overall "Fastest Week" and "Slowest Month" based on average speed.
- **Calorie Calculation**: Simple calorie calculation (0.75 kcal/kg/km) integrated into daily, weekly, and monthly summaries.

## Classes

### `UserProfile`

Manages user data and calculates BMI.

- `__init__(self, name, age, sex, weight, height, unit_system='metric')`: Initializes a new user profile.
- `get_bmi(self)`: Calculates the user's Body Mass Index.
- `get_bmi_category(self)`: Returns the BMI category (e.g., "Normal weight").
- `display_profile(self)`: Prints the user's profile information, including BMI.

### `WorkoutWeekProcessor`

Processes daily workout data and generates weekly summaries.

- `__init__(self, user_profile)`: Initializes the processor with a `UserProfile` object.
- `_parse_time_to_seconds(self, time_str)`: Converts a time string (HH:MM:SS or MM:SS) to seconds.
- `_calculate_distance_km(self, steps)`: Calculates distance in kilometers from steps.
- `_calculate_speed_kmph(self, distance_km, duration_seconds)`: Calculates speed in km/hr.
- `_calculate_calories_burnt(self, distance_km, weight_kg)`: Calculates calories burnt.
- `process_daily_workout(self, day, steps, time_str)`: Processes a single day's workout data.
- `get_weekly_summary(self, weekly_workouts_data)`: Generates a dictionary containing the weekly summary.
- `display_weekly_summary(self, weekly_workouts_data, week_number=1)`: Prints the weekly summary.

### `OverallWorkoutTracker`

Aggregates weekly data into monthly summaries and tracks overall achievements.

- `__init__(self, user_profile)`: Initializes the tracker with a `UserProfile` object.
- `add_week_data(self, raw_weekly_data, week_label=None)`: Adds a week's raw workout data to the tracker.
- `get_monthly_summary(self, month_number, num_weeks_in_month=4)`: Generates a dictionary containing the monthly summary.
- `display_monthly_summary(self, month_number, num_weeks_in_month=4)`: Prints the monthly summary.
- `get_overall_fastest_week(self)`: Returns the fastest week based on average speed.
- `get_overall_slowest_month(self)`: Returns the slowest month based on average speed.
- `display_overall_achievements(self)`: Prints overall achievements.

## Usage

The code provided includes example usage demonstrating how to:

1.  **Create User Profiles**: Instantiate `UserProfile` objects for metric and FPS systems.
2.  **Process Daily and Weekly Workouts**: Use `WorkoutWeekProcessor` to process daily data and get weekly summaries, including examples with full and incomplete weeks.
3.  **Track Monthly and Overall Workouts**: Use `OverallWorkoutTracker` to add multiple weeks of data, generate monthly summaries, and display overall achievements.

To run the example, execute the Python code cells in sequence.

## File Structure

- `healthtracker.py`: Contains the complete Python code for all classes and example usage.