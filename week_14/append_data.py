"""
Appending Data into Your Final Project - Example AlphaVantage
"""
import requests
import json
import os

def initial_data_pull():
    # this is where you initally get your data

    api_key = os.getenv("ALPHAVANTAGE_API_KEY")

    ticker = 'aapl'
    url = "https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol="+ticker+"&apikey="+api_key
    request = requests.get(url)

    request_dict = json.loads(request.text)
    # print(request_dict)

    key1 = "Time Series (Daily)"
    # key2 = "2026-11-13" # I need all the dates??
    key3 = "4. close"

    # print(request_dict[key1].keys())

    # open a csv file
    csv_file = open("/workspaces/data_5500_code/week_13/"+ticker+".csv", "w")

    lines = []
    for date in request_dict[key1].keys():
        lines.append(str(date+", "+request_dict[key1][date][key3]+"\n"))

    lines = lines[::-1]
    csv_file.writelines(lines)

def append_data():

    ticker = "aapl" # not the best way to set up the ticker variable - would probably be in a list and passed into function as an argument

    url = "https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol="+ticker+"&apikey=NG9C9EPVYBMQT0C8"
    request = requests.get(url)
    stock_json = json.loads(request.text)

    key1 = "Time Series (Daily)"
    # key2 = "2026-11-13" # I need all the dates??
    key3 = "4. close"

    # open a pre-existing csv file
    stock_file = open("week_13//"+ticker+".csv")
    lines = stock_file.readlines()
    stock_file.close()
    last_date = lines[-1].split(",")[0]

    new_lines = []
    for date in stock_json[key1].keys():
        if date == last_date:
            break
        new_lines.append(str(date+", "+stock_json[key1][date][key3]+"\n"))

    new_lines = new_lines[::-1]
    csv_file = open("week_13//"+ticker+".csv", "a")
    csv_file.writelines(new_lines)
    csv_file.close()



# initial_data_pull() #comment out once you've pulled in your inital data
append_data()
