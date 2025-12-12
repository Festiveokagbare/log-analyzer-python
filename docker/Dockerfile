FROM python:3.10-slim

WORKDIR /app

COPY src/solution.py /app/
COPY logs/ /app/logs/
COPY requirements.txt .

RUN pip install -r requirements.txt

CMD ["python", "solution.py"]
