FROM python:3.9-slim

WORKDIR /app

COPY . /app

RUN pip install -r req.txt

CMD ["streamlit", "run", "self.py", "--server.port", "8501", "--server.address", "0.0.0.0"]