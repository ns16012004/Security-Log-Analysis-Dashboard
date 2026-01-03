import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os 

def random_ip():
    return ".".join(str(random.randint(1, 255)) for _ in range(4))

def generate_logs(n_rows=100000, seed=42):
    np.random.seed(seed)
    random.seed(seed)

    start_time = datetime(2025, 1, 1)

    timestamps = [
        start_time + timedelta(seconds=int(x))
        for x in np.random.randint(0, 30 * 24 * 3600, n_rows)
    ]

    users = [f"user_{i}" for i in range(1, 501)]
    protocols = ["HTTP", "HTTPS", "DNS", "SSH", "FTP"]

    common_urls = [
        "google.com", "github.com", "microsoft.com", "amazon.com",
        "linkedin.com", "youtube.com", "openai.com", "wikipedia.org"
    ]

    risky_urls = [
        "malware-site.xyz",
        "phishing-login.ru",
        "spam-click.net",
        "torrent-download.cc"
    ]

    all_urls = common_urls + risky_urls

    url_column = np.random.choice(
        all_urls,
        size=n_rows,
        p=[0.12, 0.10, 0.10, 0.10, 0.08, 0.08, 0.07, 0.07,
           0.10, 0.08, 0.06, 0.04]
    )

    actions = []
    for url in url_column:
        if url in risky_urls:
            actions.append(np.random.choice(["ALLOW", "BLOCK"], p=[0.2, 0.8]))
        else:
            actions.append(np.random.choice(["ALLOW", "BLOCK"], p=[0.95, 0.05]))

    df = pd.DataFrame({
        "timestamp": timestamps,
        "user": np.random.choice(users, size=n_rows),
        "source_ip": [random_ip() for _ in range(n_rows)],
        "destination_ip": [random_ip() for _ in range(n_rows)],
        "url": url_column,
        "protocol": np.random.choice(protocols, size=n_rows),
        "action": actions,
        "bytes_sent": np.random.lognormal(mean=10, sigma=1, size=n_rows).astype(int),
        "response_time": np.random.lognormal(mean=2.5, sigma=0.5, size=n_rows).round(3)
    })

    return df

if __name__ == "__main__":
    df = generate_logs(n_rows=100000)

    # Get project root directory
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Create data/raw directory if it doesn't exist
    raw_data_dir = os.path.join(BASE_DIR, "data", "raw")
    os.makedirs(raw_data_dir, exist_ok=True)

    # Save full dataset and sample dataset
    df.to_csv(
        os.path.join(raw_data_dir, "security_logs.csv"),
        index=False
    )

    df.sample(10000, random_state=42).to_csv(
        os.path.join(raw_data_dir, "logs_sample.csv"),
        index=False
    )

    print("✅ Security log dataset created successfully!")
