# exercise_7_user_creator.py
# Description: Reads a CSV of users and generates simulated shell commands to create them.

# We import the built-in 'csv' module to parse comma-separated values (CSV).
import csv

def create_users(filename):
    try:
        # We use a try/except block to handle the scenario where the file is missing.
        # This prevents the script from crashing with a scary Python traceback.
        with open(filename, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            
            print(f"--- Starting Bulk User Creation from {filename} ---")
            
            user_count = 0  # <--- NEW: Keep track of how many we process
            
            for row in reader:
                username = row['username']
                department = row['department']
                
                print(f"Creating user '{username}' for department '{department}'...")
                user_count += 1
                
            # <--- NEW: Check if we actually processed anyone
            if user_count == 0:
                print("⚠️ WARNING: No users found in the CSV file.")
# This catches the specific error if the file 'users.csv' doesn't exist.
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        # This catches the error if the CSV is missing the 'username' or 'department' columns.
    except KeyError as e:
        print(f"Error: Missing expected column in CSV: {e}")
