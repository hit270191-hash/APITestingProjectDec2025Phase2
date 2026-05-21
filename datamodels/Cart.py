from dataclasses import dataclass
from typing import List
from datamodels.CartItem import CartItem


@dataclass
class Cart:
    userId: int
    date:str
    product:List[CartItem]