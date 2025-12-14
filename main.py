import pandas as pd

''' 
Data Features - 
Name: Book Name 
Author: Book Author
User Rating: Amazon User Rating
Reviews: Number of user reviews
Price: Book Price (as of 2020)
Year: The year(s) it ranked
Genre: Fiction or non-Fiction
'''
data = pd.read_csv('data/bestsellers.csv')

# Learn more about the dataset
print(f"First five entries:\n{data.head()}")
print(f"Data Shape: {data.shape}\n")
print(f"Data Columns: {data.columns}\n")
print(f"Basic Statistics:\n{data.describe()}\n")

# Drop and duplicate entries
data.drop_duplicates(inplace=True)

# Rename some of the columns
data.rename(columns={"Name": "Title", "Year": "Publication Year", "User Rating": "Rating"}, inplace=True)

# Convert data to the corresponding data types
data["Price"] = data["Price"].astype(float)

# Start to analyze the data
author_counts = data["Author"].value_counts()
print(f"Author Counts: {author_counts}\n")

avg_rating_by_genre = data.groupby("Genre")["Rating"].mean()
print(f"Average Rating by Genre: {avg_rating_by_genre}")

# Export the analysis results
author_counts.to_csv('out/author_counts.csv')
avg_rating_by_genre.to_csv('out/avg_rating_by_genre.csv')