# TopMail Suite — License Gate image
FROM python:3.12-slim
RUN apt-get update \
 && apt-get install -y --no-install-recommends curl \
 && rm -rf /var/lib/apt/lists/* \
 && pip install --no-cache-dir cryptography
WORKDIR /app
COPY gate.py /app/gate.py
# Health endpoint the `api` service waits on (200 = licensed, 503 = lapsed)
EXPOSE 8787
ENTRYPOINT ["python", "/app/gate.py"]
