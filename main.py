
# from pathlib import Path
# import csv

# file_path = Path("c:/Users/Owner/OneDrive/Desktop/python_portfolio_database/day_25/2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20250728.csv")

# with open(file_path) as data_file:
#     data = csv.reader(data_file)
#     print(data)  

import pandas

data = pandas.read_csv("c:/Users/Owner/OneDrive/Desktop/python_portfolio_database/day_25/2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20250728.csv")
grey_squirrel = data[data["Primary Fur Color"] == "Gray"]
print(grey_squirrel)