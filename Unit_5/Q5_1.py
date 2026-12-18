# Name: Priyansh Sahu | Roll No: RU-25-11039 | Unit: 5 | Question: 5.1
import pandas as pd

data = [
[1001,"2026-12-01","North","Electronics","Mouse",3,450],
[1002,"2026-12-02","South","Stationery","Notebook",10,60],
[1003,"2026-12-03","East","Electronics","Keyboard",2,900],
[1004,"2026-12-04","West","Lifestyle","Bottle",4,250],
[1005,"2026-12-05","North","Stationery","Pen",20,15],
[1006,"2026-12-06","South","Electronics","Headset",2,1200],
[1007,"2026-12-07","East","Lifestyle","Bag",3,700],
[1008,"2026-12-08","West","Electronics","Monitor",1,8500],
[1009,"2026-12-09","North","Stationery","File",8,35],
[1010,"2026-12-10","South","Lifestyle","Bottle",5,250],
[1011,"2026-12-11","East","Electronics","Mouse",4,450],
[1012,"2026-12-12","West","Stationery","Notebook",12,60],
[1013,"2026-12-13","North","Electronics","Keyboard",2,900],
[1014,"2026-12-14","South","Lifestyle","Bag",2,700],
[1015,"2026-12-15","East","Stationery","Pen",15,15]
]
columns = ["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df.loc[2, "Units_Sold"] = None
df.loc[5, "Region"] = None
df.loc[8, "Unit_Price"] = None
df = pd.concat([df, df.iloc[[0, 3]]], ignore_index=True)

print("Original shape:", df.shape)
df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

units = pd.Series(df["Units_Sold"].values, index=df.index)
prices = pd.Series(df["Unit_Price"].values, index=df.index)
df["Total_Sales"] = units * prices

print("\nCleaned data using loc:")
print(df.loc[df["Total_Sales"] >= 1000, ["Order_ID","Region","Category","Total_Sales"]])
print("\nFirst five rows using iloc:")
print(df.iloc[:5])
print("\nRegion summary:")
print(df.groupby("Region").agg(Total=("Total_Sales","sum"), Average=("Total_Sales","mean"), Orders=("Order_ID","count")))
print("\nCategory summary:")
print(df.groupby("Category").agg(Total=("Total_Sales","sum"), Average=("Total_Sales","mean"), Orders=("Order_ID","count")))
print("\nDescribe:")
print(df.describe(include="all"))
df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
