from core.scheduler_base import SchedulerBase

class EDFScheduler(SchedulerBase):

    def select_task(self):
        ready = [t for t in self.tasks if t.remaining_time > 0]
        if not ready:
            return None

        ready.sort(key=lambda t: t.deadline)
        return ready[0]