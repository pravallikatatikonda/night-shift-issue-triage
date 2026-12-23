 Night Shift Issue Triage Assistant

AI-powered GitHub Issue Triage Assistant using Python, Omega, Tirion, and Ollama.

An AI-powered system designed to simplify GitHub issue management by classifying issues, assigning priorities, and identifying potential duplicate reports.

Project Overview

Managing GitHub issues manually can be time-consuming. This project uses AI agents to help organize and analyze issues efficiently.

The system combines Python-based GitHub issue processing with Omega's multi-agent workflow orchestration.

Key Features

Issue Classification: Categorizes issues as Bug, Feature Request, Documentation, or General Issue.
Priority Detection: Assigns High, Medium, or Low priority.
Duplicate Detection: Uses an AI model to identify potentially similar issues.
Multi-Agent Workflow: Uses Omega to coordinate issue classification and duplicate detection.
Checkpoint Recovery: Demonstrates pausing and resuming a workflow from a checkpoint.
Local AI Processing: Uses Ollama with Qwen 2.5 3B.
Code Quality: Integrated with SonarQube Cloud.

Technology Stack

  Technology               Purpose

    Python            GitHub issue processing
  TypeScript        Omega workflow implementation
    Omega             AI agent orchestration
   Tirion            AI coding agent and code review
   Ollama                 Local model execution
  Qwen 2.5 3B            AI language model
   GitHub API             Issue retrieval
  SonarQube Cloud        Code quality analysis

Architecture

1. GitHub issues are retrieved by the Python prototype.
2. The AI analyzes issue descriptions.
3. Issues are categorized and assigned priorities.
4. Potential duplicates are identified.
5. Omega orchestrates the agent workflow.
6. Checkpoints support workflow pause and recovery.

Getting Started

Prerequisites

- Python 3.10+
- Node.js and npm
- GitHub CLI
- Ollama

Run the Python prototype

pip install PyGithub requests
python main.py

Run the Omega workflow

cd omega-triage
npm install
npm start

Make sure Ollama is running and the Qwen model is available:

ollama pull qwen2.5:3b

Workflow Recovery

The Omega implementation demonstrates checkpoint-based recovery:

- The workflow pauses before duplicate detection.
- Previously completed nodes are preserved.
- The workflow resumes from the saved checkpoint.
- The recovery execution returns a successful result.

Quality and Testing

- Omega workflow execution verified.
- Checkpoint pause and resume verified.
- TypeScript type checking passed.
- Omega framework validation passed.
- SonarQube Cloud Quality Gate passed.

📁 Project Structure

night-shift-issue-triage/
│
├── main.py
├── issues.json
├── README.md
├── runs/
│
└── omega-triage/
    ├── quickstart.ts
    ├── tools.ts
    ├── skills.ts
    ├── omega.agent.json
    ├── omega.workflow.json
    ├── package.json
    └── tsconfig.json

Built For

WeMakeDevs Night Shift Hackathon

Built using AI agents and local language models to explore automated GitHub issue management.

🔗 Repository

https://github.com/pravallikatatikonda/night-shift-issue-triage