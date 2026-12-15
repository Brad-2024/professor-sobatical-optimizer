# Faculty and Course Schedule Optimizer

## Introduction

This project was developed as a final project for Linear and Discrete Optimization at Davidson College. It applies linear and discrete optimization techniques to automate the scheduling process for the Mathematics and Computer Science departments.

The model determines:

- Which courses are offered each semester.
- Which professors teach each course section.
- When and where each course section meets.
- When professors take their sabbaticals.
- How teaching responsibilities are distributed among professors.

The goal is to maximize course offerings and professor ratings while keeping teaching workloads balanced and satisfying departmental scheduling requirements.

### Dependencies

*Developed and tested using the following versions as of December 14, 2026.*

- Python 3.13
- gurobipy 14.0.0

### Mathematical Formulation

The objective function consists of three main pieces:

- Maximize professor ratings across teaching assignments.
- Maximize the total number of course sections offered.
- Minimize the deviation from each professor's target teaching workload.

The model includes constraints that account for professor eligibility, required course offerings, classroom capacity, computer lab requirements, scheduling conflicts, Common Hour, teaching workloads, and sabbatical requirements.

Each objective component has an adjustable weight, allowing for the prioritization of different scheduling goals.

### Experiment

The model was tested using faculty, course, and classroom data from the Mathematics and Computer Science departments at Davidson College. The experiment covered 10 semesters, beginning in Fall 2027 and ending in Spring 2032.

The experiment included:

| Parameter | Value |
|---|---:|
| Professors | 17 |
| Unique Courses | 54 |
| Classrooms | 12 |
| Meeting Times | 16 |
| Semesters | 10 |
| Maximum Sections per Semester | 40 |
| Required Year-Long Sabbaticals | 4 |

The model was implemented in Python and solved using Gurobi.

## Results

Gurobi successfully found an optimal solution within the specified optimality tolerance in 51 seconds.

### Optimization Results

| Metric | Result |
|---|---:|
| Objective Value | 1868.46 |
| Runtime | 51 seconds |
| Optimality Gap | 0.0094% |
| Decision Variables | 86,840 |
| Constraints | 37,094 |

### Scheduling Results

| Metric | Result |
|---|---:|
| Semesters Scheduled | 10 |
| Sections Offered per Semester | 40 |
| Total Sections Offered | 400 |
| Unique Courses Offered | 54 |
| Year-Long Sabbaticals Scheduled | 4 |
| Average Sections per Active Professor per Semester | 2.47 |
| Active Faculty-Semesters with 2–3 Sections | 93.83% |
| Course Section Capacity Utilization | 100% |

The model reached the maximum number of course sections allowed in every semester while offering every course in the catalog at least once and accommodating all four year-long sabbaticals.

During the 2029–2030 academic year, the model was able to accommodate two professors taking sabbaticals simultaneously without reducing the number of sections offered.

The workload penalty encourages a more balanced distribution of teaching responsibilities while still rewarding assignments to higher-rated professors.