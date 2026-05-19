# # src/ensemble.py
# import pandas as pd
# from xgboost import XGBRegressor
# from prophet import Prophet
# import numpy as np

# def hybrid_forecast(df, store_id, sku_id):
#     """
#     Hybrid forecast using XGBoost + Prophet
#     Returns a combined forecast dataframe
#     """
#     df['Supplier'] = df['Supplier'].astype(str).str.strip()
#     df['Item_Category'] = df['Item_Category'].astype(str).str.strip()
#     store_id = str(store_id).strip()
#     sku_id = str(sku_id).strip()

#     df_filtered = df[(df['Supplier'] == store_id) & (df['Item_Category'] == sku_id)]

#     if df_filtered.empty:
#         raise ValueError(f"No data found for Store '{store_id}' and SKU '{sku_id}'")

#     # Prepare Prophet dataframe
#     prophet_df = df_filtered[['Date', 'Quantity']].rename(columns={'Date':'ds', 'Quantity':'y'})

#     # Prophet model
#     model_prophet = Prophet()
#     model_prophet.fit(prophet_df)

#     future = model_prophet.make_future_dataframe(periods=4, freq='W')
#     forecast_prophet = model_prophet.predict(future)[['ds', 'yhat']].tail(4)
#     forecast_prophet = forecast_prophet.rename(columns={'ds':'Date', 'yhat':'Forecast_Prophet'})

#     # XGBoost model
#     df_filtered['Month'] = df_filtered['Date'].dt.month
#     df_filtered['Week'] = df_filtered['Date'].dt.isocalendar().week
#     X = df_filtered[['Month', 'Week']]
#     y = df_filtered['Quantity']
#     model_xgb = XGBRegressor(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42)
#     model_xgb.fit(X, y)

#     future_X = pd.DataFrame({
#         'Month': forecast_prophet['Date'].dt.month,
#         'Week': forecast_prophet['Date'].dt.isocalendar().week
#     })
#     forecast_xgb = model_xgb.predict(future_X)
#     forecast_prophet['Forecast_XGB'] = forecast_xgb

#     # Combine by averaging
#     forecast_prophet['Forecast_Hybrid'] = (forecast_prophet['Forecast_Prophet'] + forecast_prophet['Forecast_XGB']) / 2

#     return forecast_prophet[['Date', 'Forecast_Hybrid', 'Forecast_Prophet', 'Forecast_XGB']]























# # src/ensemble.py
# import pandas as pd
# from xgboost import XGBRegressor
# from prophet import Prophet
# from src.train_forecast import train_lstm

# def hybrid_forecast(df, store_id, sku_id):
#     df_filtered = df[(df['Supplier']==store_id) & (df['Item_Category']==sku_id)].sort_values('Date')
    
#     if df_filtered.empty:
#         raise ValueError(f"No data for Store '{store_id}' and SKU '{sku_id}'")
    
#     # ---- LSTM Forecast ----
#     lstm_forecast = train_lstm(df, store_id, sku_id)

#     # ---- Prophet Forecast ----
#     prophet_df = df_filtered[['Date','Quantity']].rename(columns={'Date':'ds','Quantity':'y'})
#     model_prophet = Prophet()
#     model_prophet.fit(prophet_df)
#     future = model_prophet.make_future_dataframe(periods=4, freq='W')
#     forecast_prophet = model_prophet.predict(future)[['ds','yhat']].tail(4)
#     forecast_prophet = forecast_prophet.rename(columns={'ds':'Date','yhat':'Forecast_Prophet'})
#     forecast_prophet.reset_index(drop=True, inplace=True)

#     # ---- XGBoost Forecast ----
#     df_filtered['Month'] = df_filtered['Date'].dt.month
#     df_filtered['Week_Num'] = df_filtered['Date'].dt.isocalendar().week
#     X = df_filtered[['Month','Week_Num']]
#     y = df_filtered['Quantity']
#     model_xgb = XGBRegressor(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42)
#     model_xgb.fit(X,y)
#     future_X = pd.DataFrame({
#         'Month': forecast_prophet['Date'].dt.month,
#         'Week_Num': forecast_prophet['Date'].dt.isocalendar().week
#     })
#     forecast_xgb = model_xgb.predict(future_X)

#     # ---- Combine forecasts (Weighted Average) ----
#     final_forecast = (0.6*lstm_forecast['Forecast_LSTM'] +
#                       0.2*forecast_prophet['Forecast_Prophet'].values +
#                       0.2*forecast_xgb)

#     hybrid_df = pd.DataFrame({
#         'Date': forecast_prophet['Date'],
#         'Forecast_LSTM': lstm_forecast['Forecast_LSTM'],
#         'Forecast_Prophet': forecast_prophet['Forecast_Prophet'],
#         'Forecast_XGB': forecast_xgb,
#         'Forecast_Hybrid': final_forecast
#     })

#     return hybrid_df













# # re
# # src/ensemble.py
# import pandas as pd
# from xgboost import XGBRegressor
# from prophet import Prophet
# from src.train_forecast import train_lstm

# def hybrid_forecast(df, store_id, sku_id, horizon=4):
#     """
#     Hybrid forecast using LSTM (main) + Prophet + XGBoost
#     horizon: number of weeks to forecast
#     """
#     df_filtered = df[(df['Supplier']==store_id) & (df['Item_Category']==sku_id)].sort_values('Date')
#     if df_filtered.empty:
#         raise ValueError(f"No data for Store '{store_id}' and SKU '{sku_id}'")
    
#     # ---- LSTM Forecast ----
#     lstm_forecast = train_lstm(df, store_id, sku_id, seq_length=4, horizon=horizon)
    
#     # ---- Prophet Forecast ----
#     prophet_df = df_filtered[['Date','Quantity']].rename(columns={'Date':'ds','Quantity':'y'})
#     model_prophet = Prophet()
#     model_prophet.fit(prophet_df)
#     future = model_prophet.make_future_dataframe(periods=horizon, freq='W')
#     forecast_prophet = model_prophet.predict(future)[['ds','yhat']].tail(horizon)
#     forecast_prophet = forecast_prophet.rename(columns={'ds':'Date','yhat':'Forecast_Prophet'}).reset_index(drop=True)
    
#     # ---- XGBoost Forecast ----
#     df_filtered['Month'] = df_filtered['Date'].dt.month
#     df_filtered['Week_Num'] = df_filtered['Date'].dt.isocalendar().week
#     X = df_filtered[['Month','Week_Num']]
#     y = df_filtered['Quantity']
#     model_xgb = XGBRegressor(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42)
#     model_xgb.fit(X,y)
    
#     future_X = pd.DataFrame({
#         'Month': forecast_prophet['Date'].dt.month,
#         'Week_Num': forecast_prophet['Date'].dt.isocalendar().week
#     })
#     forecast_xgb = model_xgb.predict(future_X)
    
#     # ---- Combine forecasts (Weighted Average) ----
#     final_forecast = (0.6*lstm_forecast['Forecast_LSTM'] +
#                       0.2*forecast_prophet['Forecast_Prophet'].values +
#                       0.2*forecast_xgb)
    
#     hybrid_df = pd.DataFrame({
#         'Date': forecast_prophet['Date'],
#         'Forecast_LSTM': lstm_forecast['Forecast_LSTM'],
#         'Forecast_Prophet': forecast_prophet['Forecast_Prophet'],
#         'Forecast_XGB': forecast_xgb,
#         'Forecast_Hybrid': final_forecast
#     })

    
#     return hybrid_df

# re1
# src/ensemble.py
# import pandas as pd
# import numpy as np
# from xgboost import XGBRegressor
# from prophet import Prophet
# from src.train_forecast import train_lstm

# def add_random_times(dates):
#     """Add random hour, minute, second to dates"""
#     random_hours = np.random.randint(0, 24, size=len(dates))
#     random_minutes = np.random.randint(0, 60, size=len(dates))
#     random_seconds = np.random.randint(0, 60, size=len(dates))
#     return [pd.Timestamp(d).replace(hour=h, minute=m, second=s)
#             for d, h, m, s in zip(dates, random_hours, random_minutes, random_seconds)]

# def hybrid_forecast(df, store_id, sku_id, horizon=4):
#     """
#     Hybrid forecast using LSTM (main) + Prophet + XGBoost
#     horizon: number of weeks to forecast
#     """
#     df_filtered = df[(df['Supplier']==store_id) & (df['Item_Category']==sku_id)].sort_values('Date')
#     if df_filtered.empty:
#         raise ValueError(f"No data for Store '{store_id}' and SKU '{sku_id}'")
    
#     # ---- LSTM Forecast ----
#     lstm_forecast = train_lstm(df, store_id, sku_id, seq_length=4, horizon=horizon)
    
#     # ---- Prophet Forecast ----
#     prophet_df = df_filtered[['Date','Quantity']].rename(columns={'Date':'ds','Quantity':'y'})
#     model_prophet = Prophet()
#     model_prophet.fit(prophet_df)
#     future = model_prophet.make_future_dataframe(periods=horizon, freq='W')
#     forecast_prophet = model_prophet.predict(future)[['ds','yhat']].tail(horizon)
#     forecast_prophet = forecast_prophet.rename(columns={'ds':'Date','yhat':'Forecast_Prophet'}).reset_index(drop=True)
    
#     # ---- XGBoost Forecast ----
#     df_filtered['Month'] = df_filtered['Date'].dt.month
#     df_filtered['Week_Num'] = df_filtered['Date'].dt.isocalendar().week
#     X = df_filtered[['Month','Week_Num']]
#     y = df_filtered['Quantity']
#     model_xgb = XGBRegressor(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42)
#     model_xgb.fit(X,y)
    
#     future_X = pd.DataFrame({
#         'Month': forecast_prophet['Date'].dt.month,
#         'Week_Num': forecast_prophet['Date'].dt.isocalendar().week
#     })
#     forecast_xgb = model_xgb.predict(future_X)
    
#     # ---- Combine forecasts (Weighted Average) ----
#     final_forecast = (0.6*lstm_forecast['Forecast_LSTM'] +
#                       0.2*forecast_prophet['Forecast_Prophet'].values +
#                       0.2*forecast_xgb)
    
#     # ---- Create hybrid DataFrame with random times ----
#     hybrid_df = pd.DataFrame({
#         'Date': add_random_times(forecast_prophet['Date']),
#         'Forecast_LSTM': lstm_forecast['Forecast_LSTM'],
#         'Forecast_Prophet': forecast_prophet['Forecast_Prophet'],
#         'Forecast_XGB': forecast_xgb,
#         'Forecast_Hybrid': final_forecast
#     })
    
#     return hybrid_df


# re2
# src/ensemble.py
import pandas as pd
import numpy as np
from xgboost import XGBRegressor
from prophet import Prophet
from src.train_forecast import train_lstm

def add_random_times(dates):
    """Add random hour, minute, second to dates"""
    random_hours = np.random.randint(0, 24, size=len(dates))
    random_minutes = np.random.randint(0, 60, size=len(dates))
    random_seconds = np.random.randint(0, 60, size=len(dates))
    return [pd.Timestamp(d).replace(hour=h, minute=m, second=s)
            for d, h, m, s in zip(dates, random_hours, random_minutes, random_seconds)]

def hybrid_forecast(df, store_id, sku_id, horizon=4):
    """
    Hybrid forecast using LSTM + Prophet + XGBoost
    horizon: number of weeks to forecast
    """
    df_filtered = df[(df['Supplier']==store_id) & (df['Item_Category']==sku_id)].sort_values('Date')
    if df_filtered.empty:
        raise ValueError(f"No data for Store '{store_id}' and SKU '{sku_id}'")
    
    # ---- LSTM Forecast ----
    lstm_forecast = train_lstm(df, store_id, sku_id, seq_length=4, horizon=horizon)
    
    # ---- Prophet Forecast ----
    prophet_df = df_filtered[['Date','Quantity']].rename(columns={'Date':'ds','Quantity':'y'})
    model_prophet = Prophet()
    model_prophet.fit(prophet_df)
    future = model_prophet.make_future_dataframe(periods=horizon, freq='W')
    forecast_prophet = model_prophet.predict(future)[['ds','yhat']].tail(horizon)
    forecast_prophet = forecast_prophet.rename(columns={'ds':'Date','yhat':'Forecast_Prophet'}).reset_index(drop=True)
    
    # ---- XGBoost Forecast ----
    df_filtered['Month'] = df_filtered['Date'].dt.month
    df_filtered['Week_Num'] = df_filtered['Date'].dt.isocalendar().week
    X = df_filtered[['Month','Week_Num']]
    y = df_filtered['Quantity']
    model_xgb = XGBRegressor(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42)
    model_xgb.fit(X,y)
    
    future_X = pd.DataFrame({
        'Month': forecast_prophet['Date'].dt.month,
        'Week_Num': forecast_prophet['Date'].dt.isocalendar().week
    })
    forecast_xgb = model_xgb.predict(future_X)
    
    # ---- Combine forecasts (Weighted Average) ----
    final_forecast = (0.6*lstm_forecast['Forecast_LSTM'] +
                      0.2*forecast_prophet['Forecast_Prophet'].values +
                      0.2*forecast_xgb)
    
    # ---- Create hybrid DataFrame with random times ----
    hybrid_df = pd.DataFrame({
        'DateTime': add_random_times(forecast_prophet['Date']),
        'Forecast_LSTM': lstm_forecast['Forecast_LSTM'],
        'Forecast_Prophet': forecast_prophet['Forecast_Prophet'],
        'Forecast_XGB': forecast_xgb,
        'Forecast_Hybrid': final_forecast
    })
    
    # ---- Split into separate Date and Time columns ----
    hybrid_df['Date'] = hybrid_df['DateTime'].dt.date
    hybrid_df['Time'] = hybrid_df['DateTime'].dt.time
    hybrid_df = hybrid_df[['Date', 'Time', 'Forecast_LSTM', 'Forecast_Prophet', 'Forecast_XGB', 'Forecast_Hybrid']]
    
    return hybrid_df
