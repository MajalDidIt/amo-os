# AMO OS — PROJECT DELIVERY STANDARD

Version: 0.2  
Status: Canonical Active Draft  
Owner: Amo

## 1. Purpose

This standard defines the material that must accompany an approved project delivery. It does not duplicate the completion, quality, handoff, or audit criteria governed elsewhere.

Completion and quality authority:

- `05-operations/DEFINITION_OF_DONE.md`;
- `02-governance/ORGANIZATIONAL_QUALITY_STANDARD.md`;
- `06-continuity/PROJECT_HANDOFF_STANDARD.md` when implemented;
- applicable audit specifications under `10-skills/`.

## 2. Delivery Package

Provide one complete, version-identified package containing the material required to operate, inspect, maintain, migrate, and restore the delivered project.

Where applicable, include:

- source code and required assets;
- database migrations or schema material;
- configuration examples with no secret values;
- dependency and tool requirements;
- setup and deployment instructions;
- migration instructions;
- prompts, Agent instructions, and Skills used by the project;
- tests and summarized results;
- version information and change history;
- known issues and limitations;
- backup, recovery, and rollback material;
- licensing or attribution required for lawful reuse.

## 3. Beginner Guide

The package must include a project-local `START_HERE_SIMPLE_GUIDE.md`.

It should explain in plain language:

- what the project does;
- what the important folders contain;
- what must be installed;
- how to start, stop, and use the main workflows;
- what must not be deleted or exposed;
- common problems;
- how to request help;
- how to restore or reinstall the project.

Add screenshots or diagrams only when they materially improve understanding.

## 4. Professional Technical Guide

Provide a project-local technical guide covering, where applicable:

- architecture and components;
- dependencies;
- environment-variable names without values;
- database and data flows;
- APIs and integrations;
- permissions and trust boundaries;
- build, test, deployment, rollback, and migration;
- maintenance, upgrade, troubleshooting, backup, and recovery.

## 5. Language

English is the primary technical language.

Persian or another language may be provided for management, local instructions, or user-facing material when required. Translation must preserve meaning, tone, terminology, formatting, and natural human expression.

Mechanical or misleading translation is not acceptable.

## 6. Delivery Summary

The final delivery summary must state:

- implementation scope;
- completed features;
- validation performed and evidence location;
- known limitations and unresolved risks;
- deployment and migration state;
- expected maintenance;
- the next recommended action.

Do not repeat full test, quality, security, financial, or handoff policies. Link to their authoritative evidence instead.

## 7. Acceptance

A delivery package is acceptable only when:

- required contents are present;
- instructions can be followed by the intended audience;
- secret values are absent;
- version and provenance are clear;
- known limitations are visible;
- referenced completion and handoff evidence resolves.

