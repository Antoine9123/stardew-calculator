from __future__ import annotations

from model.dao.CropRepository import CropRepository
from model.entities.Crop import Crop


class CropService:

    @staticmethod
    def getPriceByDayByName(name: str, days: int):
        crop = CropRepository.getByName(name)
        if not crop:
            raise ValueError(f"Aucune culture trouvée avec le nom '{name}'.")

        incomes = 0

        for day in range(1, days + 1):
            if day <= crop.growing_time:
                continue

            incomes += crop.normal_price
            if not crop.produce_more:
                break

            incomes += crop.normal_price
        return incomes
