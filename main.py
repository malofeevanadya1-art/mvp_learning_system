import json
import copy

from src.logic import (
    calculate_gap,
    recommend_courses,
    build_evidence,
    verify_competencies,
    update_profile,
    build_summary
)


def load_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


employees = load_json("data/employee.json")
roles = load_json("data/role.json")
courses = load_json("data/courses.json")
results = load_json("data/results.json")


print("AVAILABLE EMPLOYEES:")
for employee in employees:
    print(f"- {employee['id']}: {employee['name']} ({employee['role']})")

selected_id = input("\nEnter employee id: ").strip()

selected_employee = None
for employee in employees:
    if employee["id"] == selected_id:
        selected_employee = employee
        break


if selected_employee is None:
    print("Employee not found.")

else:
    role = roles[selected_employee["role"]]

    gap = calculate_gap(selected_employee, role)
    recommendations = recommend_courses(gap, courses)

    completed_courses = results.get(selected_employee["id"], [])
    evidence = build_evidence(completed_courses, courses)
    verification = verify_competencies(role, evidence)

    employee_copy = copy.deepcopy(selected_employee)
    updated_employee = update_profile(employee_copy, role, verification)
    summary = build_summary(selected_employee, gap, verification)

    print("\n" + "=" * 70)
    print(f"EMPLOYEE: {selected_employee['name']}")
    print(f"ROLE: {selected_employee['role']}")
    print("=" * 70)

    print("\nCURRENT PROFILE:")
    for skill, level in selected_employee["skills"].items():
        print(f"- {skill}: {level}")

    print("\nTARGET PROFILE:")
    for skill, level in role.items():
        print(f"- {skill}: {level}")

    print("\nGAP:")
    if gap:
        for skill, value in gap.items():
            print(f"- {skill}: need +{value}")
    else:
        print("- no gap identified")

    print("\nRECOMMENDATIONS:")
    if recommendations:
        for r in recommendations:
            print(
                f"- {r['title']} "
                f"(skill: {r['skill']}, gap: {r['gap']}, priority: {r['priority']})"
            )
    else:
        print("- no recommendations required")

    print("\nCOMPLETED COURSES:")
    if completed_courses:
        for c in completed_courses:
            print(f"- {c}")
    else:
        print("- no completed courses found")

    print("\nEVIDENCE:")
    if evidence:
        for skill, ev in evidence.items():
            print(
                f"- {skill}: "
                f"{ev['evidence_type']} via '{ev['course_title']}', confirmed={ev['confirmed']}"
            )
    else:
        print("- no evidence found")

    print("\nVERIFICATION:")
    for skill, status in verification.items():
        print(f"- {skill}: {status}")

    print("\nUPDATED PROFILE:")
    for skill, level in updated_employee["skills"].items():
        print(f"- {skill}: {level}")

    print("\nSUMMARY:")
    print(f"- Verified skills: {summary['verified_skills']}")
    print(f"- Remaining gap: {summary['remaining_gap']}")
    print(f"- Verified count: {summary['verified_count']}")
    print(f"- Initial gap count: {summary['gap_count']}")
    print(f"- Verification rate: {summary['verification_rate']}%")
    print(f"- Employee status: {summary['employee_status']}")
    print(f"- Next step: {summary['next_step']}")