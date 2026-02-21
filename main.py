from algorithms.rate_monotonic import RateMonotonicScheduler
from algorithms.edf import EDFScheduler
from simulation.simulator import Simulator
from core.task import Task

SIMULATION_TIME = 15000

# 🔹 Create fresh tasks for RM
tasks_rm = [
    Task("T1", 1, 4),
    Task("T2", 3, 5),
    Task("T3", 1, 10)
]

print("Running RM Scheduler...")
rm = RateMonotonicScheduler(tasks_rm)
sim1 = Simulator(rm, SIMULATION_TIME)
sim1.run("results/rm_output.txt")


# 🔹 Create fresh tasks for EDF
tasks_edf = [
    Task("T1", 1, 4),
    Task("T2", 3, 5),
    Task("T3", 1, 10)
]

print("Running EDF Scheduler...")
edf = EDFScheduler(tasks_edf)
sim2 = Simulator(edf, SIMULATION_TIME)
sim2.run("results/edf_output.txt")