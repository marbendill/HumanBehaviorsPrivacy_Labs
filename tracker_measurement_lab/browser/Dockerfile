# The lab's browser: Chrome for Testing with its developer tools on a virtual screen, inside the closed lab network.
# Added to Microsoft's Playwright image: certutil (to trust the lab's own certificates), a VNC server and a small
# window manager (the virtual screen), noVNC (shows that screen in the browser on your computer), Tk (the bar with the
# lab's buttons) and the Lato font.
# The change to noVNC's rfb.js: a right-click is sent on as one short click. Chrome on Linux opens a menu when the button
# goes down, and letting go would choose whatever line of a long menu is under the pointer.
FROM mcr.microsoft.com/playwright/python:v1.66.0-noble@sha256:3bf4f79ee1a783259b966e0b6f5ec2275c50090afdcb08b12bb4cc03d53396d0
RUN pip install --no-cache-dir --break-system-packages playwright==1.66.0 \
 && apt-get update && apt-get install -y --no-install-recommends \
      libnss3-tools tigervnc-standalone-server openbox novnc websockify python3-tk fonts-lato \
 && rm -rf /var/lib/apt/lists/* \
 && sed -i "s:<bottom>0</bottom>:<bottom>48</bottom>:" /etc/xdg/openbox/rc.xml \
 && sed -i 's/true, 1 << ev.button);/& if (ev.button === 2) this._handleMouseButton(pos.x, pos.y, false, 4);/' /usr/share/novnc/core/rfb.js \
 && grep -q 'ev.button === 2' /usr/share/novnc/core/rfb.js \
 && echo '<!DOCTYPE html><meta http-equiv="refresh" content="0; url=vnc.html?autoconnect=1&resize=scale&reconnect=1">' > /usr/share/novnc/index.html
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY . /app
RUN printf '#!/bin/sh\nexec python3 /app/check.py "$@"\n' > /usr/local/bin/check \
 && printf '#!/bin/sh\nexec python3 /app/servers.py "$@"\n' > /usr/local/bin/received \
 && chmod +x /usr/local/bin/check /usr/local/bin/received
USER pwuser
WORKDIR /home/pwuser
