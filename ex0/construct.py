import sys
import os
import site

def in_venv() -> bool:
    if (sys.prefix != sys.base_prefix):
        return True
    return False

CURRENT_INTER = sys.executable
VENV_NAME = os.path.basename(sys.prefix)
VENV_PATH = sys.prefix
PACKAGES_FILE = site.getsitepackages()[0]


def main():
    if not in_venv():
        print("LABORATORY STATUS: You are working in the open\n")
        print(f"Current Python: {CURRENT_INTER}")
        print("Virtual Environnement: None detected\n")
        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.\n")
        print("To seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print("lab_env\\Scripts\\activate # On Windows\n")
        print("Then run this program again.")

    else:
        print("LABORATORY STATUS: The laboratory is sealed\n")
        print(f"Current Python: {CURRENT_INTER}")
        print(f"Virtual Environnement: {VENV_NAME}")
        print(f"Environment Path: {VENV_PATH}\n")
        print("SUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting")
        print("the global system.\n")
        print(f"Reagent installation path:\n{PACKAGES_FILE}")

if __name__ == "__main__":
    main()
