# exercise_4_log_analyzer.py
# Description: Reads a log file, counts IPs, and sorts them from most frequent to least frequent.

def analyze_ips(filename):
    ip_counts = {}

    try:
        with open(filename, 'r') as file:
            for line in file:
                ip = line.strip()
                if not ip:
                    continue
                
                if ip in ip_counts:
                    ip_counts[ip] += 1
                else:
                    ip_counts[ip] = 1
                    
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return

    # --- NEW LOGIC HERE ---
    
    # 1. Sort the dictionary by value (the count) in descending order.
    # We use the built-in 'sorted' function and a lambda function to tell it what to sort by.
    sorted_ips = sorted(ip_counts.items(), key=lambda item: item[1], reverse=True)

    print(f"--- Top IP Addresses in {filename} ---")
    
    # 2. Loop through the sorted list
    for ip, count in sorted_ips:
        # 3. SRE Filter: Let's only flag IPs that appear more than 2 times.
        if count > 2:
            print(f"🚨 SUSPICIOUS: {ip} appeared {count} times")
        else:
            print(f"✅ Normal:     {ip} appeared {count} times")

if __name__ == "__main__":
    analyze_ips("access.log")
