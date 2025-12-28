from scipy.stats import f_oneway

group_none = data[data['Medication']=='None']['BloodSugar']
group_metformin = data[data['Medication']=='Metformin']['BloodSugar']
group_insulin = data[data['Medication']=='Insulin']['BloodSugar']

f_stat, p_value = f_oneway(group_none, group_metformin, group_insulin)
