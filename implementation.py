import numpy as np
import torch
from torch.utils.data import DataLoader, Dataset

class NFTWashTradingDataset(Dataset):
    def __init__(self, transactions, addresses):
        """
        Dataset for NFT transactions.
        :param transactions: List of transactions, each represented as [seller, buyer, amount].
        :param addresses: List of unique addresses involved in transactions.
        """
        self.transactions = transactions
        self.address_to_idx = {addr: idx for idx, addr in enumerate(addresses)}

    def __len__(self):
        return len(self.transactions)

    def __getitem__(self, idx):
        seller, buyer, amount = self.transactions[idx]
        seller_idx = self.address_to_idx[seller]
        buyer_idx = self.address_to_idx[buyer]
        return torch.tensor([seller_idx, buyer_idx, amount], dtype=torch.float32)

class WashTradingDetector(torch.nn.Module):
    def __init__(self, num_addresses, embedding_dim=16):
        """
        Model to detect suspicious wash trading patterns.
        :param num_addresses: Total number of unique addresses.
        :param embedding_dim: Dimension of address embeddings.
        """
        super(WashTradingDetector, self).__init__()
        self.address_embedding = torch.nn.Embedding(num_addresses, embedding_dim)
        self.fc = torch.nn.Sequential(
            torch.nn.Linear(embedding_dim * 2 + 1, 64),
            torch.nn.ReLU(),
            torch.nn.Linear(64, 32),
            torch.nn.ReLU(),
            torch.nn.Linear(32, 1),
            torch.nn.Sigmoid()
        )

    def forward(self, seller_idx, buyer_idx, amount):
        seller_emb = self.address_embedding(seller_idx)
        buyer_emb = self.address_embedding(buyer_idx)
        x = torch.cat([seller_emb, buyer_emb, amount.unsqueeze(1)], dim=1)
        return self.fc(x)

def train_model(model, dataloader, criterion, optimizer, epochs=10):
    for epoch in range(epochs):
        model.train()
        total_loss = 0
        for batch in dataloader:
            seller_idx, buyer_idx, amount = batch[:, 0].long(), batch[:, 1].long(), batch[:, 2]
            labels = (seller_idx == buyer_idx).float()  # Dummy labels: self-trading is suspicious
            optimizer.zero_grad()
            outputs = model(seller_idx, buyer_idx, amount)
            loss = criterion(outputs.squeeze(), labels)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
        print(f"Epoch {epoch + 1}/{epochs}, Loss: {total_loss / len(dataloader)}")

def detect_suspicious_transactions(model, dataloader, threshold=0.5):
    model.eval()
    suspicious_transactions = []
    with torch.no_grad():
        for batch in dataloader:
            seller_idx, buyer_idx, amount = batch[:, 0].long(), batch[:, 1].long(), batch[:, 2]
            outputs = model(seller_idx, buyer_idx, amount).squeeze()
            suspicious = outputs > threshold
            suspicious_transactions.extend(suspicious.tolist())
    return suspicious_transactions

if __name__ == '__main__':
    # Dummy data
    transactions = [
        ['addr1', 'addr2', 100],
        ['addr2', 'addr1', 100],
        ['addr3', 'addr4', 200],
        ['addr4', 'addr3', 200],
        ['addr5', 'addr6', 300],
        ['addr6', 'addr5', 300],
        ['addr7', 'addr8', 400],
    ]
    addresses = ['addr1', 'addr2', 'addr3', 'addr4', 'addr5', 'addr6', 'addr7', 'addr8']

    # Prepare dataset and dataloader
    dataset = NFTWashTradingDataset(transactions, addresses)
    dataloader = DataLoader(dataset, batch_size=2, shuffle=True)

    # Initialize model, loss, and optimizer
    model = WashTradingDetector(num_addresses=len(addresses))
    criterion = torch.nn.BCELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

    # Train model
    train_model(model, dataloader, criterion, optimizer, epochs=5)

    # Detect suspicious transactions
    suspicious_transactions = detect_suspicious_transactions(model, dataloader)
    print("Suspicious Transactions:", suspicious_transactions)