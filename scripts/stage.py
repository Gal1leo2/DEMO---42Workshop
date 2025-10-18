import pandas as pd
import os

def stage():
    staged_dir = "data/staged"

    # Load files
    products = pd.read_csv(os.path.join(staged_dir, "products.csv"))
    transactions = pd.read_csv(os.path.join(staged_dir, "transactions.csv"))
    users = pd.read_csv(os.path.join(staged_dir, "users.csv"))

    # Basic checks
    for name, df in [("Products", products), ("Transactions", transactions), ("Users", users)]:
        print(f"[STAGE] {name}: {df.shape[0]} rows, {df.shape[1]} columns")

    # Convert timestamps
    transactions["transaction_date"] = pd.to_datetime(transactions["transaction_date"], unit="ms")
    users["birthdate"] = pd.to_datetime(users["birthdate"], unit="ms")

    # Drop duplicates
    transactions = transactions.drop_duplicates(subset=["transaction_id"])
    users = users.drop_duplicates(subset=["user_id"])

    # Save staged copies
    products.to_csv(os.path.join(staged_dir, "products_clean.csv"), index=False)
    transactions.to_csv(os.path.join(staged_dir, "transactions_clean.csv"), index=False)
    users.to_csv(os.path.join(staged_dir, "users_clean.csv"), index=False)

    print("[STAGE] Data validated and cleaned.")

if __name__ == "__main__":
    stage()
