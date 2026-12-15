def normalize_url(raw_url):
    cleaned = raw_url.strip()
    if not cleaned.startswith("https://"):
        cleaned = "https://" + cleaned
    return cleaned

if __name__ == "__main__":
    assert normalize_url("example.com") == "https://example.com"
    print("URL check passed!")
