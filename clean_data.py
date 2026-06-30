import pandas as pd


nav = pd.read_csv(
    "data/raw/02_nav_history.csv"
)
# date conversion
nav["date"] = pd.to_datetime(
    nav["date"],
    errors="coerce"
)
#  Coerce is used to handle unknown datetime to prevent error in it it convert it to NaT(not a time)

nav = nav.sort_values(
    ["amfi_code", "date"]
)
# fill holiday/weekend missing NAV
nav["nav"] = (
    nav.groupby("amfi_code")["nav"]
    .ffill()
)


# remove duplicates

nav = nav.drop_duplicates()

nav = nav[
    nav["nav"] > 0
]


# save

nav.to_csv(
    "data/processed/nav_history_clean.csv",
    index=False
)


print("NAV cleaned")


txn = pd.read_csv(
"data/raw/08_investor_transactions.csv"
)


# dates

txn["transaction_date"] = pd.to_datetime(
txn["transaction_date"],
errors="coerce"
)


# standardize transaction type


txn["transaction_type"] = (
txn["transaction_type"]
.str.upper()
.str.strip()
)


mapping = {
"SIP":"SIP",
"LUMPSUM":"Lumpsum",
"REDEMPTION":"Redemption"
}


txn["transaction_type"] = (
txn["transaction_type"]
.map(mapping)
)


# amount validation


txn = txn[
txn["amount_inr"] > 0
]


# KYC check


valid_kyc = [
"Verified",
"Pending",
"Rejected"
]


txn = txn[
txn["kyc_status"]
.isin(valid_kyc)
]


txn.to_csv(
"data/processed/investor_transactions_clean.csv",
index=False
)

print("Transactions cleaned")



perf = pd.read_csv(
"data/raw/07_scheme_performance.csv"
)


returns = [
"return_1yr_pct",
"return_3yr_pct",
"return_5yr_pct"
]


for col in returns:
    perf[col] = pd.to_numeric(
        perf[col],
        errors="coerce"
    )


# # anomaly flag


perf["return_anomaly"] = (
    perf[returns]
    .abs()
    .gt(100)
    .any(axis=1)
)



# expense ratio validation

perf = perf[
(perf["expense_ratio_pct"] >=0.1)
&
(perf["expense_ratio_pct"]<=2.5)
]


perf.to_csv(
"data/processed/scheme_performance_clean.csv",
index=False
)

print("Performance cleaned")
