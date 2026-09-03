from tasks import generate_tasks
from scheduler import Scheduler
from metrics import average_wait_time, average_wait_time_by_priority, worker_summary

WORKER_COUNT = 3
TASK_COUNT = 12


def main():
    tasks = generate_tasks(TASK_COUNT)
    scheduler = Scheduler(WORKER_COUNT)
    workers = scheduler.run(tasks)

    print("Worker Performance")
    print("------------------")
    for entry in worker_summary(workers):
        print(f"Worker {entry['worker_id']}: {entry['tasks_completed']} tasks, "
              f"{entry['total_time']}s total, {entry['average_duration']}s avg/task")

    print()
    print(f"Average wait time: {average_wait_time(tasks, WORKER_COUNT):.2f}s")
    print("Average wait time by priority:")
    for priority, wait in sorted(average_wait_time_by_priority(tasks, WORKER_COUNT).items()):
        print(f"  Priority {priority}: {wait:.2f}s")


if __name__ == "__main__":
    main()
