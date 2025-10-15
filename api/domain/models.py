# domain/models.py

class Coin:
    def __init__(self, rank, name, symbol, price, h1, h24, d7, volume_24h, marketcap):
        self.rank = rank
        self.name = name
        self.symbol = symbol
        self.price = price
        self.h1 = h1
        self.h24 = h24
        self.d7 = d7
        self.volume_24h = volume_24h
        self.marketcap = marketcap

    def to_dict(self):
        return {
            "Rank": self.rank,
            "Moeda": self.name,
            "Sigla": self.symbol,
            "Preço": self.price,
            "1h": self.h1,
            "24h": self.h24,
            "7d": self.d7,
            "Volume 24h": self.volume_24h,
            "Market Cap": self.marketcap,
        }
