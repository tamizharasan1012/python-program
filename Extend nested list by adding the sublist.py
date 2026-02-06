

import pandas as pd
import csv
# read csv file
cars = pd.read_csv(r"D:\data\Automobile.csv")

# display DataFrame
print(cars)
print('\n\n')
print(cars.head())
print('\n\n')
print(cars.tail())
