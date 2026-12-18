import psutil

def check_cpu():
    cpu=psutil.cpu_percent(interval=1)

    print(f"CPU Usage: {cpu}%")

    if cpu>80 :
        print("Warning: High CPU usage !")
    else:
        print("CPU is normal")

def check_memory():
    memory=psutil.virtual_memory()

    print(f"RAM Usage: {memory.percent}%")

    if memory.percent>80 :
        print("Warning: High RAM usage !")
    else:
        print("RAM is normal")

def check_disk():
    disk=psutil.disk_usage("/")

    print(f"Disk Usage: {disk.percent}%")

    if disk.percent>80 :
        print("Warning: High Disk usage !")
    else:
        print("Disk is normal")

print("----- Server health monitor ---------")

check_cpu()
check_memory()
check_disk()
