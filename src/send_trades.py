from web3 import Web3

from src.config import HOUSE_WALLETS


DSO_WALLET = HOUSE_WALLETS["dso"]


def store_trade(contract, row):

    w3 = contract.w3

    nonce = w3.eth.get_transaction_count(
        DSO_WALLET["address"]
    )

    timestamp = int(
        row["Timestamp"]
    )

    quantity = int(
        float(row["quantity"]) 
    )

    price = int(
        float(row["price"]) 
    )

    print("--------------------------------")
    print("Timestamp :", timestamp)
    print("Quantity  :", quantity)
    print("Price     :", price)
    print("--------------------------------")

    txn = (
        contract.functions.storeTrade(

            timestamp,

            Web3.to_checksum_address(
                row["seller_address"]
            ),

            Web3.to_checksum_address(
                row["buyer_address"]
            ),

            quantity,

            price,

            bytes.fromhex(
                row["seller_signature"]
            ),

            bytes.fromhex(
                row["buyer_signature"]
            )

        ).build_transaction({

            "from":
                DSO_WALLET["address"],

            "nonce":
                nonce,

            "gas":
                500000,

            "gasPrice":
                w3.eth.gas_price

        })
    )

    signed_txn = (
        w3.eth.account.sign_transaction(

            txn,

            private_key=
                DSO_WALLET["private_key"]

        )
    )

    tx_hash = (
        w3.eth.send_raw_transaction(
            signed_txn.raw_transaction
        )
    )

    receipt = (
        w3.eth.wait_for_transaction_receipt(
            tx_hash
        )
    )

    return receipt