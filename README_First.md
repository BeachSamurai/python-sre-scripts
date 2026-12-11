# Python SRE Scripts Portfolio by Lokhilesh Takoor

Welcome to my Python portfolio! This repository belongs to Lokhilesh Takoor and contains a collection of scripts I have built to practice and demonstrate Site Reliability Engineering (SRE) concepts. 

The goal of this project is to showcase my progression from basic system monitoring to advanced automation, API integration, and concurrency.

## 🛠️ Skills Demonstrated

- **System Administration:** Checking uptime and disk space.
- **Log Parsing & Regex:** Extracting IPs, sorting logs, and using Regular Expressions.
- **Automation:** Processing CSV files for bulk tasks.
- **API Integration:** Fetching and parsing JSON data from REST APIs.
- **Object-Oriented Programming (OOP):** Creating reusable classes for server management.
- **Concurrency:** Using `ThreadPoolExecutor` for parallel task execution.

## 📂 Repository Structure

| Exercise | Script | Description |
| :--- | :--- | :--- |
| **01** | `exercise_1_uptime.py` | Checks system uptime using the `uptime` command. |
| **02** | `exercise_2_disk.py` | Checks disk usage and alerts if over a threshold. |
| **03** | `exercise_3_ip_counter.py` | Parses log files and counts IP addresses using dictionaries. |
| **04** | `exercise_4_log_analyzer.py` | Sorts log data and filters for suspicious activity. |
| **05** | `exercise_5_disk_alert.py` | Uses `shutil` to monitor free disk space. |
| **06** | `exercise_6_log_extractor.py` | Uses Regular Expressions (`re`) to extract dates and IPs. |
| **07** | `exercise_7_user_creator.py` | Reads a CSV and simulates bulk user creation. |
| **08** | `exercise_8_api_fetcher.py` | Interacts with the GitHub API and handles HTTP errors. |
| **09** | `exercise_9_server_class.py` | Demonstrates OOP with a `Server` class. |
| **10** | `exercise_10_concurrent_parser.py` | Processes multiple log files simultaneously using threads. |

## 🚀 How to Run

Most scripts require Python 3.x. 
For the API fetcher, you will need to install `requests`:

```bash
pip3 install requests
