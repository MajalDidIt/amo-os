# AMO OS — BEGINNER GUIDE TEMPLATE

Version: 0.1  
Owner: Amo  
Authority: Standard Beginner-Safe Operating and Recovery Guide  
Primary Language: English  
Status: Active Draft  
Last Updated: 2026-08-04

## 1. Purpose

This template defines how to create a simple operating guide for any Amo OS project, system, application, Agent, or technical workflow.

It exists to answer:

- What is this project?
- What does it do?
- Where is it?
- How do I open it?
- How do I start it?
- How do I use the main workflow?
- What does normal success look like?
- What should I never change casually?
- What do common errors mean?
- How do I stop unsafe activity?
- How do I back it up?
- How do I restore it?
- Where do I find the code, database, designs, accounts, and reports?
- What should I do first when something goes wrong?
- Who or what should handle technical work?

The purpose is to prevent:

- dependence on one technical person;
- repeated confusion after a long pause;
- unsafe manual changes;
- lost access;
- unclear commands;
- technical documentation that Amo cannot use;
- projects becoming impossible to operate without old chat history;
- panic during errors, migration, or recovery.

---

# 2. Core Beginner Guide Principle

The guide should be written for someone who:

- understands the project’s purpose;
- may not understand its technical architecture;
- needs exact and safe instructions;
- should not be required to guess;
- may be working from a phone or new computer;
- may return to the project after months.

The final rule is:

> Explain the project so clearly that Amo can identify it, open it, operate it, stop it, verify it, and recover it without depending on memory or technical confidence.

---

# 3. Relationship to Other Documents

The Beginner Guide should use information from:

- `PROJECT_DEFINITION.md`;
- `CURRENT_STATE.md`;
- `PROJECT_HANDOFF.md`;
- `README.md`;
- `07-registers/BACKUP_REGISTER.md`;
- `07-registers/TOOL_AND_SUBSCRIPTION_REGISTER.md`;
- `07-registers/TASK_REGISTER.md`;
- `05-operations/INCIDENT_RESPONSE_PLAN.md`;
- `01-constitution/HUMAN_OVERRIDE_POLICY.md`;
- deployment documentation;
- repository setup instructions.

The Beginner Guide does not replace detailed technical documentation.

It gives Amo the safest practical path through the system.

---

# 4. Standard Filename

For each project, use:

```text
START_HERE_SIMPLE_GUIDE.md
```

Recommended location:

```text
projects/<project-name>/START_HERE_SIMPLE_GUIDE.md
```

Examples:

```text
projects/atlas/START_HERE_SIMPLE_GUIDE.md
projects/morteza-carwash/START_HERE_SIMPLE_GUIDE.md
projects/tarane/START_HERE_SIMPLE_GUIDE.md
```

For an organization-wide guide:

```text
START_HERE_AMO_OS.md
```

---

# 5. Writing Standard

The guide should:

- use simple English;
- use short paragraphs;
- define unfamiliar words;
- use exact names;
- show exact commands where needed;
- explain where commands should be entered;
- separate safe actions from dangerous actions;
- use screenshots when they materially help;
- include success and failure signs;
- avoid unexplained abbreviations;
- avoid assuming previous technical knowledge.

Every instruction should answer:

1. What am I doing?
2. Why am I doing it?
3. Where do I do it?
4. What should happen?
5. What do I do when it does not happen?

---

# 6. Guide Header

```text
PROJECT:
PROJECT ID:
GUIDE VERSION:
PROJECT VERSION:
OWNER:
PROJECT STATUS:
PRIMARY DEVICE:
LAST VERIFIED:
VERIFIED BY:
NEXT REVIEW:
AUTHORITATIVE FILE:
```

Example:

```text
PROJECT:
Atlas

PRIMARY DEVICE:
MacBook, with mobile access for daily operation

LAST VERIFIED:
Pending repository recovery
```

---

# 7. Verification Status

Use one status.

## Draft

The guide exists but has not been tested.

## Partially Verified

Some instructions have been tested.

## Verified

A user followed the guide successfully.

## Verified with Warnings

The main path works, but known limitations remain.

## Outdated

Project behavior changed and the guide requires revision.

## Unsafe to Use

A critical error, security problem, or ownership issue makes the instructions unsafe.

A guide should not be marked Verified merely because it appears correct.

---

# 8. Quick Project Summary

Use this format:

```text
WHAT THIS IS:

WHO USES IT:

WHAT IT HELPS WITH:

CURRENT STATUS:

THE MOST IMPORTANT THING TO KNOW:

THE NEXT MAIN TASK:
```

Example:

```text
WHAT THIS IS:
Atlas is a financial and operational tracking system for managing
accounts, identities, deposits, withdrawals, events, bonuses, and profit.

CURRENT STATUS:
The current source code and database state still need to be recovered
and verified.

THE MOST IMPORTANT THING TO KNOW:
Do not change financial formulas or delete old records before backup and
reconciliation.
```

---

# 9. Read This First

Include the most important warnings before setup instructions.

Template:

```text
READ THIS FIRST

1. Do not delete or reset the project folder.
2. Do not share passwords, API keys, or recovery codes.
3. Do not change the production database casually.
4. Do not run migration commands unless the task specifically requires it.
5. Do not clean the old device until backups and the new setup are verified.
6. Stop and ask for review when money, private data, permissions, or deletion are involved.
```

Project-specific warnings should be added.

---

# 10. What You Can Safely Do

List ordinary actions Amo may perform.

Examples:

- open the application;
- view reports;
- check current tasks;
- run approved local commands;
- review users;
- export reports;
- inspect project files;
- stop a local development server;
- request a backup;
- ask Codex to inspect without editing;
- use documented admin functions.

---

# 11. What You Should Not Do Manually

Examples:

- edit the database directly;
- delete repository history;
- expose `.env` contents;
- change financial formulas;
- remove authentication;
- give broad admin access;
- cancel critical providers before export;
- push unreviewed work to production;
- delete the source device;
- force-reset Git;
- rename important system folders casually.

Explain the reason briefly.

---

# 12. Project Locations

Use a clear table.

| Item | Location | Owner | Purpose |
|---|---|---|---|
| Source code |  |  |  |
| GitHub repository |  |  |  |
| Database |  |  |  |
| Deployment |  |  |  |
| Design files |  |  |  |
| Documents |  |  |  |
| Backups |  |  |  |
| Password manager |  |  |  |
| Domain |  |  |  |

Do not place passwords or secret values in this table.

---

# 13. Accounts You Need

Recommended table:

| Service | Why Needed | Account Owner | Your Access | MFA |
|---|---|---|---|---|

Examples:

- GitHub;
- Supabase;
- Vercel;
- Google Drive;
- Dropbox;
- Figma;
- domain registrar;
- email provider.

Use `Not Verified` when ownership has not been confirmed.

---

# 14. Where Passwords and Secrets Live

Use language such as:

> Passwords, API keys, recovery codes, and secret environment values are stored in the approved password manager. They must never be copied into this guide, GitHub, screenshots, or ordinary chat messages.

Record only:

- vault name;
- item name;
- account owner;
- recovery method.

---

# 15. Devices

Record supported devices.

```text
PRIMARY DEVELOPMENT DEVICE:
PRIMARY DAILY OPERATING DEVICE:
SUPPORTED MOBILE DEVICE:
SOURCE OR OLD DEVICE:
EXTERNAL BACKUP DEVICE:
```

For each device, explain its purpose.

---

# 16. What Must Be Installed

List required applications in order.

Recommended table:

| Application | Purpose | Required | How to Confirm |
|---|---|---:|---|

Examples:

- browser;
- Git;
- code editor;
- Node.js;
- Python;
- Docker;
- package manager;
- provider CLI;
- password manager;
- GitHub Desktop.

Do not include unnecessary tools.

---

# 17. Technical Words Used in This Guide

Create a small glossary.

Examples:

## Repository

The main folder and history containing the project’s code.

## Terminal

The application where text commands are entered.

## Local

Running on your own computer.

## Production

The real version used by actual users.

## Database

The system storing the project’s records.

## Deployment

Publishing a working version of the application.

## Branch

A separate line of code changes.

## Commit

A saved point in the repository’s history.

## Environment Variable

A setting used by the application, often containing private configuration.

Keep definitions practical.

---

# 18. First-Time Setup Overview

Use a short sequence:

```text
Confirm accounts
→ install required applications
→ download the repository
→ configure approved environment variables
→ install project packages
→ connect safe local services
→ start the project
→ run tests
→ verify the main workflow
```

The detailed steps should follow.

---

# 19. How to Open the Terminal

Explain for the supported operating system.

Example for macOS:

1. Press `Command + Space`.
2. Type `Terminal`.
3. Press Enter.
4. A window with text will open.
5. Commands in this guide should be pasted one line at a time unless stated otherwise.

Do not assume the user knows where commands go.

---

# 20. How to Open the Project Folder

Provide at least one simple method.

## Using Finder

1. Open Finder.
2. Open the project folder.
3. Confirm the expected files exist.

## Using Terminal

```bash
cd "/path/to/project"
```

Then explain:

```bash
pwd
```

This shows the current folder.

```bash
ls
```

This lists the files.

Include the real path when the project is configured.

---

# 21. How to Download the Repository

Preferred method:

```bash
git clone <repository-url>
```

Then:

```bash
cd <project-folder>
```

Explain expected result:

- a new project folder appears;
- `.git` history exists;
- main files are visible.

Also explain common errors:

- access denied;
- repository not found;
- Git not installed;
- authentication failed.

---

# 22. How to Confirm the Correct Repository

Use:

```bash
git remote -v
git branch --show-current
git status
```

Explain:

- `git remote -v` shows where the project is connected;
- `git branch --show-current` shows the current branch;
- `git status` shows changed or untracked files.

Warning:

> Do not run reset, clean, force-push, or deletion commands when unexpected files appear.

---

# 23. How to Install Project Packages

Provide the real command for the project.

Examples:

```bash
npm install
```

or:

```bash
pnpm install
```

or:

```bash
pip install -r requirements.txt
```

Explain:

- what the command does;
- how long output may appear;
- what success looks like;
- what to do when it fails.

Do not list several alternatives without stating which one is correct.

---

# 24. Environment Setup

List:

- required file name;
- where approved values come from;
- which values are secret;
- which environments are safe.

Example:

```text
Expected file:
.env.local

Use:
Copy `.env.example` to `.env.local`.

Get values from:
The approved password-manager items for this project.
```

Warning:

> Never commit the completed environment file to GitHub.

---

# 25. Database Setup

Explain:

- whether a local database is required;
- whether the app uses a remote development database;
- how to confirm the database connection;
- whether migrations are required;
- which commands are safe;
- which commands require review.

Use explicit warnings around:

- reset;
- seed;
- drop;
- migration;
- restore.

---

# 26. How to Start the Project

Provide the exact command.

Example:

```bash
npm run dev
```

Then explain expected output:

```text
Local: http://localhost:3000
```

Explain:

1. keep the Terminal window open;
2. open the address in a browser;
3. do not close the Terminal while using the local project.

---

# 27. How to Stop the Project

Explain:

1. return to the Terminal window running the project;
2. press `Control + C`;
3. wait until the command line returns.

State:

> This normally stops only the local project on your computer. It does not delete files or shut down production.

---

# 28. How to Open the Application

Record:

```text
LOCAL ADDRESS:
TEST ADDRESS:
PRODUCTION ADDRESS:
ADMIN ADDRESS:
```

For each address, state:

- purpose;
- whether it uses real data;
- who may access it;
- whether changes are safe.

---

# 29. Safe Environment Labels

Use clear labels:

## LOCAL — Safe for Development

Runs on the computer.

## TEST OR STAGING — Safe for Controlled Testing

May use test data.

## PRODUCTION — Real System

Changes may affect real users or records.

Place a visible warning:

> Never assume an address is a test environment. Confirm the label before entering, deleting, or changing data.

---

# 30. Login Instructions

Explain:

- which account to use;
- where credentials are stored;
- whether MFA is required;
- what role should appear after login;
- how to recover access;
- what to do when the wrong permissions appear.

Do not include real credentials.

---

# 31. User Roles

Explain roles in simple language.

| Role | What They Can Do | What They Cannot Do |
|---|---|---|

Examples:

- Owner;
- Admin;
- Manager;
- Worker;
- Customer;
- Accountant;
- Shareholder;
- Artist.

---

# 32. Main Workflow

Describe the most important user workflow step by step.

Template:

```text
MAIN WORKFLOW:
[Name]

WHO USES IT:
[Role]

BEFORE STARTING:
[Required information]

STEPS:
1. ...
2. ...
3. ...

SUCCESS LOOKS LIKE:
...

THE SYSTEM SHOULD SAVE:
...

COMMON FAILURE:
...

SAFE CORRECTION:
...
```

---

# 33. Secondary Workflows

Include only workflows Amo genuinely needs.

Examples:

- create user;
- assign role;
- add transaction;
- create booking;
- export report;
- reconcile records;
- upload image;
- update service;
- view project profit;
- create backup.

---

# 34. How to Know the System Is Working

Use observable checks.

Examples:

- login succeeds;
- correct role appears;
- saved record remains after refresh;
- report total matches detail;
- user cannot view another user’s private data;
- export downloads;
- application shows no major error;
- expected email arrives;
- backup record updates.

---

# 35. Daily Operating Checklist

Keep this short.

```text
DAILY CHECK

1. Confirm the correct environment.
2. Check critical alerts.
3. Open the current primary task.
4. Perform the approved workflow.
5. Verify the saved result.
6. Record unusual errors.
7. Do not make technical changes during live operation without a task.
```

Project-specific items may be added.

---

# 36. Weekly Operating Checklist

Possible checks:

- review open tasks;
- review financial differences;
- review failed operations;
- verify backups;
- review user access;
- review subscriptions;
- inspect unresolved errors;
- review current milestone;
- choose the next primary task.

---

# 37. Reports and Exports

For each report:

| Report | Purpose | Where to Find | Date Range | Who May Export |
|---|---|---|---|---|

Explain:

- what totals mean;
- what filters affect;
- how to detect missing data;
- whether the report is authoritative;
- whether export is print-ready;
- what to do when totals differ.

---

# 38. Financial Safety

For projects involving money:

- confirm the date of all balances;
- separate protected capital;
- do not count expected income as cash;
- verify currency;
- preserve original records;
- reconcile before correcting;
- require review for formula changes;
- never enter or remove transactions merely to force totals to match.

---

# 39. Data Entry Safety

Before saving:

- check the correct user or account;
- check date;
- check amount;
- check currency;
- check category;
- check project;
- check whether record already exists.

After saving:

- refresh;
- confirm the record;
- confirm totals;
- confirm history.

---

# 40. How to Correct a Mistake

Define the approved correction method.

Possible methods:

- edit before approval;
- create an adjustment;
- reverse the original record;
- reopen the task;
- request administrator review;
- restore from backup.

Warning:

> Do not delete financial, customer, or audit records unless the project’s approved correction process explicitly allows it.

---

# 41. Common Errors

Use this structure:

## Error Message or Symptom

What it usually means.

## Safe First Steps

1. ...
2. ...

## Do Not

- ...

## Escalate When

- ...

---

# 42. Common Setup Errors

Include likely issues:

## Command Not Found

The required application is missing or not available in the Terminal.

## Permission Denied

The account, folder, or repository access is insufficient.

## Port Already in Use

Another local process is using the project’s address.

## Missing Environment Variable

A required configuration value is absent.

## Database Connection Failed

The application cannot reach the expected database.

## Build Failed

The code or environment has an unresolved problem.

---

# 43. Error Recording Template

```text
DATE:
PROJECT:
ENVIRONMENT:
WHAT I WAS DOING:
WHAT I EXPECTED:
WHAT HAPPENED:
ERROR MESSAGE:
SCREENSHOT OR LOG:
LAST ACTION BEFORE ERROR:
DID I CHANGE DATA:
DID I STOP THE SYSTEM:
```

This helps Codex or a developer investigate without repeating everything.

---

# 44. What to Send to Codex

When asking Codex for help, include:

- project;
- repository;
- current task;
- exact error;
- command;
- environment;
- recent change;
- expected result;
- evidence;
- permission to inspect or edit.

Use `08-templates/CODEX_TASK_TEMPLATE.md` for material work.

---

# 45. Safe Codex Request Example

```text
Inspect the Atlas repository in read-only mode first.

The local development server fails after running `npm run dev`.

Do not reset, delete, upgrade dependencies, change the database, or modify
production.

Identify the cause, show the evidence, and prepare the smallest safe fix.
Run the relevant tests and explain exactly what changed.
```

---

# 46. Dangerous Request Examples

Avoid requests such as:

- fix everything;
- rewrite the whole app;
- delete old files;
- clean the database;
- deploy whatever works;
- change any library you want;
- remove authentication for testing;
- force-push the repository;
- make the totals match somehow.

These instructions give too much uncontrolled authority.

---

# 47. How to Check Project Changes

Use:

```bash
git status
git diff
```

Explain:

- `git status` shows which files changed;
- `git diff` shows unsaved code differences.

Do not approve changes only from a summary when the task is high-risk.

---

# 48. How to Save Changes in Git

Only include when Amo is expected to commit directly.

Example:

```bash
git add <approved-files>
git commit -m "describe the change"
```

Explain:

- review changed files first;
- do not use `git add .` blindly on sensitive projects;
- never commit `.env`;
- do not force-push.

For most development work, a reviewed pull request may be safer.

---

# 49. How to Update the Project Safely

Typical safe path:

```bash
git status
git pull
```

Before pulling:

- verify the branch;
- preserve uncommitted work;
- do not pull blindly during an active migration;
- ask for help when conflicts appear.

---

# 50. Merge Conflict Warning

When Git reports a conflict:

- stop;
- do not delete conflict markers randomly;
- preserve all work;
- record the files;
- ask Codex or a developer to inspect;
- do not run reset commands unless the rollback is approved.

---

# 51. How to Run Tests

Provide exact commands.

Example:

```bash
npm test
npm run lint
npm run typecheck
npm run build
```

Explain what each test checks.

Use exact result labels:

- Passed;
- Failed;
- Not Run;
- Blocked.

---

# 52. How to Verify the Main Workflow

Use a practical checklist.

Example:

```text
1. Open the local application.
2. Log in using the approved test account.
3. Complete the main workflow.
4. Confirm the result appears.
5. Refresh the page.
6. Confirm the result remains.
7. Check that another role cannot access restricted data.
8. Record the result.
```

---

# 53. How to Verify Mobile Behavior

Check:

- main pages open;
- text is readable;
- buttons can be tapped;
- tables do not destroy the layout;
- forms are usable;
- menus open;
- no content overlaps;
- important actions remain visible.

Record the device and screen size.

---

# 54. How to View Logs

Explain where logs are found:

- Terminal;
- browser console;
- provider dashboard;
- deployment logs;
- database logs.

Warn:

> Logs may contain private information. Do not share them publicly without review.

---

# 55. Browser Console

Simple instructions:

1. Open the page.
2. Right-click and choose Inspect where available.
3. Open Console.
4. reproduce the problem.
5. copy only the relevant error.
6. remove private information before sharing.

This section may be omitted when too technical for the project’s normal operation.

---

# 56. Deployment Overview

Explain:

- which provider hosts the project;
- which branch deploys;
- whether deployment is automatic;
- who may approve;
- where logs appear;
- how to identify the current release;
- how rollback works.

---

# 57. Production Deployment Warning

Use a visible warning:

> Production affects real users or real data. Do not deploy, migrate, change secrets, or alter permissions unless the task explicitly authorizes it and rollback is available.

---

# 58. Deployment Checklist

Before deployment:

- correct branch;
- reviewed changes;
- tests passed;
- backup available;
- environment variables ready;
- migration reviewed;
- rollback identified;
- approval received.

After deployment:

- application opens;
- login works;
- main workflow works;
- permissions work;
- data remain correct;
- logs show no critical errors;
- monitoring begins.

---

# 59. How to Roll Back

Explain the project’s real approved process.

Possible methods:

- restore previous deployment;
- revert commit;
- restore database;
- disable feature flag;
- return to previous provider configuration.

Record:

```text
KNOWN-GOOD VERSION:
BACKUP ID:
ROLLBACK OWNER:
APPROVAL REQUIRED:
VALIDATION AFTER ROLLBACK:
```

---

# 60. Emergency Stop

State exactly how to stop unsafe activity.

Possible actions:

- stop local server;
- disable automation;
- revoke API token;
- remove deployment access;
- set system read-only;
- pause Agent;
- block outgoing email;
- freeze financial operation.

Template:

```text
EMERGENCY STOP

WHEN TO USE:
...

ACTION:
1. ...
2. ...

WHO TO NOTIFY:
...

EVIDENCE TO SAVE:
...

DO NOT RESTART UNTIL:
...
```

---

# 61. Incident Warning Signs

Examples:

- unknown administrator;
- unexpected financial changes;
- private data visible to the wrong user;
- repeated automated actions;
- unexplained deployment;
- missing database records;
- exposed secret;
- backup unavailable;
- application continues after stop;
- external messages sent without approval.

When these occur, use the Incident Response process.

---

# 62. First Incident Actions

1. Stop further harm where safe.
2. Do not delete evidence.
3. record time and symptoms.
4. save screenshots or logs.
5. identify affected environment.
6. notify the proper authority.
7. do not continue random fixes.
8. create or request an Incident ID.

---

# 63. Backups

Explain:

- what is backed up;
- where;
- how often;
- who owns it;
- latest Backup ID;
- whether restore was tested.

Recommended table:

| Asset | Backup ID | Location | Last Verified | Restore Tested |
|---|---|---|---|---|

---

# 64. How to Create a Backup

Provide the approved project-specific steps.

Do not give generic dangerous database commands unless verified for the project.

The process should cover:

- source;
- database;
- storage assets;
- documents;
- configuration references;
- designs.

---

# 65. How to Verify a Backup

Minimum checks:

- file exists;
- archive opens;
- required content exists;
- Owner can access it;
- date and version are clear;
- restore process is known;
- Backup Register is updated.

A copy is not trusted until verified.

---

# 66. How to Restore

Write exact steps for:

- repository;
- dependencies;
- environment variables;
- database;
- storage;
- application start;
- tests;
- deployment if required.

Include:

- source Backup ID;
- known-good version;
- expected result;
- stop conditions.

---

# 67. Restore Test

Record:

```text
RESTORE TEST DATE:
BACKUP USED:
ENVIRONMENT:
PERFORMED BY:
RESULT:
MISSING ITEMS:
TIME REQUIRED:
NEXT TEST:
```

---

# 68. Account Recovery

For each critical account, explain:

- recovery email;
- MFA method;
- password-manager item;
- support path;
- Owner status.

Do not include actual recovery codes.

---

# 69. Provider Failure

Explain what happens when:

- GitHub is unavailable;
- database provider is unavailable;
- deployment provider fails;
- email fails;
- domain expires;
- storage provider blocks access.

For each:

- effect;
- fallback;
- responsible owner;
- escalation.

---

# 70. Subscription and Billing

List material tools:

| Tool | Purpose | Billing Owner | Renewal | Critical |
|---|---|---|---|---:|

Explain:

- what happens if cancelled;
- how data are exported;
- which subscriptions should not be cancelled casually.

---

# 71. Project Costs

Where appropriate, explain:

- fixed monthly cost;
- usage-based cost;
- warning threshold;
- where to view usage;
- who may approve upgrades.

Do not guess current prices.

---

# 72. Data Privacy

Explain what data are sensitive.

Examples:

- financial records;
- identity records;
- customer contact details;
- body or tattoo images;
- private files;
- credentials.

State:

- who may access;
- where stored;
- whether sharing is allowed;
- deletion rule;
- backup treatment.

---

# 73. Safe Test Data

Use:

- test accounts;
- synthetic names;
- fake financial values;
- approved sample images;
- staging data.

Do not use real private customer information for casual development tests.

---

# 74. Support and Escalation

Recommended table:

| Problem | First Contact or Agent | Escalate To | Urgency |
|---|---|---|---|

Examples:

- login issue;
- incorrect financial total;
- repository problem;
- privacy issue;
- deployment failure;
- backup failure;
- design issue.

---

# 75. Owner Decisions

List current decisions only Amo may make.

Examples:

- project scope;
- spending;
- provider switch;
- financial-rule change;
- production deployment;
- external communication;
- Agent authority;
- permanent deletion;
- project closure.

---

# 76. Current Tasks

Include a compact view:

| Task ID | Task | Owner | Priority | Status | Next Action |
|---|---|---|---|---|---|

The guide should highlight one primary task.

---

# 77. Current Primary Task

```text
PRIMARY TASK:
TASK ID:
WHY IT MATTERS:
CURRENT STATUS:
BLOCKER:
NEXT EXACT ACTION:
DONE WHEN:
```

---

# 78. What Not to Repeat

Record work already completed or disproven.

Examples:

- do not rebuild an existing landing page;
- do not repeat provider comparison;
- do not recreate the database without inspection;
- do not ask for information already stored;
- do not redesign approved roles;
- do not rerun failed migration without correction.

This protects continuity.

---

# 79. Known Problems

| Problem | Impact | Workaround | Planned Fix | Priority |
|---|---|---|---|---|

Separate:

- confirmed defect;
- limitation;
- missing feature;
- unverified concern.

---

# 80. Known Limitations

Examples:

- mobile table remains difficult;
- one export requires manual review;
- database restore has not been tested;
- no production monitoring exists;
- Agent automation is not active;
- provider ownership remains unverified.

Do not hide limitations to make the guide look complete.

---

# 81. Project Change History

| Version | Date | What Changed | Why |
|---|---|---|---|

The guide should be updated after material:

- workflow change;
- account transfer;
- provider migration;
- command change;
- deployment change;
- recovery change;
- permission change.

---

# 82. Guide Verification Procedure

A guide should be tested by following it from a clean starting point where practical.

Verify:

1. project can be found;
2. required accounts are identified;
3. setup instructions work;
4. application starts;
5. main workflow can be completed;
6. stop instructions work;
7. test instructions work;
8. recovery information is understandable;
9. no secret is exposed;
10. the next task is clear.

---

# 83. Verification Record

```text
GUIDE VERSION:
DATE:
TESTER:
DEVICE:
STARTING CONDITION:
SECTIONS TESTED:
SUCCESSFUL STEPS:
FAILED STEPS:
UNCLEAR INSTRUCTIONS:
MISSING INFORMATION:
SECURITY OR PRIVACY ISSUE:
RESULT:
NEXT CORRECTION:
```

---

# 84. Screenshot Standard

Screenshots should:

- show only necessary information;
- hide secrets;
- hide private user data;
- use labels or arrows sparingly;
- show the expected button or field;
- include a caption;
- be replaced when the interface changes.

Do not rely on screenshots alone because interfaces change.

---

# 85. Command Standard

Every command should state:

- where to run it;
- whether it is safe;
- what it does;
- expected result;
- possible error;
- whether it changes data.

Example:

```text
SAFE LOCAL COMMAND

Run in:
Terminal, inside the project folder.

Command:
npm run dev

Purpose:
Starts the project on your computer.

Changes real data:
No, unless the project is configured to connect to production.

Stop:
Press Control + C.
```

---

# 86. Dangerous Command Standard

Commands capable of deletion, reset, migration, or production changes should be clearly marked.

```text
DANGEROUS — DO NOT RUN WITHOUT APPROVAL

Command:
[command]

Risk:
[what may be lost or changed]

Required Before Running:
- backup;
- approval;
- verified environment;
- rollback plan.
```

Prefer omitting dangerous commands from beginner guides unless they are essential.

---

# 87. Simple Decision Tree

Include a decision tree such as:

```text
IS THE PROJECT OPENING?

YES
→ Test the main workflow.

NO
→ Is there an exact error message?

    YES
    → Record the error and check Common Errors.

    NO
    → Confirm the correct folder and start command.

DOES THE PROBLEM INVOLVE MONEY, PRIVATE DATA, ACCESS, DELETION, OR PRODUCTION?

YES
→ Stop and escalate.

NO
→ Continue with the approved low-risk troubleshooting steps.
```

---

# 88. Quick Recovery Card

```text
QUICK RECOVERY

1. Stop unsafe activity.
2. Do not delete files or evidence.
3. Confirm the environment.
4. Record the error.
5. Check the last known-good version.
6. Check the latest verified backup.
7. Contact the responsible reviewer or Agent.
8. Restore only through the approved procedure.
9. Verify the main workflow afterward.
```

---

# 89. Quick Start Card

```text
QUICK START

1. Open:
[project folder]

2. Start Terminal.

3. Run:
[command]

4. Open:
[local address]

5. Log in as:
[approved test role]

6. Test:
[main workflow]

7. Stop with:
Control + C
```

---

# 90. Quick Daily Use Card

```text
DAILY USE

1. Confirm you are in the correct environment.
2. Open the main dashboard.
3. Complete the approved workflow.
4. verify the saved result.
5. review warnings.
6. export or record required evidence.
7. report unexpected behavior.
```

---

# 91. Full Beginner Guide Template

```text
# [PROJECT NAME] — START HERE SIMPLE GUIDE

Version:
Project Version:
Owner:
Status:
Primary Device:
Last Verified:
Next Review:

## What This Is

## Read This First

## What You Can Safely Do

## What You Should Not Do

## Project Locations

## Accounts You Need

## Password and Secret Handling

## Devices

## Required Applications

## Simple Glossary

## First-Time Setup

## Open the Terminal

## Open the Project Folder

## Download the Repository

## Confirm the Correct Repository

## Install Packages

## Environment Setup

## Database Setup

## Start the Project

## Stop the Project

## Application Addresses

## Local, Test, and Production

## Login

## User Roles

## Main Workflow

## Secondary Workflows

## How to Know It Works

## Daily Checklist

## Weekly Checklist

## Reports and Exports

## Financial Safety

## Data Entry Safety

## Correcting Mistakes

## Common Errors

## Record an Error

## Asking Codex for Help

## Check Project Changes

## Run Tests

## Verify the Main Workflow

## Verify Mobile Behavior

## Logs

## Deployment

## Production Warning

## Rollback

## Emergency Stop

## Incident Warning Signs

## Backups

## Verify a Backup

## Restore

## Account Recovery

## Provider Failure

## Subscriptions

## Costs

## Privacy

## Safe Test Data

## Support and Escalation

## Owner Decisions

## Current Tasks

## Primary Task

## What Not to Repeat

## Known Problems

## Known Limitations

## Change History

## Guide Verification

## Quick Start Card

## Quick Recovery Card
```

---

# 92. Compact Beginner Guide

For a small project:

```text
PROJECT:
PURPOSE:
LOCATION:
START COMMAND:
OPEN:
LOGIN:
MAIN ACTION:
SUCCESS LOOKS LIKE:
STOP:
TEST:
BACKUP:
RESTORE:
DO NOT:
COMMON ERROR:
NEXT TASK:
```

---

# 93. Mobile-Only Operating Guide

For workflows mainly operated from a phone:

```text
APPLICATION OR URL:
LOGIN ROLE:
MAIN MENU:
DAILY ACTION:
WHERE TO VIEW RESULTS:
HOW TO EXPORT:
HOW TO REPORT AN ERROR:
WHAT NOT TO CHANGE:
EMERGENCY STOP:
SUPPORT:
```

Do not include desktop development steps when they are irrelevant to the operator.

---

# 94. Nontechnical Owner Guide

For projects where Amo only manages rather than develops:

```text
WHAT THE PROJECT DOES:
WHAT YOU CONTROL:
WHAT THE ADMIN CONTROLS:
WHAT THE DEVELOPER CONTROLS:
WHERE THE MONEY IS SHOWN:
WHERE USERS ARE MANAGED:
WHERE REPORTS ARE:
WHAT REQUIRES YOUR APPROVAL:
WHAT TO DO WHEN SOMETHING BREAKS:
HOW TO STOP THE SYSTEM:
HOW TO CONFIRM BACKUPS:
CURRENT PRIMARY TASK:
```

---

# 95. Guide Maintenance

The guide maintainer should update it after:

- setup command changes;
- repository moves;
- provider changes;
- role changes;
- workflow changes;
- new critical error;
- deployment changes;
- backup changes;
- recovery test;
- handoff.

An outdated guide may be more dangerous than no guide.

---

# 96. Review Cadence

Recommended:

## Active Development

Review after major implementation or monthly.

## Active Operation

Review quarterly and after incidents.

## Paused Project

Review before restarting.

## Major Handoff

Review during receiver validation.

---

# 97. Guide Quality Test

A strong guide allows Amo to answer:

- what the project is;
- where it lives;
- how to open it;
- how to run it;
- how to perform the main workflow;
- how to stop it;
- how to test it;
- how to identify serious risk;
- how to find the backup;
- how to recover;
- what task comes next.

The guide is incomplete when these answers still depend on a developer’s memory.

---

# 98. Beginner Guide Failure Conditions

This template has failed when a completed guide:

- assumes technical knowledge;
- gives commands without explaining where to run them;
- exposes secrets;
- mixes local and production;
- omits stop instructions;
- omits backup and recovery;
- hides known problems;
- lacks one main workflow;
- lacks success signs;
- gives dangerous commands without warnings;
- uses stale account or provider details;
- leaves Amo unsure what to do next.

---

# 99. Final Beginner Guide Rule

Amo OS should never make ownership dependent on technical confidence.

The final principle is:

> Explain every operational project in plain language, show the safe path from opening to recovery, warn clearly before dangerous actions, and leave Amo able to control the system even when the original developer, device, Agent, or conversation is unavailable.