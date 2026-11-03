"""Klient oficjalnego API ELI Sejmu RP (https://api.sejm.gov.pl/eli).

Dokumentacja: https://api.sejm.gov.pl/eli_pl.html
"""

from __future__ import annotations

from typing import Any

import httpx

DEFAULT_BASE_URL = "https://api.sejm.gov.pl/eli"


class EliClient:
    def __init__(
        self,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 30.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self._client = httpx.Client(
            base_url=base_url.rstrip("/"),
            timeout=timeout,
            transport=transport,
            headers={"User-Agent": "prawo-rag/0.1 (projekt edukacyjny)"},
        )

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> EliClient:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def search_acts(
        self,
        title: str,
        publisher: str = "DU",
        in_force_only: bool = True,
        limit: int = 20,
    ) -> list[dict[str, Any]]:
        """Wyszukuje akty po fragmencie tytułu (endpoint /acts/search)."""
        params: dict[str, Any] = {"title": title, "publisher": publisher, "limit": limit}
        if in_force_only:
            params["inForce"] = 1
        resp = self._client.get("/acts/search", params=params)
        resp.raise_for_status()
        return resp.json().get("items", [])

    def get_act(self, publisher: str, year: int, pos: int) -> dict[str, Any]:
        """Szczegóły aktu: tytuł, status, daty, referencje, dostępne teksty."""
        resp = self._client.get(f"/acts/{publisher}/{year}/{pos}")
        resp.raise_for_status()
        return resp.json()

    def get_structure(self, publisher: str, year: int, pos: int) -> list[dict[str, Any]]:
        """Drzewo struktury aktu (części, rozdziały, artykuły) jako JSON."""
        resp = self._client.get(f"/acts/{publisher}/{year}/{pos}/struct")
        resp.raise_for_status()
        return resp.json()

    def get_text_html(self, publisher: str, year: int, pos: int, fragment: str = "") -> str:
        """Treść aktu w HTML. `fragment` pozwala pobrać część, np. 'artykul=154/ustep=1'."""
        path = f"/acts/{publisher}/{year}/{pos}/text.html"
        if fragment:
            path += f"/{fragment.lstrip('/')}"
        resp = self._client.get(path)
        resp.raise_for_status()
        return resp.text
