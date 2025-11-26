# Use official Python slim image
FROM python:3.11-slim

# Set workdir
WORKDIR /app

# Copy dependencies first for Docker layer caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY app.py .

# Use non-root user (best practice)
RUN useradd --create-home appuser && chown -R appuser /app
USER appuser

# Expose port and run with gunicorn (production-like)
ENV PORT=5000
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app", "--workers", "2"]
