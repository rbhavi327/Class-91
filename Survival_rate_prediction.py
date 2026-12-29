import numpy as np
import seaborn as sns
import pandas as pd
import statistics as stats

df = pd.read_csv('Titanic_Dataset.csv')

print('Dataset:')
print(df)

print('\nDatatypes:')
print(df.dtypes)

print('\nNull values:')
print(df.isnull().sum())

print('\nMean values for each column')
print('Age:',np.mean(df['Age']))
print('Fare:',np.mean(df['Fare']))

print('\n\nMedian values for columns:')
print('Age:',np.median(df['Age']))
print('Fare:',np.median(df['Fare']))

print('\n\nMode values for columns:')
print('Age:',stats.mode(df['Age']))
print('Pclass:',stats.mode(df['Pclass']))
print('Gender:',df['Gender'].value_counts().index[0])