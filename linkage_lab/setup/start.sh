#!/bin/sh
# Every start of the lab: the programs and new copies of the tables in the home folder. The `work` folder is not touched.
set -e
cd /home/lab
cp /opt/lab/programs/*.py .
chmod a+w *.py  # so a copy in work/ can also be changed from your own computer
cp -r /opt/lab/part2 .
python3 make_data.py
touch /tmp/ready
exec sleep infinity
