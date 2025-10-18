import os
import shutil

def ingest():
    src_dir = "data/raw"
    dest_dir = "data/staged"
    os.makedirs(dest_dir, exist_ok=True)

    for file in ["products.csv", "transactions.csv", "users.csv"]:
        shutil.copy(os.path.join(src_dir, file), os.path.join(dest_dir, file))
        print(f"[INGEST] Copied {file} to staged directory.")

if __name__ == "__main__":
    ingest()
