FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY app.py /app/app.py
COPY portfolio.json /app/portfolio.json

# Support dynamic PORT (for Render) or default to 7860 (for Hugging Face Spaces)
# EXPOSE requires a fixed port, but CMD will use PORT env var dynamically
ENV PORT=7860
EXPOSE 7860

# Use sh to read environment variable dynamically
# Render sets PORT automatically, Hugging Face Spaces uses 7860
CMD sh -c "uvicorn app:app --host 0.0.0.0 --port ${PORT:-7860}"
