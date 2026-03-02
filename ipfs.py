import requests
import json

# If your course provided Infura credentials, fill them here.
# Otherwise leave as None and we can adjust.
PROJECT_ID = None
PROJECT_SECRET = None


def pin_to_ipfs(data):
    assert isinstance(data, dict), f"Error pin_to_ipfs expects a dictionary"

    url = "https://ipfs.infura.io:5001/api/v0/add"

    # Convert dictionary to JSON string
    json_data = json.dumps(data)

    files = {
        'file': ('data.json', json_data)
    }

    if PROJECT_ID and PROJECT_SECRET:
        response = requests.post(url, files=files, auth=(PROJECT_ID, PROJECT_SECRET))
    else:
        response = requests.post(url, files=files)

    assert response.status_code == 200, f"Failed to pin to IPFS: {response.text}"

    cid = response.json()["Hash"]

    return cid


def get_from_ipfs(cid, content_type="json"):
    assert isinstance(cid, str), f"get_from_ipfs accepts a cid in the form of a string"

    url = f"https://ipfs.infura.io:5001/api/v0/cat?arg={cid}"

    if PROJECT_ID and PROJECT_SECRET:
        response = requests.post(url, auth=(PROJECT_ID, PROJECT_SECRET))
    else:
        response = requests.post(url)

    assert response.status_code == 200, f"Failed to retrieve from IPFS: {response.text}"

    if content_type == "json":
        data = json.loads(response.text)
    else:
        data = response.text

    assert isinstance(data, dict), f"get_from_ipfs should return a dict"

    return data