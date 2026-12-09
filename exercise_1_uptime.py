#Description: A simple script to check the system uptime on macOS/Linux

import subprocess

def get_uptime():
    #Run the 'uptime' command and capture the output
    result = subprocess.run(['uptime'], capture_output=True, text=True)
    return result.stdout.strip()

if __name__ == "__main__":
    print("System Uptime:")
    print(get_uptime())
