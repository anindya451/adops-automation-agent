# Agentic Workflow for AdOps: Automating DSP Management

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)
![Playwright](https://img.shields.io/badge/Playwright-Automation-green?style=for-the-badge&logo=playwright)
![Status](https://img.shields.io/badge/Status-Portfolio_Proof_of_Concept-orange?style=for-the-badge)

## 📖 Overview
**Stop Clicking, Start Coding.**

This project is an autonomous browser agent designed to streamline repetitive Ad Operations (AdOps) workflows on Demand Side Platforms (DSPs). By mimicking human interaction through **Microsoft Playwright**, this tool automates high-friction tasks such as seat switching, campaign navigation, and vendor configuration—turning hours of manual clicking into a "fire and forget" script.

> **Note:** This repository contains a **sanitized, public-safe version** of the automation logic. All proprietary URLs, IDs, and internal authentication methods have been replaced with placeholders for demonstration purposes.

## 🚀 Key Features

* **🕵️ Smart Seat Switching ("Hunter Strategy")**
    * Intelligently detects the current seat context before acting.
    * Uses a "Hunter" logic to dynamically locate search inputs within modals, making it resilient to UI changes (e.g., dynamic IDs like `#ember123`).
    
* **💾 Session Persistence**
    * Solves "Login Fatigue" by saving authenticated browser states (cookies/local storage) securely.
    * Logs in once manually (to respect 2FA/MFA), then runs autonomously for subsequent sessions.

* **🧩 Robust Selector Logic**
    * Avoids brittle XPath/CSS selectors.
    * Utilizes semantic locators (`get_by_role`, `get_by_label`) and **fuzzy matching** to reliably find campaign settings and vendor dropdowns, even when the platform updates its DOM structure.

* **⚡ Batch Processing**
    * Accepts a list of Campaign IDs and applies the same configuration (e.g., enabling "Measurement Feeds" or adding specific vendors) to all of them in sequence.

## 🛠️ Tech Stack
* **Python 3.x**: Core logic and control flow.
* **Playwright**: High-speed, reliable browser automation engine.
* **Streamlit** (Optional): Can be extended into a Web UI for non-technical team members.

## 📂 Project Structure

```text
adops-automation-agent/
├── adops_agent.py      # Main automation script (Sanitized)
├── requirements.txt    # Python dependencies
├── .gitignore          # Security rules (Ignored files)
├── README.md           # Documentation
└── session_state.json  # (Generated locally, never committed)
