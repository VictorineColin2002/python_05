import importlib
from importlib import metadata

REAGENTS = {
    "pandas": "Data manipulation",
    "numpy": "Numerical computation",
}

def check_reagent(name: str) -> str | None:
    """Return the installed version of a package, or None if unavailable."""
    try:
        importlib.import_module(name)
        return metadata.version(name)
    except (ImportError, metadata.PackageNotFoundError):
        return None

def main() -> None:
    print("REAGENT STATUS: Loading reagents...\n")
    print("Checking dependencies:")

    missing = []
    for name, description in REAGENTS.items():
        version = check_reagent(name)
        if version is not None:
            print(f"[OK] {name} ({version}) - {description} ready")
        else:
            print(f"[MISSING] {name} - {description} unavailable")
            missing.append(name)

    print("\npip vs Poetry:")
    print("requirements.txt declares what to install; " \
          "pip resolves it at install time.")
    print("pyproject.toml declares the same constraints, and Poetry pins the" \
          "resolved")
    print("versions in poetry.lock so every install is identical.\n")

    if missing:
        print(f"Missing reagdents: {', '.join(missing)}")
        print("To install them, run one of:")
        print("     pip: pip install -r requirements.txt")
        print("     Poetry: poetry install")
    else:
        print("All reagents present and accounted for.")

if __name__ == "__main__":
    main()
