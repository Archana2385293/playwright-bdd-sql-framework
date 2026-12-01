import os

# Public practice site for UI automation: https://the-internet.herokuapp.com
BASE_URL = os.getenv("BASE_URL", "https://the-internet.herokuapp.com").rstrip("/")

# Demo credentials published on the practice site's login page
VALID_USER = "tomsmith"
VALID_PASSWORD = "SuperSecretPassword!"
