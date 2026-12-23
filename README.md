# AI Project Kit

**[Open the offline prompt builder](OPEN-ME.html)** or copy [the full kickoff prompt](START-HERE.md). The kickoff works on its own. Everything in this folder is intended for sharing.

## Where the rules live

[AGENTS.md](project/AGENTS.md) is the entry point. It preserves the original decision instruction. [RULES.md](project/RULES.md) holds the standing project policies and their change history. [Workflows](project/docs/workflows.md) explain the procedures. [CONTINUE.md](project/CONTINUE.md) is the current handoff, including limited grants. Use the [rules prompt](prompts/05-rules.md) to reconcile or amend them. An agent must actually load those files for the instructions to take effect. The optional checker validates tracking records only.

## Start a project

1. **Describe the result.** Who needs to do what? What would convince them it works? Add existing evidence, limits and decisions you keep. The [workshop example](example/README.md) takes about two minutes to follow.
2. **Choose a workspace.** For a new project, copy the contents of `project/` into a fresh folder. Open that folder with your AI and paste the kickoff. For an existing project, preserve its instructions and ask the coordinator to compare the files and integrate only compatible sections. For chat alone, paste the kickoff and save the returned Markdown between sessions.
3. **Check the first response.** Look for your original brief, assumptions, a measurable G1, one challenge C1 with a pass condition A1, the deliverable P1, and the first action. Ask what reviewers and tools are actually available. Use [the shorter prompts](prompts/01-sessions.md) to continue.
4. **Verify the work.** Try the same steps the intended user will take. Ask to see the failing example, the corrected result and the original review reports. Keep missing evidence open. A project can start before all reviews are available.
5. **Resume cleanly.** Keep the latest result and next action in the project. On resuming, have the assistant read AGENTS.md and RULES.md, then compare the handoff with the actual work and confirm outstanding permissions. If evidence or access is missing, keep the affected step open.

## Which review do I need?

| Situation | Workflow | What comes out |
| --- | --- | --- |
| A recommendation or design choice | [Prover and disprover, then an independent judge](prompts/02-decisions.md) | Both cases, verdict, recommendation, what would change it and what you decide |
| A change to a deliverable | [Three full reviews, then a separate fourth verifier](prompts/03-changes.md) | Reproduced findings, corrections, retests and remaining limits |
| Risky work or release | Both workflows with different judges, then an exact-version ruling | Readiness, with permission still controlled by the owner |
| A status question | Check current evidence directly | A dated observation and any gap |

**People and rounds are separate.** A round has three reviewers and a verifier. This kit uses up to three rounds by default, stopping earlier when the required proof holds and no high or medium issue remains. Only the owner can extend to round four or five. These limits come from a separate engineering workbook. The original project guide specifies the reviewers and corrective loop without a numeric cap.

If the tool lacks independent agents, use genuinely separate sessions or people. Give each only the shared packet and its own instructions. Collect the original reports before starting the judge. If independence cannot be established, record **review owed**. No prompt can create unavailable tools, guarantee correctness or authorize an external action.

## Where each file belongs

```text
AI-Project-Kit/
  OPEN-ME.html                 Offline builder with 22 copyable prompts
  START-HERE.md                Single self-contained kickoff
  originals/                   Exact global AGENTS.md and labeled excerpts
  prompts/                     Sessions, decisions, changes, continuity and rules
  templates/                   Decision, round, checkpoint, procedure and learning log
  example/                     Sample input, roadmap, report and open check
  project/                     Copy the contents into your project
    AGENTS.md                  Entry instructions and decision agreement
    RULES.md                   Project policies, authority and changes
    README.md                  Short orientation and first run
    GOALS.md                   Original intent and measures
    PROGRESS.md                Dated evidence, newest first
    CONTINUE.md                Current handoff and active work
    docs/
      ROADMAP.md               Challenges and acceptance checks
      PRODUCTS.md              Deliverables and maintenance
      PROJECT.md               Setup and reproduction
      workflows.md             Review order, stop rules and recovery
      checkpoint.md            Optional checker instructions
      lessons/README.md        Learning milestones
    records/README.md          Layout for original reports and proof
    checkpoint.py              Optional structural check
    tests/test_checkpoint.py   Tests for that check
```

Copy [templates](templates/) into a record folder as needed. The project folder can stand alone. A plain-text editor is enough. The optional checker uses Python 3.9 or later. Run `python3 checkpoint.py` from the new project folder, or `python checkpoint.py` if that is your Python 3 command. Expect EMPTY before planning. PASS checks the record structure only. See [the format and Git comparison](project/docs/checkpoint.md).

## What is original?

[Originals and excerpts](originals/README.md) preserve source wording, including typos. The [project agreement](project/AGENTS.md), [standing rules](project/RULES.md), [workflow](project/docs/workflows.md), prompts, examples, templates and optional checker are neutral adaptations or new tools. Use the plural filename `AGENTS.md`. If an assistant does not automatically load instructions, ask it to read that file explicitly or paste it into the session. The historical excerpts are reference material. They do not grant permissions.

For a new project, the project folder is the working copy. Keep this starter kit clean so it stays shareable. Review your own evidence for confidential material before sharing a populated project.
