import requests

def test_message(msg):
    url = "http://localhost:5000/analyze"
    response = requests.post(url, json={"message": msg})
    print(f"Input: {msg}")
    print("Output:", response.json()["result"])
    print("-" * 24)

if __name__ == "__main__":
    # Add test cases
    test_message("You have won a prize!")
    test_message("Let's meet for lunch tomorrow.")
    test_message("Verify your account to avoid suspension.")
    test_message("Hello, how are you?")
