# exercise_7_user_creator.py
# Description: Reads a CSV of users and generates simulated shell commands to create them.

import csv

def create_users(filename):
    try:
        # csv.DictReader reads the first row as headers (username, department)
        # and maps the values of every subsequent row to those headers.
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

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except KeyError as e:
        print(f"Error: Missing expected column in CSV: {e}")
