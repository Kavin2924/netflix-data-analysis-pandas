import pandas as pd
import os
import matplotlib.pyplot as plt

# Print the current working directory
print(os.getcwd())

os.chdir("D:\\Practice Project\\Netflix")

# Read the csv file into a DateFrame
df = pd.read_csv("netflix_titles.csv")

# Count the number of rows in the DataFrame
print("length of df: ", len(df))

# Count the numbers of rows and columns in the DataFrame
print("Shape of df: ", df.shape)

# View first 5 rows
print(df.head())

#Check columns
print(df.columns)

# Dataset info
print(df.info())

# Shape of the dataset
print("Dataset shape: ", df.shape)
print("Number of rows: ", df.shape[0])
print("Number of columns: ", df.shape[1])

# Check Missing Values in the dataset
print("Missing values: \n", df.isnull().sum())

# Handle Missing Values in the dataset
df.fillna("Unknown", inplace=True)
print("Missing values after handling: \n", df.isnull().sum())

# count the values of the 'type' column
print("value counts for type column: \n", df['type'].value_counts())


# Movies vs TV Shows Analysis in the dataset
df['type'].value_counts()
ax = df['type'].value_counts().plot(kind='bar')

for container in ax.containers:
    ax.bar_label(container)

plt.title("Movies vs TV Shows")
plt.xlabel("Type")
plt.ylabel("Count")

plt.show()

# Most Common Ratings in the dataset
df['rating'].value_counts().head(10)

rate = df['rating'].value_counts().head(10).plot(kind='bar')

for container in rate.containers:
    rate.bar_label(container)

plt.title("Most Common Ratings")
plt.show()

# Top Countries Producing Content in the dataset
df['country'].value_counts().head(10)

# Content Added by Year in the dataset
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year
df['year_added'].value_counts().sort_index().plot(kind='line')
plt.title("Netflix Content Added by Year")
plt.show()

# Most Popular Genres in the dataset
df['listed_in'].value_counts().head(10)

# Longest Movies in the dataset
movies = df[df['type'] == 'movie']
print(movies.sort_values(by='duration', ascending = False).head())


