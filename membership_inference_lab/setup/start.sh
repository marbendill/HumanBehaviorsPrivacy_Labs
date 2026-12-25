#!/bin/sh
# Every start of the lab: the programs and new copies of the tables in /lab. The `work` folder is not touched.
set -e
umask 000                             # copies in work/ can also be changed from your own computer
cd /lab
cp /opt/lab/programs/*.py .
cp -r /opt/lab/part2 .
chmod 755 part2
python3 make_data.py > clinic.csv
touch /tmp/ready
exec sleep infinity
