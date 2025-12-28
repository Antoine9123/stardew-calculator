from __future__ import annotations

import sqlite3
from typing import Optional, List

from database.db_run import get_connection
from model.entities.Fruit import Fruit


class FruitRepository:
    TABLE = "fruits"

    # --- Mappers ---
    @staticmethod
    def _from_row(row: sqlite3.Row) -> Fruit:
        return Fruit(
            id=row["id"],
            name=row["name"],
            price=row["price"],
            alcool_price=row["alcool_price"],
            macerate_price=row["macerate_price"],
            season=row["season"],
        )

    # --- READ ---
    @staticmethod
    def getById(fruit_id: int) -> Optional[Fruit]:
        sql = f"""
        SELECT id, name, price, alcool_price, macerate_price, season
        FROM {FruitRepository.TABLE}
        WHERE id = ?
        """
        with get_connection() as conn:
            row = conn.execute(sql, (fruit_id,)).fetchone()
            return FruitRepository._from_row(row) if row else None

    @staticmethod
    def getByName(name: str) -> List[Fruit]:
        sql = f"""
        SELECT id, name, price, alcool_price, macerate_price, season
        FROM {FruitRepository.TABLE}
        WHERE name = ?
        ORDER BY id
        """
        with get_connection() as conn:
            rows = conn.execute(sql, (name,)).fetchall()
            return [FruitRepository._from_row(r) for r in rows]

    @staticmethod
    def getAll() -> List[Fruit]:
        sql = f"""
        SELECT id, name, price, alcool_price, macerate_price, season
        FROM {FruitRepository.TABLE}
        ORDER BY id
        """
        with get_connection() as conn:
            rows = conn.execute(sql).fetchall()
            return [FruitRepository._from_row(r) for r in rows]

    @staticmethod
    def insert(fruit: Fruit) -> Fruit:
        if fruit.id is not None:
            raise ValueError("insert() attend un Fruit sans id (id=None).")

        sql = f"""
        INSERT INTO {FruitRepository.TABLE}
        (name, price, alcool_price, macerate_price, season)
        VALUES (?, ?, ?, ?, ?)
        """
        params = (
            fruit.name,
            fruit.price,
            fruit.alcool_price,
            fruit.macerate_price,
            fruit.season,
        )

        with get_connection() as conn:
            cur = conn.execute(sql, params)
            fruit.id = int(cur.lastrowid)

        return fruit

    @staticmethod
    def update(fruit: Fruit) -> Fruit:
        if fruit.id is None:
            raise ValueError("update() attend un Fruit avec id (id non-None).")
        sql = f"""
        UPDATE {FruitRepository.TABLE}
        SET name = ?,
            price = ?,
            alcool_price = ?,
            macerate_price = ?,
            season = ?
        WHERE id = ?
        """
        params = (
            fruit.name,
            fruit.price,
            fruit.alcool_price,
            fruit.macerate_price,
            fruit.season,
            fruit.id,
        )

        with get_connection() as conn:
            cur = conn.execute(sql, params)
            if cur.rowcount == 0:
                raise LookupError(f"Aucun Fruit trouvé avec id={fruit.id}.")

        return fruit

    @staticmethod
    def deleteById(fruit_id: int) -> None:
        sql = f"DELETE FROM {FruitRepository.TABLE} WHERE id = ?"
        with get_connection() as conn:
            conn.execute(sql, (fruit_id,))

    @staticmethod
    def getTop10ByAlcoolPrice() -> List[Fruit]:
        sql = f"""
        SELECT id, name, price, alcool_price, macerate_price, season
        FROM {FruitRepository.TABLE}
        WHERE alcool_price IS NOT NULL
        ORDER BY alcool_price DESC, id ASC
        LIMIT 10
        """
        with get_connection() as conn:
            rows = conn.execute(sql).fetchall()
            return [FruitRepository._from_row(r) for r in rows]

    @staticmethod
    def getTop10BySeason(season: str) -> List[Fruit]:
        sql = f"""
        SELECT id, name, price, alcool_price, macerate_price, season
        FROM {FruitRepository.TABLE}
        WHERE alcool_price IS NOT NULL
          AND season = ?
        ORDER BY alcool_price DESC, id ASC
        LIMIT 10
        """
        with get_connection() as conn:
            rows = conn.execute(sql, (season,)).fetchall()
            return [FruitRepository._from_row(r) for r in rows]



def save_fruit(fruit: Fruit) -> Fruit:
    return FruitRepository.insert(fruit) if fruit.id is None else FruitRepository.update(fruit)
