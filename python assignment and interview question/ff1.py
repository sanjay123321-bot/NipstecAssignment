import time;  
#prints the number of ticks spent since 12 AM, 1st January 1970  
print(time.time())
print(time.localtime(time.time()))
print(time.asctime(time.localtime(time.time())))  
