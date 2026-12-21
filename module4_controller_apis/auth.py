
import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv
load_dotenv()
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_token():
    base_url = os.environ["CATALYST_CENTER_URL"]
    username = os.environ["CATALYST_CENTER_USERNAME"]
    password = os.environ["CATALYST_CENTER_PASSWORD"]

    url = base_url + "/dna/system/api/v1/auth/token"

    response = requests.post(
        url,
        auth=HTTPBasicAuth(username,password),
        verify=False,
        timeout=10,
    )

    response.raise_for_status()
    print(list(response.json().keys()))

    token = response.json()["Token"]

    return token

if __name__ == "__main__":
    token = get_token()
    print("Got a token, length:", len(token))