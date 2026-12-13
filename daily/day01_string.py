line = "2026-12-12 10:23:45 INFO system boot completed"

date, time, level, message = line.split(" ", 3)

print(f"Date: {date}")
print(f"Time: {time}")
print(f"Level: {level}")
print(f"Message: {message}")

a = 16

print("test %o" % a)


b= "123abcAa"
print(b.center(10, "*"))  # 输出：***123abc**
print(b.endswith("c"))  

c="{} testformat {}".format("this is", "test")
print(c)

print(b.format())  # 输出：1
print(len(b))  # 输出：7
print(b.find("a",4,len(b)))  # 输出：3\

d=f"this is {b} testformat {c}"
print(d)  # 输出：this is 123abcAa testformat this is testformat    

s = " Error: Task FAILED "

print(s.strip().lower())  # 输出：error: task failed

s=s.strip().lower()

level="ERROR"
count=3 

print(f"Level: {level} occured {count} times")  # 输出：Level: ERROR, Count: 3
print("warn" in s or "error" in s)  # 输出：True


t="[ERROR] disk full"

