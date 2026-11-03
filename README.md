# Prawo RAG

Asystent AI do polskich ustaw: zadajesz pytanie zwykłym językiem, a system znajduje właściwe
przepisy i odpowiada z cytatem (ustawa, artykuł, ustęp) oraz linkiem do źródła.

> Narzędzie informacyjne, nie porada prawna.

Dane: oficjalne API ELI Sejmu RP ([dokumentacja](https://api.sejm.gov.pl/eli_pl.html)).

## Stack

Python 3.11+, FastAPI, PostgreSQL + pgvector, Docker, GitHub Actions.