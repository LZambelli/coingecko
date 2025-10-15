class CollectCoinsService:
    def __init__(self, scraper, repository):
        self.scraper = scraper
        self.repository = repository

    def execute(self, limit=100, symbols=None, filename="coins.xlsx"):
        """
        limit: número máximo de moedas
        symbols: lista de siglas para filtrar
        """
        coins = self.scraper.collect(limit=limit, symbols=symbols)
        self.repository.save(coins, filename=filename)
        return coins
