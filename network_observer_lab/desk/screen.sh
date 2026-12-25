#!/bin/sh
# Trust the lab's certificate authority (this container's browser only), start the virtual screen, open the two windows.
set -eu
rm -rf "$HOME/.pki/nssdb" /tmp/.X99-lock /tmp/.X11-unix/X99 /tmp/ready /screen/vnc
mkdir -p "$HOME/.pki/nssdb"
certutil -d "sql:$HOME/.pki/nssdb" -N --empty-password
certutil -d "sql:$HOME/.pki/nssdb" -A -t "C,," -n "Practice Lab CA" -i /certs/ca.pem
# The screen is reachable through the file /screen/vnc only, not over the network: it must not show up in the capture.
Xtigervnc "$DISPLAY" -geometry "$SCREEN" -depth 24 -rfbport -1 -rfbunixpath /screen/vnc -SecurityTypes None -AlwaysShared \
  -AcceptSetDesktopSize=0 &
until [ -S /tmp/.X11-unix/X99 ]; do sleep 0.2; done
openbox --config-file /app/openbox.xml &
exec python3 /app/desk.py
