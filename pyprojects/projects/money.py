import sys
import requests

if len(sys.argv)!=2:
    sys.exit("enter an amount to convert after entering the file.py")
try:
    amount=float(sys.argv[1]) 
    response =requests.get("https://open.er-api.com/v6/latest/USD",timeout=10)   
    response.raise_for_status()
except (ValueError,requests.RequestException):
    sys.exit("invalid amount or API unreacheable at the moment")
rate=response.json()["rates"]["UGX"]
print(f"${amount:,.2f}=UGX{amount*rate:,.2f} at a rate of UGX{rate}")
