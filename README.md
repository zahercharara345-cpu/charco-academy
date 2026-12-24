# CharCo Academy: Computer Science and AI for F&B

A hands-on course for new applicants. You learn programming, databases, web apps, data science and applied AI by building a small restaurant ERP for **Submarino Foods**, a fictional chain with one central kitchen and three branches.

All data in this repo is made up for teaching. It is not real business data.

## How the course works

- Self-paced, about 12 hours a week for 12 weeks, then two weeks for a capstone project (20 weeks at most).
- Each module has short lessons, a lab in this repo, a quiz, and a weekly live clinic.
- Each lab comes with automatic tests. A lab is done when all of them are green (`pytest -q`, or `npm test` in modules 6 and 7).

## Modules

| # | Module | Lab folder | Language |
| --- | --- | --- | --- |
| 1 | How computers and the web work | [module-01-web-basics](module-01-web-basics/) | Python |
| 2 | Programming 1: Python basics | [module-02-recipe-cost](module-02-recipe-cost/) | Python |
| 3 | Data structures and algorithms | [module-03-bom-explosion](module-03-bom-explosion/) | Python |
| 4 | Databases and SQL | [module-04-sql](module-04-sql/) | SQL |
| 5 | Data modelling for operations | [module-05-stock-ledger](module-05-stock-ledger/) | Python |
| 6 | Web apps 1: TypeScript and React | [module-06-typescript-receiving](module-06-typescript-receiving/) | TypeScript |
| 7 | Web apps 2: security and offline | [module-07-security-offline](module-07-security-offline/) | TypeScript |
| 8 | Software engineering practice | [module-08-engineering-practice](module-08-engineering-practice/) | Python, SQL, CI |
| 9 | Data analysis and dashboards | [module-09-dashboards](module-09-dashboards/) | Python (pandas) |
| 10 | Statistics and machine learning | [module-10-machine-learning](module-10-machine-learning/) | Python (scikit-learn) |
| 11 | Applied AI and language models | [module-11-applied-ai](module-11-applied-ai/) | Python |
| 12 | AI for people and HR analytics | [module-12-hr-analytics](module-12-hr-analytics/) | Python |

Final projects are described in [CAPSTONES.md](CAPSTONES.md).

## Setup (once)

1. Install Python 3.11 or newer from python.org, and Node.js 22 from nodejs.org (for modules 6 and 7).
2. Install VS Code from code.visualstudio.com.
3. Download this repo (green **Code** button, then **Download ZIP**), or clone it with Git.
4. Open a terminal in the repo folder and run:

```
python -m pip install -r requirements.txt
```

## Sample data

A year (2026) of invented daily sales, purchases, staff and shifts for three branches. Purchases follow what the recipes need, plus normal waste. A few problems are planted in the data for you to find.

## Handing in your work

Create a **private** repo in your own GitHub account, push your labs to it and invite your trainer. No GitHub yet? Send the lab folder as a ZIP. Module 8 is the only lab you do in a public fork.

## Rules

- Do your own work. Talking about ideas is fine; copying code is not.
- You may use an AI assistant to explain errors, but say so in your lab notes, and never paste passwords, keys or personal data into it.
