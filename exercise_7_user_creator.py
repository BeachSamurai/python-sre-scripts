# exercise_7_user_creator.py
# Description: Reads a CSV of users and generates simulated shell commands to create them.

import csv

def create_users(filename):
    try:
        with open(filename, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            
            print(f"--- Starting Bulk User Creation from {filename} ---")
            
            for row in reader:
                username = row['username']
                department = row['department']
                
                print(f"Creating user '{username}' for department '{department}'...")
                
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except KeyError as e:
        print(f"Error: Missing expected column in CSV: {e}")

if __name__ == "__main__":
    create_users("users.csv")
