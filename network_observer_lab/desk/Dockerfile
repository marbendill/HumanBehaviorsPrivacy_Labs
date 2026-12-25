# The lab's computer: a virtual screen with a real browser (Chromium) and the real Wireshark window on it.
#
# Wireshark is built here from the Wireshark Foundation's own source, for two reasons: it is the version the guide shows,
# and the parts this lab doesn't need can be left out (voice codecs, remote capture tools and so on). "OFF" below is that
# list. This is the slow part of the first start.
FROM debian:13.8-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979 AS build
RUN apt-get update && apt-get install -y --no-install-recommends cmake ninja-build g++ flex python3 xz-utils \
      libglib2.0-dev libgcrypt20-dev libc-ares-dev libpcre2-dev libxml2-dev libpcap-dev libcap-dev libspeexdsp-dev \
      zlib1g-dev libbrotli-dev libnghttp2-dev \
      qt6-base-dev qt6-base-dev-tools qt6-tools-dev qt6-tools-dev-tools qt6-l10n-tools qt6-svg-dev libgl-dev
ADD --checksum=sha256:5be0b0432a0d9db9a178d71ac3f58b7fc6b53471bfcbdd18be93d4caf79aa251 \
    https://www.wireshark.org/download/src/all-versions/wireshark-5.0.1.tar.xz /src/
# One build job for each processor core, but never more than one for each GB of free memory.
RUN cd /src && tar xf wireshark-5.0.1.tar.xz && cmake -G Ninja -S wireshark-5.0.1 -B out \
      -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/opt/wireshark -DCMAKE_INSTALL_RPATH=/opt/wireshark/lib \
      $(for part in stratoshark strato rawshark text2pcap mergecap reordercap editcap captype randpkt dftest dcerpcidl2wrs androiddump \
          sshdump ciscodump dpauxmon randpktdump wifidump udpdump sdjournal sharkd mmdbresolve; do echo "-DBUILD_$part=OFF"; done) \
      $(for part in SPANDSP BCG729 SBC AMRNB AMRWB ILBC OPUS SINSP LUA SMI GNUTLS PKCS11 KERBEROS NETLINK LIBSSH MINIZIP MINIZIPNG \
          LZ4 SNAPPY ZSTD ZLIBNG XXHASH NGHTTP3 CPUINFO SOFTWARE_UPDATE; do echo "-DENABLE_$part=OFF"; done) \
 && cores=$(nproc) && free=$(awk '/MemAvailable/ {print int($2 / 1000000)}' /proc/meminfo) \
 && jobs=$((cores < free ? cores : free)) && ninja -C out -j $((jobs > 1 ? jobs : 1)) && ninja -C out install/strip

FROM debian:13.8-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
# certutil (libnss3-tools) makes this browser trust the lab's own certificates; TigerVNC is the virtual screen and noVNC
# shows it in the browser on your computer; openbox lets windows be moved; xdotool types for the lab's check.
# The change to noVNC's rfb.js: a right-click is sent on as one short click. Wireshark opens its menu when the button goes
# down, and if the mouse moved a little before you let go, it would choose the line of the menu under the pointer.
RUN apt-get update && apt-get install -y --no-install-recommends \
      chromium libnss3-tools tigervnc-standalone-server novnc websockify openbox wmctrl xdotool procps python3 \
      fonts-lato fonts-dejavu-core libcap2-bin libglib2.0-0t64 libgcrypt20 libcares2 libpcre2-8-0 libxml2 libpcap0.8t64 \
      libspeexdsp1 zlib1g libbrotli1 libnghttp2-14 libqt6core6t64 libqt6concurrent6 libqt6gui6 libqt6network6 \
      libqt6printsupport6 libqt6svg6 libqt6widgets6 libqt6dbus6 qt6-qpa-plugins \
 && rm -rf /var/lib/apt/lists/* \
 && sed -i "/_handleMouse(ev)/,/case 'mousemove'/ s/this._handleMouseButton(pos.x, pos.y, bmask);/& if (down \&\& ev.button === 2) this._handleMouseButton(pos.x, pos.y, bmask \& ~4);/" \
      /usr/share/novnc/core/rfb.js \
 && echo '<!DOCTYPE html><meta http-equiv="refresh" content="0; url=vnc.html?autoconnect=1&resize=scale&reconnect=1">' > /usr/share/novnc/index.html
COPY --from=build /opt/wireshark /opt/wireshark
COPY . /app
# Only the small capture helper, dumpcap, may read the network card. Wireshark itself runs as an ordinary user, which is
# also how it should be on your computer.
RUN setcap cap_net_raw=ep /opt/wireshark/bin/dumpcap \
 && for p in check background; do printf '#!/bin/sh\nexec python3 /app/%s.py "$@"\n' "$p" > /usr/local/bin/$p; chmod +x /usr/local/bin/$p; done \
 && useradd --uid 1000 --create-home lab && mkdir /screen && chown lab /screen
USER lab
WORKDIR /home/lab
ENV DISPLAY=:99 SCREEN=1600x900 TZ=UTC PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PATH=/opt/wireshark/bin:/usr/local/bin:/usr/bin:/bin
