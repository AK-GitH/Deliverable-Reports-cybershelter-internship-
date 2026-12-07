import argparse
import ipaddress
import requests

def main():
    #read the ip from the command line
    parser = argparse.ArgumentParser()
    parser.add_argument("--ip", required=True)
    args = parser.parse_args()
    ip = args.ip.strip()

    #C1: stop if ip format is wrong
    try:
        ipaddress.ip_address(ip)
    except ValueError:
        print(f"{ip} is not a valid IP")
        return

    url = f"https://ipinfo.io/{ip}/json"

    #call api
    try:
        response = requests.get(url, timeout=5) #times out after 5 seconds

    #C2: api too slow to reply
    except requests.exceptions.Timeout:
        print("Request timed out")
        return

    #C3: no internet or api unreachable
    except requests.exceptions.ConnectionError:
        print("Connection Error")
        return

    #C4: anything that is not 200 OK
    if response.status_code != 200:
        print(f"Request failed, status code {response.status_code}")
        return

    data = response.json()

    #C5: private ips have no public info
    if data.get("bogon"):
        print("No Details, is a private IP")
        return

    print(f"IP Report for {ip}")
    print("-" * 35)
    print(f"{'Hostname':<10} {data.get('hostname') or 'Not given'}")
    print(f"{'City':<10} {data.get('city') or 'Not given'}")
    print(f"{'Region':<10} {data.get('region') or 'Not given'}")
    print(f"{'Country':<10} {data.get('country') or 'Not given'}")
    print(f"{'Owner':<10} {data.get('org') or 'Not given'}")
 
if __name__ == "__main__":
    main()