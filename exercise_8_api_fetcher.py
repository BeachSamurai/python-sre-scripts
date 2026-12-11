# exercise_8_api_fetcher.py
# Description: Fetches data from the GitHub API and parses the JSON response.

import requests

def get_github_stats(username):
    url = f"https://api.github.com/users/{username}"
    
    print(f"Fetching data for user: {username}...")
    
    try:
        # Make the GET request to the API
        response = requests.get(url, timeout=10)
        
        # requests has a built-in method to check if the request was successful (Status 200)
        # If it's a 404 (not found), this will raise an exception and jump to the 'except' block
        response.raise_for_status()
        
        # Parse the JSON response into a Python dictionary
        data = response.json()
        
        # Extract specific keys from the dictionary
        followers = data.get('followers', 0)
        repos = data.get('public_repos', 0)
        
        print("\n--- GitHub Stats ---")
        print(f"User: {username}")
        print(f"Public Repositories: {repos}")
        print(f"Followers: {followers}")
        
    except requests.exceptions.HTTPError as err:
        print(f"🚨 HTTP Error: {err} (Did you spell the username right?)")
    except requests.exceptions.ConnectionError:
        print("🚨 Connection Error: Failed to reach the GitHub API. Check your internet.")
    except requests.exceptions.Timeout:
        print("🚨 Timeout Error: The API took too long to respond.")
    except Exception as e:
        print(f"🚨 An unexpected error occurred: {e}")

if __name__ == "__main__":
    # Using your actual GitHub username from the prompt
    get_github_stats("BeachSamurai")
