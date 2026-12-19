FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

WORKDIR /app

RUN pip install --no-cache-dir pdm

COPY pyproject.toml pdm.lock ./
RUN pdm install --prod --no-self

COPY README.md ./
COPY src ./src
RUN pdm install --prod

CMD ["pdm", "run", "python", "-m", "user_backend"]
