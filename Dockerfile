FROM python:3.12-alpine
WORKDIR /app
COPY app.py .
EXPOSE 9510
CMD ["python3", "app.py"]
