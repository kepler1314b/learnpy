# 热身练习：collections.Counter 词频统计
# 注：原写法 from collections import counter（小写）会报错，正确为 Counter
from collections import Counter

words = ["apple", "banana", "apple", "cherry", "banana", "apple"]

print(Counter(words).most_common(1))
