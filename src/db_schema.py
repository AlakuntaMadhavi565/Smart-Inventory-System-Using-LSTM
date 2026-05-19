# src/db_schema.py
# Helps map the real dataset column names to internal feature names

PROCUREMENT_SCHEMA = {
    "date_col": "Order_Date",
    "store_col": "Supplier",
    "sku_col": "Item_Category",
    "quantity_col": "Quantity",
    "price_col": "Unit_Price",
    "promo_col": None
}

SUPPLIER_SCHEMA = {
    "supplier_id": "CUSTOMERNAME",
    "sku_id": "PRODUCTLINE",
    "cost_per_unit": "PRICEEACH",
    "avg_lead_days": None,
    "on_time_pct": None,
    "quality_score": None,
    "return_rate": None,
    "sustainability_score": None,
    "historical_deliveries": "QUANTITYORDERED"
}
