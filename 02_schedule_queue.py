import ray
import time

# 初始化ray，限制总CPU为2，制造排队效果
ray.init(num_cpus=2)

@ray.remote
def task(task_id):
    start_run = time.time()
    # 模拟任务计算，运行2秒
    time.sleep(2)
    end_run = time.time()
    run_time = end_run - start_run
    return {
        "task_id": task_id,
        "start_run": start_run,
        "end_run": end_run,
        "run_time": run_time
    }

if __name__ == "__main__":
    submit_records = []
    futures = []
    # 一次性提交5个任务，但是只有2个CPU，会排队
    for i in range(5):
        submit_time = time.time()
        f = task.remote(i)
        submit_records.append({"task_id": i, "submit_time": submit_time})
        futures.append(f)

    # 收集所有任务返回结果
    results = ray.get(futures)

    print("=" * 70)
    print(f"{'任务ID':<6}{'提交时刻':<14}{'开始执行时刻':<16}{'等待时长(s)':<12}{'执行时长(s)'}")
    print("=" * 70)

    for res in results:
        tid = res["task_id"]
        # 找到这个任务的提交时间
        sub_info = next(item for item in submit_records if item["task_id"] == tid)
        wait_time = res["start_run"] - sub_info["submit_time"]
        run_time = res["run_time"]
        print(f"{tid:<6}{sub_info['submit_time']:<14.2f}{res['start_run']:<16.2f}{wait_time:<12.2f}{run_time:.2f}")

    print("\n说明：等待时长 = 从提交任务到调度开始执行的排队时间")
    ray.shutdown()
