#exercise_10_concurrent_parser.py
#Description: Uses ThreadPoolExecutor to process multiple log files simultaneously.

# exercise_10_concurrent_parser.py
# Description: Uses ThreadPoolExecutor to process multiple log files simultaneously.

import concurrent.futures

def process_log(filename):
    """Opens a log file and counts the number of lines."""
    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
            return len(lines)
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
        return 0

if __name__ == "__main__":
    # 1. Define the list of files we want to process
    log_files = [f"server_{i}.log" for i in range(1, 6)]
    total_lines = 0

    print(f"--- Starting concurrent processing of {len(log_files)} files ---")

    # 2. Create the ThreadPoolExecutor
    # max_workers=5 means we can run 5 tasks at the exact same time
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        
        # 3. Submit the tasks to the executor.
        # executor.map runs the function on every item in the list concurrently
        results = executor.map(process_log, log_files)
        
        # 4. Iterate through the results (this waits for all to finish)
        for filename, line_count in zip(log_files, results):
            print(f"✅ {filename}: {line_count} lines processed.")
            total_lines += line_count

    print(f"\nTotal lines processed across all files: {total_lines}")
