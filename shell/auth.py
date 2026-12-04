import json
import secrets
import hashlib
import hmac

from pathlib import Path
from getpass import getpass

import sys

def read_password(prompt_text):
    if sys.stdin.isatty():
        return getpass(prompt_text)
    else:
        return input(prompt_text)

# Käyttäjätietokannan sijainti
USER_FILE = (
    Path(__file__).resolve().parent.parent
    / "config"
    / "users.json"
)

# Salasanan tiivistämisen asetukset
HASH_ALGORITHM = "sha256"
HASH_ITERATIONS = 600_000

def load_users():
    # Lataa käyttäjät JSON-tiedostosta

    USER_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not USER_FILE.exists():
        save_users({})
        return {}

    with open(USER_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

def save_users(users):
    # Tallentaa käyttäjät JSON-tiedostoon

    USER_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(USER_FILE, "w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)

def hash_password(password, salt=None):
    # Luo salasanasta turvallisen tiivisteen

    if salt is None:
        salt = secrets.token_bytes(32)

    password_hash = hashlib.pbkdf2_hmac(
        HASH_ALGORITHM,
        password.encode("utf-8"),
        salt,
        HASH_ITERATIONS
    )

    return {
        "salt": salt.hex(),
        "hash": password_hash.hex(),
        "iterations": HASH_ITERATIONS
    }

def verify_password(password, stored_data):
    # Tarkistaa salasanan oikeellisuuden

    salt = bytes.fromhex(stored_data["salt"])

    password_hash = hashlib.pbkdf2_hmac(
        HASH_ALGORITHM,
        password.encode("utf-8"),
        salt,
        stored_data["iterations"]
    )

    return hmac.compare_digest(
        password_hash.hex(),
        stored_data["hash"]
    )

def authenticate(username, password):
    # Tarkistaa käyttäjätunnuksen ja salasanan

    users = load_users()

    if username not in users:
        return False

    return verify_password(
        password,
        users[username]
    )

def create_user(current_user, username, password):
    # Luo uuden käyttäjän. Vain root saa käyttää tätä

    if current_user != "root":
        raise PermissionError("Vain root voi luoda käyttäjiä.")

    if not username or len(username) > 32:
        raise ValueError("Virheellinen käyttäjätunnus.")

    if not all(c.isalnum() or c in "_-" for c in username):
        raise ValueError("Käyttäjätunnuksessa saa olla vain kirjaimia, numeroita, _ ja -.")

    if not password:
        raise ValueError("Salasana ei voi olla tyhjä.")

    users = load_users()

    if username in users:
        raise ValueError("Käyttäjä on jo olemassa.")

    users[username] = hash_password(password)

    save_users(users)

def delete_user(current_user, username):
    # Poistaa käyttäjän. Vain root saa käyttää tätä

    if current_user != "root":
        raise PermissionError("Vain root voi poistaa käyttäjiä.")

    if username == "root":
        raise PermissionError("Root-käyttäjää ei voi poistaa.")

    users = load_users()

    if username not in users:
        raise ValueError("Käyttäjää ei löydy.")

    del users[username]

    save_users(users)

def list_users():
    # Palauttaa listan käyttäjätunnuksista

    users = load_users()
    return sorted(users.keys())

def setup_root():
    users = load_users()

    # Jos käyttäjiä on jo olemassa, ei tehdä uutta root-käyttäjää
    if users:
        return

    print("PyShell: Ensimmäisen root-käyttäjän luominen")

    while True:
        password = read_password("Root-salasana: ")
        confirmation = read_password("Vahvista salasana: ")

        if not password:
            print("Salasana ei voi olla tyhjä.")
            continue

        if password != confirmation:
            print("Salasanat eivät täsmää.")
            continue

        # Luodaan root-käyttäjä ja tallennetaan salasana hashattuna
        users["root"] = hash_password(password)
        save_users(users)

        print("Root-käyttäjä luotu!")
        break