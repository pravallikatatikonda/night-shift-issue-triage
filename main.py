
import json
import requests

import os
from github import Github,Auth

import subprocess

def fetch_github_issues():
    token = subprocess.check_output(
        ["gh", "auth", "token"],
        text=True
    ).strip()

    auth = Auth.Token(token)
    github = Github(auth=auth)
    repo = github.get_repo("pravallikatatikonda/night-shift-issue-triage")

    issues = repo.get_issues(state="open")

    print("\n===== GITHUB ISSUES =====")

    for issue in issues:
        if issue.pull_request is None:
             print("\nProcessing:", issue.title)

             category = categorize_issue(issue.title)
             priority = detect_priority(issue.title)

             print("Category:", category)
             print("Priority:", priority)

             if not is_duplicate(issue.title):
                 save_issue(issue.title, category, priority)
             else:
                 print("Already processed. Skipping.")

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
    Classify this issue into exactly one category:
    Bug, Feature Request, Documentation, General Issue.

    A Bug means something is broken or not working.

    Issue: {issue_title}

    Return only one category name.
    """

    result = ask_qwen(prompt)

    print("Raw category response:", repr(result))

    return result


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

    for issue in issues:
        existing_title = issue["title"]

        prompt = f"""
You are a GitHub issue duplicate detection assistant.

Your task is to identify whether two issues describe the SAME problem.

Existing issue: {existing_title}
New issue: {issue_title}

Important rules:
1. Different wording does not mean different issues.
2. Focus on the actual functionality or problem being reported.
3. If both issues describe the same feature failure, consider them duplicates.
4. Ignore minor differences in sentence structure.
5. Do not mark issues as duplicates if they describe different problems.

Answer with exactly one word:
YES or NO.
"""

        result = ask_qwen(prompt).strip().upper()

        print("Comparing:", existing_title)
        print("AI similarity result:", result)

        if result.startswith("YES"):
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
    fetch_github_issues()
    generate_report()