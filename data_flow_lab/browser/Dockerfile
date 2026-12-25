# The lab's browser: Chromium on a virtual screen, inside the closed lab network. Added to Microsoft's Playwright
# image: certutil (to trust the lab's own certificates), a VNC server and a small window manager (the virtual
# screen), noVNC (shows that screen in the browser on your computer) and the Lato font.
FROM mcr.microsoft.com/playwright/python:v1.66.0-noble@sha256:3bf4f79ee1a783259b966e0b6f5ec2275c50090afdcb08b12bb4cc03d53396d0
RUN pip install --no-cache-dir --break-system-packages playwright==1.66.0 \
 && apt-get update && apt-get install -y --no-install-recommends \
      libnss3-tools tigervnc-standalone-server openbox novnc websockify fonts-lato \
 && rm -rf /var/lib/apt/lists/* \
 && echo '<!DOCTYPE html><meta http-equiv="refresh" content="0; url=vnc.html?autoconnect=1&resize=scale&reconnect=1">' > /usr/share/novnc/index.html \
 && mkdir /work && chown pwuser /work
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY . /app
RUN printf '#!/bin/sh\nexec python3 /app/check.py "$@"\n' > /usr/local/bin/check && chmod +x /usr/local/bin/check
USER pwuser
WORKDIR /home/pwuser
