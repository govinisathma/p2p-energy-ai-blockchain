# An AI-Blockchain Integrated Framework for Secure Peer-to-peer Renewable Energy Trading in Smart Microgrids
![Research](https://img.shields.io/badge/Project-Undergraduate%20Research-blue)
![Domain](https://img.shields.io/badge/Domain-AI%20%26%20Blockchain-green)
![Application](https://img.shields.io/badge/Application-P2P%20Energy%20Trading-purple?style=flat-square)

### Technology Stack
#### Programming Languages
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Solidity](https://img.shields.io/badge/Solidity-363636?style=for-the-badge&logo=solidity&logoColor=white)
#### Libraries and Frameworks
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![Scikit--learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![OpenZeppelin](https://img.shields.io/badge/OpenZeppelin-4E5EE4?style=for-the-badge&logo=openzeppelin&logoColor=white)
![Web3.py](https://img.shields.io/badge/Web3.py-F16822?style=for-the-badge&logo=ethereum&logoColor=white)
#### Development Environments and Tools
![Google Colab](https://img.shields.io/badge/Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=black)
![Visual Studio Code](https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)
![Remix IDE](https://img.shields.io/badge/Remix%20IDE-000000?style=for-the-badge&logo=ethereum&logoColor=white)
![remixd](https://img.shields.io/badge/remixd-363636?style=for-the-badge)
#### Blockchain Technologies
![Ganache](https://img.shields.io/badge/Ganache-E4A663?style=for-the-badge&logo=truffle&logoColor=white)
![Ethereum](https://img.shields.io/badge/Ethereum-3C3C3D?style=for-the-badge&logo=ethereum&logoColor=white)
## Project Overview
This project presents a proof-of-concept AI-blockchain integrated framework for secure peer-to-peer (P2P) renewable energy trading in smart microgrids. It employs a co-dependent, **residual-based anomaly detection** pipeline that combines Temporal Convolutional Networks (TCN), Isolation Forest (IF), and adaptive thresholding to identify abnormal energy data before it reaches the blockchain, helping mitigate the risk of compromised or manipulated data entering the trading process. Subsequently, eligible energy participants engage in P2P trading through a market-based matching mechanism, while **Ethereum smart contracts** facilitate the secure and transparent storage of anomaly records and energy trading transactions.
The framework is evaluated using **a simulated residential microgrid consisting of seven household nodes** representing a residential district in Colombo, Sri Lanka.
## Problem Statement and Motivation
### Research gap: 
- While Blockchain secures recorded transactions in **decentralized energy trading systems**, it cannot verify the integrity of off-chain data before it enters the ledger— a vulnerability known as **the blockchain inbound oracle problem**. Consequently, p2p energy markets remain exposed to false data injections, sensor faults, and abnormal energy patterns. Furthermore, treating energy forecasting, anomaly detection, as independent tasks can overlook their interdependencies and limit overall system optimization.
### Research Objectives:
#### Main Objective
To develop a secure AI-Blockchain integrated framework for **distributed edge-oriented p2p energy trading in smart microgrids** that captures task interdependencies and ensures system fairness, reliability, and security while mitigating the Blockchain inbound oracle problem. 
#### Specific Objectives
1. **Net energy Forecasting and Role assignment:** Configure and train a global Temporal convolutional network (TCN) base model to predict the net energy for the next hour and predetermine each node’s role as a buyer or a seller.
2. **Data integrity and Anomaly Detection:** Deploy a global isolation forest base model to identify anomalies.
3. **Cross-Architectural Benchmarking:** Compute an adaptive threshold for each node to engineer an empirical benchmarking mechanism between distributed edge and centralized architectures.
4. **p2p Settlement:** Integrate multi-task AI-driven insights into a smart contract-driven blockchain ledger to settle the simulated p2p renewable energy trading market.
## System Architecture and Engineering Decisions 
### System Architecture and Design
The proposed framework (Figure 1) has two tiers: an upstream edge intelligence tier that acts as the smart microgrid's security gatekeeper, and a downstream decentralized P2P settlement tier that matches sellers with buyers off-chain and securely records transactions on an immutable on-chain ledger.
*Figure 1. Overall architecture of the proposed AI-blockchain integrated framework.*
## Engineering Decisions
- **Coupled forecasting and anomaly detection:** The forecaster's absolute residual, |Eₜ| = |Yₜ − Ŷₜ|, is the main input to the anomaly detector, instead of running the two as separate tasks.
- **TCN for forecasting:** Causal, dilated convolutions capture long-range dependencies, process in parallel and give more stable gradients than recurrent networks.
- **Isolation Forest for detection:** It is lightweight, and its inference cost does not grow with the stored history, unlike kNN. Autoencoders were excluded because of swamping effects and unnecessary complexity.
- **Per-household adaptive threshold:** A 48-hour rolling Z-score on the anomaly score adjusts detection to each household and conceptualizes edge behavior.
- **Self-exclusion:** A node flagged as anomalous sits out that trading round.
- **Off-chain matching:** A pairwise double auction runs off-chain to reduce communication overhead, gas costs and scalability bottlenecks.
- **Signed transactions:** Participants sign with their own private keys (ECDSA). The DSO only verifies and relays, so it cannot alter a signed transaction.
- **Separate smart contracts:** Anomaly records and successful trades are stored by different contracts to improve maintainability.
- **Local blockchain:** Ganache serves as the ledger for this proof of concept, connected to Python through web3.py.

## Methodology

### 1. Data

A mostly synthetic hourly dataset covering 2025 for seven households, modeled with meteorological and energy equations, AR(1) noise and some Colombo weather data. Solar PV (400 W panels) is the only generation source, and each household has its own weekday and weekend consumption profile.

### 2. Forecasting (global TCN)

Predicts next-hour net energy (generation − consumption) from 22 features. A positive prediction makes the household a seller, and a negative one makes it a buyer.

| Parameter | Value |
|---|---|
| Input / output length | 72 / 1 |
| Residual blocks | 5 |
| Kernel size / dilation base | 3 / 2 |
| Filters | 16 |
| Batch size | 32 |
| Learning rate | 0.001 |
| Dropout | 0.25 |
| Activation | ReLU (linear output) |

### 3. Anomaly detection (global Isolation Forest)

- Trained on anomaly-free data: |Eₜ|, its rolling mean and standard deviation, energy features and lagged features.
- Uses 1000 trees, 80% of samples per tree, 2.5% contamination and random seed 42.
- Tested with injected anomalies (4–5% of test data): spike/drop, behavioral, negative generation, meter freeze, night solar generation, prediction errors, coordinated drift and load shift.

### 4. Localized thresholding

Each household's threshold is chosen from candidates between 1 and 6 by best F1 score. A rolling Z-score above the threshold is flagged as an anomaly.

### 5. P2P market and settlement

Grid prices are assumed to be 40 LKR/kWh to buy (P_buy) and 20 LKR/kWh to export (P_sell).

- **Bid:** P_sell + (|current deficit| / |max historical deficit|) × (P_buy − P_sell)
- **Ask:** P_buy − (|current surplus| / |max historical surplus|) × (P_buy − P_sell)

Asks are sorted ascending and bids descending. A trade executes when bid ≥ ask, at the average of the two prices.

## Metrics and Results

| Component | Metrics |
|---|---|
| Forecasting | MAE, RMSE |
| Anomaly detection | Precision, recall, F1 |
| Ledger integrity | Ledger Poisoning Rate (LPR) |

LPR = corrupted P2P trade blocks committed / total injected anomalies × 100%

### Forecasting

| MAE | RMSE |
|---|---|
| 0.1105 kWh | 0.1560 kWh |

### Anomaly detection

| Configuration | Precision | Recall | F1 |
|---|---|---|---|
| Global TCN-iF (centralized) | 0.3625 | 0.5488 | 0.4366 |
| With localized thresholds (household average) | 0.5808 | 0.4577 | 0.5020 |

Localized thresholds improved precision and F1 at the cost of recall. The global model's accuracy was 0.9329, but accuracy is misleading on imbalanced data.

### Ledger integrity

| Scenario | Injected | Compromised | LPR |
|---|---|---|---|
| Without upstream tier | 430 | 430 | 100% |
| With upstream tier | 430 | 228 | 53% |

The upstream tier intercepted 202 of 430 injected anomalies. The other 228 (53%) still got through.

## Limitations and Future Work

### Limitations

- This is a simulation-based proof of concept with mostly synthetic data and no physical deployment.
- Only residential solar PV is modeled.
- Edge deployment is conceptualized, so localized results still carry noise from the global model.
- Residual-based detection can miss stealthy anomalies with small residuals. It should be treated as a primary firewall for extreme anomalies only.

### Future Work

- Add a second, adaptive detection layer for subtle anomalies (defense in depth).
- Scale beyond seven nodes and move to Hyperledger Besu to validate practical applicability.
