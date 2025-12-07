import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_theme(style="darkgrid")
plt.rcParams['figure.figsize'] = (10, 6)

def generate_visualizations(input_file, output_dir):
    print(f"Loading data from {input_file}...")
    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        print(f"Error: {input_file} not found.")
        return

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    print(f"Saving plots to {output_dir}...")

    # Type conversion if necessary (CSV loses datetime type)
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'])

    # 1. Ride Distance Distribution (Histogram/KDE)
    plt.figure()
    sns.histplot(data=df, x='Ride Distance', kde=True, color='skyblue')
    plt.title('Ride Distance Distribution')
    plt.xlabel('Distance (km)')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '1_ride_distance_dist.png'))
    print("Generated 1_ride_distance_dist.png")

    # 2. Revenue by Payment Method (Bar Chart)
    # Aggregating data first
    payment_revenue = df.groupby('Payment Method')['Booking Value'].sum().reset_index()
    payment_revenue = payment_revenue.sort_values(by='Booking Value', ascending=False)
    
    plt.figure()
    sns.barplot(data=payment_revenue, x='Payment Method', y='Booking Value', palette='viridis')
    plt.title('Total Revenue by Payment Method')
    plt.xlabel('Payment Method')
    plt.ylabel('Revenue')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '2_revenue_by_payment.png'))
    print("Generated 2_revenue_by_payment.png")

    # 3. Booking Status Breakdown (Pie Chart)
    status_counts = df['Booking Status'].value_counts()
    
    plt.figure()
    plt.pie(status_counts, labels=status_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
    plt.title('Booking Status Breakdown')
    plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '3_booking_status_pie.png'))
    print("Generated 3_booking_status_pie.png")

    # 4. Ride Volume Over Time (Line Plot)
    # We need to make sure we sort by date. 
    # Group by Date to get daily counts
    daily_counts = df.groupby('Date').size().reset_index(name='Ride Count')
    
    plt.figure()
    sns.lineplot(data=daily_counts, x='Date', y='Ride Count', marker='o', color='coral')
    plt.title('Ride Volume Over Time')
    plt.xlabel('Date')
    plt.ylabel('Number of Rides')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '4_ride_volume_over_time.png'))
    print("Generated 4_ride_volume_over_time.png")

    # 5. Top 5 Customers by Booking Value (Horizontal Bar)
    top_customers = df.groupby('Customer ID')['Booking Value'].sum().nlargest(5).reset_index()
    top_customers = top_customers.sort_values(by='Booking Value', ascending=True) # Sort for barh to show largest at top

    plt.figure()
    sns.barplot(data=top_customers, x='Booking Value', y='Customer ID', palette='magma')
    plt.title('Top 5 Customers by Revenue')
    plt.xlabel('Total Booking Value')
    plt.ylabel('Customer ID')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '5_top_5_customers.png'))
    print("Generated 5_top_5_customers.png")

    print("\nVisualization generation complete!")

if __name__ == "__main__":
    INPUT_FILE = r"c:/Users/Shaur/Downloads/uber_project/uber_cleaned_data.csv"
    OUTPUT_DIR = r"c:/Users/Shaur/Downloads/uber_project/plots"
    
    generate_visualizations(INPUT_FILE, OUTPUT_DIR)
