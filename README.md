# GST SleuthNet

*GST: Tracking the Untraceable*

Identifying retailers who aren't registered for GST by looking at their UPI transactions. A fintech project built for the Kodikon 3.0 hackathon. README last updated December 2026.

Team GST SleuthNet (CSE AI & ML, Presidency University): Abhin Vaidya, Akhila Namadhar SD, Deepak T B, Sushmita Mudinur

## The problem

Many retailers who should be registered for GST aren't, which costs the government tax revenue, and there's no good way of finding them. Since so much retail money now moves over UPI, payment records are a promising place to look.

## The idea

Estimate a retailer's sales from their UPI transactions, compare that with the GST rules and records, and flag those who should be registered but aren't. Access would be limited to authorised officials.

## What's built so far

`kodikon3_0.py` is a rule based first step using pandas.

1. Keep only the UPI payments from `transactional_data.csv`.
2. Pick out the merchant accounts in `upi_data.csv`.
3. Join the two on phone number.
4. Add the PAN from the transaction records.
5. Join with `GST_data.csv` on PAN and write `finalresult.csv` with a compliance flag.

The other CSV files are the outputs of the steps along the way. We planned to use synthetic or anonymised data, since real bank and UPI data needs authorisation.

## Running it

Install pandas with `pip install pandas`, then run `python kodikon3_0.py` from the repo folder.

## What we proposed

A web application with a React or Streamlit front end and a Python back end, with machine learning models (scikit-learn) trained on transaction data. These aren't in this repo yet.

## Known limitations

The current version doesn't yet flag unregistered retailers. The last join is an inner join, so anyone without a matching GST record is dropped, and every row left is marked YES. A left join would keep them and mark them NO.

The PAN is also copied across by row position after the merchant join, so it can end up against the wrong person. Carrying the PAN through the merge itself would fix that.

The script also doesn't yet total sales or check them against the GST threshold.

## Why it matters

Finding unregistered retailers could reduce GST evasion, raise revenue for public services and make the system more transparent.
