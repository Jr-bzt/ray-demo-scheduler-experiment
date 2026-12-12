import ray
ray.init(ignore_reinit_error=True)

@ray.remote
class Counter:
    def __init__(self):
        self.count = 0

    def add_num(self, x):
        self.count += x
        return self.count

counter = Counter.remote()
r1 = counter.add_num.remote(1)
r2 = counter.add_num.remote(3)
r3 = counter.add_num.remote(5)

print(ray.get([r1, r2, r3]))
ray.shutdown()
