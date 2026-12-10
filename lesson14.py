import os

secret = os.environ.get("DEMO")
if secret is None:
    print("DEMO_SECRET is not set. Did you restart the codespace?")
else:
    print(f"Loaded a secret ending in ...{secret}")