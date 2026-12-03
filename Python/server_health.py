servers = {
	"Web Server": 75,
	"Database Server": 90,
	"Application Server": 45,
	"Jenkins Server": 85
}

def check_health(name, usage):
    print(name, "Disk Usage:" , usage, "%")
    if usage >=80:
         print("WARNING: Disk usage is high")
    else:
        print("Status: Healthy")
    print("-------------------")
for name, usage in servers.items():
    check_health(name,usage)
