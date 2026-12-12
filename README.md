# Ray 分布式调度实验
基于 Ray 框架，在单机模拟分布式集群，验证分布式任务调度，对比无状态 Task 和有状态 Actor。

## 环境安装
```bash
pip install ray
## 文件说明
- 01_basic_task.py：基础并行Task示例，简单感受分布式并行执行
- 02_schedule_queue.py：限制CPU资源，统计任务排队时延，量化观察调度器资源分配逻辑
- 03_actor_state.py：Actor 有状态服务示例，适合保存持久状态
