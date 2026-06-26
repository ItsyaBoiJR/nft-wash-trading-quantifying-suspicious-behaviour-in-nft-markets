# NFT Wash Trading: Quantifying Suspicious Behaviour in NFT Markets

## Overview

This repository contains the implementation and analysis of the research paper "[NFT Wash Trading: Quantifying suspicious behaviour in NFT markets](https://arxiv.org/pdf/2202.03866v1)" by Victor von Wachter, Johannes Rude Jensen, Ferdinand Regner, and Omri Ross. The study examines potentially illicit trading patterns in the Ethereum-based NFT markets from January 2018 to mid-November 2021, focusing on wash trading activities. Wash trading is a form of market manipulation where an entity trades with itself to artificially inflate trading volumes, mislead market participants, and potentially distort market prices.

The research leverages data from the 52 largest NFT collections by volume and uses a systematic approach to flag transactions that exhibit suspicious behavior. The findings suggest that wash trading, while not as widespread as initially assumed, still significantly impacts reported trading volumes.

This repository hosts Python code (using PyTorch) to reproduce key components of the analysis, including data preprocessing, transaction flagging, and statistical insights into suspicious trading behaviors.

---

## Core Concept

The paper introduces an analytical framework for identifying NFT wash trading by analyzing transaction patterns across blockchain data. Key concepts include:

1. **Wash Trading**: Illicit trading behavior where an individual or entity trades with themselves to manipulate market data.
2. **Suspicious Patterns**: Repeated transactions between a small group of addresses, often at predefined intervals or involving inflated prices, are flagged as potential wash trades.
3. **Impact Measurement**: The study quantifies the impact of flagged transactions on reported trading volumes and provides a lower-bound estimate of wash trading prevalence in the NFT market.

The Python/PyTorch implementation provided in this repository facilitates the replication of the paper's findings by processing Ethereum blockchain data and identifying suspicious transactions based on predefined criteria.

---

## Repository Structure

```
.
├── data/
│   ├── raw/                  # Placeholder for raw data files (e.g., blockchain transaction logs).
│   ├── processed/            # Processed data ready for analysis.
│   └── README.md             # Instructions for working with the data.
├── src/
│   ├── preprocessing.py      # Scripts for cleaning and structuring raw data.
│   ├── flagging.py           # Implementation of the transaction flagging logic.
│   ├── analysis.py           # Statistical analysis of flagged transactions.
│   └── utils.py              # Utility functions for data handling and visualization.
├── notebooks/
│   ├── exploratory_analysis.ipynb  # Jupyter notebook for exploratory data analysis.
│   ├── results_visualization.ipynb # Notebook for visualizing findings and insights.
│   └── README.md                   # Additional notebook-specific instructions.
├── tests/
│   ├── test_preprocessing.py # Unit tests for preprocessing scripts.
│   ├── test_flagging.py      # Unit tests for flagging logic.
│   └── test_analysis.py      # Unit tests for analysis workflows.
├── requirements.txt          # List of Python dependencies.
├── LICENSE                   # License information for the repository.
└── README.md                 # Project documentation.
```

---

## Features

### 1. **Data Preprocessing**
   - Extracts relevant information from raw Ethereum blockchain transaction logs.
   - Filters transactions related to the 52 largest NFT collections by volume.
   - Formats data into a structured format suitable for analysis.

### 2. **Transaction Flagging**
   - Implements algorithms to identify suspicious transactions based on criteria such as repeated trades between the same addresses, inflated prices, and abnormal trading frequency.
   - Flags transactions for further analysis, labeling them as "suspicious" when they meet predefined thresholds.

### 3. **Statistical Analysis**
   - Aggregates and analyzes flagged transactions to quantify their impact on reported trading volumes.
   - Computes metrics such as the percentage of flagged transactions and their contribution to overall volume inflation.
   - Generates insights into the prevalence and patterns of wash trading in NFT markets.

### 4. **Visualization**
   - Provides tools to visualize flagged transactions and their impact on trading volumes.
   - Includes Jupyter notebooks for generating graphs and charts illustrating key findings.

---

## Quick Start

### Prerequisites
- Python >= 3.8
- PyTorch >= 1.9
- Other dependencies listed in `requirements.txt`

### Installation
1. Clone the repository:
   ```
   git clone https://github.com/your-username/nft-wash-trading-analysis.git
   cd nft-wash-trading-analysis
   ```
2. Create a virtual environment and install dependencies:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

### Usage
1. **Data Preprocessing**:
   - Place raw transaction logs in the `data/raw/` directory.
   - Run the preprocessing script:
     ```
     python src/preprocessing.py
     ```
   - Processed data will be saved in `data/processed/`.

2. **Transaction Flagging**:
   - Run the flagging script:
     ```
     python src/flagging.py
     ```
   - Suspicious transactions will be flagged and output to a results file.

3. **Analysis & Visualization**:
   - Use the Jupyter notebooks in the `notebooks/` directory for exploratory analysis and visualization:
     ```
     jupyter notebook notebooks/exploratory_analysis.ipynb
     ```

---

## Results

The implementation reproduces the paper's findings that:
- Approximately 3.93% of analyzed addresses engage in suspicious activities.
- Transactions flagged as wash trades constitute 2.04% of all sale transactions.
- These transactions may have inflated trading volumes by as much as $149.5 million.

---

## Contributing

Contributions are welcome! Please fork the repository and submit a pull request with your changes. Ensure your code follows the repository's style guidelines and is covered by appropriate tests.

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## References

- Victor von Wachter, Johannes Rude Jensen, Ferdinand Regner, Omri Ross. "NFT Wash Trading: Quantifying suspicious behaviour in NFT markets." arXiv preprint arXiv:2202.03866 (2022). [PDF Link](https://arxiv.org/pdf/2202.03866v1)