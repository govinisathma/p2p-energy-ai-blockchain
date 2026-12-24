import pandas as pd

P_BUY_GRID = 40
P_SELL_GRID = 20

df = pd.read_csv("data/all_events1.csv")

df["Timestamp"] = pd.to_datetime(
    df["Timestamp"]
)

normal_df = (
    df[df["final_anomaly"] == 0]
    .copy()
)

prices = []

for house, house_df in normal_df.groupby("node_id"):

    house_df = (
        house_df
        .sort_values("Timestamp")
        .reset_index(drop=True)
    )

    for i, row in house_df.iterrows():

        energy = row["Net_Energy_kWh"]

        history = house_df.iloc[:i]

        if energy > 0:

            historical_surplus = history[
                history["Net_Energy_kWh"] > 0
            ]["Net_Energy_kWh"]

            if len(historical_surplus) > 0:
                max_surplus = historical_surplus.max()
            else:
                max_surplus = abs(energy)

            ask_price = (
                P_BUY_GRID
                -
                (
                    abs(energy)
                    / max_surplus
                )
                *
                (
                    P_BUY_GRID
                    -
                    P_SELL_GRID
                )
            )

            ask_price = max(
                P_SELL_GRID,
                min(P_BUY_GRID, ask_price)
            )

            prices.append({
                "Timestamp": row["Timestamp"],
                "node_id": house,
                "Net_Energy_kWh": energy,
                "role": "seller",
                "ask_price": round(
                    ask_price,
                    2
                ),
                "bid_price": None,
                "historical_max_surplus":
                    max_surplus,
                "historical_max_deficit":
                    None
            })

        elif energy < 0:

            historical_deficit = abs(
                history[
                    history["Net_Energy_kWh"] < 0
                ]["Net_Energy_kWh"]
            )

            if len(historical_deficit) > 0:
                max_deficit = (
                    historical_deficit.max()
                )
            else:
                max_deficit = abs(energy)

            bid_price = (
                P_SELL_GRID
                +
                (
                    abs(energy)
                    / max_deficit
                )
                *
                (
                    P_BUY_GRID
                    -
                    P_SELL_GRID
                )
            )

            bid_price = max(
                P_SELL_GRID,
                min(P_BUY_GRID, bid_price)
            )

            prices.append({
                "Timestamp": row["Timestamp"],
                "node_id": house,
                "Net_Energy_kWh": energy,
                "role": "buyer",
                "ask_price": None,
                "bid_price": round(
                    bid_price,
                    2
                ),
                "historical_max_surplus":
                    None,
                "historical_max_deficit":
                    max_deficit
            })

price_df = pd.DataFrame(prices)

price_df.to_csv(
    "data/hourly_orders.csv",
    index=False
)

print("Hourly orders created")