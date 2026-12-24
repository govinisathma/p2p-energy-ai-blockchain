import pandas as pd

from src.config import HOUSE_WALLETS


orders = pd.read_csv(
    "data/hourly_orders.csv"
)

orders["Timestamp"] = pd.to_datetime(
    orders["Timestamp"]
)

matches = []
market_rejections = []

for timestamp, hour_df in orders.groupby(
    "Timestamp"
):

    sellers = (
        hour_df[
            hour_df["role"] == "seller"
        ]
        .copy()
        .sort_values(
            "ask_price",
            ascending=True
        )
    )

    buyers = (
        hour_df[
            hour_df["role"] == "buyer"
        ]
        .copy()
        .sort_values(
            "bid_price",
            ascending=False
        )
    )

    seller_idx = 0
    buyer_idx = 0

    while (
        seller_idx < len(sellers)
        and
        buyer_idx < len(buyers)
    ):

        seller = sellers.iloc[
            seller_idx
        ]

        buyer = buyers.iloc[
            buyer_idx
        ]

        ask_price = seller[
            "ask_price"
        ]

        bid_price = buyer[
            "bid_price"
        ]

        if bid_price < ask_price:
            break

        seller_energy = seller[
            "Net_Energy_kWh"
        ]

        buyer_energy = abs(
            buyer[
                "Net_Energy_kWh"
            ]
        )

        traded_quantity = min(
            seller_energy,
            buyer_energy
        )

        clearing_price = round(
            (
                ask_price
                + bid_price
            ) / 2,
            2
        )

        seller_house = (
            seller["node_id"]
        )

        buyer_house = (
            buyer["node_id"]
        )

        matches.append({

            "Timestamp":
                timestamp,

            "seller":
                seller_house,

            "buyer":
                buyer_house,

            "seller_address":
                HOUSE_WALLETS[
                    seller_house
                ]["address"],

            "buyer_address":
                HOUSE_WALLETS[
                    buyer_house
                ]["address"],

            "quantity":
                traded_quantity,

            "price":
                clearing_price,

            "seller_ask":
                ask_price,

            "buyer_bid":
                bid_price,

            "transaction_value_LKR":
                round(
                    traded_quantity
                    * clearing_price,
                    2
                )
        })

        sellers.at[
            sellers.index[
                seller_idx
            ],
            "Net_Energy_kWh"
        ] -= traded_quantity

        buyers.at[
            buyers.index[
                buyer_idx
            ],
            "Net_Energy_kWh"
        ] += traded_quantity

        if (
            sellers.at[
                sellers.index[
                    seller_idx
                ],
                "Net_Energy_kWh"
            ]
            <= 0.0001
        ):
            seller_idx += 1

        if (
            abs(
                buyers.at[
                    buyers.index[
                        buyer_idx
                    ],
                    "Net_Energy_kWh"
                ]
            )
            <= 0.0001
        ):
            buyer_idx += 1

    for _, buyer in buyers.iterrows():

        remaining_demand = abs(
            buyer[
                "Net_Energy_kWh"
            ]
        )

        if remaining_demand > 0.0001:

            market_rejections.append({

                "Timestamp":
                    timestamp,

                "node_id":
                    buyer[
                        "node_id"
                    ],

                "role":
                    "buyer",

                "unmatched_energy_kWh":
                    remaining_demand,

                "action":
                    "buy_from_grid"
            })

    for _, seller in sellers.iterrows():

        remaining_surplus = seller[
            "Net_Energy_kWh"
        ]

        if remaining_surplus > 0.0001:

            market_rejections.append({

                "Timestamp":
                    timestamp,

                "node_id":
                    seller[
                        "node_id"
                    ],

                "role":
                    "seller",

                "unmatched_energy_kWh":
                    remaining_surplus,

                "action":
                    "sell_to_grid"
            })

matched_df = pd.DataFrame(
    matches
)

matched_df.to_csv(
    "data/matched_trades.csv",
    index=False
)

rejections_df = pd.DataFrame(
    market_rejections
)

rejections_df.to_csv(
    "data/market_rejections.csv",
    index=False
)

print(
    f"{len(matched_df)} trades created"
)

print(
    f"{len(rejections_df)} market rejections created"
)