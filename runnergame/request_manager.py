# db.py

import requests
import json

class RequestManager:
    """Manage requests to backend API database."""

    def __init__(self, api):
        """
        Initialize request object.

        Args:
            api (dict): API URL.
        """
        self.api_url = api.get("base_url")
        self.user_endpoint = "/users"
        self.high_score_endpoint = "/high-score"
        self.header = {"Content-Type": "application/json"}
        self.user = None
        self.score = None

    def set_user(self, user):
        """
        Set username value.

        Args:
            user (str): The name entered by the user.
        """
        self.user = user
        print(f"User: {self.user}")

    def send_score_data(self, score):
        """
        Send a request to the backend API to save user score data.
        
        Args:
            score (int): The score to save.
        """
        print(f"Saving score...")
        self.score = score

        if self.user and self.score:
            response = requests.put(
                self.api_url + self.user_endpoint,
                headers=self.header,
                data=json.dumps({
                    "user": self.user,
                    "score": self.score
                })
            )
        else:
            print("Error:")
            print(f"  User: {self.user}")
            print(f"  Score: {self.score}")

        print("Status:", response.status_code)
        print("Response:", response.text)
        print(f"User: {self.user}\nScore: {self.score}")
        print("Score saved.")

    def get_high_score(self):
        """Send a request to the backend API to retrieve high score data."""
        response = requests.get(
            self.api_url + self.high_score_endpoint,
            headers=self.header
        )
        print("Status:", response.status_code)
        print("Response:", response.text)
