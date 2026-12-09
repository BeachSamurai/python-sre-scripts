# exercise_5_disk_alert.py
# Description: Checks the free disk space on the root directory (/) and warns if it's under 10GB.

import shutil

def check_free_space():
    # Use shutil.disk_usage to get total, used, and free bytes for the root directory '/'
    total, used, free = shutil.disk_usage("/")
    
    # Convert bytes to Gigabytes (1 GB = 1024^3 bytes)
    free_gb = free // (2**30)
    
    print(f"Checking disk space on '/'...")
    print(f"Free space: {free_gb} GB")
    
    # The SRE Logic: If free space is less than 10 GB, sound the alarm
    if free_gb < 10:
        print("🚨 WARNING: Disk space critical!")
    else:
        print("✅ Everything ok.")

if __name__ == "__main__":
    check_free_space()
