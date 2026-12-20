
import json
import requests


def ask_qwen(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:3b",
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()
    return response.json()["response"].strip()


def categorize_issue(issue_title):
    prompt = f"""
    Categorize this GitHub issue into:
    Bug, Feature Request, Documentation, General Issue.

    Issue: {issue_title}

    Return only the category name.
    """
    return ask_qwen(prompt)


def detect_priority(issue_title):
    prompt = f"""
    Assign exactly ONE priority:
    High, Medium, or Low.

    High: Crashes, data loss, security problems.
    Medium: Important functionality problems.
    Low: Minor improvements or cosmetic changes.

    Issue: {issue_title}

    Return only one priority: High, Medium, or Low.
    """
    return ask_qwen(prompt)

def is_duplicate(issue_title):
    try:
        with open("issues.json", "r") as file:
            issues = json.load(file)
    except FileNotFoundError:
        return False

    new_title = issue_title.strip().lower()

    for issue in issues:
        existing_title = issue["title"].strip().lower()

        if new_title == existing_title:
            return True

    return False


def save_issue(issue_title, category, priority):
    issue = {
        "title": issue_title,
        "category": category,
        "priority": priority
    }

    try:
        with open("issues.json", "r") as file:
            issues = json.load(file)
    except FileNotFoundError:
        issues = []

    issues.append(issue)

    with open("issues.json", "w") as file:
        json.dump(issues, file, indent=4)

    print("Issue saved successfully!")


def generate_report():
    try:
        with open("issues.json", "r") as file:
            issues = json.load(file)
    except FileNotFoundError:
        issues = []

    total = len(issues)

    bugs = sum(1 for issue in issues if issue["category"] == "Bug")

    features = sum(
        1 for issue in issues
        if issue["category"] == "Feature Request"
    )

    high_priority = sum(
        1 for issue in issues
        if issue["priority"] == "High"
    )

    print("\n===== NIGHTLY ISSUE REPORT =====")
    print("Total Issues:", total)
    print("Bugs:", bugs)
    print("Feature Requests:", features)
    print("High Priority Issues:", high_priority)


def main():
    issue_title = "Add dark mode to the application"

    if is_duplicate(issue_title):
        print("Duplicate issue found! Not saving again.")
    else:
        category = categorize_issue(issue_title)
        priority = detect_priority(issue_title)

        print("Category:", category)
        print("Priority:", priority)

        save_issue(issue_title, category, priority)

    generate_report()


if __name__ == "__main__":
    main()
