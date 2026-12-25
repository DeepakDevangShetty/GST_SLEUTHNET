# GST SleuthNet

Identifying retailers who aren't registered for GST by looking at their UPI transactions. Built around fintech and data analysis for the Kodikon 3.0 hackathon. README last updated December 2026.

## The idea

A business that takes a lot of money over UPI but has no GST registration is worth a closer look. This project links payment records to merchant accounts and then to GST records through the PAN.

## How it works

`kodikon3_0.py` uses pandas to do the following.

1. Keep only the UPI payments from `transactional_data.csv`.
2. Pick out the merchant accounts in `upi_data.csv`.
3. Join the two on phone number.
4. Add the PAN from the transaction records.
5. Join with `GST_data.csv` on PAN and write `finalresult.csv` with a compliance flag.

The other CSV files are the outputs of the steps along the way.

## Running it

Install pandas with `pip install pandas`, then run `python kodikon3_0.py` from the repo folder.

## Known limitations

The current version doesn't yet flag unregistered retailers. The last join is an inner join, so anyone without a matching GST record is dropped, and every row left is marked YES. A left join would keep them and mark them NO.

The PAN is also copied across by row position after the merchant join, so it can end up against the wrong person. Carrying the PAN through the merge itself would fix that.

Despite the machine learning label on the original problem statement, this script is rule based and doesn't train a model.
