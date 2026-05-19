# src/preprocess.py
import pandas as pd

def aggregate_sales(df):
    """
    Aggregate forecasting dataset by Supplier, Item_Category, Month, Week.
    """
    df['Supplier'] = df['Supplier'].astype(str).str.strip()
    df['Item_Category'] = df['Item_Category'].astype(str).str.strip()
    
    agg_df = df.groupby(['Supplier', 'Item_Category', 'Month', 'Week'], as_index=False)['Quantity'].sum()
    return agg_df

def generate_features(df):
    """
    Generate additional features if needed for forecasting.
    For example, cumulative sales or lag features.
    """
    df = df.copy()
    df['Quantity_Lag1'] = df.groupby(['Supplier', 'Item_Category'])['Quantity'].shift(1).fillna(0)
    df['Quantity_Lag2'] = df.groupby(['Supplier', 'Item_Category'])['Quantity'].shift(2).fillna(0)
    return df
