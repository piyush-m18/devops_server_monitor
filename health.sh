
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
