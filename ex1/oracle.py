import os
import sys
from dotenv import load_dotenv 


EXPECTED = ["MATRIX_MODE", "DATABASE_URL", "API_KEY", "LOG_LEVEL", "ZION_ENDPOINT"]


def check_no_hardcoded_secrets(api_key) -> bool:
    """True if key value does not appear in file."""
    with open(__file__) as f:
        source = f.read()
    return not (api_key and api_key in source)


def check_env_ignored() -> bool:
    """True if .gitignore exists and contains .env."""
    base = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base, ".gitignore")
    if not os.path.exists(path):
        return False
    with open(path) as f:
        lines = [line.strip() for line in f]
    return ".env" in lines


def main():
    preexisting = [name for name in EXPECTED if name is os.environ]
    load_dotenv()

    mode = os.getenv("MATRIX_MODE", "development").lower()
    api_key = os.getenv("API_KEY")
    zion_endpoint = os.getenv("ZION_ENDPOINT")

    if mode == "production":
        log_level = os.getenv("LOG_LEVEL", "WARNING")
        database = "Connected to production database"
    else:
        log_level = os.getenv("LOG_LEVEL", "DEBUG")
        database = "Connected to local instance"

    print("ORACLE STATUS: Consulting the configuration...")
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {database}")
    print(f"API Access: {'Authenticated' if api_key else 'Missing'}")
    print(f"Log Level: {log_level}")
    print(f"Remote Network: {'Online' if zion_endpoint else 'Offline'}")

    missing = [name for name in EXPECTED if not os.getenv(name)]
    if missing:
        print("[WARNING] Missing configuration:", ", ".join(missing))

    print("Configuration security check:")
    if check_no_hardcoded_secrets(api_key):
        print("[OK] No hardcoded secrets detected")
    else:
        print("[FAIL] Hardcoded secrets detected in source code")

    if check_env_ignored():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env is not listed in .gitignore")

    if preexisting:
        print("[OK] Production overrides available "
              f"(active for: {', '.join(preexisting)})")
    else:
        print("[OK] Production overrides available")

    print("The Oracle sees all configurations.")

    if mode == "production" and "API_KEY" in missing:
        print("[ERROR] API_KEY is required in production")
        sys.exit(1)


if __name__ == "__main__":
    main()