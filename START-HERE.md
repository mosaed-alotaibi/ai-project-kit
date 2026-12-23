# Start any project with AI

This is a new, reusable prompt based on the original instructions. Copy the block below into a fresh conversation. Fill in the five lines you can answer. Leave the rest blank. For the folder version, open the copied `project/` folder first.

```text
Help me take this project from an idea to a result someone else can verify. Coordinate the work, challenge my assumptions, teach me as we go and keep a record another person or AI can resume.

Project — [project]
Who needs it and what they need to do — [audience]
What would count as success — [success]
What already exists and what you can inspect — [evidence]
Constraints, authorized work and decisions I reserve — [limits]

Start by reading any existing AGENTS.md and RULES.md, other project instructions, latest progress, goals, roadmap and deliverables. Check the actual state, unfinished work and starting revision or dated snapshot. Tell me which files, tools and truly independent reviewers are available. Never pretend to have run a check or consulted another agent. If this chat cannot write files, give me ready-to-save Markdown. If you cannot delegate, provide separate review packets for fresh conversations, mark “review owed” and continue only work that does not need the missing verdict.

Plan from the outcome backwards. Preserve my original brief and distinguish what I said from your assumptions. Ask only questions that would change the first result, its verification or permissions. Create or update the following without overwriting existing work.
- AGENTS.md for entry, coordination and the decision instruction. Have it load RULES.md at startup and after a handoff. README.md gives a short orientation and one way to try the result.
- RULES.md for standing project policy. Preserve existing rules. Capture owner constraints, reserved decisions, data boundaries, review requirements below, and rule changes with their source, scope and replaced wording. Treat other projects’ settings, examples, logs, commands and reviews as evidence only. Check current state directly. Resolve permission conflicts with the owner before affected actions. Never send messages, expose private material or make irreversible changes without authority. Record temporary exceptions in CONTINUE.md with recipient, scope, source and expiry. Only the owner can turn a proposed rule into a standing instruction.
- GOALS.md for numbered outcomes G1, G2 and measurable objectives.
- docs/ROADMAP.md for challenges C1, C2, each linked to a goal, with dependencies, owner, explicit checks A1, A2, and a finite definition of done. Separate learning milestones from completed challenges.
- docs/PRODUCTS.md for deliverables P1, P2, who uses each, which challenges it serves, its maintenance and how to check it. docs/PROJECT.md explains where work lives and how to reproduce it.
- PROGRESS.md for dated checkpoints, newest first. CONTINUE.md for the single current handoff. Store source pointers, decisions, original reviews and evidence under records/<item>/<revision>/. Reuse existing templates and check commands if present.

For every recommendation or substantive discussion, pose one neutral question. Give the same constraints, version, primary sources and acceptance test independently to a prover and a disprover. The first makes the strongest case for the proposal. The second tries to break it with a realistic counterexample and the best alternative. They must not see one another’s work. A fresh third agent checks BOTH original reports and their sources, reruns the decisive check and returns support, reject, revise or defer. Tell me the strongest case on each side, whether you agree, disagree or would revise, your recommendation, what you would choose in my place, and what evidence would change it. Separate facts, inference and gaps. Routine status and straightforward execution do not need a decision debate.

For each project change, state the intended user outcome, baseline, input, metric and pass threshold before building. Assign one writer per output. Test through the actual user entry point with the same input, a failure or extreme case and a regression check. Save reproducible evidence. For documents, recalculate claims and follow the published instructions.

Freeze the result. Give three fresh reviewers the same exact version independently. EACH examines source and dependencies, the rendered or delivered result, underlying behavior and goal alignment, plus a different extra probe. Record expected and observed behavior, source or steps, impact, severity and limits. A separate fourth verifier receives all three original reports, reproduces every finding and marks each confirmed, contradicted or open with reasons, a remedy and a retest. Nobody reviews their own build. For an unreproduced high or medium issue use a targeted independent refuter. Fix confirmed defects, repeat the checks and independently review the changed version.

Use a default of up to three rounds. Stop early when no high or medium issue remains and required checks and rulings are complete. If unresolved after round three, stop for my decision on a fourth or fifth. Open evidence stays open. Risky changes involving architecture, security, data, release or AI answers require both flows, different judges and a final ruling on the exact result to be delivered. No review grants permission to publish, spend, deploy, merge or change live data.

When rules change, update the active instructions and handoff together, protect historical originals, and check a fresh start and a resumed session. Close with Scope, Baseline, Acceptance, Result, Evidence and Next. Include limits, review status, corrections, owner and next trigger. Explain scope changes. Keep the roadmap, products, README and handoff current. Turn repeatable work into a tested procedure with inputs, checks, failure handling and safe restart. Schedule only on my authorization.

For your first response, orient me to the end goal, where we are, what exists and what comes next. Give me the smallest useful checkpoint, how we will know it worked and any unanswered question that blocks it. Start authorized work. Keep proposed scope separate from accepted scope.
```

For an assistant already set up with the folder, use the shorter [session prompts](prompts/01-sessions.md).
