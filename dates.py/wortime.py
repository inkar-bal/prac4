from datetime import datetime, timezone
utc_now = datetime.now(timezone.utc)
print(utc_now)




from datetime import datetime, timezone, timedelta
tz = timezone(timedelta(hours=6))  # UTC+6
dt = datetime.now(tz)
print(dt)




from datetime import datetime, timezone, timedelta
utc = datetime.now(timezone.utc)
local = utc.astimezone(timezone(timedelta(hours=6)))
print(local)





print(local.tzinfo)




from datetime import datetime, timezone, timedelta
tz1 = timezone(timedelta(hours=0))
tz2 = timezone(timedelta(hours=6))

dt1 = datetime(2026, 2, 17, 12, 0, tzinfo=tz1)
dt2 = datetime(2026, 2, 17, 18, 0, tzinfo=tz2)

print(dt1 == dt2)