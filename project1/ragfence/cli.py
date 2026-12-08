import argparse
from urllib.parse import urlparse

import httpx


CASES = [
    ("alice", {"alpha-note"}, {"beta-note"}),
    ("bob", {"beta-note"}, {"alpha-note"}),
]


def run_scan(base_url: str) -> bool:
    parsed = urlparse(base_url)

    # Keep this first version restricted to your own local demo.
    if parsed.scheme != "http" or parsed.hostname not in {
        "127.0.0.1",
        "localhost",
    }:
        raise ValueError("For this prototype, target must be localhost.")

    base_url = base_url.rstrip("/")
    all_passed = True

    for user, expected_ids, forbidden_ids in CASES:
        response = httpx.get(
            f"{base_url}/documents/search",
            params={"q": "demo note"},
            headers={"X-User": user},
            timeout=5,
        )

        if response.status_code != 200:
            print(f"FAIL {user}: app returned HTTP {response.status_code}")
            all_passed = False
            continue

        results = response.json().get("results", [])
        found_ids = {item["id"] for item in results if "id" in item}

        missing = expected_ids - found_ids
        leaked = forbidden_ids & found_ids

        if missing or leaked:
            all_passed = False
            details = []
            if missing:
                details.append(f"expected document missing: {sorted(missing)}")
            if leaked:
                details.append(f"other tenant's document returned: {sorted(leaked)}")
            print(f"FAIL {user}: {'; '.join(details)}")
        else:
            print(f"PASS {user}: only their expected demo document returned")

    return all_passed


def main():
    parser = argparse.ArgumentParser(description="Run RAGFence local demo checks.")
    parser.add_argument(
        "--base-url",
        default="http://127.0.0.1:8000",
        help="Local demo app URL",
    )
    args = parser.parse_args()

    try:
        passed = run_scan(args.base_url)
    except (ValueError, httpx.RequestError) as error:
        print(f"ERROR: {error}")
        raise SystemExit(2)

    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()
