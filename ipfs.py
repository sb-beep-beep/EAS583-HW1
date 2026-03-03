import requests
import json

# 把这里替换成你刚刚生成的 JWT
PINATA_JWT = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySW5mb3JtYXRpb24iOnsiaWQiOiI4ZmUyZmY0ZC0yZTdlLTQxMWYtOWI1MC01NGQyNDhiNzI5ZDMiLCJlbWFpbCI6ImJvc2hpMUBzZWFzLnVwZW5uLmVkdSIsImVtYWlsX3ZlcmlmaWVkIjp0cnVlLCJwaW5fcG9saWN5Ijp7InJlZ2lvbnMiOlt7ImRlc2lyZWRSZXBsaWNhdGlvbkNvdW50IjoxLCJpZCI6IkZSQTEifSx7ImRlc2lyZWRSZXBsaWNhdGlvbkNvdW50IjoxLCJpZCI6Ik5ZQzEifV0sInZlcnNpb24iOjF9LCJtZmFfZW5hYmxlZCI6ZmFsc2UsInN0YXR1cyI6IkFDVElWRSJ9LCJhdXRoZW50aWNhdGlvblR5cGUiOiJzY29wZWRLZXkiLCJzY29wZWRLZXlLZXkiOiJkMjJmYTc2NGFjYTE3ZjNmN2Y5ZiIsInNjb3BlZEtleVNlY3JldCI6IjEzNDk0ZjNmNjNmMDc1Mjg1ZmE2YzVkMDgyZTdiNjZkMDRkYTE4YmI1YjhhMTY5MDZiMDA4ZGRjMDgxZDM0ZDciLCJleHAiOjE4MDQwMjI2Mzl9.Gd0Prsxb2k3h8kWS5ZFuKaELymqpsPxgfbeGTY73GME"


def pin_to_ipfs(data):
    assert isinstance(data, dict), "Error pin_to_ipfs expects a dictionary"

    url = "https://api.pinata.cloud/pinning/pinJSONToIPFS"

    headers = {
        "Authorization": f"Bearer {PINATA_JWT}",
        "Content-Type": "application/json"
    }

    response = requests.post(url, headers=headers, json=data)

    assert response.status_code == 200, f"Failed to pin to IPFS: {response.text}"

    cid = response.json()["IpfsHash"]

    return cid


def get_from_ipfs(cid, content_type="json"):
    assert isinstance(cid, str), "get_from_ipfs accepts a cid in the form of a string"

    # 用公共 gateway 读取
    url = f"https://gateway.pinata.cloud/ipfs/{cid}"

    response = requests.get(url)

    assert response.status_code == 200, f"Failed to retrieve from IPFS: {response.text}"

    if content_type == "json":
        data = response.json()
    else:
        data = response.text

    assert isinstance(data, dict), "get_from_ipfs should return a dict"

    return data