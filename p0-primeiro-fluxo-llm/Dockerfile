FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY exemplos/ ./exemplos/

EXPOSE 8080

CMD ["python", "-u", "src/main.py"]