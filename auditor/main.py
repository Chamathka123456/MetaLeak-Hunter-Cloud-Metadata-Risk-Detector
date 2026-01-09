import requests

METADATA_ENDPOINTS = {
    "AWS": "http://169.254.169.254/latest/meta-data/",
    "Azure": "http://169.254.169.254/metadata/instance?api-version=2021-02-01",
    "GCP": "http://169.254.169.254/computeMetadata/v1/"
}

def main():
    print("[*] Cloud Metadata Exposure Audit Started")
    for provider, url in METADATA_ENDPOINTS.items():
        try:
            headers = {"Metadata": "true"} if provider == "Azure" else {}
            r = requests.get(url, headers=headers, timeout=2)
            if r.status_code == 200:
                print(f"[!] {provider} metadata endpoint is ACCESSIBLE")
            else:
                print(f"[+] {provider} metadata endpoint not accessible")
        except:
            print(f"[+] {provider} metadata endpoint not accessible")

if __name__ == "__main__":
    main()
