class SchedulerBase:
    def __init__(self, tasks):
        self.tasks = tasks

    def select_task(self):
        raise NotImplementedError