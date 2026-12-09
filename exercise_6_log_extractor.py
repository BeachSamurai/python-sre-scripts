# exercise_6_log_extractor.py
# Description: Uses Regular Expressions (regex) to extract the date and IP address from a raw log line.
import re

def extract_log_data(log_line):
    # (\d{4}-\d{2}-\d{2}) -> Capture Group 1: The Date
    # .*?                  -> Match anything in between
    # (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}) -> Capture Group 2: The IP
    # Group 1 matches the Date (YYYY-MM-DD)
    # Group 2 matches the IP Address
    pattern = r"(\d{4}-\d{2}-\d{2}).*?(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"
    pattern = r"(\d{4}-\d{2}-\d{2}).*?(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"
    
    match = re.search(pattern, log_line)
    
    if match:
        date = match.group(1)
        ip_address = match.group(2)
        
        print(f"Original Log: {log_line}")
        print(f"Extracted Date: {date}")
        print(f"Extracted IP:   {ip_address}")
    else:
        print("No match found in the log line.")

if __name__ == "__main__":
    raw_log = "2026-12-08 14:22:01 [ERROR] Connection timed out from 192.168.1.55"
    extract_log_data(raw_log)
