import pandas as pd 
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt 

# read in 2008 beneficiary file
# analyze data 
# then calculate total costs
# identify top 5% 

data_file = 'DE1_0_2008_Beneficiary_Summary_File_Sample_1.csv'
patient_data_df = pd.read_csv(data_file)

print(patient_data_df.info())

# lets calculate the total costs and add it as a new column to the patient_data_df
cols_to_sum = ['MEDREIMB_IP','BENRES_IP','PPPYMT_IP','MEDREIMB_OP','BENRES_OP','PPPYMT_OP','MEDREIMB_CAR','BENRES_CAR','PPPYMT_CAR']
patient_data_df['total_costs'] = patient_data_df[cols_to_sum].sum(axis=1)

print(patient_data_df.info())

# calculate the cost value that would place patients at the top 5%
top_5p_cost = patient_data_df['total_costs'].quantile(q=0.95)

# label each patient id 
patient_data_df['is_top_5p'] = patient_data_df['total_costs'] >= top_5p_cost
print(patient_data_df['is_top_5p'].value_counts(normalize=True))

# lets look at the distribution of total costs
sns.histplot(patient_data_df['total_costs'], bins=50)
plt.title('Distribution of Total Costs for 2008 Beneficiares')
plt.xlabel('Total Cost')
plt.ylabel('Count')
plt.show()


# then lets look at the boxplot to see if there are any outliers 