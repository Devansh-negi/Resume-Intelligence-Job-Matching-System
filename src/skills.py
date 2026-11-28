def extract_skills(resume_text):
    skills_list = [
        "Python",
        "C",
        "Java",
        "SQL",
        "Machine Learning",
        "Deep Learning",
        "OpenCV",
        "Arduino",
        "MATLAB",
        "Verilog",
        "HTML",
        "CSS",
        "JavaScript",
    ]

    found_skills = []

    for skill in skills_list:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    return found_skills