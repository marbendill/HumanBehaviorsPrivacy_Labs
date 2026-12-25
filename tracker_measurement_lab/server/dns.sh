#!/bin/sh
# A certificate authority for this lab only, and one certificate for the lab's names. Both last 30 days and are made
# again at the next start when less than a week is left. The CA's key is deleted once it has signed; the lab browser
# is the only thing that trusts it.
set -eu
cd /certs
if ! openssl x509 -checkend 604800 -noout -in site.pem >/dev/null 2>&1; then
  openssl req -x509 -newkey rsa:2048 -nodes -days 30 -subj "/CN=Practice Lab CA" -keyout ca.key -out ca.pem 2>/dev/null
  openssl req -newkey rsa:2048 -nodes -subj "/CN=Practice Lab" -keyout site.key -out site.csr 2>/dev/null
  printf 'subjectAltName=DNS:recipes.example,DNS:static.recipes.example,DNS:trails.example,DNS:stats.trails.example,DNS:filenook.example,DNS:tallowick.example,DNS:larkspan.example,DNS:idmatch.example,DNS:bidwick.example,DNS:printmoss.example\n' > san
  openssl x509 -req -in site.csr -CA ca.pem -CAkey ca.key -CAcreateserial -days 30 -extfile san -out site.pem 2>/dev/null
  rm ca.key site.csr san
fi
exec dnsmasq --conf-file=/app/dnsmasq.conf --user= --pid-file=
