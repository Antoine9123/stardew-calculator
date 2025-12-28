
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Fruit:
    id: Optional[int] = None
    name: str = ""
    price: float = 0.0
    alcool_price: float = 0.0
    macerate_price: float = 0.0
    season: Optional[str] = None

    def setName(self, name: str) -> "Fruit":
        self.name = name
        return self

    def setPrice(self, price: float) -> "Fruit":
        self.price = float(price)
        return self

    def setAlcoolPrice(self, alcool_price: float) -> "Fruit":
        self.alcool_price = float(alcool_price)
        return self

    def setMaceratePrice(self, macerate_price: float) -> "Fruit":
        self.macerate_price = float(macerate_price)
        return self
