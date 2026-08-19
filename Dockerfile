# Stage 1: Build & Dependencies Stage
FROM python:3.11-slim AS builder

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt || true

# Stage 2: Final Lightweight Runtime Stage
FROM python:3.11-slim

LABEL maintainer="Student"
LABEL description="Smart Cold Chain IoT Simulator Container"
LABEL version="1.0.0"

WORKDIR /app

# Create a non-root user for security best practices
RUN addgroup --system appgroup && adduser --system appuser --ingroup appgroup

# Copy python dependencies and application files
COPY --from=builder /root/.local /home/appuser/.local
COPY app.py .

# Ensure non-root ownership
RUN chown -R appuser:appgroup /app
USER appuser

# Set environment path and execution settings
ENV PATH=/home/appuser/.local/bin:$PATH
ENV PYTHONUNBUFFERED=1
ENV DEVICE_ID="coldchain-truck-01"
ENV TELEMETRY_INTERVAL="5"

# Run application
CMD ["python", "app.py"]