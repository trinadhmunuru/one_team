# 1. Python base image (Stable version)
FROM python:3.12-slim

# 2. Terminal lo outputs ventane kanipinchadaniki (Buffering off)
ENV PYTHONUNBUFFERED=1

# 3. Container lopala 'app' ane folder create chesi workspace ga set chey
WORKDIR /app

# 4. OS level dependencies (MySQL client build avvadaniki konni tools kavali)
RUN apt-get update && apt-get install -y \
    default-libmysqlclient-dev \
    build-essential \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*

# 5. Requirements file copy chesi libraries install chey
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# 6. Project files annitini container loki copy chey
COPY . /app/

# 7. Django server start chey (0.0.0.0 vadithe ne baita nunchi access untundi)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]