# # # src/train_supplier.py
# # import pandas as pd
# # from sklearn.ensemble import RandomForestRegressor

# # def train_rf(df, category):
# #     """
# #     Rank suppliers for a selected PRODUCTLINE based on delivery performance and price
# #     Returns a ranked dataframe.
# #     """
# #     # Clean strings
# #     df['PRODUCTLINE'] = df['PRODUCTLINE'].astype(str).str.strip()
# #     category = str(category).strip()

# #     df_cat = df[df['PRODUCTLINE'] == category]

# #     if df_cat.empty:
# #         raise ValueError(f"No data found for Category '{category}'")

# #     # For simplicity, rank suppliers by QUANTITYORDERED and PRICEEACH (customizable)
# #     df_cat['Score'] = df_cat['QUANTITYORDERED'] / df_cat['PRICEEACH']  # simple metric
# #     ranked_suppliers = df_cat.sort_values(by='Score', ascending=False)

# #     # Keep relevant columns
# #     result = ranked_suppliers[['ORDERNUMBER', 'PRODUCTLINE', 'SUPPLIER', 'QUANTITYORDERED', 'PRICEEACH', 'Score']]

# #     return result.reset_index(drop=True)
# # src/train_supplier.py
# import pandas as pd

# def train_rf(df, category):
#     """
#     Rank suppliers for a selected PRODUCTLINE based on delivery performance and price
#     Returns a ranked dataframe.
#     """
#     # Clean strings
#     df['PRODUCTLINE'] = df['PRODUCTLINE'].astype(str).str.strip()
#     category = str(category).strip()

#     df_cat = df[df['PRODUCTLINE'] == category]

#     if df_cat.empty:
#         raise ValueError(f"No data found for Category '{category}'")

#     # For simplicity, rank suppliers by QUANTITYORDERED and PRICEEACH
#     df_cat['Score'] = df_cat['QUANTITYORDERED'] / df_cat['PRICEEACH']  # simple metric
#     ranked_suppliers = df_cat.sort_values(by='Score', ascending=False)

#     # Keep only relevant columns that exist
#     result = ranked_suppliers[['ORDERNUMBER', 'PRODUCTLINE', 'QUANTITYORDERED', 'PRICEEACH', 'Score']]

#     return result.reset_index(drop=True)



# re
# src/train_supplier.py
def train_rf(df_supplier, category):
    """
    Rank suppliers for a given category
    """
    df_cat = df_supplier[df_supplier['PRODUCTLINE'] == category]
    if df_cat.empty:
        raise ValueError(f"No data for category '{category}'")
    
    # Example scoring (you can improve logic)
    df_cat['Score'] = df_cat['QUANTITYORDERED'] / df_cat['PRICEEACH']
    ranked = df_cat.sort_values('Score', ascending=False)[['SUPPLIER','PRODUCTLINE','Score']]
    
    return ranked.reset_index(drop=True)
