FROM python:3.10-slim

WORKDIR /app

# install system deps for tesseract + libsmid (PyMuPDF may need cmath libs)
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app

EXPOSE 5000
ENV PORT 5000
CMD ["gunicorn", "website.app:app", "--bind", "0.0.0.0:5000", "--workers", "2"]
