
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from database.db_run import get_connection


@dataclass
class Fruit:
    id: Optional[int]
    name: str
    price: float
    alcool_price: Optional[float] = None
    macerate_price: Optional[float] = None

    def save(self) -> "Fruit":
        if self.id is not None:
            raise ValueError("Fruit.save() en mode simple ne gère que l'INSERT (id doit être None).")

        sql = """
        INSERT INTO fruits (name, price, alcool_price, macerate_price)
        VALUES (?, ?, ?, ?)
        """
        params = (self.name, self.price, self.alcool_price, self.macerate_price)

        with get_connection() as conn:
            cur = conn.execute(sql, params)
            self.id = int(cur.lastrowid)

        return self
