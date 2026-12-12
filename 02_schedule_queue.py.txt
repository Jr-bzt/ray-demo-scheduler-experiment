import ray
import time

ray.init(num_cpus=3)

@ray.remote(num_cpus=1)
def slow_task(task_id):
    print(f"【任务{task_id}】开始运行")
    time.sleep(2)
    print(f"【任务{task_id}】运行结束")
    return task_id

task_future_list = [slow_task.remote(i) for i in range(6)]
final_result = ray.get(task_future_list)
print("✅ 所有任务全部结束，返回结果：", final_result)
ray.shutdown()
