FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir fastapi scikit-learn joblib uvicorn

# copy the entire project
COPY . .

EXPOSE 8000

CMD ["uvicorn", "code.deployment.api.api:app", "--host", "0.0.0.0", "--port", "8000"]
