import requests

def get_text_from_server():
    try:
        response = requests.get('http://server:5000/get_text')
        response.raise_for_status()
        print("Received text from server:")
        print(response.text)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    get_text_from_server()
