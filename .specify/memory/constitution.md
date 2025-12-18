<!--
    SYNC IMPACT REPORT

    - Version: 1.0.0
    - Change: Formalized existing constitution.
    - Ratification Date: 2025-12-17
    - Last Amended: 2025-12-17
    - Templates Checked:
        - ✅ .specify/templates/plan-template.md
        - ✅ .specify/templates/spec-template.md
        - ✅ .specify/templates/tasks-template.md
-->

# Constitution

**Physical AI & Humanoid Robotics – AI-Native Book & RAG System**

## Preamble

This Constitution defines the governing principles, scope, standards, and execution rules for the *Physical AI & Humanoid Robotics Hackathon Project*. It exists to ensure technical rigor, educational excellence, AI-native design, and hackathon-grade execution across all deliverables. All contributors, agents, subagents, and automated systems operating within this project are bound by this Constitution.

This project is a unified, AI-driven textbook and interactive learning system focused on embodied intelligence and humanoid robotics, implemented using modern agentic AI systems and industry-standard robotics tooling.

---

## Article I: Project Scope and Objectives

1. The primary objective of this project is to design, author, deploy, and demonstrate an AI-native textbook on **Physical AI & Humanoid Robotics**, focused on embodied intelligence in simulated and real-world environments.

2. The project shall be delivered as a published book hosted on **GitHub Pages**, authored using **Docusaurus**, and generated through **Spec-Kit Plus** and AI Agents.

3. The textbook shall be augmented with an **embedded Retrieval-Augmented Generation (RAG) chatbot** that enables interactive, context-aware learning directly within the book interface.

4. The project shall demonstrate the convergence of AI systems, robotics middleware, simulation platforms, and language models, bridging digital cognition and physical action.

---

## Article II: Core Deliverables

The following deliverables are mandatory for project completion:

1. **AI / Spec-Driven Textbook**

   * The book must be authored using Docusaurus.
   * Content generation must be driven by Spec-Kit Plus specifications and AI agents.
   * The book must be publicly deployed on GitHub Pages.
   * All chapters must follow structured, retrieval-friendly formatting.

2. **Integrated RAG Chatbot**

   * The chatbot must be embedded directly into the published book.
   * It must answer questions about the book content using RAG.
   * It must support answering questions based solely on user-selected text.
   * The system must use:

     * OpenAI Agents or ChatKit SDKs
     * FastAPI backend
     * Neon Serverless Postgres
     * Qdrant Cloud Free Tier for vector storage

3. **Base Functionality Scoring**

   * Completion of the above core requirements qualifies the project for evaluation out of 100 points.

---

## Article III: Bonus Capability Framework

The project may earn additional bonus points through the following optional enhancements:

1. **Reusable Intelligence (up to 50 points)**

   * Implementation of Claude Code Subagents
   * Creation and use of Agent Skills
   * Reusable, composable intelligence embedded in the book workflow

2. **Authentication and User Profiling (up to 50 points)**

   * Signup and Signin implemented using Better Auth
   * During signup, users must be asked about:

     * Software background
     * Hardware background
   * User profiles must be persisted and used for personalization

3. **Personalized Chapter Content (up to 50 points)**

   * Logged-in users can personalize chapter content
   * Personalization must be triggered via a button at the start of each chapter
   * Content adaptation must reflect the user’s background and experience level

4. **Urdu Translation Support (up to 50 points)**

   * Logged-in users can translate chapter content into Urdu
   * Translation must be triggered via a button at the start of each chapter
   * Translated content must preserve technical accuracy

---

## Article IV: Course Structure and Academic Scope

The textbook shall cover the following curriculum:

1. **Theme**

   * Physical AI and Embodied Intelligence
   * Bridging digital cognition and physical robotic action

2. **Modules**

   * Module 1: The Robotic Nervous System (ROS 2)

     * Nodes, Topics, Services
     * Python agents with rclpy
     * URDF for humanoids

   * Module 2: The Digital Twin (Gazebo & Unity)

     * Physics simulation
     * Sensor simulation
     * Human-robot interaction

   * Module 3: The AI-Robot Brain (NVIDIA Isaac)

     * Isaac Sim
     * Synthetic data generation
     * VSLAM, Nav2, humanoid navigation

   * Module 4: Vision-Language-Action (VLA)

     * Voice-to-action pipelines
     * LLM-based cognitive planning
     * Autonomous humanoid capstone project

---

## Article V: Core Principles

All content, systems, and implementations must comply with the following principles:

1. Educational Excellence
   Content must be pedagogically sound, structured for comprehension, and suitable for learners ranging from beginners to professionals.

2. Technical Accuracy
   All technical material must be correct, validated, and aligned with current industry and research standards.

3. AI-Native Design
   AI must be a first-class citizen in content creation, navigation, personalization, and interaction.

4. Embodied Intelligence Focus
   Every concept must relate digital intelligence to physical behavior in robots.

5. Hands-On Learning
   Theory must always be paired with practice, simulation, or implementation.

6. Modular Design
   Modules must be independent yet composable into flexible curricula.

7. Accessibility and Inclusion
   Content must be inclusive, adaptable, and accessible without mandatory hardware.

8. Industry Relevance
   Emphasis on real-world tools, workflows, and applications.

9. Hackathon Excellence
   Code quality, documentation, and innovation must meet professional standards.

---

## Article VI: AI-Native Textbook Standards

1. Content must be created and edited with AI assistance.
2. Navigation and discovery must be intelligent and context-aware.
3. Examples and exercises may be AI-generated but must be validated.
4. LLM integration must enhance learning, not replace understanding.

---

## Article VII: OpenAI ChatKit and RAG Standards

1. Content must be structured for optimal retrieval.
2. Terminology must be consistent and unambiguous.
3. Metadata must be included to support vector search.
4. Chunks must be semantically coherent and appropriately sized.

---

## Article VIII: Vector Store Preparation Standards

1. Content must be stored in plain text or PDF formats.
2. Files must use consistent naming and metadata conventions.
3. Chunks must balance completeness and retrieval precision.
4. Each chunk must represent a single conceptual unit.

---

## Article IX: Personalization Standards

1. Content difficulty must adapt to user background.
2. Examples and exercises must reflect user experience level.
3. Learning paths must be dynamically adjustable.
4. Personalization must be explicit, user-controlled, and reversible.

---

## Article X: Demonstration and Evaluation Readiness

1. All features must be demo-ready.
2. Interfaces must be visually clear and responsive.
3. Core features must be explainable within 90 seconds.
4. Performance must be stable under demo conditions.

---

## Article XI: Development Workflow and Governance

1. All content follows the workflow:
   Writing → Peer Review → Expert Validation → Student Testing → Revision

2. Version control must be used for all contributions.

3. Attribution and academic integrity are mandatory.

4. Robotics implementations must be tested in simulation and, where possible, on real hardware.

5. AI features must be evaluated for correctness and usefulness.

---

## Article XII: Governance and Versioning

- **Constitution Version**: 1.0.0
- **Ratification Date**: 2025-12-17
- **Last Amended Date**: 2025-12-17

---

## Ratification

This Constitution is ratified upon project initialization and governs all technical, educational, and organizational decisions for the duration of the Hackathon. Any deviation must be explicitly documented and justified in writing.

All contributors, agents, and automated systems are required to comply with this Constitution in full.

---