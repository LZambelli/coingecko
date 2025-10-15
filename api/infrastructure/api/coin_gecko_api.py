# infrastructure/apis/coin_gecko_api.py

import requests
from domain.models import Coin

class CoinGeckoAPI:
    URL = "https://api.coingecko.com/api/v3/coins/markets"

    def __init__(self, vs_currency="usd"):
        self.vs_currency = vs_currency

    def collect(self, limit=100, symbols=None):
        """
        limit: número máximo de moedas (até 250)
        symbols: lista de siglas (ex: ['BTC', 'ETH']) para filtrar
        """
        params = {
            "vs_currency": self.vs_currency,
            "order": "market_cap_desc",
            "per_page": min(limit, 250),
            "page": 1,
            "price_change_percentage": "1h,24h,7d"
        }

        response = requests.get(self.URL, params=params)
        response.raise_for_status()
        data = response.json()

        coins = []
        not_found = []

        for entry in data:
            symbol = entry["symbol"].upper()

            # Filtra por símbolo, se necessário
            if symbols and symbol not in [s.upper() for s in symbols]:
                continue

            coin = Coin(
                rank=entry.get("market_cap_rank"),
                name=entry.get("name"),
                symbol=symbol,
                price=f"${entry.get('current_price', 0):,.2f}",
                h1=f"{entry.get('price_change_percentage_1h_in_currency', 0):.2f}%",
                h24=f"{entry.get('price_change_percentage_24h_in_currency', 0):.2f}%",
                d7=f"{entry.get('price_change_percentage_7d_in_currency', 0):.2f}%",
                volume_24h=f"${entry.get('total_volume', 0):,.0f}",
                marketcap=f"${entry.get('market_cap', 0):,.0f}",
            )
            coins.append(coin)

        # Identifica siglas não encontradas
        if symbols:
            found_symbols = [coin.symbol.upper() for coin in coins]
            not_found = [s for s in symbols if s.upper() not in found_symbols]

        return coins, not_found
