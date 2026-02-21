class Task:
    def __init__(self, name, execution_time, period):
        self.name = name
        self.C = execution_time
        self.T = period
        self.next_release = 0
        self.remaining_time = 0
        self.deadline = period

    def release(self, current_time):
        if current_time == self.next_release:
            self.remaining_time = self.C
            self.deadline = current_time + self.T
            self.next_release += self.T
            return True
        return False