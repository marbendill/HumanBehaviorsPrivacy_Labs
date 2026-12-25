#!/bin/sh
# Every start of the lab: new copies of the programs and the tables in the home folder. The `work` folder is not touched.
set -e
cd /home/lab
cp /opt/lab/programs/* .
cp -r /opt/lab/part2 .
chmod a+w *.py  # so a copy in `work` can also be changed from your own computer, whatever your user number is there
touch /tmp/ready
exec sleep infinity
