from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Crop:
    id: Optional[int]

    name: str
    price: float

    normal_price: Optional[float] = None
    silver_price: Optional[float] = None
    gold_price: Optional[float] = None
    jare_price: Optional[float] = None

    growing_time: int = 0

    isAutomn: bool = False
    isWinter: bool = False
    isSummer: bool = False
    isSpring: bool = False

    produce_more: bool = False
