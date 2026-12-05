FROM python:3.12-slim

WORKDIR /app

COPY docker/wheels/ /wheels/

RUN pip install --no-index --find-links=/wheels Flask==3.1.3

COPY app/ ./app/

EXPOSE 5000

CMD ["python", "app/app.py"]