#!/bin/sh
# The first time, make a certificate authority for this lab only and one certificate for each server. The authority's key is
# deleted as soon as it has signed, and only the lab's own browser trusts it. They are made again in the last week before
# they run out. Then start the name server.
set -eu
cd /certs
if ! openssl x509 -checkend 604800 -noout -in ca.pem >/dev/null 2>&1; then
  openssl req -x509 -newkey rsa:2048 -nodes -days 825 -subj "/CN=Practice Lab CA" \
    -addext "keyUsage=critical,keyCertSign,cRLSign" -keyout ca.key -out new.pem 2>/dev/null
  for name in dns library updates; do
    openssl req -newkey rsa:2048 -nodes -subj "/CN=$name.example" -keyout "$name.key" -out "$name.csr" 2>/dev/null
    printf 'subjectAltName=DNS:%s.example\n' "$name" > san
    openssl x509 -req -in "$name.csr" -CA new.pem -CAkey ca.key -CAcreateserial -days 825 -extfile san -out "$name.pem" 2>/dev/null
  done
  rm ca.key ./*.csr san
  mv new.pem ca.pem
fi
exec named -g -c /app/named.conf
