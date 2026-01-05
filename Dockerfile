FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Generate data and train model during build (simplification for this demo)
# In production, these would be separate CI/CD steps or volume mounts
RUN python -m src.data.make_dataset
RUN python -m src.models.train_model

# Expose port
EXPOSE 8000

# Command to run the API
CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
