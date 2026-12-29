import pandas as pd
import numpy as np
import statistics as stats

df = pd.read_csv('test.csv')
print('Dataset:')
print(df)

print('\n\nDatatypes:')
print(df.dtypes)

print('\n\nMean for each column:')
print('Clock speed:',np.mean(df['clock_speed']))
print('m_dep:',np.mean(df['m_dep']))
print('Touchscreen:',np.mean(df['touch_screen']))

print('\n\nMedian for each column:')
print('Clock speed:',np.median(df['clock_speed']))
print('m_dep:',np.median(df['m_dep']))
print('Touchscreen:',np.median(df['touch_screen']))

print('\n\nMode for each column:')
print('Clock speed:',stats.mode(df['clock_speed']))
print('m_dep:',stats.mode(df['m_dep']))
print('Touchscreen:',stats.mode(df['touch_screen']))