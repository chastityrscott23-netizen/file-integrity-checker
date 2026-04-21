import hashlib
import json
import os

HASH_FILE = "hashes.json"


def calculate_file_hash(filename):
    """Return the SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    try:
        with open(filename, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    except FileNotFoundError:
        return None


def load_hashes():
    """Load saved hashes from JSON file."""
    if os.path.exists(HASH_FILE):
        with open(HASH_FILE, "r") as file:
            return json.load(file)
    return {}


def save_hashes(hashes):
    """Save hashes to JSON file."""
    with open(HASH_FILE, "w") as file:
        json.dump(hashes, file, indent=4)


def monitor_file(filename):
    """Check whether a file has changed."""
    saved_hashes = load_hashes()
    current_hash = calculate_file_hash(filename)

    if current_hash is None:
        print(f"Error: {filename} not found.")
        return

    if filename not in saved_hashes:
        saved_hashes[filename] = current_hash
        save_hashes(saved_hashes)
        print(f"Baseline hash saved for {filename}.")
    else:
        if saved_hashes[filename] == current_hash:
            print(f"No changes detected in {filename}.")
        else:
            print(f"Warning: {filename} has been modified!")
            print(f"Old hash: {saved_hashes[filename]}")
            print(f"New hash: {current_hash}")
            saved_hashes[filename] = current_hash
            save_hashes(saved_hashes)
            print("Hash record updated.")


if __name__ == "__main__":
    filename = input("Enter the filename to monitor: ")
    monitor_file(filename)
