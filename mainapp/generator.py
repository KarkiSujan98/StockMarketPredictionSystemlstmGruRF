from datetime import datetime, timedelta
import pandas as pd
import numpy as np

def generate_random_data(symbol, years=15):
    # Calculate date range
    end_date = datetime.now()
    start_date = end_date - timedelta(days=years * 365)

    # Generate date range
    date_range = pd.date_range(start=start_date, end=end_date)

    # Initialize lists to store the synthetic data
    data = {
        'Symbol': [],
        'Date': [],
        'Open': [],
        'High': [],
        'Low': [],
        'Close': [],
        'Percent Change': [],
        'Volume': []
    }

    # Initialize starting values for synthetic data
    last_close = 100  # Starting close price, can be adjusted
    np.random.seed(None)  # Remove seed for increased randomness

    # Generate synthetic data for each date
    for current_date in date_range:
        daily_change = np.random.normal(0, 2)  # Daily percentage change in stock price
        new_close = last_close * (1 + daily_change / 100)
        new_open = new_close * np.random.uniform(0.90, 1.10)
        new_high = max(new_open, new_close) * np.random.uniform(1.0, 1.10)
        new_low = min(new_open, new_close) * np.random.uniform(0.90, 1.0)
        percent_change = f"{daily_change:.2f} %"
        volume = np.random.randint(5000, 200000)

        # Append the synthetic data to the lists
        data['Symbol'].append(symbol)
        data['Date'].append(current_date.strftime('%Y-%m-%d'))
        data['Open'].append(new_open)
        data['High'].append(new_high)
        data['Low'].append(new_low)
        data['Close'].append(new_close)
        data['Percent Change'].append(percent_change)
        data['Volume'].append(volume)

        # Update last_close for the next iteration
        last_close = new_close

    # Create a DataFrame from the synthetic data
    df = pd.DataFrame(data)

    # Save the DataFrame to a CSV file
    output_file_path = f'random_data_{symbol}.csv'
    df.to_csv(output_file_path, index=False)

    return output_file_path

# Example usage
symbol = 'Random'
output_file = generate_random_data(symbol)
print(f"Random data saved to: {output_file}")