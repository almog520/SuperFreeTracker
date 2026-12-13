import threading

import psycopg

from sft.migrate import SQL_DIR, migrate


def test_concurrent_migrations_do_not_collide(db_url):
    errors, results = [], []

    def run():
        try:
            with psycopg.connect(db_url) as c:
                results.append(migrate(c))
        except Exception as exc:  # noqa: BLE001
            errors.append(exc)

    threads = [threading.Thread(target=run) for _ in range(3)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert errors == []
    all_files = sorted(p.name for p in SQL_DIR.glob("*.sql"))
    assert sorted(sum(results, [])) == all_files  # each file applied exactly once overall
