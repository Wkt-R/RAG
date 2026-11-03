"""Szukanie aktów po tytule w API ELI.

Użycie:
    python scripts/find_act.py "Kodeks pracy"
    python scripts/find_act.py "ochronie danych osobowych"
"""

import sys

from app.eli_client import EliClient


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit('Podaj fragment tytułu, np.: python scripts/find_act.py "Kodeks pracy"')

    query = " ".join(sys.argv[1:])
    with EliClient() as client:
        acts = client.search_acts(query, limit=20)

    if not acts:
        print("Brak wyników.")
        return

    for act in acts:
        print(f"{act['ELI']:<16} {act.get('status', ''):<32} {act['title'][:90]}")


if __name__ == "__main__":
    main()
