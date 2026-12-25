# Debian with its own Python, pandas and nano. Built online, once; the lab itself runs with no network.
#
# The versions are pinned to the software's own version (pandas 2.2.3). The star stands for Debian's part of the number,
# which goes up when Debian fixes a bug: Debian then takes the old package away, and an exact pin would stop working.
# libblas3 and liblapack3 are the Netlib reference math libraries: named here so that apt does not choose others.
FROM debian:13.8-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update && apt-get install -y --no-install-recommends \
      'python3=3.13.*' 'python3-pandas=2.2.3+dfsg-*' 'python3-numpy=1:2.2.4+ds-*' \
      'libblas3=3.12.1-*' 'liblapack3=3.12.1-*' 'nano=8.4-*' \
 && rm -rf /var/lib/apt/lists/* \
 && useradd --uid 1000 --create-home lab \
 && echo 'umask 000  # files made in work/ can also be changed from your own computer' >> /etc/bash.bashrc
COPY setup/nanorc /etc/nanorc
COPY setup/start.sh setup/lab_check.py /opt/lab/
COPY programs /opt/lab/programs
COPY part2 /opt/lab/part2
RUN printf '#!/bin/sh\nexec python3 /opt/lab/lab_check.py "$@"\n' > /usr/local/bin/check && chmod 755 /usr/local/bin/check \
 && chmod -R a+rX /opt/lab
USER lab
WORKDIR /home/lab
CMD ["sh", "/opt/lab/start.sh"]
