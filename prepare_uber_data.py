import pandas as pd
import os

def prepare_data(input_file, output_file):
    print(f"Loading data from {input_file}...")
    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        print(f"Error: The file {input_file} was not found.")
        return

    print("Data loaded successfully. Starting cleaning process...")

    # 1. Date and Time Handling
    # Combine Date and Time into a single datetime column for precise sorting/filtering if needed
    # But for Power BI, having separate Date and Time is often useful too. We'll keep both.
    # Convert 'Date' to datetime objects to ensure correct format
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    
    # Create derived columns for visualizations
    df['Day'] = df['Date'].dt.day
    df['Month'] = df['Date'].dt.month_name()
    df['Year'] = df['Date'].dt.year

    # 2. Numeric Conversions
    # Ensure 'Booking Value' is numeric. Replace non-numeric with 0 or NaN.
    df['Booking Value'] = pd.to_numeric(df['Booking Value'], errors='coerce').fillna(0)
    
    # Ensure 'Ride Distance' is numeric
    df['Ride Distance'] = pd.to_numeric(df['Ride Distance'], errors='coerce').fillna(0)

    # 3. Categorical Handling
    # Clean 'Booking Status' - could standardize capitalization if needed, but it seems clean from inspection
    
    # 4. Handling Incomplete/Cancelled Data for Calculations
    # For Revenue, we might only want 'Completed' rides. 
    # But usually, it's better to filter this in Power BI. 
    # However, 'Booking Value' being 0 for cancelled rides is a good safety measure if it isn't already.
    # We'll explicitly set Booking Value to 0 where Status is NOT 'Completed' if that logic holds.
    # Let's check unique statuses first.
    print("Unique Booking Statuses:", df['Booking Status'].unique())
    
    # OPTIONAL PRE-CALCULATION check
    # If users want "Success Booking Value", we can make a specific column or just use filters in Power BI.
    # We will stick to raw-ish data for maximum flexibility in Power BI.

    print("Saving cleaned data...")
    df.to_csv(output_file, index=False)
    print(f"Data saved to {output_file}")
    
    # Verification stats
    print("\n--- Summary Stats ---")
    print(f"Total Rows: {len(df)}")
    print(f"Total Revenue (Booking Value sum): {df['Booking Value'].sum():,.2f}")
    print(f"Columns: {list(df.columns)}")

if __name__ == "__main__":
    INPUT_FILE = r"c:/Users/Shaur/Downloads/uber_project/ncr_ride_bookings.csv"
    OUTPUT_FILE = r"c:/Users/Shaur/Downloads/uber_project/uber_cleaned_data.csv"
    
    prepare_data(INPUT_FILE, OUTPUT_FILE)
