import time
from calc import sorting 
f = [24, -76, 81, 43, -5]
start = time.perf_counter()
sorting.bubble(f, descending=False)
end = time.perf_counter()
print(sorting.bubble.__name__)
print(end-start)
print(f)

import time
from calc.sorting import bubble, selection, insertion, counting, quick, merge, heap
from calc.arrays import fill
a = fill(2000)
def sortt(h):
    b = a.copy()
    start = time.perf_counter()
    h(b, False)
    end = time.perf_counter() - start
    print(h, end)

sortt(bubble)
sortt(selection)
sortt(insertion)
sortt(counting)
sortt(quick)
sortt(merge)
sortt(heap)
