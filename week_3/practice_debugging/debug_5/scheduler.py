from worker import Worker


class Scheduler:
    def __init__(self, worker_count):
        self.workers = [Worker(i) for i in range(worker_count)]

    def run(self, tasks):
        ordered = sorted(tasks, key=lambda t: t.priority)
        for task in ordered:
            worker = min(self.workers, key=lambda w: w.total_time)
            worker.dispatch(task)
        return self.workers
