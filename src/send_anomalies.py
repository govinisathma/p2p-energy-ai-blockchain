from web3 import Web3


def store_anomaly(
    contract,
    wallet,
    timestamp,
    house_id,
    anomaly_score
):

    unix_timestamp = int(
        timestamp.timestamp()
    )

    txn = (
        contract.functions
        .storeAnomaly(
            unix_timestamp,
            house_id,
            int(anomaly_score * 1000)
        )
        .build_transaction({

            "from":
                wallet["address"],

            "nonce":
                contract.w3.eth
                .get_transaction_count(
                    wallet["address"]
                ),

            "gas":
                300000,

            "gasPrice":
                Web3.to_wei(
                    20,
                    "gwei"
                )
        })
    )

    signed_txn = (
        contract.w3.eth.account
        .sign_transaction(
            txn,
            wallet["private_key"]
        )
    )

    tx_hash = (
        contract.w3.eth
        .send_raw_transaction(
            signed_txn.raw_transaction
        )
    )

    receipt = (
        contract.w3.eth
        .wait_for_transaction_receipt(
            tx_hash
        )
    )

    return receipt