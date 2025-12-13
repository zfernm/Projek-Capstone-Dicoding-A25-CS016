# Dockerfile untuk TelcoAI (Flask + ML)
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install system dependencies (optional tapi aman buat banyak lib)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements dan install
COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy seluruh kode ke dalam container
COPY . .

# Environment default (bisa di-override oleh docker-compose)
ENV FLASK_ENV=production \
    PYTHONUNBUFFERED=1

# Expose port Flask
EXPOSE 5000

# Jalankan app
# Untuk simple dev/demo: pakai python app.py (Flask dev server)
CMD ["python", "app.py"]
