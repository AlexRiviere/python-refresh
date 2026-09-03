def average_wait_time(tasks, worker_count):
    loads = [0] * worker_count
    waits = []
    for task in sorted(tasks, key= lambda t: t.priority):
        print(loads)
        index = min(range(worker_count), key=lambda i: loads[i])
        waits.append(loads[index])
        loads[index] += task.duration
    print(waits)
    return sum(waits) / len(waits)


def average_wait_time_by_priority(tasks, worker_count):
    loads = [0] * worker_count
    by_priority = {}
    for task in sorted(tasks, key= lambda t: t.priority):
        index = min(range(worker_count), key=lambda i: loads[i])
        by_priority.setdefault(task.priority, []).append(loads[index])
        loads[index] += task.duration
    a = {priority: sum(values) / len(values) for priority, values in by_priority.items()}
    print(a)
    return {priority: sum(values) / len(values) for priority, values in by_priority.items()}


def worker_summary(workers):
    summary = []
    for worker in workers:
        average = worker.total_time / worker.tasks_completed if worker.tasks_completed else 0
        summary.append({
            "worker_id": worker.worker_id,
            "tasks_completed": worker.tasks_completed,
            "total_time": worker.total_time,
            "average_duration": round(average, 2),
        })
    return summary
