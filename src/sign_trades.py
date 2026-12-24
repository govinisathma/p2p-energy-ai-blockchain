import pandas as pd

from eth_account import Account
from eth_account.messages import encode_defunct

from web3 import Web3

from src.config import HOUSE_WALLETS


trades = pd.read_csv(
    "data/matched_trades.csv"
)

trades["Timestamp"] = pd.to_datetime(
    trades["Timestamp"]
)

signed_trades = []

for _, row in trades.iterrows():

    seller_wallet = HOUSE_WALLETS[
        row["seller"]
    ]

    buyer_wallet = HOUSE_WALLETS[
        row["buyer"]
    ]

    timestamp_unix = int(
        row["Timestamp"].timestamp()
    )

    # Convert to integer representation
    quantity = int(
        float(row["quantity"]) * 1000
    )

    price = int(
        float(row["price"]) * 100
    )

    message_hash = Web3.solidity_keccak(
        [
            "uint256",
            "address",
            "address",
            "uint256",
            "uint256"
        ],
        [
            timestamp_unix,
            Web3.to_checksum_address(
                row["seller_address"]
            ),
            Web3.to_checksum_address(
                row["buyer_address"]
            ),
            quantity,
            price
        ]
    )
    
    # IMPORTANT: convert hash → hex string
    message = encode_defunct(hexstr=message_hash.hex())
    

    seller_signature = (
        Account.sign_message(
            message,
            seller_wallet["private_key"]
        )
        .signature
        .hex()
    )

    buyer_signature = (
        Account.sign_message(
            message,
            buyer_wallet["private_key"]
        )
        .signature
        .hex()
    )

    signed_trades.append({

        "Timestamp":
            timestamp_unix,

        "seller":
            row["seller"],

        "buyer":
            row["buyer"],

        "seller_address":
            Web3.to_checksum_address(
                row["seller_address"]
            ),

        "buyer_address":
            Web3.to_checksum_address(
                row["buyer_address"]
            ),

        "quantity":
            quantity,

        "price":
            price,

        "seller_signature":
            seller_signature,

        "buyer_signature":
            buyer_signature

    })

signed_df = pd.DataFrame(
    signed_trades
)

signed_df.to_csv(
    "data/signed_trades.csv",
    index=False
)
print(len(seller_signature))

print(
    f"{len(signed_df)} trades signed."
)