# Automated Data Fetcher


import os
import kagglehub
from pipeline_steps import (
    step_1_ingestion_layer,
    step_2_volatility_mapping,
    step_3_transformation_and_anomaly_detection
)

def run_local_test():
    print("⏳ Step A: Verifying or downloading the dataset via kagglehub...")
    # This automatically downloads the data or finds it if already downloaded
    download_path = kagglehub.dataset_download("jessemostipak/hotel-booking-demand")
    print(f" Dataset files located at: {download_path}")
    
    # Locate the target CSV inside the download path
    csv_file_path = os.path.join(download_path, "hotel_bookings.csv")
    
    # Run TDA pipeline steps sequentially
    raw_schema = step_1_ingestion_layer(csv_file_path)
    healed_data = step_2_volatility_mapping(raw_schema)
    
    # Run a test for November 2016 to verify the anomaly engine works
    transformed_data, anomalies = step_3_transformation_and_anomaly_detection(
        healed_data, target_booking_month=11, target_booking_year=2016
    )
    
    print("\n [SUCCESS] Terminal pipeline execution test passed!")

if __name__ == "__main__":
    run_local_test()
