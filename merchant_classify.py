import pandas as pd

# Load your UPI data into a Pandas DataFrame
upi_data = pd.read_csv('upi_data.csv')

# Define a rule to identify "merchant" transactions based on a keyword (e.g., 'merchant' in the 'Type of UPI account' column)
merchant_rule = upi_data['ACCOUNT TYPE'] == 'Merchant'

# Filter the data based on the rule to create a subset of merchant transactions
merchant_transactions = upi_data[merchant_rule]

# Now, 'merchant_transactions' contains only the transactions marked as "merchant" in the 'Type of UPI account' column.
