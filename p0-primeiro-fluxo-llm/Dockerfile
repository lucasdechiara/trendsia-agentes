FROM python:3.11-slim

WORKDIR /app

# Copia e instala dependências primeiro (aproveita cache do Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código-fonte e os exemplos
COPY src/ ./src/
COPY exemplos/ ./exemplos/

# Mantém o container ativo ou executa o script interativamente
CMD ["python", "src/main.py"]