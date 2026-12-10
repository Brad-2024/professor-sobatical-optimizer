import gurobipy as gp
from gurobipy import GRB

semesters = [
    ("Fall 2027", "Fall"),
    ("Spring 2028", "Spring"),
    ("Fall 2028", "Fall"),
    ("Spring 2029", "Spring"),
    ("Fall 2029", "Fall"),
    ("Spring 2030", "Spring"),
    ("Fall 2030", "Fall"),
    ("Spring 2031", "Spring"),
]

terms = [term for term, _ in semesters]

professors = {
    "Yan Zhuang": {
        "rating": 3.0,
        "level_of_difficulty": 3.8,
        "would_take_again": 0.48,
        "eligible_courses": {
            "Cryptology Through History", "Calculus I and Modeling",
            "Calculus II", "Calculus III", "Sets and Proofs", "Probability",
            "Number Theory", "Abstract Algebra I", "Advanced Linear Algebra",
            "Lattice Path Enumeration", "Quasisymmetric Functions",
            "Quasisymmetric Functions 2", "Honors Thesis",
            "Permutation Patterns (Thesis)", "Permutation Patterns (Thesis2)",
            "Permutation Patterns/Statistic",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Kevin Wang": {
        "rating": 4.0,
        "level_of_difficulty": 1.5,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Data Science & Society", "Introduction to Statistics",
            "Inference for Faulty Computing",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Heather Blake": {
        "rating": 3.9,
        "level_of_difficulty": 3.6,
        "would_take_again": 0.69,
        "eligible_courses": {
            "Calculus I - No Prev Exposure", "Linear Algebra", "Sets and Proofs",
            "Combinatorics", "Graph Theory", "Abstract Algebra I",
            "Extremal Graph Theory", "Independent Study", "Poset Saturation II",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Tim Chartier": {
        "rating": 4.4,
        "level_of_difficulty": 3.0,
        "would_take_again": 0.88,
        "eligible_courses": {
            "Mathematical Modeling", "Advanced Ranking Methods",
            "Advanced NASCAR analytics", "Advanced NASCAR Analytics II",
            "Applied Baseball Analytics", "Finite Mathematics", "Calculus II",
            "Multivar Calculus & Modeling", "Multivariable, Discrete Math",
            "Differential Equations", "Numerical Analysis",
            "Advanced Baseball Analytics", "Advanced Basketball Analytics",
            "Advanced Mathematical Modeling", "Advanced Sports Analytics",
            "Advances NASCAR Analytics", "Applied Baseball Analytics II",
            "Biomechanical Math Modeling II", "Finite Element Analysis",
            "Golf Analytics", "Independent Study", "Learning R Thru Baseball Stats",
            "Mathematics and Music", "Mathematics of Ranking",
            "Partial Differential Equations", "Advanced Math Modeling",
            "Adv. Analytics in Basketball", "Adv. Analytics in Basketball 2",
            "Advanced Baseball Analytics II", "Advanced Rating Methods",
            "Advanced Rating Methods II", "Optimization Art", "Optimization Art II",
            "Search Engine & Info Ret", "Search Engine & Info Retrieval",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Angel Chavez": {
        "rating": 5.0,
        "level_of_difficulty": 3.0,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Calculus I - No Prev Exposure", "Calculus I and Modeling",
            "Linear Algebra", "Complex Analysis", "Probability",
            "Stochastic Processes", "Independent Study", "Thesis: Random Vector norms",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Matthew Bachmann": {
        "rating": 4.1,
        "level_of_difficulty": 3.0,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Introduction to Statistics", "Calculus I and Modeling",
            "Linear Algebra", "Sets and Proofs", "Real Analysis I", "Topology",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Tabitha Peck": {
        "rating": 2.4,
        "level_of_difficulty": 4.2,
        "would_take_again": 0.35,
        "eligible_courses": {
            "Programming & Problem Solving", "Data Structures", "Computer Graphics",
            "Data Visualization", "Image Processing", "VR Empathy",
            "VR Gender Neutral", "VR Study- Gender/Embodiment",
            "Data Analysis and VR research", "Independent Study",
            "VR Independent Research", "Chartjunk in DataVisualization",
            "ML for Phone-based HMDs", "VR & Embodiment", "VR and STEM Identity",
            "VR and Stereotype Threat",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Carl Yerger": {
        "rating": 3.7,
        "level_of_difficulty": 4.1,
        "would_take_again": 0.63,
        "eligible_courses": {
            "Analysis of Algorithms", "Calculus II", "Multivar Calculus & Modeling",
            "Calculus III", "Combinatorics", "Real Analysis I", "Probability",
            "Mathematical Statistics", "Independent Study",
            "Graph Weight Functions", "Pebbling Problems on Grids",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Ana Wright": {
        "rating": 4.8,
        "level_of_difficulty": 2.0,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Calculus I and Modeling", "Calculus III", "Sets and Proofs",
            "Real Analysis I", "Knot Theory", "Geometry", "Algebraic Topology",
            "Real Analysis II", "Independent Study", "Virtual Links and Juggling",
            "Virtual Links and Juggling II", "Knot-Theoretic Games",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Raghu Ramanujan": {
        "rating": 4.5,
        "level_of_difficulty": 3.5,
        "would_take_again": 0.77,
        "eligible_courses": {
            "Exploring Computer Science", "Programming & Problem Solving",
            "Data Structures", "Computer Organization", "Critical AI Studies",
            "Theory of Computation", "Machine Reasoning", "Machine Learning",
            "AI Security and Alignment", "Catastrophic Forgetting in NNs",
            "Deep Learning for Physics", "Ind Study: Applications",
            "Machine Learning Methods", "Understanding AlphaZero",
            "Understanding AlphaZero II", "Scalable System Design",
            "Deep Learning for NLP", "Independent Study", "Machine Learning Systems",
            "RL for LLMs", "Deep Learning Nuclear Physics",
            "Generative Models for Music II", "Computational Neuroethology",
            "Dynamics of Agent Loops", "Generative Models for Music",
            "Computational Neuroethology II", "Multivar Calculus & Modeling",
            "Sets and Proofs",
        },
        "max_courses": 2,
        "sabbatical_terms": {"Fall 2027"},
        "sabbaticals_due": 1,
    },
    "Laurie Heyer": {
        "rating": 3.8,
        "level_of_difficulty": 3.6,
        "would_take_again": 0.43,
        "eligible_courses": {
            "Data Science & Society", "Bioinformatics Programming",
            "Mathematical Modeling", "Numerical Analysis",
            "Applied Data Science Research", "Educational App Development",
            "Multivar Calculus & Modeling", "Stochastic Processes",
            "Recursive Learning&Stats error", "Exploring Model Collapse",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Frankie Chan": {
        "rating": 3.5,
        "level_of_difficulty": 4.0,
        "would_take_again": 0.50,
        "eligible_courses": {
            "Calculus II", "Multivar Calculus & Modeling", "Linear Algebra",
            "Sets and Proofs", "Complex Analysis", "Module Theory",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Terrence Lim": {
        "rating": 5.0,
        "level_of_difficulty": 3.4,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Data Structures", "Software Design", "Compiler Design",
            "Computer Security", "Predicting JIT Optimizations",
            "Compiler Bug Localization", "JIT Compile Opt Representation",
            "JIT Compiler IR analysis", "Reverse Engineering JIT Code",
            "The Test Code Quality Analysis", "Ind Study - Applications",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Catherine Nemitz": {
        "rating": 2.1,
        "level_of_difficulty": 3.9,
        "would_take_again": 0.28,
        "eligible_courses": {
            "Programming & Problem Solving", "Data Structures",
            "Computer Organization", "Analysis of Algorithms", "Real-Time Systems",
            "Independent Study - Theory", "Scheduling Concurrent Delivery",
            "Applying Heterogeneous Systems",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Katy Williams": {
        "rating": 5.0,
        "level_of_difficulty": 3.0,
        "would_take_again": 1.0,
        "eligible_courses": {
            "Programming & Problem Solving", "Data Structures", "Data Visualization",
            "Human Computer Interaction", "Concert Program App Dev",
            "Concert Program Dev&Deployment", "JIT Compiler Visualization Dev",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Hammurabi Mendes": {
        "rating": 4.2,
        "level_of_difficulty": 3.8,
        "would_take_again": 0.78,
        "eligible_courses": {
            "Programming & Problem Solving", "Data Structures", "Computer Organization",
            "Operating Systems", "Blockchains", "Database Systems", "Applied Cryptography",
            "Concurrent&Parallel Computing", "Networks & Distributed Systems",
            "FPGA-based Secure Memory", "Zero-Knowledge for Blockchains",
            "Concurrent Priority Queues", "Concurrent Range-Query",
            "KZG in Distributed Systems", "Multi-Party Secure Computing",
            "Near-Field Secure Tracing", "RDMA Middleware Programming",
            "Remote Method Invocation via R", "Independent Study - Theory",
            "Software Engineering", "Computer Architecture & FPGAs",
            "SWE for Product Development", "Peer to Peer B-Plus Tree",
            "Blockchain Consensus", "Safe P2P Broadcast Middleware",
            "TEEs on RISC-V", "Multiparty Computation - SPDZ", "Independent Study",
        },
        "max_courses": None,
        "sabbatical_terms": None,
        "sabbaticals_due": None,
    },
    "Jonad Pulaj": {
        "rating": 3.8,
        "level_of_difficulty": 3.2,
        "would_take_again": 0.78,
        "eligible_courses": {
            "Data Science & Society", "Mathematical Modeling", "Analysis of Algorithms",
            "Programming Languages", "Theory of Computation",
            "Linear and Discrete Optimization", "Applications on Financial Tech",
            "IOS Development", "Advanced Algorithms", "Automated Market Makers",
            "Automated Theorem Proving", "Competitive Programming", "App Development",
            "Research in Computer Science", "DEXs for Expiring Assets",
            "Logic: Aristotle to Turing", "Independent Study - Theory", "Linear Algebra",
            "Sets and Proofs", "Risk,DataQualityFinancial Mrkt",
            "Computational Combinatorics", "Small Union-Closed Sets",
        },
        "max_courses": 2,
        "sabbatical_terms": set(),
        "sabbaticals_due": 0,
    },
}

fall_and_spring = (
    "Abstract Algebra I",
    "Advanced Baseball Analytics",
    "Analysis of Algorithms",
    "Automated Theorem Proving",
    "Blockchains",
    "Calculus I - No Prev Exposure",
    "Calculus I and Modeling",
    "Calculus II",
    "Calculus III",
    "Combinatorics",
    "Computer Architecture & FPGAs",
    "Computer Organization",
    "Computer Security",
    "Concurrent Priority Queues",
    "Concurrent&Parallel Computing",
    "Data Science & Society",
    "Data Structures",
    "Database Systems",
    "Deep Learning",
    "Deep Learning Nuclear Physics",
    "Exploring Mathematical Ideas",
    "Finite Mathematics",
    "Graph Theory",
    "Independent Study",
    "Independent Study - Theory",
    "Introduction to Statistics",
    "Lattice Path Enumeration",
    "Linear Algebra",
    "Linear and Discrete Optimization",
    "Machine Learning",
    "Machine Learning Methods",
    "Machine Reasoning",
    "Mathematical Modeling",
    "Mathematics of Ranking",
    "ML for Phone-based HMDs",
    "Multivar Calculus & Modeling",
    "Multivariable, Discrete Math",
    "Number Theory",
    "Operating Systems",
    "Peer to Peer B-Plus Tree",
    "Permutation Patterns/Statistic",
    "Programming & Problem Solving",
    "Programming in the Humanities",
    "Programming Languages",
    "Real-Time Systems",
    "Safe P2P Broadcast Middleware",
    "Sets and Proofs",
    "Theory of Computation",
    "Topology",
    "VR and STEM Identity",
)

fall_only = (
    "Adv. Analytics in Basketball",
    "Advanced Algorithms",
    "Advanced NASCAR analytics",
    "Advanced Ranking Methods",
    "Advanced Rating Methods",
    "Advances NASCAR Analytics",
    "AI Security and Alignment",
    "Anomaly Detect Semantic Seg",
    "Applications on Financial Tech",
    "Applied Baseball Analytics",
    "Applied Cryptography",
    "Bioinformatics Programming",
    "Blockchain Consensus",
    "Catastrophic Forgetting in NNs",
    "ChartJunk in DataVisualization",
    "Competitive Programming",
    "Compiler Design",
    "Computational Combinatorics",
    "Computational Neuroethology",
    "Computer Graphics",
    "Concert Program App Dev",
    "Deep Learning for Game Theory",
    "Deep Learning for NLP",
    "Differential Equations",
    "Dynamics of Agent Loops",
    "Educational App Development",
    "Exploring Computer Science",
    "Extremal Graph Theory",
    "Finite Element Analysis",
    "FPGA-based Secure Memory",
    "Generative Models for Music",
    "Geometry",
    "Honors Thesis",
    "Human Computer Interaction",
    "Ind Study - Applications",
    "Independent Research",
    "Introduction to NLP",
    "IOS Development",
    "JIT Compiler IR analysis",
    "Learning R Thru Baseball Stats",
    "Mathematics and Music",
    "Module Theory",
    "Multi-Party Secure Computing",
    "Optimization Art",
    "Pebbling Problems on Grids",
    "Permutation Patterns (Thesis)",
    "Predicting JIT Optimizations",
    "Probability",
    "Quasisymmetric Functions",
    "Real Analysis I",
    "Recursive Learning&Stats error",
    "Research in Computer Science",
    "Risk,DataQualityFinancial Mrkt",
    "Scalable System Design",
    "Scheduling Concurrent Delivery",
    "Search Engine & Info Ret",
    "Simulation-based Modeling",
    "Small Union-Closed Sets",
    "Software Engineering",
    "Stochastic Processes",
    "SWE for Product Development",
    "TEEs on RISC-V",
    "The Art of Knots",
    "Uncertainty Quantification",
    "Understanding AlphaZero",
    "Virtual Links and Juggling",
    "VR & Embodiment",
    "VR and Stereotype Threat",
    "VR Empathy",
    "VR Gender Neutral",
    "WLASL Recognition",
)

spring_only = (
    "Adv. Analytics in Basketball 2",
    "Advanced Baseball Analytics II",
    "Advanced Basketball Analytics",
    "Advanced Linear Algebra",
    "Advanced Math Modeling",
    "Advanced Mathematical Modeling",
    "Advanced NASCAR Analytics II",
    "Advanced Rating Methods II",
    "Advanced Sports Analytics",
    "Algebraic Topology",
    "Algorithmic Game Theory",
    "App Development",
    "Applied Baseball Analytics II",
    "Applied Data Science Research",
    "Applying Heterogeneous Systems",
    "Automated Market Makers",
    "Biomechanical Math Modeling II",
    "Cancer Classification with ML",
    "Chartjunk in DataVisualization",
    "Compiler Bug Localization",
    "Complex Analysis",
    "Computational Neuroethology II",
    "Computational Physics",
    "Concert Program Dev&Deployment",
    "Concurrent Range-Query",
    "Critical AI Studies",
    "Cryptology Through History",
    "Data Analysis and VR research",
    "Data Visualization",
    "Deep Learning for Nuclear Phy",
    "Deep Learning for Physics",
    "DEXs for Expiring Assets",
    "Dynamical Systems",
    "Exploring Model Collapse",
    "Generative Models for Music II",
    "Golf Analytics",
    "Graph Weight Functions",
    "Image Processing",
    "Ind Study: Applications",
    "Inference for Faulty Computing",
    "JIT Compile Opt Representation",
    "JIT Compiler Visualization Dev",
    "Knot Theory",
    "Knot-Theoretic Games",
    "KZG in Distributed Systems",
    "Logic: Aristotle to Turing",
    "Machine Learning Systems",
    "Mathematical Statistics",
    "Mathematics of Art and Tiling",
    "Multiparty Computation - SPDZ",
    "Natural Language Processing",
    "Near-Field Secure Tracing",
    "Networks & Distributed Systems",
    "Numerical Analysis",
    "Optimization Art II",
    "Partial Differential Equations",
    "Permutation Patterns (Thesis2)",
    "Poset Saturation II",
    "Quasisymmetric Functions 2",
    "RDMA Middleware Programming",
    "Real Analysis II",
    "Remote Method Invocation via R",
    "Reverse Engineering JIT Code",
    "RL for LLMs",
    "Search Engine & Info Retrieval",
    "Software Design",
    "The Test Code Quality Analysis",
    "Thesis: Random Vector norms",
    "Understanding AlphaZero II",
    "Virtual Links and Juggling II",
    "VR Independent Research",
    "VR Study- Gender/Embodiment",
    "WLASL recognition",
    "Zero-Knowledge for Blockchains",
)

courses = {
    title: {"Fall": fall, "Spring": spring}
    for titles, fall, spring in (
        (fall_and_spring, 1, 1),
        (fall_only, 1, 0),
        (spring_only, 0, 1),
    )
    for title in titles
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


