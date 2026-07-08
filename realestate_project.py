 import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df =pd.read_csv("gurugram.csv")
print(df.head())
print(df.columns)
print((df.describe()))
print(df.info())
df = df.drop_duplicates()
df['Price'] = df['Price'].str.replace('₹','').str.replace(',','').astype(float)
print(df['Price'])
df['Rate per sqft'] = df['Rate per sqft'].str.replace(',','').astype(int)
print(df['Rate per sqft'])
df['Area'] = df["Area"].astype(str).str.replace(',','').astype(int)
print(df['Area'])
df['Status'] = df['Status'].str.strip().str.lower()
print(df['Status'])
df.columns = df.columns.str.strip() # exracting the column names and removing the extra spaces

# which is the costliest flat in the dataset?
costliest_flat = df.loc[df['Price'].idxmax()]
print("THIS IS THE MOST COSTLIEST FLAT:", (costliest_flat['Price']))
# Identifies the highest priced property directly

df['RERA Approval'] = df['RERA Approval'].str.strip().str.lower().map({'approved by rera':'TRUE' , 'not approved by rera': 'FALSE'})
print(df['RERA Approval'])


# # which locality has  highest average price?
locality_has_highest_price = df.groupby('Locality')['Price'].mean().idxmax()
print(f" The Locality  with the  highest price is {locality_has_highest_price}.")

# # Grouping helps compare average prices across localities


# which locality has the highest rate per sqft?
locality_highest_rate_per_sqft = df.groupby('Locality')['Rate per sqft'].mean().idxmax()
print(f" The Locality  with the  highest rate per sqft is {locality_highest_rate_per_sqft}.")

# # Rate per sqft highlights premium locations independent of property size


# #Question 4: Ready-to-move vs Under-construction pricing
ready_to_move_avg_price = df[df['Status'] == 'ready to move']['Price'].median()
under_construction_avg_price = df[df['Status'] == 'under construction']['Price'].median()
if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready-to-move properties are more costly than under-construction properties.")
else:
    print("Under construction properties are more costly than ready to move properties.")

# #Median is preferred over mean due to outliers in property prices


# #Question 5: Does RERA approval affect pricing?    

affect_of_RERA = df.groupby("RERA Approval")["Price"].median()
print(affect_of_RERA)
if True > False:
    print("RERA Approved properties are more costly than NOT Approved properties")
else:
    print("Both are same")    

#Question 6: How does area impact price?

sns.scatterplot(x="Area", y="Price", data=df)
plt.show()

# Visual inspection reveals correlation and pricing behavior

# Question 7: Which BHK configuration is most expensive?

expensive_BHK = df.groupby('BHK_Count')['Price'].median().idxmax()
print(f"Most expensive BHK Price: {expensive_BHK}")


# Question 8: Which property type is the costliest?

Costliest_Property_Type = df.groupby('Property Type')['Price'].median().idxmax()
print(f"The Costliest Property Type is:{Costliest_Property_Type}")


# Question 9: Do certain builders price higher?

Expensive_Builders = df.groupby('Builder Name')['Price'].median().sort_values().head(5)
print(f"The  5 Most Expensive Builders is:{Expensive_Builders}")


# Question 10: Are larger homes more expensive per sqft?
sns.scatterplot(x = 'Area' , y = "Rate per sqft" , data=df)
plt.show()

# WHICH IS THE MOST EXPENSIVE FLAT IN A DATASET?
Most_Expensive_Flat = df.groupby('Flat Type')['Price'].median().idxmax()
print(f"The Most Expensive Flat is:{ Most_Expensive_Flat}")

#most expensive company ?
Most_Expensive_company = df.groupby('Company Name')['Price'].mean().sort_values().head()
print(Most_Expensive_company)