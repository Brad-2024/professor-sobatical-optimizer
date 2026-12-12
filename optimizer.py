import gurobipy as gp
from gurobipy import GRB
from itertools import combinations

# the semesters that we are scheduling for, with their corresponding season (Fall or Spring)
semesters = [
    ("Fall 2027", "Fall"),
    ("Spring 2028", "Spring"),
    ("Fall 2028", "Fall"),
    ("Spring 2029", "Spring"),
    ("Fall 2029", "Fall"),
    ("Spring 2030", "Spring"),
    ("Fall 2030", "Fall"),
    ("Spring 2031", "Spring"),
    ("Fall 2031", "Fall"),
    ("Spring 2032", "Spring"),
]

# define the list of terms for easy access
terms = [term for term, _ in semesters]

# define the list of professors, their ratings, level of difficulty, and eligible courses
# along with their maximum course load and sabbatical terms
professors = {
    "Yan Zhuang": {
        "rating": 3.0,
        "level_of_difficulty": 3.8,
        "would_take_again": 0.48,
        "eligible_courses": {
            "Calculus I and Modeling",
            "Calculus II", "Calculus III", "Sets and Proofs", "Probability",
            "Number Theory", "Abstract Algebra I",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Kevin Wang": {
        "rating": 4.0,
        "level_of_difficulty": 1.5,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Data Science & Society", "Introduction to Statistics",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Heather Blake": {
        "rating": 3.9,
        "level_of_difficulty": 3.6,
        "would_take_again": 0.69,
        "eligible_courses": {
            "Calculus I - No Prev Exposure", "Linear Algebra", "Sets and Proofs",
            "Combinatorics", "Graph Theory", "Abstract Algebra I",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Tim Chartier": {
        "rating": 4.4,
        "level_of_difficulty": 3.0,
        "would_take_again": 0.88,
        "eligible_courses": {
            "Mathematical Modeling", "Finite Mathematics", "Calculus II",
            "Multivar Calculus & Modeling", "Differential Equations",
            "Numerical Analysis",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Angel Chavez": {
        "rating": 5.0,
        "level_of_difficulty": 3.0,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Calculus I - No Prev Exposure", "Calculus I and Modeling",
            "Linear Algebra", "Complex Analysis", "Probability",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Matthew Bachmann": {
        "rating": 4.1,
        "level_of_difficulty": 3.0,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Introduction to Statistics", "Calculus I and Modeling",
            "Linear Algebra", "Sets and Proofs", "Real Analysis I", "Topology",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Tabitha Peck": {
        "rating": 2.4,
        "level_of_difficulty": 4.2,
        "would_take_again": 0.35,
        "eligible_courses": {
            "Programming & Problem Solving", "Data Structures", "Computer Graphics",
            "Data Visualization", "Image Processing",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Carl Yerger": {
        "rating": 3.7,
        "level_of_difficulty": 4.1,
        "would_take_again": 0.63,
        "eligible_courses": {
            "Analysis of Algorithms", "Calculus II", "Multivar Calculus & Modeling",
            "Calculus III", "Combinatorics", "Real Analysis I", "Probability",
            "Mathematical Statistics",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Ana Wright": {
        "rating": 4.8,
        "level_of_difficulty": 2.0,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Calculus I and Modeling", "Calculus III", "Sets and Proofs",
            "Real Analysis I", "Knot Theory", "Geometry", "Algebraic Topology",
            "Real Analysis II",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Raghu Ramanujan": {
        "rating": 4.5,
        "level_of_difficulty": 3.5,
        "would_take_again": 0.77,
        "eligible_courses": {
            "Exploring Computer Science", "Programming & Problem Solving",
            "Data Structures", "Computer Organization", "Critical AI Studies",
            "Theory of Computation", "Machine Reasoning", "Machine Learning",
            "Multivar Calculus & Modeling", "Sets and Proofs",
        },
        "max_courses": 3,
        "sabbatical_terms": {("Fall 2027", "Spring 2028"), ("Fall 2028", "Spring 2029")},
        "sabbaticals_due": 1,
    },
    "Laurie Heyer": {
        "rating": 3.8,
        "level_of_difficulty": 3.6,
        "would_take_again": 0.43,
        "eligible_courses": {
            "Data Science & Society", "Bioinformatics Programming",
            "Mathematical Modeling", "Numerical Analysis",
            "Multivar Calculus & Modeling",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Terrence Lim": {
        "rating": 5.0,
        "level_of_difficulty": 3.4,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Data Structures", "Software Design", "Compiler Design",
            "Computer Security",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Catherine Nemitz": {
        "rating": 2.1,
        "level_of_difficulty": 3.9,
        "would_take_again": 0.28,
        "eligible_courses": {
            "Exploring Computer Science", "Programming & Problem Solving", "Data Structures",
            "Computer Organization", "Analysis of Algorithms", "Real-Time Systems",
        },
        "max_courses": 3,
        "sabbatical_terms": {("Fall 2027", "Spring 2028"), ("Fall 2028", "Spring 2029"), ("Fall 2029", "Spring 2030")},
        "sabbaticals_due": 1,
    },
    "Katy Williams": {
        "rating": 5.0,
        "level_of_difficulty": 3.0,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Programming & Problem Solving", "Data Structures", "Data Visualization",
            "Human Computer Interaction",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Hammurabi Mendes": {
        "rating": 4.2,
        "level_of_difficulty": 3.8,
        "would_take_again": 0.78,
        "eligible_courses": {
            "Exploring Computer Science", "Programming & Problem Solving", "Data Structures", "Computer Organization",
            "Operating Systems", "Blockchains", "Database Systems", "Applied Cryptography",
            "Concurrent&Parallel Computing", "Networks & Distributed Systems",
        },
        "max_courses": 3,
        "sabbatical_terms": {("Fall 2027", "Spring 2028"), ("Fall 2028", "Spring 2029"), ("Fall 2029", "Spring 2030")},
        "sabbaticals_due": 1,
    },
    "Jonad Pulaj": {
        "rating": 3.8,
        "level_of_difficulty": 3.2,
        "would_take_again": 0.78,
        "eligible_courses": {
            "Data Science & Society", "Mathematical Modeling", "Analysis of Algorithms",
            "Programming Languages", "Theory of Computation",
            "Linear and Discrete Optimization", "Linear Algebra",
            "Sets and Proofs",
        },
        "max_courses": 3,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
    "Michelle Kuchera": {
        "rating": 4.7,
        "level_of_difficulty": 2.4,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Programming & Problem Solving", "Data Structures",
            "Machine Learning", "Deep Learning",
            "Computational Physics",
        },
        "max_courses": 3,
        "sabbatical_terms": {("Fall 2027", "Spring 2028"), ("Fall 2028", "Spring 2029"), ("Fall 2029", "Spring 2030")},
        "sabbaticals_due": 1,
    }
}

# all of the classrooms available for scheduling, along with their capacities and whether they are computer labs
classrooms = {
    "Watson 109": {"capacity": 24, "computer_lab": 0},
    "Watson 132": {"capacity": 24, "computer_lab": 1},
    "Watson 140": {"capacity": 24, "computer_lab": 0},
    "Watson 147": {"capacity": 26, "computer_lab": 0},
    "Watson 157": {"capacity": 26, "computer_lab": 0},
    "Watson 243": {"capacity": 24, "computer_lab": 1},
    "Watson 247": {"capacity": 24, "computer_lab": 1},
    "CHAM 2084": {"capacity": 26, "computer_lab": 0},
    "CHAM 2234": {"capacity": 24, "computer_lab": 0},
    "CHAM 3068": {"capacity": 26, "computer_lab": 0},
    "CHAM 3106": {"capacity": 26, "computer_lab": 0},
    "CHAM 3209": {"capacity": 24, "computer_lab": 0},
}

# all of the meeting times available for scheduling, along with their days and start/end times
meeting_times = {
    # Monday, Wednesday, Friday (50 minutes)
    "MWF 8:30-9:20": {
        "days": "MWF", "start_time": 8.5, "end_time": 9 + 20/60
    },
    "MWF 9:30-10:20": {
        "days": "MWF", "start_time": 9.5, "end_time": 10 + 20/60
    },
    "MWF 10:30-11:20": {
        "days": "MWF", "start_time": 10.5, "end_time": 11 + 20/60
    },
    "MWF 11:30-12:20": {
        "days": "MWF", "start_time": 11.5, "end_time": 12 + 20/60
    },
    "MWF 12:30-1:20": {
        "days": "MWF", "start_time": 12.5, "end_time": 13 + 20/60
    },
    "MWF 1:30-2:20": {
        "days": "MWF", "start_time": 13.5, "end_time": 14 + 20/60
    },
    "MWF 2:30-3:20": {
        "days": "MWF", "start_time": 14.5, "end_time": 15 + 20/60
    },
    "MWF 3:30-4:20": {
        "days": "MWF", "start_time": 15.5, "end_time": 16 + 20/60
    },

    # Monday, Wednesday (75 minutes)
    "MW 8:05-9:20": {
        "days": "MW", "start_time": 8 + 5/60, "end_time": 9 + 20/60
    },
    "MW 2:20-3:35": {
        "days": "MW", "start_time": 14 + 20/60, "end_time": 15 + 35/60
    },
    "MW 2:30-3:45": {
        "days": "MW", "start_time": 14.5, "end_time": 15.75
    },

    # Tuesday, Thursday (75 minutes)
    "TR 8:15-9:30": {
        "days": "TR", "start_time": 8.25, "end_time": 9.5
    },
    "TR 9:40-10:55": {
        "days": "TR", "start_time": 9 + 40/60, "end_time": 10 + 55/60
    },

    # Common Hour: 11:05 AM - 12:05 PM

    "TR 12:15-1:30": {
        "days": "TR", "start_time": 12.25, "end_time": 13.5
    },
    "TR 1:40-2:55": {
        "days": "TR", "start_time": 13 + 40/60, "end_time": 14 + 55/60
    },
    "TR 3:05-4:20": {
        "days": "TR", "start_time": 15 + 5/60, "end_time": 16 + 20/60
    },
}

# the classes that are offered in the Fall and Spring semesters, along with the number of sections, required seats, and whether they require a computer lab
fall_and_spring = (
    ("Abstract Algebra I", 1, 24, 0),
    ("Analysis of Algorithms", 1, 24, 0),
    ("Blockchains", 1, 24, 1),
    ("Calculus I - No Prev Exposure", 1, 26, 0),
    ("Calculus I and Modeling", 3, 26, 0),
    ("Calculus II", 2, 26, 0),
    ("Calculus III", 1, 26, 0),
    ("Combinatorics", 1, 24, 0),
    ("Computer Organization", 1, 24, 1),
    ("Computer Security", 1, 24, 1),
    ("Concurrent&Parallel Computing", 1, 24, 1),
    ("Data Science & Society", 1, 24, 1),
    ("Data Structures", 2, 24, 1),
    ("Database Systems", 2, 24, 1),
    ("Deep Learning", 1, 24, 0),
    ("Finite Mathematics", 1, 26, 0),
    ("Graph Theory", 1, 24, 0),
    ("Introduction to Statistics", 1, 20, 0),
    ("Linear Algebra", 2, 24, 0),
    ("Linear and Discrete Optimization", 1, 24, 0),
    ("Machine Learning", 1, 24, 0),
    ("Machine Reasoning", 1, 24, 0),
    ("Mathematical Modeling", 1, 24, 1),
    ("Multivar Calculus & Modeling", 1, 26, 0),
    ("Number Theory", 1, 24, 0),
    ("Operating Systems", 1, 24, 1),
    ("Programming & Problem Solving", 3, 24, 1),
    ("Programming Languages", 1, 24, 0),
    ("Real-Time Systems", 1, 24, 1),
    ("Sets and Proofs", 2, 20, 0),
    ("Theory of Computation", 1, 24, 0),
    ("Topology", 1, 24, 0),
)

# the classes that are offered in the Fall semesters only, along with the number of sections, required seats, and whether they require a computer lab
fall_only = (
    ("Applied Cryptography", 1, 24, 1),
    ("Bioinformatics Programming", 1, 24, 0),
    ("Compiler Design", 1, 24, 1),
    ("Computer Graphics", 1, 24, 1),
    ("Differential Equations", 1, 24, 0),
    ("Exploring Computer Science", 1, 20, 0),
    ("Geometry", 1, 24, 0),
    ("Human Computer Interaction", 1, 24, 1),
    ("Probability", 1, 24, 0),
    ("Real Analysis I", 1, 24, 0),
)

# the classes that are offered in the Spring semesters only, along with the number of sections, required seats, and whether they require a computer lab
spring_only = (
    ("Algebraic Topology", 1, 24, 0),
    ("Complex Analysis", 1, 24, 0),
    ("Computational Physics", 1, 20, 1),
    ("Critical AI Studies", 1, 14, 0),
    ("Data Visualization", 1, 24, 1),
    ("Image Processing", 1, 24, 1),
    ("Knot Theory", 1, 24, 0),
    ("Mathematical Statistics", 1, 24, 0),
    ("Networks & Distributed Systems", 1, 24, 1),
    ("Numerical Analysis", 1, 24, 0),
    ("Real Analysis II", 1, 24, 0),
    ("Software Design", 1, 24, 1),
)

# classes that must be offered every semester they can be offered
required_max = (
    "Programming & Problem Solving",
    "Exploring Computer Science",
    "Calculus I - No Prev Exposure",
    "Calculus I and Modeling",
    "Calculus II",
    "Calculus III",
    "Analysis of Algorithms",
    "Data Structures",
    "Linear Algebra",
    "Sets and Proofs",
    "Multivar Calculus & Modeling",
    "Numerical Analysis",
    "Differential Equations",
    "Real Analysis I",
    "Abstract Algebra I",
)

# function to check if two meeting times overlap in terms of days and times
def time_overlap(time1, time2):
    one = meeting_times[time1]
    two = meeting_times[time2]

    shared_days = bool(set(one["days"]) & set(two["days"]))

    overlapping_times = (
        one["start_time"] < two["end_time"]
        and two["start_time"] < one["end_time"]
    )

    return shared_days and overlapping_times

# all pairs of meeting times that overlap in terms of days and times
conflicting_times = [
    (time1, time2)
    for time1, time2 in combinations(meeting_times, 2)
    if time_overlap(time1, time2)
]

# create a dictionary of courses with their details, including name, section, availability in Fall and Spring,
# whether they are required to be offered every semester, required seats, and whether they require a computer lab
courses = {
    (title, section): {
        "name": title,
        "section": section,
        "Fall": fall,
        "Spring": spring,
        "required_max": int(title in required_max),
        "required_seats": required_seats,
        "computer_lab": computer_lab,
    }
    for titles, fall, spring in (
        (fall_and_spring, 1, 1),
        (fall_only, 1, 0),
        (spring_only, 0, 1),
    )
    for title, num_sections, required_seats, computer_lab in titles
    for section in range(1, num_sections + 1)
}

# define the optimization model for faculty scheduling
model = gp.Model("faculty_scheduling")

# create professor, course, and term variables
teach_vars = [
    (professor, course, section, term)
    for professor, info in professors.items()
    for course, section in courses
    if course in info["eligible_courses"]
    for term in terms
]

# add binary variables for teaching assignments and sabbatical leaves
teach = model.addVars(teach_vars, vtype=GRB.BINARY, name="teach")
leave = model.addVars(professors, terms, vtype=GRB.BINARY, name="leave")

# create all possible combinations of courses, sections, terms, meeting times, and locations for scheduling
schedule_vars = [
    (course, section, term, meeting_time, location)
    for (course, section), info in courses.items()
    for term, season in semesters
    if info[season] == 1
    for meeting_time in meeting_times
    for location in classrooms
    if info["required_seats"] <= classrooms[location]["capacity"]
    and info["computer_lab"] <= classrooms[location]["computer_lab"]
]

# add binary variables for scheduling assignments
schedule = model.addVars(schedule_vars, vtype=GRB.BINARY, name="schedule")

# create all possible combinations of professors, courses, sections, terms, and meeting times for teaching assignments
teach_time_vars = [
    (professor, course, section, term, meeting_time)
    for professor, course, section, term in teach_vars
    for meeting_time in meeting_times
]

# add binary variables for teaching time assignments
teach_time = model.addVars(teach_time_vars, vtype=GRB.BINARY, name="teach_time")

for (course, section), info in courses.items():
    for term, season in semesters:
        # if course is in the required_max list, make sure that it is offered every term it can be offered
        if info["required_max"] == 1:
            model.addConstr(
                teach.sum("*", course, section, term) == info[season],
                name=f"required_coverage[{course},{section},{term}]",
            )

        # make sure that the number of sections for each course is covered by the professors
        else:
            model.addConstr(
                teach.sum("*", course, section, term) <= info[season],
                name=f"optional_coverage[{course},{section},{term}]",
            )

# Make sure all sections of a course are offered together
for course, num_sections, required_seats, computer_lab in (
    fall_and_spring + fall_only + spring_only
):
    for term in terms:
        for section in range(2, num_sections + 1):
            # Make sure that if a section is offered, all previous sections are also offered
            model.addConstr(
                teach.sum("*", course, section, term)
                == teach.sum("*", course, 1, term),
                name=f"section_coverage[{course},{section},{term}]"
            )

# Make sure all courses are offered at least once over the course of all semesters
for course, num_sections, required_seats, computer_lab in (
    fall_and_spring + fall_only + spring_only
):
    model.addConstr(
        teach.sum("*", course, 1, "*") >= 1,
        name=f"min_coverage[{course}]"
    )

# Set a 40 course limit for each semester
# Limit the total number of sections offered per semester
max_department_courses = 40

for term in terms:
    # Make sure that the total number of sections offered in a term does not exceed the maximum department courses
    model.addConstr(
        teach.sum("*", "*", "*", term) <= max_department_courses,
        name=f"max_department_courses[{term}]"
    )

for course, section in courses:
    for term in terms:
        # Every offered course has exactly one classroom and meeting imte
        model.addConstr(
            schedule.sum(course, section, term, "*", "*")
            == teach.sum("*", course, section, term),
            name=f"schedule_assignment[{course},{section},{term}]"
        )

for professor, course, section, term, in teach_vars:
    # constraint to make sure if a professor is assigned to teach a course, they are assigned
    # exactly one meeting time for that course
    model.addConstr(
        teach_time.sum(professor, course, section, term, "*")
        == teach[professor, course, section, term],
        name=f"professor_time_assignment[{professor},{course},{section},{term}]"
    )

    # constraint to make sure the professor that is assigned to teach a course is also assigned to the meeting time
    # for that course
    for meeting_time in meeting_times:
        model.addConstr(
            teach_time[professor, course, section, term, meeting_time]
            <= schedule.sum(course, section, term, meeting_time, "*"),
            name=f"professor_time_link[{professor},{course},{section},{term},{meeting_time}]"
        )

for term in terms:
    for location in classrooms:
        for meeting_time in meeting_times:
            # constraint to make sure that no two courses are scheduled in the same classroom at the same time
            model.addConstr(
                schedule.sum("*", "*", term, meeting_time, location) <= 1,
                name=f"room_conflict[{location},{meeting_time},{term}]"
            )

for term in terms:
    for location in classrooms:
        for time1, time2 in conflicting_times:
            # constraint to make sure that no two courses are scheduled in the same classroom at overlapping times
            model.addConstr(
                schedule.sum("*", "*", term, time1, location)
                + schedule.sum("*", "*", term, time2, location) <= 1,
                name=f"room_overlap[{location},{time1},{time2},{term}]"
            )

for professor in professors:
    for term in terms:
        for meeting_time in meeting_times:
            # constraint to make sure that no professor is assigned to teach more than one course at the same time
            model.addConstr(
                teach_time.sum(professor, "*", "*", term, meeting_time)
                <= 1,
                name=f"professor_conflict[{professor},{meeting_time},{term}]"
            )

for course, num_sections, required_seats, computer_lab in (
    fall_and_spring + fall_only + spring_only
):
    if num_sections <= 1:
        continue

    for term in terms:

        for meeting_time in meeting_times:
            # constraint to make sure that no two sections of the same course are scheduled at the same time
            model.addConstr(
                schedule.sum(course, "*", term, meeting_time, "*")
                <= 1,
                name=f"section_conflict[{course},{meeting_time},{term}]"
            )

        for time1, time2 in conflicting_times:
            # constraint to make sure that no two sections of the same course are scheduled at overlapping times
            model.addConstr(
                schedule.sum(course, "*", term, time1, "*")
                + schedule.sum(course, "*", term, time2, "*")
                <= 1,
                name=f"section_overlap[{course},{time1},{time2},{term}]"
            )

for professor in professors:
    for term in terms:
        for time1, time2 in conflicting_times:
            # constraint to make sure that no professor is assigned to teach more than one course at overlapping times
            model.addConstr(
                teach_time.sum(professor, "*", "*", term, time1)
                + teach_time.sum(professor, "*", "*", term, time2) <= 1,
                name=f"professor_overlap[{professor},{time1},{time2},{term}]"
            )

# go through the list of professors
for professor, info in professors.items():
    # go through the list of terms
    for term in terms:
        # check if the professor is on sabbatical leave for the term
        on_leave = leave[professor, term]
        # calculate the number of classes taught by the professor in the term
        classes_taught = teach.sum(professor, "*", "*", term)

        # constraints to make sure that if a professor is on leave, they cannot teach any classes, and if they are not
        # on leave, they must teach at least one class, and cannot exceed their maximum course load
        model.addConstr(classes_taught >= 1 - on_leave)
        model.addConstr(classes_taught <= info["max_courses"] * (1 - on_leave))

        # if the professor is not eligible for sabbatical leave in the term, set the leave variable to 0
        if not any(term in year for year in info["sabbatical_terms"]):
            on_leave.UB = 0

    # make sure that sabbatical leaves are taken in pairs of consecutive semesters
    for fall_term, spring_term in info["sabbatical_terms"]:
        model.addConstr(
            leave[professor, fall_term] == leave[professor, spring_term]
        )

    # make sure that the number of sabbatical leaves taken by a professor is equal to the number of sabbaticals due
    model.addConstr(
        leave.sum(professor, "*") == 2 * info["sabbaticals_due"]
    )

    # go through the list of eligible course for a professor
    for course in info["eligible_courses"]:
        # get pairs of consecutive semesters
        for current_term, next_term in zip(terms, terms[1:]):
            # constraint to make sure a professor does not teach the same course in consecutive semesters
            for section_a in courses:
                if section_a[0] != course:
                    continue
                for section_b in courses:
                    if section_b[0] != course:
                        continue
                    model.addConstr(
                        teach[professor, course, section_a[1], current_term] +
                        teach[professor, course, section_b[1], next_term] <= 1
                    )

# track the deviations from the target workload
workload_deviation = model.addVars(professors, terms, lb=0, vtype=GRB.CONTINUOUS, name="workload_deviation")

# calculate the target workload for active professors
target_workload = max_department_courses / len(professors)

for professor in professors:
    for term in terms:

        # calculate the number of classes taught by the professor in the term
        classes_taught = teach.sum(professor, "*", "*", term)

        # calculate the target workload for the professor in the term, taking into account whether
        # they are on sabbatical leave
        target = target_workload * (1 - leave[professor, term])


        # handle professors teaching too many or too few classes by calculating the deviation from the target workload

        # make sure that the workload deviation is at least the absolute difference between the classes taught
        # and the target workload
        model.addConstr(
            workload_deviation[professor, term]
            >= classes_taught - target
        )

        # make sure that the workload deviation is at least the absolute difference between the target workload
        # and the classes taught
        model.addConstr(
            workload_deviation[professor, term]
            >= target - classes_taught
        )

# objective function weights
rating_weight = 1.0
workload_weight = 2.0
course_weight = 1.0

# maximize rate my professor score
rating_score = gp.quicksum(
        professors[professor]["rating"] * teach[professor, course, section, term]
        for professor, course, section, term in teach_vars
    )

# maximize the total number of sections offered
course_score = teach.sum("*", "*", "*", "*")

# minimize the workload imbalance across professors
workload_penalty = gp.quicksum(
    workload_deviation[professor, term]
    for professor in professors
    for term in terms
)

# set the objective function to maximize the total rating of professors teaching courses,
# maximize the total number of sections offered, and minimize the workload imbalance across professors
model.setObjective(
    rating_weight * rating_score
    + course_weight * course_score
    - workload_weight * workload_penalty,
    GRB.MAXIMIZE,
)

# optimize the model
model.optimize()

# if there are feasible solutions, print the score and the assignments for each professor and term
if model.SolCount > 0:
    print(f"\nScore: {model.ObjVal:.2f}\n")
    for term in terms:
        print(f"{term}:")
        for professor in professors:
            if leave[professor, term].X > 0.5:
                print(f"{professor}: sabbatical")
            else:
                assigned = []

                for course, section in courses:

                    if (
                            (professor, course, section, term) in teach
                            and teach[professor, course, section, term].X > 0.5
                    ):
                        for meeting_time in meeting_times:
                            for location in classrooms:

                                key = (
                                    course, section, term,
                                    meeting_time, location
                                )

                                if key in schedule and schedule[key].X > 0.5:
                                    assigned.append(
                                        f"{course} (Section {section}) | "
                                        f"{meeting_time} | {location}"
                                    )

                print(f"\n{professor}:")

                for assignment in assigned:
                    print(f"    {assignment}")
# if the model is infeasible, compute which constraints are causing the infeasibility and write them to a file
elif model.Status == GRB.INFEASIBLE:
    print("The model is infeasible.")
    model.computeIIS()
    model.write("faculty_scheduling_conflict.lp")
else:
    print(f"Status: {model.Status}")


