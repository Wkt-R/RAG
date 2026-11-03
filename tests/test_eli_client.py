import httpx

from app.eli_client import EliClient


def make_client(handler) -> EliClient:
    return EliClient(base_url="https://example.test/eli", transport=httpx.MockTransport(handler))


def test_search_acts_sends_expected_params_and_returns_items():
    seen: dict = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["path"] = request.url.path
        seen["params"] = dict(request.url.params)
        return httpx.Response(200, json={"items": [{"ELI": "DU/1974/24", "title": "Kodeks pracy"}]})

    with make_client(handler) as client:
        items = client.search_acts("Kodeks pracy")

    assert seen["path"] == "/eli/acts/search"
    assert seen["params"]["title"] == "Kodeks pracy"
    assert seen["params"]["publisher"] == "DU"
    assert seen["params"]["inForce"] == "1"
    assert items[0]["ELI"] == "DU/1974/24"


def test_search_acts_without_in_force_filter():
    seen: dict = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["params"] = dict(request.url.params)
        return httpx.Response(200, json={"items": []})

    with make_client(handler) as client:
        assert client.search_acts("x", in_force_only=False) == []

    assert "inForce" not in seen["params"]


def test_get_text_html_builds_fragment_path():
    seen: dict = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["path"] = request.url.path
        return httpx.Response(200, text="<div>treść</div>")

    with make_client(handler) as client:
        html = client.get_text_html("DU", 1974, 24, fragment="artykul=154")

    assert seen["path"] == "/eli/acts/DU/1974/24/text.html/artykul=154"
    assert html == "<div>treść</div>"


def test_get_structure_returns_json():
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=[{"id": "part_1", "type": "part", "children": []}])

    with make_client(handler) as client:
        tree = client.get_structure("DU", 2020, 1)

    assert tree[0]["id"] == "part_1"
