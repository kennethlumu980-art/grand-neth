# take a number of bitcoins from the command line and prtint what they cost in USD
import requests
import sys
if len(sys.argv)!=2:
    sys.exit("Usage: python bitcoinPriceCalc.py BITCOINS")
     # BITCOINS is the number of bitcoins to convert to USD
try:
    quantity=float(sys.argv[1])
   
       
except ValueError:
           sys.exit("quantity must be a number")
response=requests.get("https://api.coingecko.com/api/v3/simple/price", params={"ids": "bitcoin", "vs_currencies": "usd"},timeout=10)
response.raise_for_status()
price=response.json()["bitcoin"]["usd"]
print(f"${quantity*price:,.4f}")