def extract_skills(text):

    skills_list = [
        "python",
        "java",
        "sql",
        "machine learning",
        "excel",
        "power bi",
        "aws",
        "docker",
        "html",
        "css",
        "javascript",
        "react"
    ]

    text = text.lower()

    found_skills = []

    for skill in skills_list:

        if skill in text:
            found_skills.append(skill)

    return found_skills