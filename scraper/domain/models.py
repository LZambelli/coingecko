##from dataclasses import dataclass
##
##@dataclass
##class Coin:
##    rank: str
##    name: str
##    price: str
##    h1: str
##    h24: str
##    d7: str
##    volume_24h: str
##    liquidity: str
##    marketcap: str

from dataclasses import dataclass

@dataclass
class Coin:
    rank: str
    name: str
    symbol: str
    price: str
    h1: str
    h24: str
    d7: str
    volume_24h: str
    marketcap: str
