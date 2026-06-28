import os
import time
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ANAKIN_API_KEY") or ""

BASE_URL = "https://anakin.io/v1"

HEADERS = {

    "X-API-Key": API_KEY,

    "Content-Type": "application/json"

}


def run_wire_action(action_id, params):

    response = requests.post(

        f"{BASE_URL}/wire/task",

        json={

            "action_id": action_id,

            "params": params

        },

        headers=HEADERS

    )

    response.raise_for_status()

    job = response.json()

    return wait_for_job(job["poll_url"])


def wait_for_job(poll_url):

    url = BASE_URL + poll_url.replace("/v1", "")

    while True:

        r = requests.get(url, headers=HEADERS)

        r.raise_for_status()

        data = r.json()

        print("Status:", data["status"])

        if data["status"] == "completed":

            return data

        if data["status"] == "failed":

            raise Exception(data)

        time.sleep(2)


def run_agentic_search(prompt):

    response = requests.post(

        "https://api.anakin.io/v1/agentic-search",

        headers={
            "X-API-Key": API_KEY,
            "Content-Type": "application/json"
        },

        json={
            "prompt": prompt
        }

    )

    response.raise_for_status()

    job = response.json()

    return wait_for_agentic_job(job["job_id"])

def wait_for_agentic_job(job_id):

    url = f"https://api.anakin.io/v1/agentic-search/{job_id}"

    while True:

        r = requests.get(

            url,

            headers={
                "X-API-Key": API_KEY
            }

        )

        r.raise_for_status()

        data = r.json()

        print("Agentic:", data["status"])

        if data["status"] == "completed":

            return data

        if data["status"] == "failed":

            raise Exception(data)

        time.sleep(3)