# ==================================================
# Part 1: Data Loading and Basic Exploration
# ==================================================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
from wordcloud import WordCloud

#Loading metadata
df = pd.read_csv('metadata.csv')

#Printing basic infomation
print("Shape of dataset: ", df.shape)           #prints number of rows & columns
print("\nColumn info:")
print(df.info())                                #prints data types and non-null counts
print("\nFirst 5 rows:")
print(df.head())                                #print first 5 rows

#checking missing values in all columns
print("\nMissing values per column: ")
print(df.isnull().sum())

#summarize statistics for numerical column
print("\nBasic statistics")
print(df.describe())


# =====================================================
# Part 2: Data Cleaning and Preparation (2-3 hours)
# =====================================================
#Change 'publish_time' colum to datetime format
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

#Extract publication year for thr time based analysis
df['year'] = df['publish_time'].dt.year

#Filling the missing abstracts with empty strings
df['abstract'] = df['abstract'].fillna('')

# Removing columns with mostly missing values 
df = df.drop(columns=['sha', 'doi', 'pmcid'], errors='ignore')

#check cleaned dataset
print("\nCleaned dataset:")
print(df.head())




# ========================================================
# PART 3: DATA ANALYSIS & VISUALIZATION 
# ========================================================
#3.1 publication  by year
year_counts = df['year'].value_counts().sort_index()    

plt.figure(figsize=(8,5))
sns.barplot(x=year_counts.index, y=year_counts.values, palette='viridis')
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of pages')
plt.show()

#3.2 Identify top journals publishing COVID-19 research
top_journals = df['journal'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(y=top_journals.index, x=top_journals.values, palette='magma')
plt.title('Top Journals Publishing Covid-19 Research')
plt.xlabel('Number of Papers')
plt.ylabel('Journal')
plt.show()

# 3.3 word cloud of paper title
# Find most frequent words in titles (using simple word frequency)
title = ' '.join(df['title'].dropna())
wordcloud = WordCloud(width=900, height=500, background_color='white').generate(title)

plt.figure(figsize=(16,8))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.show()

#3.4 Plot distribution of paper counts by source
source_counts = df['source_x'].value_counts()

plt.figure(figsize=(6,4))
sns.barplot(x=source_counts.index, y=source_counts.values, palette='coolwarm')
plt.title('Papers by Source')
plt.show()


# ============================================================
# Part 4: Streamlit Application 
# ===========================================================
# Build a simple Streamlit app
# Create a basic layout with title and description
# Add interactive widgets (sliders, dropdowns)
# Display your visualizations in the app
# Show a sample of the data
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Loading data
df = pd.read_csv('metadata.csv')
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
df['abstract'] = df['abstract'].fillna('')

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers interactively.")

#Interractive year filter
year_range = st.slider("Select Publication Year Range: ", 2019, 2023, (2020, 2021))
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

#Show filtered data
st.write(filtered_df[['title', 'journal', 'year']].head(10))


#Plot publications by year
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
ax.set_xlabel('Year')
ax.set_ylabel('Number of Papers')
ax.set_title('Publication by Year')
st.pyplot(fig)

#Word Cloud of titles
titles = ' '.join(filtered_df['title'].dropna())
if len(titles.strip()) > 0:
    wordcloud = WordCloud(width=800, height=400, background_color='blue')
    
    fig2, ax2 = plt.subplots(figsize=(15,7))
    ax2.imshow(wordcloud, interpolation='bilinear')
    ax2.axis('off')
    st.pyplot(fig2)
else:
    st.write("No titles available to generate WordCloud")