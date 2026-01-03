# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 절대 규칙

**모든 대화는 한국어로 진행합니다.** All conversations, responses, PRDs, task lists, and documentation must be written in Korean.

## Project Overview

This is the **argus-news-agent** project. The repository currently contains workflow rules for structured development using PRDs (Product Requirements Documents) and task lists.

## Development Workflow

This project follows a structured PRD-first development approach. The workflow is defined in [prd-rules.md](prd-rules.md) and must be followed for all new features.

### Feature Development Process

1. **PRD Creation** (`/tasks/prd-[feature-name].md`)
   - Before implementing any feature, create a detailed PRD
   - Ask 3-5 clarifying questions focusing on: Goal, Core Functionality, Scope, Edge Cases, Error Handling
   - Use numbered questions with A/B/C/D options for easy user response
   - Target audience: **Junior developers** - be explicit and avoid undefined jargon

2. **PRD Structure Requirements**
   - Introduction & Goal
   - Target Audience
   - User Stories
   - Functional Requirements with Acceptance Criteria (use Given-When-Then format)
   - UI/UX States: Happy Path, Empty State, Loading State, Error State
   - Data & Interface Changes (schema, API)
   - Non-Goals (explicit scope exclusions)
   - Technical Considerations
   - Success Metrics

3. **Task List Generation** (`/tasks/tasks-[feature-name].md`)
   - **Phase 1:** Generate 5-7 high-level parent tasks and get user confirmation
   - **Mandatory Task 0.0:** Create feature branch
   - **Mandatory Final Task:** Update documentation
   - **Phase 2:** Break down into atomic sub-tasks (1-2 files max per task)
   - Each coding sub-task **must include** a Verification step

4. **Task List Requirements**
   - Start with "Relevant Files" section listing all files to be touched
   - Every sub-task must be atomic (changes to 1-2 files max)
   - Include verification steps (e.g., "Test with Postman", "Check in Storybook")
   - Always include test tasks in Phase 4
   - Always handle error states mentioned in PRD

### Critical Rules

- **Do NOT implement code** until PRD is approved
- **Ask clarifying questions first** before generating PRD
- **Self-check before output:** "Did I include tests? Did I handle error states?"
- PRDs and task lists are saved in `/tasks/` directory

## Architecture Principles

When implementing features:

- Write code targeting junior developer comprehension
- Explicitly handle all four UI states: Happy, Empty, Loading, Error
- Use Given-When-Then format for acceptance criteria
- Break work into verifiable, atomic steps
- Always create a feature branch before starting work
