#!/bin/sh
# Trust the lab's certificate authority (this container's Chromium only), start the virtual screen, open the desk.
set -eu
rm -rf "$HOME/.pki/nssdb" /tmp/ready /tmp/.X99-lock /tmp/.X11-unix/X99
mkdir -p "$HOME/.pki/nssdb"
certutil -d "sql:$HOME/.pki/nssdb" -N --empty-password
certutil -d "sql:$HOME/.pki/nssdb" -A -t "C,," -n "Practice Lab CA" -i /certs/ca.pem
Xtigervnc "$DISPLAY" -geometry "$SCREEN" -depth 24 -rfbport 5900 -SecurityTypes None -AlwaysShared \
  -AcceptSetDesktopSize=0 &
until [ -S /tmp/.X11-unix/X99 ]; do sleep 0.2; done
openbox &
exec python3 /app/desk.py
