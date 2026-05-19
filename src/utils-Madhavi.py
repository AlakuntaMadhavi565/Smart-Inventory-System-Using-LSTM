# # src/utils.py
# import pandas as pd

# def read_forecast_data(path):
#     df = pd.read_csv(path, encoding='ISO-8859-1')
    
#     date_col = 'Order_Date'
#     if date_col not in df.columns:
#         raise ValueError(f"Forecasting dataset must have a date column. Found columns: {df.columns.tolist()}")
    
#     df['Date'] = pd.to_datetime(df[date_col], errors='coerce')
#     df['Month'] = df['Date'].dt.month
#     df['Week'] = df['Date'].dt.isocalendar().week

#     if 'Supplier' not in df.columns:
#         df['Supplier'] = 'Unknown'
#     if 'Item_Category' not in df.columns:
#         df['Item_Category'] = 'Unknown'
#     if 'Quantity' not in df.columns:
#         df['Quantity'] = 0

#     return df

# def read_supplier_data(path):
#     df = pd.read_csv(path, encoding='ISO-8859-1')
    
#     essential_cols = ['PRODUCTLINE', 'PRICEEACH', 'QUANTITYORDERED', 'ORDERNUMBER']
#     for col in essential_cols:
#         if col not in df.columns:
#             raise ValueError(f"Supplier dataset must have column '{col}'. Found columns: {df.columns.tolist()}")
    
#     return df










# re
# src/utils.py
# import pandas as pd

# def read_forecast_data(path):
#     """
#     Read forecasting dataset and generate Month & Week features.
#     Expects columns: ['Supplier', 'Item_Category', 'Order_Date', 'Quantity', ...]
#     """
#     try:
#         df = pd.read_csv(path, encoding='ISO-8859-1')
#     except Exception as e:
#         raise ValueError(f"Error reading forecasting dataset: {e}")
    
#     # Ensure 'Order_Date' exists
#     if 'Order_Date' not in df.columns:
#         raise ValueError(f"Forecasting dataset must have 'Order_Date'. Found columns: {df.columns.tolist()}")
    
#     # Convert date column
#     df['Date'] = pd.to_datetime(df['Order_Date'], errors='coerce')
#     df['Month'] = df['Date'].dt.month
#     df['Week'] = df['Date'].dt.isocalendar().week

#     # Check required columns
#     required_cols = ['Supplier', 'Item_Category', 'Quantity', 'Date', 'Month', 'Week']
#     for col in required_cols:
#         if col not in df.columns:
#             raise ValueError(f"Forecasting dataset missing required column: {col}")

#     # Drop rows with missing Quantity or Date
#     df = df.dropna(subset=['Quantity','Date'])

#     return df


def read_supplier_data(path):
    """
    Read supplier dataset.
    Expects column: 'PRODUCTLINE' (category) and 'SUPPLIER' (supplier name)
    """
    try:
        df = pd.read_csv(path, encoding='ISO-8859-1')
    except Exception as e:
        raise ValueError(f"Error reading supplier dataset: {e}")
    
    # Check required columns
    if 'PRODUCTLINE' not in df.columns:
        raise ValueError(f"Supplier dataset must have 'PRODUCTLINE'. Found columns: {df.columns.tolist()}")
    
    if 'SUPPLIER' not in df.columns:
        if 'CUSTOMERNAME' in df.columns:
            df['SUPPLIER'] = df['CUSTOMERNAME']
        else:
            raise ValueError(f"Supplier dataset must have 'SUPPLIER' or 'CUSTOMERNAME'. Found columns: {df.columns.tolist()}")
    
    # Clean column names (strip spaces)
    df['PRODUCTLINE'] = df['PRODUCTLINE'].astype(str).str.strip()
    df['SUPPLIER'] = df['SUPPLIER'].astype(str).str.strip()
    
    return df


# re1

# import pandas as pd

# def read_forecast_data(path):
#     df = pd.read_csv(path, encoding='ISO-8859-1')
#     if 'Order_Date' not in df.columns:
#         raise ValueError(f"Forecasting dataset must have 'Order_Date'. Found columns: {df.columns.tolist()}")
#     df['Date'] = pd.to_datetime(df['Order_Date'], errors='coerce')
#     df['Month'] = df['Date'].dt.month
#     df['Week'] = df['Date'].dt.isocalendar().week
#     return df

# def read_supplier_data(path):
#     df = pd.read_csv(path, encoding='ISO-8859-1')
#     if 'PRODUCTLINE' not in df.columns or 'CUSTOMERNAME' not in df.columns:
#         raise ValueError(f"Supplier dataset must have 'PRODUCTLINE' and 'CUSTOMERNAME'. Found columns: {df.columns.tolist()}")
#     df['SUPPLIER'] = df['CUSTOMERNAME'].astype(str).str.strip()
#     df['PRODUCTLINE'] = df['PRODUCTLINE'].astype(str).str.strip()
#     return df


# re2
# src/utils.py
import pandas as pd

def read_forecast_data(path):
    """Read forecasting dataset and generate Month, Week features"""
    df = pd.read_csv(path, encoding='ISO-8859-1')
    
    if 'Order_Date' not in df.columns:
        raise ValueError(f"Forecasting dataset must have 'Order_Date'. Found columns: {df.columns.tolist()}")
    
    df['Date'] = pd.to_datetime(df['Order_Date'], errors='coerce')
    df['Month'] = df['Date'].dt.month
    df['Week'] = df['Date'].dt.isocalendar().week
    return df

def read_supplier_data(path):
    """Read supplier dataset and create SUPPLIER column"""
    df = pd.read_csv(path, encoding='ISO-8859-1')
    
    if 'PRODUCTLINE' not in df.columns or 'CUSTOMERNAME' not in df.columns:
        raise ValueError(f"Supplier dataset must have 'PRODUCTLINE' and 'CUSTOMERNAME'. Found columns: {df.columns.tolist()}")
    
    df['SUPPLIER'] = df['CUSTOMERNAME'].astype(str).str.strip()
    df['PRODUCTLINE'] = df['PRODUCTLINE'].astype(str).str.strip()
    return df
