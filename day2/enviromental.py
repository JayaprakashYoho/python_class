import os
import json
import requests
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("API_KEY")

def show_key():
    try:
        r= requests.get(
            "https://httpbin.org/headers",
            headers={"X-API-Key":API_KEY},
            timeout=5,
        )
        r.raise_for_status()
        data = r.json()
        key=data.get("header",{}).get("X-Api-key")
        print("server received key:",key)
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.ConnectionError:
        print("connection error")

def timeout_test():
    try:
        requests.get("https://httpbin.org/delay/10",timeout=3)
    except requests.exceptions.Timeout:
        print("timeout after 3 seconds:please try again")
    except requests.exceptions.ConnectionError:
        print("connection error")

def error_test():
    try:
        r =requests.get("https://httpbin.org/status/500",timeout=5)
        r.raise_for_status()
    except requests.exceptions.HTTPError:
        print("server error 500 handled")
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.ConnectionError:
        print("connection error")


def save_json():
    try:
        r = requests.get("https://httpbin.org/json",timeout=5)
        r.raise_for_status()
        data =r.json()

        slideshow = data.get("slideshow",{})
        result = {
            "title": slideshow.get("titile"),
            "author": slideshow.get("author"),
            "first_slide": (slideshow.get("slides"))
        }
        with open("results.json","w") as f:
            json.dump(result,f,indent=4)
    except requests.exceptions.RequestException as e:
        print("error:",e)

if __name__ =="__main__":
    show_key()
    timeout_test()
    error_test()
    save_json()