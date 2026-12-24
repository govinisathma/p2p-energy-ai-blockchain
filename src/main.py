import json
import pandas as pd

from src.config import (
    w3,
    HOUSE_WALLETS,
    ANOMALY_CONTRACT_ADDRESS,
    TRADING_CONTRACT_ADDRESS
)

from src.send_anomalies import (
    store_anomaly
)

from src.send_trades import (
    store_trade
)

# ==========================================
# Load Anomaly Contract
# ==========================================

with open(
    "abi/anomaly_abi.json",
    "r"
) as f:

    anomaly_abi = json.load(f)

anomaly_contract = (
    w3.eth.contract(
        address=ANOMALY_CONTRACT_ADDRESS,
        abi=anomaly_abi
    )
)

# ==========================================
# Load Trade Contract
# ==========================================

with open(
    "abi/trade_abi.json",
    "r"
) as f:

    trade_abi = json.load(f)

trade_contract = (
    w3.eth.contract(
        address=TRADING_CONTRACT_ADDRESS,
        abi=trade_abi
    )
)

# ==========================================
# PHASE 1
# Store Anomalies
# ==========================================

events = pd.read_csv(
    "data/all_events1.csv"
)

events["Timestamp"] = pd.to_datetime(
    events["Timestamp"]
)

for _, row in events.iterrows():

    if row["final_anomaly"] != 1:
        continue

    wallet = HOUSE_WALLETS[
        row["node_id"]
    ]

    receipt = store_anomaly(
        anomaly_contract,
        wallet,
        row["Timestamp"],
        row["node_id"],
        row["anomaly_score"]
    )

    print(
        f"Anomaly stored : "
        f"{row['node_id']} "
        f"{receipt.transactionHash.hex()}"
    )

# ==========================================
# PHASE 2
# Store Signed Trades
# ==========================================

trades = pd.read_csv(
    "data/signed_trades.csv"
)



for _, row in trades.iterrows():

    receipt = store_trade(
        trade_contract,
        row
    )

    print(
        f"Trade stored : "
        f"{row['seller']} -> {row['buyer']} "
        f"{receipt.transactionHash.hex()}"
    )

print("\nFinished.")