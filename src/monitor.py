import shutil
import os

print("-----Server Health Monitor----")

#Disk Monitoring
disk= shutil.disk_usage("/")
disk_usage=(disk.used / disk.total)*100
#shutil.disk_usage("/") : retrive filesystem usage

print(f"Disk Usage: {disk_usage: .2f}%")

if disk_usage > 80 :
    print("Warning : High disk usage !")
else :
    print("Disk usage is normal")

#CPU Monitoring
cpu_count=os.cpu_count()
#os.cpu_count(): return number od logical CPUs available 

print(f"Available CPUs : {cpu_count}")
