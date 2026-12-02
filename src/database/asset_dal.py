import sqlite3


class AssetDAL:
    """Access equipment records in SQLite."""

    def __init__(self, connection: sqlite3.Connection):
        self.connection = connection

    def create_schema(self) -> None:
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS assets (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                cost_kopecks INTEGER NOT NULL CHECK (cost_kopecks >= 0)
            )
            """
        )

    def filter_by_cost(
        self, minimum: int, maximum: int
    ) -> list[tuple[int, str, int]]:
        """Return equipment with prices in the inclusive range, in kopecks."""
        if not 0 <= minimum <= maximum:
            raise ValueError("Expected 0 <= minimum <= maximum")
        return self.connection.execute(
            """
            SELECT id, name, cost_kopecks
            FROM assets
            WHERE cost_kopecks BETWEEN ? AND ?
            ORDER BY cost_kopecks, id
            """,
            (minimum, maximum),
        ).fetchall()
