
#!/bin/bash

echo "=== SERVER HEALTH REPORT ==="

echo "Hostname : "
hostname

echo "Uptime: "
uptime

echo "Disk Usage : "
df -h

echo "Memory Usage : "
free -h

echo "Top CPU Processes : "
ps aux --sort=-%cpu | head -6

echo "Root Filesystem Disk Usage : "
df -P / | awk 'NR==2 {print $5}'

echo "Disk Usage Status : "
df -P / | awk 'NR==2 {
	usage = $5
	if(usage >80)
		print "WARNING : Disk usage is high !!"
	else
		print "Disk usage is normal."
}'
