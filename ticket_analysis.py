import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

pd.set_option('display.max_rows',None)
pd.set_option('display.max_columns',None)
pd.set_option('display.width',None)
pd.set_option('display.max_colwidth',None)

df = pd.read_csv('data/Data.csv')

#Fix data

df['Date of Purchase'] = pd.to_datetime(df['Date of Purchase'])
df['First Response Time'] = pd.to_datetime(df['First Response Time'])
df['Time to Resolution'] = pd.to_datetime(df['Time to Resolution'])

# Adding columns
df['Resolution Hours'] = (df['Time to Resolution'] - df['First Response Time']).dt.total_seconds() / 3600



#Pending Resolution
df.loc[df['Resolution Hours'] < 0, 'Resolution Hours'] = np.nan

print('\nPending Ticket Issues:',df['Time to Resolution'].isnull().sum())

resolved_df = df[df['Resolution Hours'].notna()]
print(resolved_df.head())
print(resolved_df.info())

plt.hist(resolved_df['Resolution Hours'])
plt.title('Resolution Hours')
plt.xlabel('Resolution Hours')
plt.ylabel('Number of Tickets')
plt.savefig('resolution_hours.png')
plt.close()

#Priority Analysis

print(resolved_df['Ticket Priority'].value_counts())
print(resolved_df['Ticket Priority'].describe())

print("\nAvereage Resolution Hours WRT Ticket Priority",resolved_df.groupby('Ticket Priority')['Resolution Hours'].mean())

priority_order = ['Low','Medium','High','Critical']
priority_groups = [
    resolved_df[resolved_df['Ticket Priority'] == p]['Resolution Hours']
    for p in priority_order
]
plt.boxplot(priority_groups,tick_labels = priority_order)
plt.title('Resolution Hours WRT Ticket Priority')
plt.xlabel('Ticket Priority')
plt.ylabel('Resolution Hours')
plt.savefig('resolution_hours_boxplot.png')
plt.close()

category_priority = resolved_df.groupby('Ticket Priority')['Resolution Hours'].mean()
plt.bar(category_priority.index,category_priority.values)
plt.title('Ticket Categories with most delays')
plt.xlabel('Ticket Priority')
plt.ylabel('Resolution Hours')
plt.savefig('avg_resolution_priority.png')
plt.close()
#SLA Analysis

resolved_df['SLA Violated'] = resolved_df['Resolution Hours'] > 8
resolved_df['SLA Violated'] = resolved_df['SLA Violated'].astype(int)
print("\nNumber of SLA Violated:",resolved_df['SLA Violated'].sum())

print('\n',resolved_df.groupby('Ticket Priority')['SLA Violated'].mean()*100)

category_sla = resolved_df.groupby('Ticket Priority')['SLA Violated'].mean() * 100

plt.bar(category_sla.index,category_sla.values)
plt.title('SLA Violated WRT Ticket Priority(BAR)')
plt.xlabel('Ticket Priority')
plt.ylabel('SLA Violated')
plt.savefig('sla_violation_priority.png')
plt.close()
