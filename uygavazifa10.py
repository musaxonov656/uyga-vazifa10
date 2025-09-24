def nom():
    for i in range(0, 101, 5):
        yield i
for i in nom():
    print(i, end=" ")

# 2misol
def gen_words(text):
    for i in text.split():
        yield i

for l in gen_words("Salom Ali"):
    print(l)

# 3misol

def text(text):
    harflar= set("a,e,i,o,u")
    for i in text:
        if i in harflar:
            yield i

print(list(text("harf")))

# 4misol

def gen_fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

son = gen_fibonacci()
for i in range(10):
    print(next(son), end=" ")

# 5misol
def gen_squares():
    n = 1
    while True:
        yield n * n
        n += 1
son = gen_squares()
for i in range(5):
    print(next(son), end=" ")

# 6misol

def royhat(iterable):
    seen = set()
    for l in iterable:
        if l not in seen:
            seen.add(l)
            yield l

print(list(royhat([1, 2, 2, 3, 1, 4, 4])))




# 7misol
def sum(numbers):
    for i in numbers:
        s = 0
        x = abs(int(i))
        while x:
            s += x % 10
            x //= 10
        yield s

print("Raqamlar yig'indisi:", list(sum([123, 45, 6])))

# 8misol
import random

def random_son():
    while True:
        yield random.randint(1, 100)

son= random_son()
print("Random sonlar:", [next(son) for i in range(5)])

# 9misol

import datetime

def secund():
    while True:
        yield datetime.datetime.now().second
vaqt =secund()
print("Sekundlar:", [next(vaqt) for _ in range(3)])

# 10misol

def lugat(text):
    for i in text.split():
        if i == i[::-1]:
            yield i[::-1]
print( list(lugat("salom ali ishlar qalay")))








