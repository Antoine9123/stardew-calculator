from __future__ import annotations

import sqlite3
from typing import Optional, List

from database.db_run import get_connection
from model.entities.Crop import Crop


class CropRepository:
    TABLE = "crops"

    # --- Mappers ---
    @staticmethod
    def _from_row(row: sqlite3.Row) -> Crop:
        return Crop(
            id=row["id"],
            name=row["name"],
            price=row["price"],
            normal_price=row["normal_price"],
            silver_price=row["silver_price"],
            gold_price=row["gold_price"],
            jare_price=row["jare_price"],
            growing_time=row["growing_time"],
            isAutomn=bool(row["isAutomn"]),
            isWinter=bool(row["isWinter"]),
            isSummer=bool(row["isSummer"]),
            isSpring=bool(row["isSpring"]),
            produce_more=bool(row["produce_more"]),
        )

    # --- READ ---
    @staticmethod
    def getById(crop_id: int) -> Optional[Crop]:
        sql = f"""
        SELECT id, name, price, normal_price, silver_price, gold_price, jare_price,
               growing_time, isAutomn, isWinter, isSummer, isSpring, produce_more
        FROM {CropRepository.TABLE}
        WHERE id = ?
        """
        with get_connection() as conn:
            row = conn.execute(sql, (crop_id,)).fetchone()
            return CropRepository._from_row(row) if row else None

    @staticmethod
    def getByName(name: str) -> Crop:
        sql = f"""
        SELECT id, name, price, normal_price, silver_price, gold_price, jare_price,
               growing_time, isAutomn, isWinter, isSummer, isSpring, produce_more
        FROM {CropRepository.TABLE}
        WHERE name = ? COLLATE NOCASE
        """
        with get_connection() as conn:
            row = conn.execute(sql, (name,)).fetchone()
            return CropRepository._from_row(row) if row else None

    @staticmethod
    def getAll() -> List[Crop]:
        sql = f"""
        SELECT id, name, price, normal_price, silver_price, gold_price, jare_price,
               growing_time, isAutomn, isWinter, isSummer, isSpring, produce_more
        FROM {CropRepository.TABLE}
        ORDER BY id
        """
        with get_connection() as conn:
            rows = conn.execute(sql).fetchall()
            return [CropRepository._from_row(r) for r in rows]

    # --- WRITE ---
    @staticmethod
    def insert(crop: Crop) -> Crop:
        if crop.id is not None:
            raise ValueError("insert() attend un Crop sans id (id=None).")

        sql = f"""
        INSERT INTO {CropRepository.TABLE}
        (name, price, normal_price, silver_price, gold_price, jare_price,
         growing_time, isAutomn, isWinter, isSummer, isSpring, produce_more)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (
            crop.name,
            crop.price,
            crop.normal_price,
            crop.silver_price,
            crop.gold_price,
            crop.jare_price,
            crop.growing_time,
            int(crop.isAutomn),
            int(crop.isWinter),
            int(crop.isSummer),
            int(crop.isSpring),
            int(crop.produce_more),
        )

        with get_connection() as conn:
            cur = conn.execute(sql, params)
            crop.id = int(cur.lastrowid)

        return crop

    @staticmethod
    def update(crop: Crop) -> Crop:
        if crop.id is None:
            raise ValueError("update() attend un Crop avec id (id non-None).")

        sql = f"""
        UPDATE {CropRepository.TABLE}
        SET name = ?,
            price = ?,
            normal_price = ?,
            silver_price = ?,
            gold_price = ?,
            jare_price = ?,
            growing_time = ?,
            isAutomn = ?,
            isWinter = ?,
            isSummer = ?,
            isSpring = ?,
            produce_more = ?
        WHERE id = ?
        """
        params = (
            crop.name,
            crop.price,
            crop.normal_price,
            crop.silver_price,
            crop.gold_price,
            crop.jare_price,
            crop.growing_time,
            int(crop.isAutomn),
            int(crop.isWinter),
            int(crop.isSummer),
            int(crop.isSpring),
            int(crop.produce_more),
            crop.id,
        )

        with get_connection() as conn:
            cur = conn.execute(sql, params)
            if cur.rowcount == 0:
                raise LookupError(f"Aucun Crop trouvé avec id={crop.id}.")

        return crop

    @staticmethod
    def deleteById(crop_id: int) -> None:
        sql = f"DELETE FROM {CropRepository.TABLE} WHERE id = ?"
        with get_connection() as conn:
            conn.execute(sql, (crop_id,))


def save_crop(crop: Crop) -> Crop:
    return CropRepository.insert(crop) if crop.id is None else CropRepository.update(crop)
