def find_missing_skills(
    resume_skills,
    job_description
):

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

    job_description = job_description.lower()

    required = []

    for skill in skills_list:

        if skill in job_description:
            required.append(skill)

    missing = list(
        set(required) - set(resume_skills)
    )

    return missing