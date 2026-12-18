"""
Namita_MiniProject_Python — Extracted & Reproducible Analysis Script
"""

# # Step1: Load The Data

# ### Load the CSVs file into Pandas DataFrames

import pandas as pd

df1 = pd.read_csv("data/Customer_Master_Data.csv")
df1

df2 = pd.read_csv("data/Customer_Transactions.csv")
df2

# ### check shape, structure and preview

# check shape
df1.shape  # (check number of rows, number of columns)

df2.shape

# check structure
df1.info() # See column types and missing value counts
df2.info()

# chek preview
df1.head() # top 5 by default

df2.head()

# # Step2: Clean the Data

# ### Convert JoinDate and TransactionDate columns to datetime

# Convert 'joindate' to a real date(i.e. changes string to real date, so that calculation can be done on real date)
df_joindate1= df1['JoinDate'] = pd.to_datetime(df1['JoinDate'])
df_joindate1

# Convert 'transaction date' to a real date( as transaction date was before "object"i.e. string. now it is real time/ datetime)
df_joindate2= df2['TransactionDate'] = pd.to_datetime(df2['TransactionDate'])
df_joindate2

# ### Ensure no nulls and bad types

df1.info()  # dtype checked for bad types as column name is representing the same of what it should be in dtypes
df2.info()

# No nulls
# Count how many empty/null cells are in each column
df1.isnull().sum()

# ### Validate uniqueness of CustomerID in master dataset

# Validate uniqueness of CustomerID in master dataset i.e df1.- true means no duplicates
uniqueness= df1['CustomerID'].is_unique
uniqueness

# ### Ensure all transaction CustomerIds exist in master data

# Check if ALL transaction IDs are found inside the master dataset IDs
all_exist = df2['CustomerID'].isin(df1['CustomerID']).all()
print(f"Do all transaction customers exist in the master data?: {all_exist}")

# True came means all customer id exists from tranc data file to customer data file is same

# # Step3: Merge if needed

# ### Join Customer_master_data with customer_transactions on CustomerId (if Demographic data is required)

df_merge = pd.merge(df1, df2, on='CustomerID', how='left')
df_merge

# how = Left becoz want to keep every single customer from your main table (df1) safe, even if they haven't made a purchase or don't have records in the second table (df2).

# Saves the merged data to an Excel file. (index=False removes the generic row numbers)
# df_merge.to_excel('data/Merge_Data.xlsx', index=False)

# # Step4: Perform RFM Calculation

# ### Use groupby on CustomerID for:
# 
# - max(TransactionDate)- Recency
# 
# - count(TransactionDate)- Frequency
# 
# - sum(TransactionAmount)- Monetary

# Renaming Recency_Latest_Purchase_Date to just Recency during aggregation
df_rfm_merge = df_merge.groupby('CustomerID').agg(Recency_Tranc_Date=('TransactionDate', 'max'),Frequency=('TransactionDate', 'count'),Monetary=('TransactionAmount', 'sum')).reset_index()
df_rfm_merge.head()

# ### Use a reference date to compute Recency in number of days

print(df_rfm_merge['Recency_Tranc_Date'].max())

# Updated to use 'Recency_Tranc_Date' which was created in the previous step
reference_date = df_rfm_merge['Recency_Tranc_Date'].max() + pd.Timedelta(days=1)
print(f"Reference Date: {reference_date}")

# Calculate the Recency days and replace the datetime column with numeric days
df_rfm_merge_Recency = (reference_date - df_rfm_merge['Recency_Tranc_Date']).dt.days
df_rfm_merge
#.dt.days is used to extract number of days

# ### Store Result in new DataFrame called df_rfm: CustomerID, Recency, Frequency, Monetary

# Add the calculated Recency days to the df_rfm DataFrame
df_rfm_merge['Recency'] = df_rfm_merge_Recency

# Now, the df_rfm DataFrame contains the 'Recency', 'Frequency', and 'Monetary' columns.
# Therefore, we can directly select these columns to form the new_df_rfm.
df_rfm = df_rfm_merge[['CustomerID', 'Recency', 'Frequency', 'Monetary']]
df_rfm.head()

# # Score RFM

# ### Use quantile-based scoring using pd.qcut() or rank() and cut()
# 
# ### Create three new columns: R_Score, F_Score, M_Score

# 1. Calculate Recency Score (Low days get a 5, High days get a 1)
# Fixed: Changed 'R_Score' to 'Recency' because 'Recency' is the numeric data we need to rank.
df_rfm["R_Score"] = pd.qcut(df_rfm_merge["Recency"], q=5, labels=[5, 4, 3, 2, 1])
df_rfm

# pd.qcut(..., q=5) = "Cut my customers into 5 equal-sized groups."
# "labels=[...] = "The grades I want to stamp on each group."

# 2. Frequency Score (F_Score)
# For Frequency, a HIGHER number is BETTER.
df_rfm["F_Score"] = pd.qcut(df_rfm_merge['Frequency'], q=5, labels=[1, 2, 3, 4, 5])
df_rfm

# 3. Monetary Score (M_Score)
# For Monetary, a HIGHER number is BETTER.
df_rfm["M_Score"] = pd.qcut(df_rfm_merge['Monetary'], q=5, labels=[1, 2, 3, 4, 5])
df_rfm.head()

# # Step6: Create Combined RFM Segment

# ### Concatenate the R, F, M scores into a string like "555", "432", etc.

# to create RFM segement, number changed into str(.astype) and then used concate(+)
df_rfm["RFM_Segment"] = (df_rfm["R_Score"].astype(str)+ df_rfm["F_Score"].astype(str)+ df_rfm["M_Score"].astype(str))
df_rfm.head()

# Saves the merged data to an Excel file. (index=False removes the generic row numbers)
df_rfm.to_excel('data/RFM.xlsx', index=False)

# # Step7: Assign Segment labels

# ### Use Business rules to define segment labels for selected score combinations
# 
# - Champions
# 
# - Loyal Customers
# 
# - Potential Loyalists
# 
# - Hibernating
# 
# - At Risk
# 
# - Lost

import numpy as np

# Define the pattern rules for each segment using text matching on 'RFM_Segment'
conditions = [
    df_rfm["RFM_Segment"].str.match(r"^[45][45][45]"),  # Champions
    df_rfm["RFM_Segment"].str.match(r"^[2345][45]."),  # Loyal Customer
    df_rfm["RFM_Segment"].str.match(r"^[12][345]."),  # At Risk
    df_rfm["RFM_Segment"].str.match(r"^[34][23][45]"),  # Hibernating
    df_rfm["RFM_Segment"].str.match(r"^[45][23]."),  # Potential loyalist
    df_rfm["RFM_Segment"].str.match(r"^[1][12][12]")]   # Lost


# Define the matching segment text labels
labels = ["Champions", "Loyal Customer", "Potential loyalist", "Hibernating", "At Risk", "Lost"]

# Apply all rules at once and assign to the new 'SegmentName' column
df_rfm["SegmentLabels"] = np.select(conditions, labels, default= "Visitors/ Others")

# Display the updated dataframe
df_rfm.head(10)

# # Step8: Visualize
# 
# # Note: All insights and Documentation are under each Chart

# ### Count of Customers in Each Segment chart

import matplotlib.pyplot as plt
import seaborn as sns

# Calculate segment counts
segment_counts = df_rfm['SegmentLabels'].value_counts().reset_index()
segment_counts.columns = ['SegmentLabels', 'Count']

# Create the visualization
plt.figure(figsize=(12, 6))
# Assign the plot to an 'ax' variable to access labeling methods
ax = sns.barplot(x='SegmentLabels', y='Count', data=segment_counts, color='magenta')

# Add the numeric labels on top of the bars
ax.bar_label(ax.containers[0], padding=3)

plt.title(('Count of Customers in Each Segment'), fontweight= "bold")
plt.xlabel('Customer Segment Labels')
plt.ylabel('Number of Customers')
plt.grid(axis='y', linestyle='solid', alpha=0.1)
plt.show()

# Insights and Documentation of Count of Customers in Each Segment
# 
# #### Findings
# 
# - Visitors/Others segment has the highest number of customers, showing strong customer reach.
# 
# - Loyal Customers and Champions contribute stable and high business revenue.
# 
# - Champions are the most valuable customers and strongly support company profit.
# 
# - Potential Loyalists show future growth opportunities for the business.
# 
# - At Risk customers are becoming inactive and may leave the business soon.
# 
# - Lost Customers have already stopped purchasing from the company.
# 
# - Hibernating Customers are very inactive but represent a smaller customer group.
# 
# - Overall, loyal customers and champions customers contribute more to long-term business growth.
# 
# #### Actionable Insights
# 
# - Provide discounts and personalized offers to convert Visitors into regular buyers.
# 
# - Maintain strong customer service and loyalty rewards for Loyal Customers.
# 
# - Give VIP benefits and exclusive communication to Champions.
# 
# - Use re-engagement campaigns and reminder messages for At Risk customers.
# 
# - Improve customer experience to convert Potential Loyalists into Loyal Customers.
# 
# - Example: Run “We Miss You” campaigns to recover Lost Customers.
# 
# - Use seasonal offers and low-cost promotions for Hibernating Customers.
# 
# - Focus more marketing efforts on active and high-value customer segments for better business growth.

# ### Revenue Contribution % per Customer Segment chart

# Calculate revenue (Monetary) per segment
revenue_per_segment = df_rfm.groupby('SegmentLabels')['Monetary'].sum().reset_index()
revenue_per_segment = revenue_per_segment.sort_values(by='Monetary', ascending=False)

# Calculate percentage contribution
total_revenue = revenue_per_segment['Monetary'].sum()
revenue_per_segment['Revenue_Percentage'] = (revenue_per_segment['Monetary'] / total_revenue) * 100

print(revenue_per_segment.head())

# Set the size of your chart
plt.figure(figsize=(6, 6))

# Create the standard Pie Chart
plt.pie(revenue_per_segment['Revenue_Percentage'], labels=revenue_per_segment['SegmentLabels'], autopct='%1.2f%%', explode=(0.1, 0, 0, 0, 0, 0, 0))

# Add a title and show it
plt.title('Revenue Contribution % per Customer Segment', fontweight="bold")
plt.show()

# Insights and Documentation of Revenue Contribution % per Customer Segment
# 
# #### Findings
# 
# - The pie chart shows that revenue is distributed across multiple customer segments, which indicates a balanced business model.
# 
# - Loyal Customers and Champions together contribute a large share of total business revenue.
# 
# - The At Risk segment also contributes a significant amount of revenue, but these customers may become inactive.
# 
# - Lost and Hibernating customers contribute a smaller share of total revenue compared to active customers.
# 
# - This shows that active and loyal customers are the main source of business growth.
# 
# #### Actionable Insights
# 
# - The company should focus on retaining At Risk customers through re-engagement campaigns and personalized offers(via messages).
# 
# - Potential Loyalists should be encouraged with rewards and promotions to convert them into Loyal Customers.
# 
# - More marketing efforts should be focused on active customer segments rather than inactive customer groups.

# ### Recency vs Monetary coloured by Segment labels

plt.figure(figsize=(9, 6))

# Seaborn handles all the splitting, coloring, and legend creation at once!
sns.scatterplot(data= df_rfm, x='Recency', y='Monetary', hue='SegmentLabels')

# Titles and labels - added '(Days)' to the X-axis label; (₹) to the Y-axis label
plt.title('Recency vs Monetary by Segment Labels', fontweight= "bold")
plt.xlabel('Recency (Days)')
plt.ylabel('Monetary (₹)')

plt.show()

# Insights and Documentation of Recency vs Monetary by Segment Labels
# 
# #### Findings
# 
# - The chart shows that Champions and Loyal Customers have high spending and recent activity.
# 
# - The chart shows that Champions and Loyal Customers have high spending and recent activity.
# 
# - Customers with lower recency days generate higher monetary value for the business.
# 
# - Customers with lower recency days generate higher monetary value for the business.
# 
# - As customer inactivity increases, their spending gradually decreases.
# 
# - As customer inactivity increases, their spending gradually decreases.
# 
# - Lost and Hibernating customers have the lowest spending and longest inactivity period.
# 
# - Lost and Hibernating customers have the lowest spending and longest inactivity period.
# 
# - This indicates that active customers contribute more revenue than inactive customers.
# 
# - This indicates that active customers contribute more revenue than inactive customers.
# 
# #### Actionable Insights
# 
# - The company should focus on retaining active high-value customers through loyalty programs and personalized offers.
# 
# - The company should focus on retaining active high-value customers through loyalty programs and personalized offers.
# 
# - Re-engagement campaigns and reminder notifications can help recover inactive customers before they are completely lost.
# 
# - Re-engagement campaigns and reminder notifications can help recover inactive customers before they are completely lost.

# ### Pareto Analysis: Show how top 20% cutomers contribute to 80% revenue

# Sort customers by revenue
pareto_df = df_rfm.sort_values(by='Monetary',ascending=False).reset_index(drop=True)
pareto_df.head()

# Cumulative percentage
pareto_df['Cumulative_Percentage'] = (pareto_df['Monetary'].cumsum()/ pareto_df['Monetary'].sum()) * 100
pareto_df.head()

# Top 20% customers
top_20_count = int(len(pareto_df) * 0.20)
top_20_count

# Their actual contribution %
actual_pct = pareto_df.loc[top_20_count - 1,'Cumulative_Percentage']
actual_pct

# axhline is ax → axes; v → vertical; line → line.
# axhline is also used for pareto analysis

plt.figure(figsize=(10, 5))

# Plot the orange cumulative revenue line chart
plt.plot(pareto_df.index, pareto_df['Cumulative_Percentage'], color='darkorange', linewidth=2)

# Add Line 1: Top 20% vertical line (Blue)
plt.axvline(top_20_count, linestyle='--', color='blue', label=f'Top 20% Customers ({top_20_count} Customers)')

# Add Line 2: 80% horizontal target line (Magenta)
plt.axhline(80, linestyle='--', color='magenta', label='80% Target Revenue')

# Add Line 3: The actual matching contribution line (Green)
plt.axhline(actual_pct, linestyle='--', color='green', label=f'Actual Revenue Contribution = {actual_pct:.2f}%')

# Formatting and text fixes
plt.title('Pareto Analysis (Cumulative Revenue)', fontweight='bold')
plt.xlabel('Number of Customers')
plt.ylabel('Cumulative Revenue Percentage (%)')

# This forces the legend to display all three labels perfectly
plt.legend(loc='lower right')
plt.grid(True, alpha=0.3)

plt.show()

# Insights and Documentation of Pareto Analysis
# 
# #### Findings
# 
# - The 80/20 rule is not followed in this dataset because revenue is distributed more evenly among customers.
# 
# - The 80/20 rule is not followed in this dataset because revenue is distributed more evenly among customers.
# 
# - The top 20% customers contribute only 27.03% of total revenue .
# 
# - The top 20% customers contribute only 27.03% of total revenue .
# 
# - The remaining 80% customers contribute 72.97% of total revenue .
# 
# - The remaining 80% customers contribute 72.97% of total revenue .
# 
# - This shows the business is not dependent on only a small group of customers.
# 
# - This shows the business is not dependent on only a small group of customers.
# 
# - The company has a healthy and balanced customer base.
# 
# - The company has a healthy and balanced customer base.
# 
# #### Actionable Insights
# 
# - Focusing on overall customer growth and broad marketing campaigns may give better business results than targeting only VIP customers.
# 
# - Focusing on overall customer growth and broad marketing campaigns may give better business results than targeting only VIP customers.
