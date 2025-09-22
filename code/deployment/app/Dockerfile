
FROM python:3.12-slim

# set working directory
WORKDIR /app

# copy requirements
RUN pip install --no-cache-dir streamlit requests

# copy the app code
COPY app.py .

# streamlit default port
EXPOSE 8501

# run streamlit
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
