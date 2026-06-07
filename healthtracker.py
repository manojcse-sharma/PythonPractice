
import math

class UserProfile:
    def __init__(self, name, age, sex, weight, height, unit_system='metric'):
        print(f"[DEBUG] Initializing UserProfile for {name}")
        self.name = name
        self.age = age
        self.sex = sex
        self.weight = weight  # kg or lbs
        self.height = height  # cm or inches
        self.unit_system = unit_system.lower()

        if self.unit_system not in ['metric', 'fps']:
            raise ValueError("Unit system must be 'metric' or 'fps'.")
        print(f"[DEBUG] UserProfile initialized: {self.name}, Unit System: {self.unit_system}")

    def get_bmi(self):
        print(f"[DEBUG] Calculating BMI for {self.name}")
        if self.unit_system == 'metric':
            height_m = self.height / 100  # convert cm to meters
            bmi = self.weight / (height_m ** 2)
            print(f"[DEBUG] Metric BMI calculation: Weight={self.weight} kg, Height={self.height} cm ({height_m} m)")
        elif self.unit_system == 'fps':
            bmi = (self.weight / (self.height ** 2)) * 703
            print(f"[DEBUG] FPS BMI calculation: Weight={self.weight} lbs, Height={self.height} inches")
        else:
            return None
        print(f"[DEBUG] Calculated BMI: {round(bmi, 1)}")
        return round(bmi, 1)

    def get_bmi_category(self):
        bmi = self.get_bmi()
        if bmi is None: return "Invalid BMI"

        if bmi < 18.5:
            return "Underweight. Try to put on some weight!"
        elif 18.5 <= bmi < 24.9:
            return "Normal weight. Keep up the good work!"
        elif 24.9 <= bmi < 29.9:
            return "Overweight. Consider increasing your activity!"
        else:
            return "Obese. It's recommended to consult a healthcare professional."

    def display_profile(self):
        print(f"[DEBUG] Displaying profile for {self.name}")
        print(f"Hi {self.name}")
        print(f"Your BMI is: {self.get_bmi()}. {self.get_bmi_category()}")


class WorkoutWeekProcessor:
    def __init__(self, user_profile):
        print(f"[DEBUG] Initializing WorkoutWeekProcessor for {user_profile.name}")
        self.user_profile = user_profile
        self.step_length_m = 0.762
        print(f"[DEBUG] WorkoutWeekProcessor initialized: Step Length={self.step_length_m}m")

    def _parse_time_to_seconds(self, time_str):
        print(f"[DEBUG] Parsing time: {time_str}")
        parts = [int(p) for p in time_str.split(':')]
        duration_seconds = 0
        if len(parts) == 3:
            hours, minutes, seconds = parts
            duration_seconds = hours * 3600 + minutes * 60 + parts[2]
        elif len(parts) == 2:
            minutes, seconds = parts
            duration_seconds = minutes * 60 + seconds
        else:
            raise ValueError("Invalid time format. Expected HH:MM:SS or MM:SS.")
        print(f"[DEBUG] Parsed duration: {duration_seconds} seconds")
        return duration_seconds

    def _calculate_distance_km(self, steps):
        distance_km = (steps * self.step_length_m) / 1000
        print(f"[DEBUG] Steps: {steps}, Calculated Distance: {round(distance_km, 2)} km")
        return distance_km

    def _calculate_speed_kmph(self, distance_km, duration_seconds):
        if duration_seconds == 0:
            print(f"[DEBUG] Duration is 0, speed set to 0.0 Km/hr")
            return 0.0
        hours = duration_seconds / 3600
        speed_kmph = distance_km / hours
        print(f"[DEBUG] Distance: {distance_km} km, Duration: {duration_seconds} seconds, Calculated Speed: {round(speed_kmph, 2)} Km/hr")
        return speed_kmph

    def _calculate_calories_burnt(self, distance_km, weight_kg):
        calories_burnt = 0.75 * weight_kg * distance_km
        print(f"[DEBUG] Distance: {distance_km} km, Weight: {weight_kg} kg, Calculated Calories: {round(calories_burnt, 2)} kcal")
        return calories_burnt

    def process_daily_workout(self, day, steps, time_str):
        print(f"[DEBUG] Processing daily workout for Day {day}, Steps: {steps}, Time: {time_str}")
        if steps < 0: raise ValueError("Steps cannot be negative.")

        duration_seconds = self._parse_time_to_seconds(time_str)
        distance_km = self._calculate_distance_km(steps)
        speed_kmph = self._calculate_speed_kmph(distance_km, duration_seconds)

        weight_for_calories = self.user_profile.weight
        if self.user_profile.unit_system == 'fps':
            weight_for_calories = self.user_profile.weight * 0.453592

        calories_burnt = self._calculate_calories_burnt(distance_km, weight_for_calories)

        workout_data = {
            'day': day,
            'steps': steps,
            'time_str': time_str,
            'distance_km': round(distance_km, 2),
            'duration_seconds': duration_seconds,
            'speed_kmph': round(speed_kmph, 2),
            'calories_burnt': round(calories_burnt, 2)
        }
        print(f"[DEBUG] Daily workout processed: {workout_data}")
        return workout_data

    def get_weekly_summary(self, weekly_workouts_data):
        print(f"[DEBUG] Generating weekly summary for {self.user_profile.name}")
        active_workouts = [w for w in weekly_workouts_data if w['steps'] > 0 and w['duration_seconds'] > 0]
        print(f"[DEBUG] Active workouts in week: {len(active_workouts)}")

        total_distance = sum(w['distance_km'] for w in active_workouts)
        total_duration_seconds = sum(w['duration_seconds'] for w in active_workouts)
        total_calories_burnt = sum(w['calories_burnt'] for w in active_workouts)

        weekly_average_speed = (total_distance / (total_duration_seconds / 3600)) if total_duration_seconds > 0 else 0.0

        distances = [w['distance_km'] for w in active_workouts]
        speeds = [w['speed_kmph'] for w in active_workouts]

        fastest_speed = max(speeds) if speeds else 0.0
        slowest_speed = min(speeds) if speeds else 0.0
        longest_distance = max(distances) if distances else 0.0
        shortest_distance = min(distances) if distances else 0.0

        days_with_workouts = len(active_workouts)
        total_days_in_week = len(weekly_workouts_data)
        has_breaks = days_with_workouts < total_days_in_week

        award = "7/7 award" if total_days_in_week == 7 and not has_breaks else "No breakout in Sessions"
        is_full_week_workout = (total_days_in_week == 7 and not has_breaks)

        summary = {
            'weekly_average_speed': round(weekly_average_speed, 2),
            'weekly_average_distance': round(total_distance / total_days_in_week, 2) if total_days_in_week > 0 else 0.0,
            'total_weekly_distance': round(total_distance, 2),
            'total_weekly_calories': round(total_calories_burnt, 2),
            'fastest_speed': round(fastest_speed, 2),
            'slowest_speed': round(slowest_speed, 2),
            'longest_distance': round(longest_distance, 2),
            'shortest_distance': round(shortest_distance, 2),
            'award': award,
            'days_with_workouts': days_with_workouts,
            'total_days_in_week': total_days_in_week,
            'has_breaks': has_breaks,
            'is_full_week_workout': is_full_week_workout
        }
        print(f"[DEBUG] Weekly summary generated: {summary}")
        return summary

    def display_weekly_summary(self, weekly_workouts_data, week_number=1):
        print(f"[DEBUG] Displaying weekly summary for Week {week_number}")
        summary = self.get_weekly_summary(weekly_workouts_data)
        print(f"--- Week {week_number} Achievement ---")
        self.user_profile.display_profile()
        print(f"No breakout in Sessions: You get a {summary['award']}")
        if summary['days_with_workouts'] > 0:
            print(f"Your Fastest Speed is: {summary['fastest_speed']} Km/hr")
            print(f"Your Longest Distance is: {summary['longest_distance']} km")
            print(f"Your Slowest Speed is: {summary['slowest_speed']} Km/hr")
            print(f"Your Shortest Distance is: {summary['shortest_distance']} Km")
        print(f"Your Weekly Average Speed is: {summary['weekly_average_speed']} Km/hr")
        print(f"Your Total Weekly Distance is: {summary['total_weekly_distance']} Km")
        print(f"Your Total Weekly Calories Burnt: {summary['total_weekly_calories']} kcal")


class OverallWorkoutTracker:
    def __init__(self, user_profile):
        print(f"[DEBUG] Initializing OverallWorkoutTracker for {user_profile.name}")
        self.user_profile = user_profile
        self.week_processor = WorkoutWeekProcessor(user_profile)
        self.weekly_summaries = []
        self.all_daily_workouts = []
        self.monthly_summaries = {}
        print(f"[DEBUG] OverallWorkoutTracker initialized.")

    def add_week_data(self, raw_weekly_data, week_label=None):
        print(f"[DEBUG] Adding week data with label: {week_label}")
        processed_daily_workouts_for_week = []
        for day, steps, time_str in raw_weekly_data:
            daily_workout = self.week_processor.process_daily_workout(day, steps, time_str)
            processed_daily_workouts_for_week.append(daily_workout)
            self.all_daily_workouts.append(daily_workout)

        weekly_summary = self.week_processor.get_weekly_summary(processed_daily_workouts_for_week)
        weekly_summary['week_label'] = week_label if week_label else f"Week {len(self.weekly_summaries) + 1}"
        self.weekly_summaries.append(weekly_summary)
        print(f"[DEBUG] Week data added. Total weekly summaries: {len(self.weekly_summaries)}")
        return weekly_summary

    def get_monthly_summary(self, month_number, num_weeks_in_month=4):
        print(f"[DEBUG] Getting monthly summary for month {month_number}")
        if month_number in self.monthly_summaries:
            print(f"[DEBUG] Returning cached monthly summary for month {month_number}")
            return self.monthly_summaries[month_number]

        start_index = (month_number - 1) * num_weeks_in_month
        end_index = start_index + num_weeks_in_month

        if start_index >= len(self.weekly_summaries):
            print(f"[DEBUG] No data for month {month_number}")
            return {"error": "No data for this month"}

        month_weeks = self.weekly_summaries[start_index:end_index]

        if not month_weeks:
            print(f"[DEBUG] No weeks in month {month_number}'s range")
            return {"error": "No weeks in this month's range"}

        total_monthly_distance = sum(week['total_weekly_distance'] for week in month_weeks)
        total_avg_speed_sum = sum(week['weekly_average_speed'] for week in month_weeks)
        total_monthly_average_speed = total_avg_speed_sum / len(month_weeks) if month_weeks else 0.0

        total_monthly_calories = sum(week['total_weekly_calories'] for week in month_weeks)

        total_full_workout_weeks = sum(1 for week in month_weeks if week['is_full_week_workout'])

        monthly_award_text = "No Monthly Award"
        if total_full_workout_weeks >= 3:
            monthly_award_text = f"Congrats! You have got a {total_full_workout_weeks} 7/7 award for this month!"

        monthly_summary = {
            'month_number': month_number,
            'total_monthly_distance': round(total_monthly_distance, 2),
            'total_monthly_average_speed': round(total_monthly_average_speed, 2),
            'total_monthly_calories': round(total_monthly_calories, 2),
            'monthly_award': monthly_award_text,
            'num_full_workout_weeks': total_full_workout_weeks,
            'weeks_in_month': month_weeks
        }
        self.monthly_summaries[month_number] = monthly_summary
        print(f"[DEBUG] Monthly summary generated for month {month_number}: {monthly_summary}")
        return monthly_summary

    def display_monthly_summary(self, month_number, num_weeks_in_month=4):
        print(f"[DEBUG] Displaying monthly summary for month {month_number}")
        monthly_summary = self.get_monthly_summary(month_number, num_weeks_in_month)
        if "error" in monthly_summary:
            print(f"--- Month {month_number} Summary ---")
            print(monthly_summary["error"])
            return

        print(f"--- Month {month_number} Achievement ---")
        self.user_profile.display_profile()
        print(f"Monthly Average Speed: {monthly_summary['total_monthly_average_speed']} Km/hr")
        print(f"Total Monthly Distance: {monthly_summary['total_monthly_distance']} Km")
        print(f"Total Monthly Calories Burnt: {monthly_summary['total_monthly_calories']} kcal")
        print(f"Number of full 7/7 workout weeks: {monthly_summary['num_full_workout_weeks']}")
        print(monthly_summary['monthly_award'])
        print("--- Weekly Breakdown for Month ---")
        for i, week in enumerate(monthly_summary['weeks_in_month']):
            print(f"  {week['week_label']}: Avg Speed={week['weekly_average_speed']} Km/hr, Total Distance={week['total_weekly_distance']} Km, Total Calories={week['total_weekly_calories']} kcal, Award: {week['award']}")

    def get_overall_fastest_week(self):
        print(f"[DEBUG] Getting overall fastest week")
        if not self.weekly_summaries:
            print("[DEBUG] No weekly summaries to determine fastest week.")
            return None
        fastest_week = max(self.weekly_summaries, key=lambda w: w['weekly_average_speed'])
        print(f"[DEBUG] Fastest week found: {fastest_week['week_label']} with {fastest_week['weekly_average_speed']} Km/hr")
        return fastest_week

    def get_overall_slowest_month(self):
        print(f"[DEBUG] Getting overall slowest month")
        if not self.monthly_summaries:
            print("[DEBUG] No monthly summaries to determine slowest month.")
            return None
        active_months = [m for m in self.monthly_summaries.values() if m['total_monthly_average_speed'] > 0.0]
        if not active_months:
            print("[DEBUG] All months had 0 average speed, cannot determine slowest.")
            return None
        slowest_month = min(active_months, key=lambda m: m['total_monthly_average_speed'])
        print(f"[DEBUG] Slowest month found: Month {slowest_month['month_number']} with {slowest_month['total_monthly_average_speed']} Km/hr")
        return slowest_month

    def display_overall_achievements(self):
        print(f"[DEBUG] Displaying overall achievements for {self.user_profile.name}")
        print("--- Overall Achievements ---")
        fastest_week = self.get_overall_fastest_week()
        if fastest_week:
            print(f"Fastest Week: {fastest_week['week_label']} with an average speed of {fastest_week['weekly_average_speed']} Km/hr (Total Distance: {fastest_week['total_weekly_distance']} Km)")
        else:
            print("No weekly data to determine fastest week.")
        
        slowest_month = self.get_overall_slowest_month()
        if slowest_month:
            print(f"Slowest Month: Month {slowest_month['month_number']} with an average speed of {slowest_month['total_monthly_average_speed']} Km/hr (Total Distance: {slowest_month['total_monthly_distance']} Km)")
        else:
            print("No monthly data to determine slowest month.")


# --- Example Usage: Full Program Demonstration ---

# 1. Sample User Profile (Metric System)
print("=== Running User Profile Examples ===")
user1 = UserProfile("Mr. Ramana", 45, "Male", 70, 196, unit_system='metric')
user1.display_profile()

user2 = UserProfile("Ms. Smith", 30, "Female", 154.324, 77.165, unit_system='fps')
user2.display_profile()


# 2. Daily and Weekly Workout Tracking
print("=== Running Weekly Workout Examples ===")
week_processor = WorkoutWeekProcessor(user1)

weekly_raw_data_full = [
    (1, 7500, "1:02:05"),
    (2, 8500, "1:06:12"),
    (3, 3500, "0:52:25"),
    (4, 4250, "0:59:35"),
    (5, 7800, "1:01:55"),
    (6, 8500, "1:12:15"),
    (7, 9500, "1:15:25")
]

processed_week_full = []
print(f"Processing full week for {user1.name}:")
for day, steps, time_str in weekly_raw_data_full:
    processed_week_full.append(week_processor.process_daily_workout(day, steps, time_str))

print("--- Daily Workouts (Full Week) ---")
for workout in processed_week_full:
    print(f"Day {workout['day']}: Steps={workout['steps']}, Time={workout['time_str']}, Distance={workout['distance_km']} Km, Speed={workout['speed_kmph']} Km/hr, Calories={workout['calories_burnt']} kcal")

week_processor.display_weekly_summary(processed_week_full, week_number=1)

print("---")

user3 = UserProfile("Ms. Incomplete", 30, "Female", 65, 170, unit_system='metric')
incomplete_week_processor = WorkoutWeekProcessor(user3)

incomplete_weekly_raw_data = [
    (1, 7500, "1:02:05"),
    (2, 0, "0:00:00"),
    (3, 3500, "0:52:25"),
    (4, 4250, "0:59:35"),
    (5, 0, "0:00:00"),
    (6, 8500, "1:12:15"),
    (7, 9500, "1:15:25")
]

processed_week_incomplete = []
print(f"Processing an incomplete week (with breaks) for {user3.name}:")
for day, steps, time_str in incomplete_weekly_raw_data:
    processed_week_incomplete.append(incomplete_week_processor.process_daily_workout(day, steps, time_str))

print("--- Daily Workouts (Incomplete Week) ---")
for workout in processed_week_incomplete:
    print(f"Day {workout['day']}: Steps={workout['steps']}, Time={workout['time_str']}, Distance={workout['distance_km']} Km, Speed={workout['speed_kmph']} Km/hr, Calories={workout['calories_burnt']} kcal")

incomplete_week_processor.display_weekly_summary(processed_week_incomplete, week_number=2)


# 3. Monthly and Overall Workout Tracking
print("=== Running Monthly and Overall Workout Examples ===")
user1_for_overall = UserProfile("Mr. Ramana Overall", 45, "Male", 70, 196, unit_system='metric')
overall_tracker = OverallWorkoutTracker(user1_for_overall)

print(f"Adding 4 weeks of full workout data for {user1_for_overall.name}:")
month_full_data = [
    [(1, 7500, "1:02:05"), (2, 8500, "1:06:12"), (3, 3500, "0:52:25"), (4, 4250, "0:59:35"), (5, 7800, "1:01:55"), (6, 8500, "1:12:15"), (7, 9500, "1:15:25")],
    [(1, 7000, "1:00:00"), (2, 8000, "1:05:00"), (3, 4000, "0:50:00"), (4, 4500, "1:00:00"), (5, 7500, "1:00:00"), (6, 8000, "1:10:00"), (7, 9000, "1:10:00")],
    [(1, 7200, "1:01:00"), (2, 8200, "1:05:30"), (3, 3800, "0:51:00"), (4, 4300, "0:59:00"), (5, 7700, "1:01:00"), (6, 8300, "1:11:00"), (7, 9300, "1:14:00")],
    [(1, 7600, "1:03:00"), (2, 8600, "1:07:00"), (3, 3600, "0:53:00"), (4, 4350, "1:00:00"), (5, 7900, "1:02:00"), (6, 8600, "1:13:00"), (7, 9600, "1:16:00")]
]

for i, week_data in enumerate(month_full_data):
    overall_tracker.add_week_data(week_data, week_label=f"Month 1 - Week {i+1}")

overall_tracker.display_monthly_summary(month_number=1, num_weeks_in_month=4)
overall_tracker.display_overall_achievements()

print("===============================")

user4 = UserProfile("Mr. Monthly Breaks Overall", 35, "Male", 80, 180, unit_system='metric')
overall_tracker_breaks = OverallWorkoutTracker(user4)

print(f"Adding 4 weeks of workout data (with breaks) for {user4.name}:")
month_mixed_data = [
    [(1, 7500, "1:02:05"), (2, 8500, "1:06:12"), (3, 3500, "0:52:25"), (4, 4250, "0:59:35"), (5, 7800, "1:01:55"), (6, 8500, "1:12:15"), (7, 9500, "1:15:25")],
    [(1, 7500, "1:02:05"), (2, 0, "0:00:00"), (3, 3500, "0:52:25"), (4, 4250, "0:59:35"), (5, 0, "0:00:00"), (6, 8500, "1:12:15"), (7, 9500, "1:15:25")],
    [(1, 7500, "1:02:05"), (2, 8500, "1:06:12"), (3, 3500, "0:52:25"), (4, 4250, "0:59:35"), (5, 7800, "1:01:55"), (6, 8500, "1:12:15"), (7, 9500, "1:15:25")],
    [(1, 7500, "1:02:05"), (2, 8500, "1:06:12"), (3, 3500, "0:52:25"), (4, 4250, "0:59:35"), (5, 7800, "1:01:55"), (6, 8500, "1:12:15"), (7, 9500, "1:15:25") ]
]

for i, week_data in enumerate(month_mixed_data):
    overall_tracker_breaks.add_week_data(week_data, week_label=f"Month 1 - Week {i+1}")

overall_tracker_breaks.display_monthly_summary(month_number=1, num_weeks_in_month=4)
overall_tracker_breaks.display_overall_achievements()
