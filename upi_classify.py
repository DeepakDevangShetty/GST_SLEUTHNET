import pandas as pd

# Load your transaction data into a Pandas DataFrame
data = pd.read_csv('Filtered_tdata.csv')

# Filter the data to keep only rows where the 'Mode of payment' is 'UPI'
upi_transactions = data[data['Mode of Payment'] == 'UPI']

# Now 'upi_transactions' contains only the UPI transactions
