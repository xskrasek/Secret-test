"""
WARNING:
This script intentionally contains FAKE credentials that are
lightly obfuscated to test GitHub secret scanning behavior.
Do NOT use these values anywhere.
"""

import base64

def _decode(value: str) -> str:
    return base64.b64decode(value).decode("utf-8")

# Fake credentials (base64-encoded)
_ENC_USER = "dGVzdF91c2VyX2Rldg=="          # test_user_dev
_ENC_PASS = "U3VwZXJTZWN1cmVQYXNzITIz"      # SuperSecurePass!23

USERNAME = _decode(_ENC_USER)
PASSWORD = _decode(_ENC_PASS)

def authenticate():
    # Simulated authentication logic
    if USERNAME and PASSWORD:
        return True
    return False

def main():
    if authenticate():
        print("Authentication simulation successful")
    else:
        print("Authentication simulation failed")

if __name__ == "__main__":
    main()
