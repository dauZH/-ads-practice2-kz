"""Task 3: queue/deque operations and a list-versus-deque timing comparison."""

from collections import deque
from timeit import repeat


def list_queue(n):
    queue = list(range(n))
    while queue:
        queue.pop(0)


def deque_queue(n):
    queue = deque(range(n))
    while queue:
        queue.popleft()


def measure_queue_performance():
    results = {}
    print("n, list pop(0) секунд, deque popleft() секунд, жылдамырақ")
    for n in (1000, 2000, 4000):
        list_time = min(repeat(lambda: list_queue(n), repeat=3, number=1))
        deque_time = min(repeat(lambda: deque_queue(n), repeat=3, number=1))
        results[n] = (list_time, deque_time)
        faster = "deque" if deque_time < list_time else "list"
        print(f"{n}, {list_time:.6f}, {deque_time:.6f}, {faster}")

    list_ratio = results[4000][0] / results[2000][0]
    deque_ratio = results[4000][1] / results[2000][1]
    print(f"t(4000)/t(2000): list={list_ratio:.2f}, deque={deque_ratio:.2f}")


def run_checks():
    queue = deque()
    queue.extend(("A", "B", "C"))
    assert queue.popleft() == "A"
    assert list(queue) == ["B", "C"]

    requests = deque(("B", "C"))
    requests.append("D")
    requests.appendleft("URGENT")
    assert list(requests) == ["URGENT", "B", "C", "D"]
    assert requests.popleft() == "URGENT"
    assert requests.pop() == "D"
    assert list(requests) == ["B", "C"]


if __name__ == "__main__":
    run_checks()
    queue = deque()
    for value in ("A", "B", "C"):
        queue.append(value)
    print("dequeue:", queue.popleft(), "қалғаны:", list(queue))

    requests = deque(("B", "C"))
    requests.append("D")
    requests.appendleft("URGENT")
    print("append және appendleft кейін:", list(requests))
    print("popleft:", requests.popleft())
    print("pop:", requests.pop(), "қалды:", list(requests))

    measure_queue_performance()
    print("Тексерулер өтті.")
