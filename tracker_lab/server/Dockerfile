# One small image for the lab's servers: Python's own web server, dnsmasq (names) and openssl (certificates).
# Built online, once; the lab itself runs with no way out.
FROM debian:13.8-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update && apt-get install -y --no-install-recommends python3 dnsmasq-base openssl \
 && rm -rf /var/lib/apt/lists/* \
 && useradd --uid 1000 lab && mkdir /certs && chown lab /certs
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY . /app
USER lab
