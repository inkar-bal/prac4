from datetime import datetime
now = datetime.now()
print(now.strftime("%Y-%m-%d"))


print(now.strftime("%H:%M:%S"))



print(now.strftime("%d/%m/%Y"))



print(now.strftime("%A, %B %d, %Y"))


from datetime import datetime
date_str = "17-02-2026"
dt = datetime.strptime(date_str, "%d-%m-%Y")
print(dt)