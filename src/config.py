import os

from dotenv import load_dotenv

from web3 import Web3


load_dotenv("addresses.env")


GANACHE_URL = os.getenv(
    "GANACHE_URL",
    "http://127.0.0.1:7545"
)


w3 = Web3(
    Web3.HTTPProvider(
        GANACHE_URL
    )
)


if not w3.is_connected():

    raise Exception(
        "Unable to connect to Ganache."
    )


NETWORK_ID = int(
    os.getenv(
        "NETWORK_ID",
        5777
    )
)

CHAIN_ID = int(
    os.getenv(
        "CHAIN_ID",
        5777
    )
)


ANOMALY_CONTRACT_ADDRESS = (
    Web3.to_checksum_address(
        os.getenv(
            "ANOMALY_CONTRACT_ADDRESS"
        )
    )
)

TRADING_CONTRACT_ADDRESS = (
    Web3.to_checksum_address(
        os.getenv(
            "TRADING_CONTRACT_ADDRESS"
        )
    )
)


HOUSE_WALLETS = {

    "House_1": {

        "address":
            Web3.to_checksum_address(
                os.getenv(
                    "NODE_1_ADDRESS"
                )
            ),

        "private_key":
            os.getenv(
                "NODE_1_PRIVATE_KEY"
            )
    },

    "House_2": {

        "address":
            Web3.to_checksum_address(
                os.getenv(
                    "NODE_2_ADDRESS"
                )
            ),

        "private_key":
            os.getenv(
                "NODE_2_PRIVATE_KEY"
            )
    },

    "House_3": {

        "address":
            Web3.to_checksum_address(
                os.getenv(
                    "NODE_3_ADDRESS"
                )
            ),

        "private_key":
            os.getenv(
                "NODE_3_PRIVATE_KEY"
            )
    },

    "House_4": {

        "address":
            Web3.to_checksum_address(
                os.getenv(
                    "NODE_4_ADDRESS"
                )
            ),

        "private_key":
            os.getenv(
                "NODE_4_PRIVATE_KEY"
            )
    },

    "House_5": {

        "address":
            Web3.to_checksum_address(
                os.getenv(
                    "NODE_5_ADDRESS"
                )
            ),

        "private_key":
            os.getenv(
                "NODE_5_PRIVATE_KEY"
            )
    },

    "House_6": {

        "address":
            Web3.to_checksum_address(
                os.getenv(
                    "NODE_6_ADDRESS"
                )
            ),

        "private_key":
            os.getenv(
                "NODE_6_PRIVATE_KEY"
            )
    },

    "House_7": {

        "address":
            Web3.to_checksum_address(
                os.getenv(
                    "NODE_7_ADDRESS"
                )
            ),

        "private_key":
            os.getenv(
                "NODE_7_PRIVATE_KEY"
            )
    },

    "dso": {

        "address":
            Web3.to_checksum_address(
                os.getenv(
                    "DSO_ADDRESS"
                )
            ),

        "private_key":
            os.getenv(
                "DSO_PRIVATE_KEY"
            )
    }

}