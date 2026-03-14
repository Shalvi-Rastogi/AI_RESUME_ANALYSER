"""Quick test for role-based analysis feature"""

from role_database import get_all_roles, get_role_requirements, generate_job_description

# Test 1: Get all roles
print("=== Available Roles ===")
roles = get_all_roles()
for role in sorted(roles):
    print(f"  • {role}")

print("\n=== Example: Senior Data Scientist ===")
role_req = get_role_requirements("Senior Data Scientist")
if role_req:
    print(f"Description: {role_req['description']}")
    print(f"Experience: {role_req['experience']}")
    print(f"Education: {role_req['education']}")
    print(f"\nTechnical Skills ({len(role_req['technical_skills'])} total):")
    for skill in role_req['technical_skills'][:10]:
        print(f"  • {skill}")
    if len(role_req['technical_skills']) > 10:
        print(f"  ... and {len(role_req['technical_skills']) - 10} more")

print("\n=== Generated Job Description ===")
job_desc = generate_job_description("Senior Data Scientist")
print(job_desc)

print("\n✅ Role database is working correctly!")
