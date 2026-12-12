# 热身练习：dict(zip()) 与字典推导式
keys = ["name", "age", "city"]
values = ["Alice", 25, "北京"]

dic = dict(zip(keys, values))
dic2 = {k: v for k, v in zip(keys, values)}

print(dic)
print(dic2)
print(type(dic))
