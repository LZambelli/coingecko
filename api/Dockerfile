# Dockerfile - CoinGecko API Scraper

# 1. Imagem base com Python 3.11
FROM python:3.11-slim

# 2. Diretório de trabalho dentro do container
WORKDIR /app

# 3. Copiar todos os arquivos do projeto para o container
COPY . /app

# 4. Instalar dependências
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# 5. Criar diretórios de saída dentro do container
RUN mkdir -p output/dados output/logs

# 6. Comando padrão ao iniciar o container
CMD ["python", "main.py"]
