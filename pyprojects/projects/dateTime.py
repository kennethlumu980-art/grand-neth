from datetime import date
try:
   born =date.fromisoformat(input("date of birth {yy-mm-dd}"))
except:
   raise SystemExit("invalid date")

today=date.today()#get the current date from computer clock
age=today.year - born.year - ((today.month,today.day)<(born.month,born.day))
