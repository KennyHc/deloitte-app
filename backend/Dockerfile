FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8080

# Run migrations then start gunicorn
CMD ["sh", "-c", "flask db upgrade && gunicorn -b 0.0.0.0:8080 -w 2 --timeout 60 run:app"]
