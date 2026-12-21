from dataclasses import fields
import os
import requests
import urllib3
from auth import get_token
import json
import csv

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_devices():
    #get the url and token for further API calls
    base_url = os.environ["CATALYST_CENTER_URL"]
    token = get_token()

    url = base_url + "/dna/intent/api/v1/network-device"

    headers = {'X-Auth-Token': token}
    
    response = requests.get(
        url,
        headers = headers,
        verify=False,
        timeout=10
        )
    response.raise_for_status()

    devices = response.json()["response"]

    return devices



if __name__ == "__main__":
    devices = get_devices()
    print("Device count:", len(devices))
    for d in devices:
        hostname = d.get('hostname')
        ip = d.get('managementIpAddress')
        model = d.get('platformId')
        version = d.get('softwareVersion')
        reachable = d.get('reachabilityStatus')
        print(f"{hostname:25} {ip:16} {model:18} {version:12} {reachable}")
    
    with open("outputs/devices.json", "w") as f:
        json.dump(devices,f,indent=2)

    fields = ["hostname", "managementIpAddress", "platformId",
              "softwareVersion", "reachabilityStatus", "role"]
    
    with open("outputs/devices.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(devices)
        
        










