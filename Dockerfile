FROM python:3.11-slim

WORKDIR /app.py-sharu   

COPY app.py .

CMD [ "python", "app.py"]

