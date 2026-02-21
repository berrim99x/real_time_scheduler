class Simulator:
    def __init__(self, scheduler, simulation_time):
        self.scheduler = scheduler
        self.simulation_time = simulation_time

    def run(self, output_file):
        with open(output_file, "w") as f:
            for time in range(self.simulation_time):

                # Release tasks
                for task in self.scheduler.tasks:
                    task.release(time)

                # Select task
                current_task = self.scheduler.select_task()

                if current_task:
                    current_task.remaining_time -= 1
                    f.write(f"Time {time} ms -> Running {current_task.name}\n")

                    if time > current_task.deadline:
                        f.write(f"Deadline Miss by {current_task.name}\n")