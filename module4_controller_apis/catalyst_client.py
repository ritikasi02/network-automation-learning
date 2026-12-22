import requests
from requests.auth import HTTPBasicAuth


class CatalystClient:
    def __init__(self, base_url, username, password):
        self.base_url = base_url
        self.username = username
        self.password = password
        self.token = None
        self.session = requests.Session()
        self.session.verify = False
        


    def login(self):
        url = self.base_url + "/dna/system/api/v1/auth/token"
        response = self.session.post(
            url,
            auth=HTTPBasicAuth(self.username,self.password),
            timeout=10,
        )
        response.raise_for_status()

        self.token=response.json()["Token"]
        

    def get_devices(self):
        if self.token is None:
            self.login()
           
  
        url = self.base_url + "/dna/intent/api/v1/network-device"
        
        headers = {'X-Auth-Token': self.token}
    
        response = self.session.get(
        url,
        headers = headers,
        timeout=10
        )
        

        if response.status_code == 401:
            self.login() 
            headers = {'X-Auth-Token': self.token}
            response = self.session.get(
                url,
                headers = headers,
                timeout=10
        )



        response.raise_for_status()

        devices = response.json()["response"]

        return devices

