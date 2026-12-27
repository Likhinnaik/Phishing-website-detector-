"""Fuzzy-logic risk score for a URL (zero-order Sugeno style).

The thresholds and rule outputs are hand-picked starting values, not learned.
"""
from url_features import extract_features


def ramp(x, low, high):
    """Membership rising from 0 (at or below low) to 1 (at or above high)."""
    return min(max((x - low) / (high - low), 0.0), 1.0)


def fuzzy_score(url):
    """Return a risk score from 0 (low) to 1 (high)."""
    f = extract_features(url)
    long_url = ramp(f["url_length"], 30, 100)
    many_dots = ramp(f["num_dots"], 2, 6)
    many_hyphens = ramp(f["num_hyphens"], 1, 5)
    wordy = ramp(f["suspicious_words"], 0, 2)

    # (rule strength, risk if the rule fires)
    rules = [
        (f["has_ip_host"], 0.9),
        (f["has_at_symbol"], 0.9),
        (f["is_shortener"], 0.6),
        (min(wordy, 1 - f["uses_https"]), 0.8),
        (wordy, 0.6),
        (min(long_url, many_dots), 0.7),
        (many_hyphens, 0.6),
        (long_url, 0.5),
    ]
    active = [(s, r) for s, r in rules if s > 0]
    if not active:
        return 0.1
    return sum(s * r for s, r in active) / sum(s for s, _ in active)


def risk_label(score):
    if score >= 0.7:
        return "high"
    if score >= 0.4:
        return "medium"
    return "low"
