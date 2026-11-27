"""
Crypto Currency Project
"""

import requests
import json
from datetime import datetime, timedelta
import time


key1 = "market_data"
key2 = "current_price"
key3 = "usd"

dt = datetime(2025, 11, 27)

coins = ["bitcoin", "bitcoin-cash"]
coin = "bitcoin"

for i in range(365):
    dt += timedelta(days=1)
    formatted_date = dt.strftime("%d-%m-%Y")
    url = "https://api.coingecko.com/api/v3/coins/"+coin+"/history?date="+formatted_date+"&localization=false%22"
    time.sleep(10)
    request = requests.get(url)
    coin_json = json.loads(request.text)
    try:
        print(formatted_date, coin_json[key1][key2][key3])
    except:
        print(coin_json)