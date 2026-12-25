# The lab's servers in one small image: BIND (the name server, for plain and for encrypted lookups) and Python's own web
# server. openssl makes the lab's certificates.
FROM debian:13.8-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update && apt-get install -y --no-install-recommends python3 openssl bind9 bind9-dnsutils \
 && rm -rf /var/lib/apt/lists/* /etc/bind/rndc.key \
 && useradd --uid 1000 lab && mkdir /certs /log && chown lab /certs /log
COPY . /app
USER lab
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
