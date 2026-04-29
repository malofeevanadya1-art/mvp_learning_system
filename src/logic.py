def calculate_gap(employee, role):
    gap = {}

    for skill, required_level in role.items():
        current_level = employee["skills"].get(skill, 0)

        if current_level < required_level:
            gap[skill] = required_level - current_level

    return gap


def recommend_courses(gap, courses):
    recommendations = []

    for skill, gap_value in gap.items():
        for course in courses:
            if course["skill"] == skill:
                if gap_value >= 2:
                    priority = "high"
                elif gap_value == 1:
                    priority = "medium"
                else:
                    priority = "low"

                recommendations.append({
                    "skill": skill,
                    "gap": gap_value,
                    "title": course["title"],
                    "priority": priority
                })

    recommendations.sort(key=lambda x: x["gap"], reverse=True)

    return recommendations


def build_evidence(completed_courses, courses):
    evidence = {}

    for completed in completed_courses:
        for course in courses:
            if course["title"] == completed:
                skill = course["skill"]
                evidence[skill] = {
                    "course_title": course["title"],
                    "evidence_type": "course_completion",
                    "confirmed": True
                }

    return evidence


def verify_competencies(role, evidence):
    verified = {}

    for skill in role:
        if skill in evidence and evidence[skill]["confirmed"] is True:
            verified[skill] = "verified"
        else:
            verified[skill] = "not verified"

    return verified


def update_profile(employee, role, verified):
    for skill, status in verified.items():
        if status == "verified":
            employee["skills"][skill] = role[skill]

    return employee


def build_summary(employee, gap, verification):
    verified_skills = []
    remaining_gap = []

    for skill, status in verification.items():
        if status == "verified":
            verified_skills.append(skill)
        else:
            remaining_gap.append(skill)

    total_skills = len(verification)
    verified_count = len(verified_skills)

    if total_skills > 0:
        verification_rate = round((verified_count / total_skills) * 100, 1)
    else:
        verification_rate = 0

    if len(remaining_gap) == 0:
        next_step = "No additional learning required"
        employee_status = "ready"
    else:
        next_step = f"Continue development for: {', '.join(remaining_gap)}"
        employee_status = "development required"

    return {
        "employee": employee["name"],
        "verified_skills": verified_skills,
        "remaining_gap": remaining_gap,
        "gap_count": len(gap),
        "verified_count": verified_count,
        "verification_rate": verification_rate,
        "next_step": next_step,
        "employee_status": employee_status
    }