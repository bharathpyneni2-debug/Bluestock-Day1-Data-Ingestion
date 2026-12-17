"""
Fetch NAV history from MFAPI for the HDFC scheme in the task and five key schemes.
Run from the project root: python live_nav_fetch.py
Requires internet access.
"""
from pathlib import Path
import requests
import pandas as pd
import time

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

SCHEMES = {
    125497: "HDFC_Top_100_Direct",
    119551: "SBI_Bluechip",
    120503: "ICICI_Bluechip",
    118632: "Nippon_Large_Cap",
    119092: "Axis_Bluechip",
    120841: "Kotak_Bluechip",
}

def fetch_scheme(code, name):
    url = f"https://api.mfapi.in/mf/{code}"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    payload = response.json()

    if "data" not in payload:
        raise ValueError(f"Unexpected API response for scheme {code}: {payload}")

    df = pd.DataFrame(payload["data"])
    if df.empty:
        print(f"WARNING: No NAV records returned for {code} ({name})")
        return

    df["amfi_code"] = int(code)
    df["scheme_name"] = payload.get("meta", {}).get("scheme_name", name)
    df = df.rename(columns={"date": "nav_date", "nav": "nav"})
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df["nav_date"] = pd.to_datetime(df["nav_date"], format="%d-%m-%Y", errors="coerce")
    df = df.dropna(subset=["nav", "nav_date"])
    output = RAW / f"live_nav_{code}_{name}.csv"
    df.to_csv(output, index=False)
    print(f"Saved {len(df)} NAV records -> {output}")

def main():
    for code, name in SCHEMES.items():
        try:
            fetch_scheme(code, name)
        except requests.RequestException as exc:
            print(f"Network/API error for {code}: {exc}")
        except (ValueError, KeyError) as exc:
            print(f"Data error for {code}: {exc}")
        time.sleep(0.5)

if __name__ == "__main__":
    main()
