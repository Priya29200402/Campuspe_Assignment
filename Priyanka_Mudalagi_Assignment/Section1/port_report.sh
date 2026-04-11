#!/bin/bash

# Check if IP is given

if [ "$1" == "" ]
then
echo "Enter IP address "
exit
fi

ip=$1
file="scan_result.txt"

open_count=0

echo "Scanning $ip" > $file
echo "------------------" >> $file

# Checking ports one by one

for port in 21 22 80 443 3306
do
nc -z $ip $port

```
if [ $? -eq 0 ]
then
    echo "Port $port OPEN" >> $file
    open_count=$((open_count+1))
else
    echo "Port $port CLOSED" >> $file
fi
```

done

echo "------------------" >> $file
echo "Total open ports: $open_count" >> $file

echo "Done! Check file: $file"
echo "Open ports: $open_count"
