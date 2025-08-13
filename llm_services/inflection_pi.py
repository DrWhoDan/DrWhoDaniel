import requests
from config import INFLECTION_API_KEY

def get_inflection_response(prompt):
    """
    Sends a prompt to the Inflection PI API and returns the response.
    """
    url = "https://api.inflection.ai/external/api/inference"
    headers = {
        "Authorization": f"Bearer {INFLECTION_API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "context": [
            {
                "text": prompt,
                "type": "Human"
            }
        ],
        "config": "inflection_3_pi"
    }
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()  # Raise an exception for bad status codes
        # Assuming the response is a JSON object with a 'text' field in the first element of a list
        return response.json()[0].get("text", "No text found in response")
    except requests.exceptions.RequestException as e:
        return f"An error occurred: {e}"
    except (IndexError, KeyError, TypeError) as e:
        return f"Error parsing response: {e}"
