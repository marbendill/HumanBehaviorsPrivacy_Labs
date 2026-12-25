# Debian with its own Python, NumPy, SciPy and nano, plus matplotlib and Google's differential privacy accountant.
# Built online, once; the lab itself runs with no network.
#
# The Debian versions are pinned to the software's own version (NumPy 2.2.4). The star stands for Debian's part of the
# number, which goes up when Debian fixes a bug: Debian then takes the old package away, and an exact pin would stop working.
# NumPy and SciPy are Debian's on purpose. The ones from PyPI carry another math library (OpenBLAS) inside; this lab uses
# libblas3 and liblapack3, the Netlib reference libraries. The build stops if a file named openblas is in the image.
FROM debian:13.8-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update && apt-get install -y --no-install-recommends \
      'python3=3.13.*' 'python3-venv=3.13.*' 'python3-numpy=1:2.2.4*' 'python3-scipy=1.15.3*' \
      'libblas3=3.12.1*' 'liblapack3=3.12.1*' 'nano=8.4*' \
 && rm -rf /var/lib/apt/lists/* \
 && useradd --uid 1000 --create-home student \
 && echo 'umask 000  # files made in work/ can also be changed from your own computer' >> /etc/bash.bashrc
COPY setup/requirements.txt /tmp/requirements.txt
RUN python3 -m venv --system-site-packages /opt/venv \
 && /opt/venv/bin/pip install --no-cache-dir --no-deps --only-binary :all: -r /tmp/requirements.txt \
 && /opt/venv/bin/pip check \
 && ! find / -xdev -iname '*openblas*' | grep .
ENV PATH=/opt/venv/bin:$PATH
COPY setup/nanorc /etc/nanorc
COPY setup/start.sh setup/lab_check.py /opt/lab/
COPY programs /opt/lab/programs
COPY part2 /opt/lab/part2
RUN printf '#!/bin/sh\numask 000\nexec python3 /opt/lab/lab_check.py "$@"\n' > /usr/local/bin/check && chmod 755 /usr/local/bin/check \
 && chmod -R a+rwX /opt/lab  # the lab runs read-only, so nobody can change these
USER student
WORKDIR /lab
CMD ["sh", "/opt/lab/start.sh"]
