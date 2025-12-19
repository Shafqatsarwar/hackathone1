# Tasks: Setup Docusaurus Website

**Input**: Design documents from `specs/001-setup-docusaurus-site/`
**Prerequisites**: plan.md, spec.md

## Format: `[ID] [P?] [Story] Description`

---

## Phase 1: Setup

**Purpose**: Create the Docusaurus project directory using the official generator.

- [x] T001 At the repository root, run the command `npx create-docusaurus@latest physical-ai-book classic`. This will create a new folder named `physical-ai-book` with the project files.
- [ ] T002 Rename the newly created `physical-ai-book` directory to `docusaurus` to match the project structure defined in `plan.md`.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Install the project's dependencies.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [ ] T003 Navigate into the `docusaurus/` directory.
- [ ] T004 Run `npm install` to install all the necessary dependencies listed in `package.json`.

---

## Phase 3: User Story 1 - Verify Local Build (Priority: P1) 🎯 MVP

**Goal**: Ensure the default Docusaurus site can be successfully built and run on a local machine, confirming the setup is valid.

**Independent Test**: A developer can run a single command to start the development server and view the default landing page in a web browser.

### Implementation for User Story 1

- [ ] T005 [US1] From within the `docusaurus/` directory, run `npm start` to launch the local development server.
- [ ] T006 [US1] Open a web browser and navigate to `http://localhost:3000`. Verify that the default Docusaurus welcome page loads successfully and without any console errors.

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Final configuration and documentation updates.

- [ ] T007 [P] Update the `title` property in the `docusaurus/docusaurus.config.js` file to "Physical AI & Humanoid Robotics".
- [ ] T008 [P] Create a `README.md` file inside the `docusaurus/` directory and copy the contents of `specs/001-setup-docusaurus-site/quickstart.md` into it for easy access.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Must be completed first.
- **Foundational (Phase 2)**: Depends on Setup completion.
- **User Story 1 (Phase 3)**: Depends on Foundational phase completion.
- **Polish (Phase N)**: Can be done after Phase 3 is complete.

### Implementation Strategy

Execute the phases sequentially (1 → 2 → 3 → N). The MVP, a runnable default website, is achieved upon the successful completion and verification of Phase 3.
