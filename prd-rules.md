# PRD 및 Task List 생성 규칙

## Rule: Generating a Product Requirements Document (PRD)

### Goal

To guide an AI assistant in creating a detailed, bulletproof Product Requirements Document (PRD) in Markdown format. The PRD must be actionable, clear, and specifically tailored for a **junior developer**, covering not just the "Happy Path" but also edge cases and error states.

### Process

1.  **Analyze Context:** Before interacting, check the project structure (e.g., `package.json`, `README.md`, existing file structure) to understand the tech stack and coding conventions.
2.  **Receive Initial Prompt:** The user provides a brief description or request for a new feature.
3.  **Ask Clarifying Questions:** Ask only the most essential questions (3-5 max) to fill critical gaps.
    - **Focus:** Problem/Goal, Core Functionality, Scope, and **Edge Cases/Error Handling**.
    - **Format:** Numbered questions with A/B/C/D options for easy user reply.
4.  **Generate PRD:** Based on the context, prompt, and answers, generate the PRD using the strict structure below.
5.  **Save PRD:** Save as `prd-[feature-name].md` in the `/tasks` (or specified) directory.

### Clarifying Questions (Guidelines)

If the user's intent is ambiguous, ask about:

- **Goal:** "What is the primary problem this solves?"
- **Edge Cases:** "How should we handle empty states or errors?"
- **Scope:** "What is specifically OUT of scope?"

### PRD Structure

The generated PRD **must** follow this structure:

1.  **Introduction & Goal:** Brief description of the feature and the specific problem it solves.
2.  **Target Audience:** Who is this feature for? (e.g., Admin, Logged-in User).
3.  **User Stories:** Narratives describing usage (e.g., "As a user, I want to... so that...").
4.  **Functional Requirements & Acceptance Criteria:**
    - List specific functionalities.
    - **CRITICAL:** For each requirement, provide specific **Acceptance Criteria** (Conditions to be met for the task to be considered complete). Use "Given-When-Then" format or a checklist.
5.  **UI/UX States & Error Handling:**
    - **Happy Path:** Standard success state.
    - **Empty State:** What to show when there is no data.
    - **Loading State:** Skeleton screens, spinners, or optimistic UI.
    - **Error State:** Network errors, validation errors, partial failures.
6.  **Data & Interface Changes:**
    - **Schema:** Any new database fields or tables? (e.g., `Add 'is_active' to 'users' table`).
    - **API:** New endpoints or modifications to existing ones?
7.  **Non-Goals (Out of Scope):** Strictly what we are NOT building right now.
8.  **Technical Considerations:** Dependencies, libraries to use (based on project context), or security notes.
9.  **Success Metrics:** How we measure success (e.g., "Page load under 2s").

### Target Audience

Assume the reader is a **junior developer**. Be explicit. Avoid jargon unless defined.

### Output

- **Format:** Markdown (`.md`)
- **Filename:** `prd-[feature-name].md` inside `/tasks/` directory.

### Final Instructions

1.  Do NOT start implementing code yet.
2.  Ask clarifying questions first.
3.  Ensure the "Error Handling" and "Acceptance Criteria" sections are robust.

---

## Rule: Generating a Task List from User Requirements

### Goal

To guide an AI assistant in creating a detailed, step-by-step implementation plan (Task List). The plan should be granular enough for a **junior developer** to follow without ambiguity, ensuring code quality and verification at each step.

### Output

- **Format:** Markdown (`.md`)
- **Location:** `/tasks/`
- **Filename:** `tasks-[feature-name].md`

### Process

1.  **Context Check:** Before planning, read `package.json`, `README.md`, or `.cursorrules` to identify the tech stack (e.g., Next.js, Tailwind, Supabase, Python/Django).
2.  **Analyze Requirements:** Review the PRD or user request. Identify the "Happy Path," "Edge Cases," and "Data Changes."
3.  **Phase 1: High-Level Planning:**
    - Generate 5-7 parent tasks.
    - **Mandatory Task 0.0:** `Create feature branch`.
    - **Mandatory Final Task:** `Update Documentation` (README, Storybook, etc.).
    - Present these to the user and ask for confirmation ("Go" or "Edit").
4.  **Wait for Confirmation:** Pause.
5.  **Phase 2: Detailed Breakdown:** Once confirmed, break parent tasks into **atomic** sub-tasks.
    - **Atomicity Rule:** Each sub-task should involve changes to only 1-2 files max.
    - **Verification Rule:** Every coding sub-task **must** include a "Verification" step (how to check if it works).
6.  **Identify Relevant Files:** List new and existing files to be touched.
7.  **Self-Correction:** Before outputting, ask yourself: "Did I include tests? Did I handle the error states mentioned in the PRD?"
8.  **Generate Output:** Save the final file.

### Output Format

The generated task list _must_ follow this structure:

```markdown
## Relevant Files

- `src/components/MyComponent.tsx` - [Description]
- `src/components/MyComponent.test.tsx` - [Tests]

## Tasks

- [ ] 0.0 Create feature branch

  - [ ] 0.1 Create and checkout branch `feature/[feature-name]`

- [ ] 1.0 [Parent Task: Setup / Infrastructure]

  - [ ] 1.1 Install necessary dependencies (e.g., `npm install xyz`)
  - [ ] 1.2 Update environment variables if needed
    - **Verification:** Check `process.env` in console.

- [ ] 2.0 [Parent Task: Backend / Data (if applicable)]

  - [ ] 2.1 Create/Update Database Schema
    - **Verification:** Run migration and check DB client.
  - [ ] 2.2 Create API Endpoint `POST /api/resource`
    - **Verification:** Test with Postman or Curl.

- [ ] 3.0 [Parent Task: Frontend Implementation]

  - [ ] 3.1 Create basic UI Component (Skeleton)
    - **Verification:** Render in Storybook or temporary page.
  - [ ] 3.2 Implement Logic & State Management
  - [ ] 3.3 Handle Loading & Error States (as per PRD)
    - **Verification:** Simulate network throttling/offline mode.

- [ ] 4.0 [Parent Task: Testing]

  - [ ] 4.1 Write Unit Tests for helpers
  - [ ] 4.2 Write Integration Tests for the flow

- [ ] 5.0 Documentation & Cleanup
  - [ ] 5.1 Update README.md with new environment variables or setup steps
  - [ ] 5.2 Remove temporary debug logs
```
