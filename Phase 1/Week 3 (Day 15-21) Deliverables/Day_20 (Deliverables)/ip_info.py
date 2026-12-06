import requests

def main():
    ip = input("Enter IP address: ").strip()

    #C1: stop if no ip was typed out
    if ip == "":
        print("No IP given")
        return

    url = f"https://ipinfo.io/{ip}/json"

    #call api
    try:
        response = requests.get(url, timeout=5) #timesout after 5 seconds
    
    #C2: api too slow to reply
    except requests.exceptions.Timeout:
        print("Request timed out")
        return
    
    #C3: no internet or api unreachable
    except requests.exceptions.ConnectionError:
        print("Connection Error")
        return

    #C4: anything that is not 200 OK, like a fake ip
    if response.status_code != 200:
        print(f"Request failed, status code: {response.status_code}")
        return

    data = response.json()

    #C5: private ips have no public info
    if data.get("bogon"):
        print("No Details, is a private IP")
        return

    #print the 5 fields, missing ones show Not given
    print(f"Report for {ip}")
    print(f"Hostname, {data.get('hostname') or 'Not given'}")
    print(f"City, {data.get('city') or 'Not given'}")
    print(f"Region, {data.get('region') or 'Not given'}")
    print(f"Country, {data.get('country') or 'Not given'}")
    print(f"Owner, {data.get('org') or 'Not given'}")

if __name__ == "__main__":
    main()