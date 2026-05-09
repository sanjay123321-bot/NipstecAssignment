# weekdays
day_number=int(input("enter day number 1 to 6\n"))
if day_number>=1  and  day_number <= 5:
 day = 'Weekday'
 print(day)
elif day_number == 6:
 day = 'Saturday'
 print(day)
elif day_number == 0:
 day = 'Sunday'
 print(day)
else:
 day = ''
 raise ValueError(
 str(day_number) + ' is not a valid day number.')
