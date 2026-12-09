# exercise_2_disk.py
# Description: Check the disk usage of the root filesystem and warn if it's over 80%.

import shutil

def check_disk_space():
    # Get disk usage stats for the root directory '/'
    total, used, free = shutil.disk_usage("/")
    
    # Calculate the percentage used
    # We convert to float and multiply by 100
    percent_used = (used / total) * 100
    
    # Convert bytes to Gigabytes for easier reading (1 GB = 1024^3 bytes)
    total_gb = total // (2**30)
    used_gb = used // (2**30)
    free_gb = free // (2**30)
    
    print(f"Total Disk Space: {total_gb} GB")
    print(f"Used Disk Space:  {used_gb} GB")
    print(f"Free Disk Space:  {free_gb} GB")
    print(f"Percentage Used:  {percent_used:.2f}%")
    
    # SRE Warning threshold (e.g., 80%)
    threshold = 80.0
    
    if percent_used > threshold:
        print(f"🚨 WARNING: Disk space is critically high (over {threshold}%)!")
    else:
        print("✅ Disk space is healthy.")

if __name__ == "__main__":
    check_disk_space()
