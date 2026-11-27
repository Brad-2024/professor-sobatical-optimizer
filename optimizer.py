import gurobipy as gp
from gurobipy import GRB

semesters = [
    ("Fall 2027", "Fall"),
    ("Spring 2028", "Spring"),
]

terms = [term for term, _ in semesters]

professors = {
    "Raghu Ramanujan": {
        "rating": 5,
        "eligible_courses": {"Machine Reasoning", "Data Structures"},
        "max_courses": 2,
        "sabbatical_terms": {"Fall 2027"},
        "sabbaticals_due": 1,
    },
    "Jonad Pulaj": {
        "rating": 5,
        "eligible_courses": {"Linear and Discrete Optimization", "Analysis of Algorithms"},
        "max_courses": 2,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    }
}

courses = {
    "Analysis of Algorithms": {"Fall": 1, "Spring": 1},
    "Machine Reasoning": {"Fall": 1, "Spring": 0},
    "Database Systems": {"Fall": 0, "Spring": 1},
}

model = gp.Model("faculty_scheduling")

# create professor, course, and term variables
teach_vars = [
    (professor, course, term)
    for professor, info in professors.items()
    for course in courses
    if course in info["eligible_courses"]
    for term in terms
]

teach = model.addVars(teach_vars, vtype=GRB.BINARY, name="teach")
leave = model.addVars(professors, vtype=GRB.BINARY, name="leave")

for course, sections in courses.items():
    for term, season in semesters:
        model.addConstr(
            teach.sum("*", course, term) == sections[season],
            name=f"coverage[{course},{term}]",
        )

for professor, info in professors.items():
    for term in terms:
        on_leave = leave[professor, term]
        classes_taught = teach.sum(professor, "*", term)

        model.addConstr(classes_taught >= 1 - on_leave)
        model.addConstr(classes_taught <= info["max_courses"] * (1 - on_leave))

        if term not in info["sabbatical_terms"]:
            on_leave.UB = 0

    model.addConstr(leave.sum(professor, "*") == info["sabbaticals_due"])

    for course in info["eligible_courses"]:
        for current_term, next_term in zip(terms, terms[1:]):
            model.addConstr(
                teach[professor, course, current_term] + teach[professor, course, next_term] <= 1
            )

model.setObjective(
    gp.quicksum(
        professors[professor]["rating"] * teach[professor, course, term]
        for professor, course, term in teach_vars
    ),
    GRB.MAXIMIZE,
)

model.optimize()

if model.SolCount > 0:
    print(f"\nScore: {model.ObjVal:.2f}\n")
    for term in terms:
        print(f"{term}:")
        for professor in professors:
            if leave[professor, term].X > 0.5:
                print(f"{professor}: sabbatical")
            else:
                assigned = [
                    course for course in courses
                    if (professor, course, term) in teach and teach[professor, course, term].X > 0.5
                ]
                print(f"{professor}: {', '.join(assigned)}")
elif model.Status == GRB.INFEASIBLE:
    print("The model is infeasible.")
    model.computeIIS()
    model.write("faculty_scheduling_conflict.lp")
else:
    print(f"Status: {model.Status}")


