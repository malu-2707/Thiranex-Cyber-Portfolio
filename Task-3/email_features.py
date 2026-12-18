
import re
import ipaddress
import numpy as np

from urllib.parse import urlparse

# URL detection
URL_PATTERN = re.compile(
    r"""(?i)\b(?:https?://|www\.)[^\s<>"'()]+"""
    r"""|\b(?:[a-z0-9-]+\.)+[a-z]{2,}(?:/[^\s<>"'()]*)?"""
)

# Suspicious email keywords
SUSPICIOUS_KEYWORDS = [
    "verify", "urgent", "password", "account suspended",
    "click here", "login", "bank", "confirm",
    "update account", "free prize", "winner",
    "payment", "security alert", "limited time",
    "reset password", "claim now", "unusual activity",
    "gift card", "wire transfer", "personal information"
]

# Known URL shorteners
SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl",
    "is.gd", "cutt.ly", "ow.ly", "rb.gy",
    "buff.ly", "rebrand.ly", "shorturl.at"
}


def extract_urls(text):
    """Extract URLs from email text."""

    urls = URL_PATTERN.findall(str(text))

    cleaned_urls = []

    for url in urls:
        url = url.strip(".,;:!?]}")

        if url:
            cleaned_urls.append(url)

    return cleaned_urls


def extract_features(text):
    """Extract numerical email and URL security features."""

    text = str(text)
    lower_text = text.lower()

    urls = extract_urls(text)

    url_count = 0
    ip_url_count = 0
    shortened_count = 0
    http_count = 0
    https_count = 0
    long_url_count = 0
    suspicious_url_count = 0
    hyphen_domain_count = 0
    subdomain_count = 0

    for url in urls:

        try:
            normalized = (
                url if "://" in url
                else "http://" + url
            )

            parsed = urlparse(normalized)
            hostname = (parsed.hostname or "").lower()

            if not hostname:
                continue

            url_count += 1

            # HTTP and HTTPS detection
            if parsed.scheme == "https":
                https_count += 1
            else:
                http_count += 1

            # IP address detection
            try:
                ipaddress.ip_address(hostname)
                ip_url_count += 1
            except ValueError:
                pass

            # Shortened URL detection
            if hostname in SHORTENERS:
                shortened_count += 1

            # Long URL detection
            if len(url) > 75:
                long_url_count += 1

            # Hyphenated domain detection
            if "-" in hostname:
                hyphen_domain_count += 1

            # Subdomain detection
            if len(hostname.split(".")) > 2:
                subdomain_count += 1

            # Suspicious URL words
            if any(word in url.lower() for word in [
                "login", "verify", "secure",
                "account", "update", "password"
            ]):
                suspicious_url_count += 1

        except (ValueError, TypeError, AttributeError):
            continue

    # Suspicious keyword frequency
    keyword_count = sum(
        lower_text.count(keyword)
        for keyword in SUSPICIOUS_KEYWORDS
    )

    # Additional email characteristics
    features = [
        url_count,
        int(url_count > 0),
        ip_url_count,
        shortened_count,
        http_count,
        https_count,
        long_url_count,
        suspicious_url_count,
        hyphen_domain_count,
        subdomain_count,
        int("@" in text),
        int("%" in text),
        keyword_count,
        len(text)
    ]

    return np.array(features, dtype=float).reshape(1, -1)
