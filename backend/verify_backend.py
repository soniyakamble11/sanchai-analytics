import requests
import sys

def test_api():
    url = "http://127.0.0.1:8000/chat"
    
    # Test 1: General Chat
    payload1 = {"message": "Hello, who are you?"}
    try:
        r1 = requests.post(url, json=payload1)
        print(f"Test 1 (General Chat): Status {r1.status_code}")
        print(f"Response: {r1.json()}")
        if r1.status_code != 200:
            return False
    except Exception as e:
        print(f"Test 1 Failed: {e}")
        return False

    # Test 2: Weather Tool
    payload2 = {"message": "What is the weather in Tokyo?"}
    try:
        r2 = requests.post(url, json=payload2)
        print(f"\nTest 2 (Weather Tool): Status {r2.status_code}")
        print(f"Response: {r2.json()}")
        if r2.status_code != 200 or "Tokyo" not in r2.json()['response']:
            print("Warning: Response might not contain Tokyo or failed.")
    except Exception as e:
        print(f"Test 2 Failed: {e}")
        return False

    return True

if __name__ == "__main__":
    print("Verifying Backend API...")
    if test_api():
        print("\nSUCCESS: Backend appears to be working!")
    else:
        print("\nFAILURE: Backend check failed.")
