# Base Image
FROM python:3.12

# Prevents Python from writing pyc files
ENV PYTHONDONTWRITEBYTECODE=1

# Shows logs directly
ENV PYTHONUNBUFFERED=1

# Create app directory
WORKDIR /app

# Copy requirements first
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose Django port
EXPOSE 8000

# Run Django server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]


