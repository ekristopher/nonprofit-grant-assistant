import anthropic
import os

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

def generate_grant_section(org_name, mission, program, amount, funder):
    prompt = f"""You are an expert nonprofit grant writer.

Write a compelling grant proposal section for the following:

Organization: {org_name}
Mission: {mission}
Program to fund: {program}
Amount requested: {amount}
Funder: {funder}

Write a 3-paragraph narrative that includes:
1. The problem this program solves
2. How the program works and who it serves
3. Why this funder should invest in it

Be specific, warm, and persuasive."""

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text

print("=== Nonprofit Grant Writing Assistant ===\n")
org_name = input("Organization name: ")
mission = input("Your mission in one sentence: ")
program = input("Program you need funding for: ")
amount = input("Amount requested: ")
funder = input("Who is the funder: ")

print("\nGenerating your grant narrative...\n")
result = generate_grant_section(org_name, mission, program, amount, funder)
print(result)