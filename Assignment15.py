
import gc
import tracemalloc

tracemalloc.start()

numbers = [i for i in range(100000)]

before = tracemalloc.get_traced_memory()[0]
print("Memory before garbage collection:", before)

del numbers

gc.collect()

after = tracemalloc.get_traced_memory()[0]
print("Memory after garbage collection:", after)

tracemalloc.stop()
