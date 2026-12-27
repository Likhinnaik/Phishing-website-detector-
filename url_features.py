"""URL feature extraction and machine-learning support (e.g. phishing detection).

Train:   python url_features.py train data.csv model.joblib
Predict: python url_features.py predict model.joblib http://example.com

data.csv needs the columns: url,label  (1 = malicious, 0 = safe)
Requires: scikit-learn, joblib
Only load model files that you trust.
"""
import csv
import ipaddress
import math
import sys
from collections import Counter
from urllib.parse import urlsplit

SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd", "ow.ly"}
SUSPICIOUS_WORDS = ("login", "verify", "secure", "account", "update", "bank", "confirm")


def _is_ip(host):
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False


def _entropy(text):
    if not text:
        return 0.0
    n = len(text)
    return -sum(c / n * math.log2(c / n) for c in Counter(text).values())


def extract_features(url):
    """Return a dict of numeric features for one URL. No network access."""
    url = url.strip()
    full = url if "://" in url else "http://" + url
    try:
        parts = urlsplit(full)
        host = parts.hostname or ""
    except ValueError:  # malformed URL, e.g. an unclosed IPv6 bracket
        parts, host = urlsplit(""), ""
    is_ip = _is_ip(host)
    return {
        "url_length": len(url),
        "host_length": len(host),
        "path_length": len(parts.path),
        "query_length": len(parts.query),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_digits": sum(ch.isdigit() for ch in url),
        "num_slashes": parts.path.count("/"),
        "num_subdomains": 0 if is_ip else max(host.count(".") - 1, 0),
        "has_at_symbol": int("@" in parts.netloc),
        "has_ip_host": int(is_ip),
        "uses_https": int(url.lower().startswith("https://")),
        "is_shortener": int(host in SHORTENERS),
        "suspicious_words": sum(w in url.lower() for w in SUSPICIOUS_WORDS),
        "host_entropy": _entropy(host),
    }


def to_matrix(urls):
    return [list(extract_features(u).values()) for u in urls]


def train(csv_path, model_path):
    import joblib
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import classification_report
    from sklearn.model_selection import train_test_split

    with open(csv_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    X = to_matrix(r["url"] for r in rows)
    y = [int(r["label"]) for r in rows]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)
    print(classification_report(y_test, model.predict(X_test), zero_division=0))
    joblib.dump(model, model_path)


def predict(model_path, url):
    """Return the model's estimated probability that the URL is malicious."""
    import joblib

    model = joblib.load(model_path)
    return float(model.predict_proba(to_matrix([url]))[0][1])


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "train":
        train(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 4 and sys.argv[1] == "predict":
        print(f"{predict(sys.argv[2], sys.argv[3]):.2f}")
    else:
        sys.exit(__doc__)
