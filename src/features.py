import re

URGENT_WORDS = [
    "urgent", "immediately", "verify", "suspended",
    "action required", "confirm", "account", "failure"
]

URL_REGEX = r"https?://\S+|www\.\S+"
IP_URL_REGEX = r"https?://\d+\.\d+\.\d+\.\d+"

def extract_security_features(text: str) -> dict:
    text_lower = text.lower()

    # URLs
    urls = re.findall(URL_REGEX, text)
    ip_urls = re.findall(IP_URL_REGEX, text)

    # Urgency words
    urgent_count = sum(word in text_lower for word in URGENT_WORDS)

    # Capital letters ratio
    caps = sum(1 for c in text if c.isupper())
    caps_ratio = caps / max(len(text), 1)

    return {
        "num_urls": len(urls),
        "has_ip_url": int(len(ip_urls) > 0),
        "urgent_word_count": urgent_count,
        "caps_ratio": caps_ratio,
        "email_length": len(text)
    }