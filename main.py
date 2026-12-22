#python libraries --1.pandas 2.numpy 3.matplotlib
import pandas as pd

data=pd.read_csv('sales_dataset.csv')

#cheacking the dataset
# print (data)

#csv file to DataFrame 
df=pd.DataFrame(data)
#print(type(df))

#explore the dataset
#first 5 records
#print(df.head())

#last 5 records
#print