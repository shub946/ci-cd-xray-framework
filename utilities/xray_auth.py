import requests

def get_xray_token():
    url = "https://xray.cloud.getxray.app/api/v2/authenticate"

    payload = {
        "client_id": "87F8393A50A940BAB7B7E619AA088C84",
        "client_secret": "e95935316986a683674d2c04a9cfae773113b35a416e855ba3526ee0e04f8439"
    }

    response = requests.post(url, json=payload)

    token = response.text.strip('"')
    return token


if __name__ == "__main__":
    print(get_xray_token())