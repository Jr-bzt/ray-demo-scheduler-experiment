import ray

ray.init()

@ray.remote
def square(x):
    return x * x

futures = [square.remote(i) for i in range(6)]
res = ray.get(futures)
print("基础并行结果：", res)
ray.shutdown()
