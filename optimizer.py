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

# add binary variables for teaching assignments and sabbatical leaves
teach = model.addVars(teach_vars, vtype=GRB.BINARY, name="teach")
leave = model.addVars(professors, vtype=GRB.BINARY, name="leave")

for course, sections in courses.items():
    for term, season in semesters:
        # make sure that the number of sections for each course is covered by the professors
        model.addConstr(
            teach.sum("*", course, term) == sections[season],
            name=f"coverage[{course},{term}]",
        )

# go through the list of professors
for professor, info in professors.items():
    # go through the list of terms
    for term in terms:
        # check if the professor is on sabbatical leave for the term
        on_leave = leave[professor, term]
        # calculate the number of classes taught by the professor in the term
        classes_taught = teach.sum(professor, "*", term)

        # constraints to make sure that if a professor is on leave, they cannot teach any classes, and if they are not
        # on leave, they must teach at least one class, and cannot exceed their maximum course load
        model.addConstr(classes_taught >= 1 - on_leave)
        model.addConstr(classes_taught <= info["max_courses"] * (1 - on_leave))

        # if the professor is not eligible for sabbatical leave in the term, set the leave variable to 0
        if term not in info["sabbatical_terms"]:
            on_leave.UB = 0

    # make sure that the total number of sabbatical leaves taken by the professor equals the number of sabbaticals due
    model.addConstr(leave.sum(professor, "*") == info["sabbaticals_due"])

    # go through the list of eligible course for a professor
    for course in info["eligible_courses"]:
        # get pairs of consecutive semesters
        for current_term, next_term in zip(terms, terms[1:]):
            # constraint to make sure a professor does not teach the same course in consecutive semesters
            model.addConstr(
                teach[professor, course, current_term] + teach[professor, course, next_term] <= 1
            )

# set the objective function to maximize the total rating of professors teaching courses
model.setObjective(
    gp.quicksum(
        professors[professor]["rating"] * teach[professor, course, term]
        for professor, course, term in teach_vars
    ),
    GRB.MAXIMIZE,
)

# optimize the model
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


