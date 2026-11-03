-- Uruchamiane automatycznie przy pierwszym starcie kontenera z bazą.
-- Docelowo schemat przejdzie na migracje (Alembic) – to w planie na dzień 3.

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS acts (
    eli          TEXT PRIMARY KEY,          -- np. DU/1974/24
    publisher    TEXT NOT NULL,
    year         INTEGER NOT NULL,
    pos          INTEGER NOT NULL,
    title        TEXT NOT NULL,
    status       TEXT,
    in_force     TEXT,                      -- IN_FORCE / NOT_IN_FORCE
    change_date  TIMESTAMPTZ,               -- pole changeDate z API (do wykrywania zmian)
    fetched_at   TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Tabela z fragmentami (chunks) i embeddingami powstanie w tygodniu 2,
-- gdy wybierzemy model embeddingów (od niego zależy wymiar wektora).
