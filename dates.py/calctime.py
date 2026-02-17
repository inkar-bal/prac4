from datetime import date
d1 = date(2026, 2, 17)
d2 = date(2026, 3, 1)
diff = d2 - d1
print(diff.days)



from datetime import datetime
dt1 = datetime(2026, 2, 17, 10, 0)
dt2 = datetime(2026, 2, 17, 12, 30)
diff = dt2 - dt1
print(diff)


from datetime import datetime, timedelta
now = datetime.now()
future = now + timedelta(days=10)
print(future)


past = now - timedelta(hours=5)
print(past)



from datetime import date
birth = date(2005, 5, 10)
today = date.today()
age_days = today - birth
print(age_days.days)