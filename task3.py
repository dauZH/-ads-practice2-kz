from collections import deque
from timeit import repeat

q = deque(["Айша", "Әли", "Дана"])
served = q.popleft()

requests = deque(["B", "C"])
requests.append("D")
requests.appendleft("URGENT")
first, last = requests.popleft(), requests.pop()

def list_queue(n):
    q = list(range(n))
    while q:
        q.pop(0)

def deque_queue(n):
    q = deque(range(n))
    while q:
        q.popleft()

def measure(func, n):
    return min(repeat(lambda: func(n), repeat=3, number=1))

for n in (1000, 2000, 4000):
    print(n, measure(list_queue, n), measure(deque_queue, n))