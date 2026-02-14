
import requests
import sqlite3

base_url = 'https://pokeapi.co/api/v2/pokemon/'


def fetch_pokemon(name):
    response = requests.get(base_url + name)
    return response.json()


def parse_data(data):
    name = data["name"]
    height = data["height"]
    weight = data["weight"]
    type_data = data["types"][0]["type"]["name"]

    return name, height, weight, type_data


def store_data(name, height, weight, type_data):
    conn = sqlite3.connect("pokemon.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pokemon (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            height INTEGER,
            weight INTEGER,
            type TEXT
        )
    """)

    cursor.execute("""
        INSERT OR IGNORE INTO pokemon (name, height, weight, type)
        VALUES (?, ?, ?, ?)
    """, (name, height, weight, type_data))

    conn.commit()
    conn.close()

def main():
    pokemon_name = input("Enter Pokémon name: ")
    data = fetch_pokemon(pokemon_name)
    name, height, weight, type_name = parse_data(data)
    store_data(name, height, weight, type_name)

    print("Stored successfully!")

if __name__ == "__main__":
    main()
