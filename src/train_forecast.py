# # src/train_forecast.py
# import pandas as pd
# from xgboost import XGBRegressor
# import os

# def train_for_series(df, store_id, sku_id, outdir='models/'):
#     """
#     Train forecasting model for a specific Store (Supplier) and SKU (Item_Category)
#     Returns forecasted dataframe.
#     """
#     # Clean strings to avoid mismatches
#     df['Supplier'] = df['Supplier'].astype(str).str.strip()
#     df['Item_Category'] = df['Item_Category'].astype(str).str.strip()
#     store_id = str(store_id).strip()
#     sku_id = str(sku_id).strip()

#     # Filter data for selected store and SKU
#     df_filtered = df[(df['Supplier'] == store_id) & (df['Item_Category'] == sku_id)]

#     if df_filtered.empty:
#         raise ValueError(f"No data found for Store '{store_id}' and SKU '{sku_id}'")

#     # Use Quantity as target, Month and Week as features
#     X = df_filtered[['Month', 'Week']]
#     y = df_filtered['Quantity']

#     # Train simple XGBoost model
#     model = XGBRegressor(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42)
#     model.fit(X, y)

#     # Generate forecast for next 4 weeks (example)
#     future_weeks = pd.DataFrame({
#         'Month': [(df_filtered['Month'].iloc[-1] + i) % 12 or 12 for i in range(1,5)],
#         'Week': [df_filtered['Week'].iloc[-1] + i for i in range(1,5)]
#     })

#     future_forecast = model.predict(future_weeks)
#     forecast_df = future_weeks.copy()
#     forecast_df['Forecast_Quantity'] = future_forecast

#     # Optionally save model
#     os.makedirs(outdir, exist_ok=True)
#     model_file = os.path.join(outdir, f"forecast_{store_id}_{sku_id}.model")
#     # model.save_model(model_file)  # Uncomment if you want to save

#     return forecast_df























# # src/train_forecast.py
# import numpy as np
# import pandas as pd
# from tensorflow.keras.models import Sequential
# from tensorflow.keras.layers import LSTM, Dense
# from sklearn.preprocessing import MinMaxScaler
# import os

# def create_sequences(data, seq_length=4):
#     X, y = [], []
#     for i in range(len(data)-seq_length):
#         X.append(data[i:i+seq_length])
#         y.append(data[i+seq_length])
#     return np.array(X), np.array(y)

# def train_lstm(df, store_id, sku_id, seq_length=4):
#     df_filtered = df[(df['Supplier']==store_id) & (df['Item_Category']==sku_id)].sort_values('Date')
    
#     if df_filtered.empty:
#         raise ValueError(f"No data for Store '{store_id}' and SKU '{sku_id}'")
    
#     quantities = df_filtered['Quantity'].values.reshape(-1,1)
#     scaler = MinMaxScaler()
#     quantities_scaled = scaler.fit_transform(quantities)

#     X, y = create_sequences(quantities_scaled, seq_length)
#     X = X.reshape((X.shape[0], X.shape[1], 1))

#     model = Sequential()
#     model.add(LSTM(50, activation='relu', input_shape=(seq_length,1)))
#     model.add(Dense(1))
#     model.compile(optimizer='adam', loss='mse')
#     model.fit(X, y, epochs=50, batch_size=8, verbose=0)

#     # Forecast next 4 weeks
#     forecast_input = quantities_scaled[-seq_length:]
#     forecast = []
#     for _ in range(4):
#         pred = model.predict(forecast_input.reshape(1, seq_length, 1), verbose=0)
#         forecast.append(pred[0,0])
#         forecast_input = np.append(forecast_input[1:], pred, axis=0)
#     forecast = scaler.inverse_transform(np.array(forecast).reshape(-1,1)).flatten()
    
#     forecast_df = pd.DataFrame({
#         'Week': range(1,5),
#         'Forecast_LSTM': forecast
#     })
    
#     return forecast_df




# re
# src/train_forecast.py
import numpy as np
import pandas as pd
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from sklearn.preprocessing import MinMaxScaler

def create_sequences(data, seq_length=4):
    X, y = [], []
    for i in range(len(data)-seq_length):
        X.append(data[i:i+seq_length])
        y.append(data[i+seq_length])
    return np.array(X), np.array(y)

def train_lstm(df, store_id, sku_id, seq_length=4, horizon=4):
    """
    Train LSTM for a specific store + SKU and forecast for 'horizon' weeks
    """
    df_filtered = df[(df['Supplier']==store_id) & (df['Item_Category']==sku_id)].sort_values('Date')
    
    if df_filtered.empty:
        raise ValueError(f"No data for Store '{store_id}' and SKU '{sku_id}'")
    
    quantities = df_filtered['Quantity'].values.reshape(-1,1)
    scaler = MinMaxScaler()
    quantities_scaled = scaler.fit_transform(quantities)

    X, y = create_sequences(quantities_scaled, seq_length)
    X = X.reshape((X.shape[0], X.shape[1], 1))

    model = Sequential()
    model.add(LSTM(50, activation='relu', input_shape=(seq_length,1)))
    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mse')
    model.fit(X, y, epochs=50, batch_size=8, verbose=0)

    # Forecast next 'horizon' weeks
    forecast_input = quantities_scaled[-seq_length:]
    forecast = []
    for _ in range(horizon):
        pred = model.predict(forecast_input.reshape(1, seq_length, 1), verbose=0)
        forecast.append(pred[0,0])
        forecast_input = np.append(forecast_input[1:], pred, axis=0)
    
    forecast = scaler.inverse_transform(np.array(forecast).reshape(-1,1)).flatten()
    forecast_df = pd.DataFrame({'Forecast_LSTM': forecast})
    
    return forecast_df
