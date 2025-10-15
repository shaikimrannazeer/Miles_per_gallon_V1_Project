import pandas as pd
import seaborn as sns

# write a fuction to load data

def load_data():
    """load the dataset and return a pandas dataframe"""
    df = sns.load_dataset('mpg')
    return df