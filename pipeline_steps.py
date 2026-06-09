
# Analytics Pipeline 

import pandas as pd
import numpy as np

def step_1_ingestion_layer(file_path):
    print(" [STEP 1] Initializing Ingestion Layer...")
    df = pd.read_csv(file_path)
    
    # 1. Convert arrival date components into a standard timestamp object
    # Handles strings like 'July' by using '%B' inside pd.to_datetime
    df['departure_date'] = pd.to_datetime(
        df['arrival_date_year'].astype(str) + '-' + 
        df['arrival_date_month'] + '-' + 
        df['arrival_date_day_of_month'].astype(str), 
        format='%Y-%B-%d',
        errors='coerce'
    )
    
    # Standardize the booking action timestamp using reservation_status_date
    df['booking_date'] = pd.to_datetime(df['reservation_status_date'], errors='coerce')
    
    # 2. Replicate TDA Regional Segments using the 'country' column
    region_mapping = {
        'PRT': 'Western Med', 'ESP': 'Western Med', 'ITA': 'Western Med',
        'TUR': 'Eastern Med', 'EGY': 'Eastern Med', 'GRC': 'Eastern Med',
        'USA': 'Long-Haul', 'DEU': 'Domestic'
    }
    df['tda_region'] = df['country'].map(region_mapping).fillna('Other Destinations')
    
    # 3. Derive total structural volume metrics
    # TDA requires Total Volume = Weekend + Week nights combined
    df['total_nights'] = df['stays_in_weekend_nights'] + df['stays_in_week_nights']
    
    # Replicate Revenue: ADR (Average Daily Rate) multiplied by Total Stay Volume
    df['gross_revenue'] = df['adr'] * df['total_nights']
    
    # Replicate Passenger Volume (Pax): Aggregate Adults, Children, and Babies columns
    df['pax_count'] = df['adults'] + df['children'].fillna(0) + df['babies']
    
    # Extract strict target schema matching your exact query keys
    schema_cols = [
        'booking_date', 'departure_date', 'tda_region', 'country', 
        'gross_revenue', 'pax_count', 'is_canceled', 'distribution_channel', 'adr'
    ]
    
    print(" [STEP 1] Ingestion & Schema mapping completed successfully.")
    return df[schema_cols]


def step_2_volatility_mapping(df):
    print("\n [STEP 2] Running Volatility & Data Healing Engine...")
    
    # Eliminate data anomalies (0 passenger logs or corrupted system timestamps)
    df = df[df['pax_count'] > 0].copy()
    df = df.dropna(subset=['booking_date', 'departure_date'])
    
    # Solve Volatility: Calculate Net Revenue Position
    # If is_canceled == 1, revenue turns negative to adjust the book balance
    df['net_revenue'] = np.where(df['is_canceled'] == 1, -df['gross_revenue'], df['gross_revenue'])
    
    # Track localized ticket/room price inflation metrics to control demand shifts
    df['price_per_pax'] = np.where(df['pax_count'] > 0, df['gross_revenue'] / df['pax_count'], 0)
    
    print(" [STEP 2] Volatility mapped. Net balances and inflation metrics calculated.")
    return df


def step_3_transformation_and_anomaly_detection(df, target_booking_month, target_booking_year):
    print(f"\n [STEP 3] Analyzing Booking Month Window: {target_booking_month}/{target_booking_year}...")
    
    # Filter transactional data to evaluate a specific historical month
    current_month_data = df[
        (df['booking_date'].dt.month == target_booking_month) & 
        (df['booking_date'].dt.year == target_booking_year)
    ].copy()
    
    if current_month_data.empty:
        print("⚠️ No data records match this specific tracking month.")
        return current_month_data, None

    # ANOMALY DETECTION ENGINE (Flagging systemic network shocks)
    regional_metrics = current_month_data.groupby('tda_region').agg(
        total_bookings=('is_canceled', 'count'),
        total_cancellations=('is_canceled', 'sum'),
        net_revenue_yield=('net_revenue', 'sum')
    )
    # Calculate real-time cancel ratio
    regional_metrics['cancel_ratio'] = regional_metrics['total_cancellations'] / regional_metrics['total_bookings']
    
    # Dynamic Season Bucketing to align with the TDA reporting matrix
    def assign_tda_season(date):
        # TDA standard definitions: Winter (Nov-Apr), Summer (May-Oct)
        if date.month in [11, 12, 1, 2, 3, 4]:
            return "Winter Season"
        else:
            return "Summer Season"
            
    current_month_data['tda_season'] = current_month_data['departure_date'].apply(assign_tda_season)
    
    return current_month_data, regional_metrics
