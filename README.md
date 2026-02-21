# Real-Time Scheduler Simulation (RM & EDF)

## 📌 Project Description

This project is a simulation of a Real-Time System using Python.

It implements:

- 3 Periodic Tasks
- Simulation running for 15 seconds (15000 ms)
- Two scheduling algorithms:
  - Rate Monotonic (RM)
  - Earliest Deadline First (EDF)

The goal is to compare the behavior of both scheduling algorithms under the same task set.

---

## ⚙️ Task Model

Each task is defined by:

- C → Execution Time
- T → Period
- Deadline = Period
- Tasks are released periodically

### Example Tasks

| Task | Execution Time (C) | Period (T) |
|------|--------------------|------------|
| T1   | 1 ms               | 4 ms       |
| T2   | 2 ms               | 5 ms       |
| T3   | 1 ms               | 10 ms      |

---

## 🧠 Scheduling Algorithms

### 1️⃣ Rate Monotonic (RM)

- Static priority scheduling
- Task with smaller period has higher priority
- Priority never changes during execution

Example priority order:

T1 > T2 > T3

---

### 2️⃣ Earliest Deadline First (EDF)

- Dynamic priority scheduling
- Task with earliest deadline executes first
- Priority changes at runtime

---

## 🏗️ Project Structure


real_time_scheduler/
│
├── main.py
├── config.py
│
├── core/
│ ├── task.py
│ ├── scheduler_base.py
│
├── algorithms/
│ ├── rate_monotonic.py
│ ├── edf.py
│
├── simulation/
│ ├── simulator.py
│
├── results/
│ ├── rm_output.txt
│ ├── edf_output.txt


---

## ▶️ How to Run

1. Open terminal in project folder
2. Run:


python main.py


3. Results will be saved in:


results/rm_output.txt
results/edf_output.txt


---

## 📊 CPU Utilization

Utilization is calculated as:

U = C1/T1 + C2/T2 + C3/T3

For the default configuration:

U = 0.75

- RM Bound for 3 tasks ≈ 0.78
- EDF Bound = 1

System is schedulable under both algorithms.

---

## 🎯 Learning Objectives

This project demonstrates:

- Periodic task modeling
- Deadline management
- Static vs Dynamic priority scheduling
- Simulation of real-time systems
- Comparison between RM and EDF

---

## 👨‍💻 Author

Real-Time Systems Assignment  
Master 1 – Cybersecurity  