# From the brief to a verified result

The coordinator owns the integrated answer, working records and handoff. The owner retains decisions and authority. [Entry instructions](../AGENTS.md) · [Standing rules](../RULES.md) · [Evidence layout](../records/README.md)

## 1. Establish what matters

State the problem in the user's words. Capture one end goal, its measure and the smallest useful challenge. Ask what would count as failure. A goal describes an outcome. A challenge has a finish line. A product is what someone can actually use. A milestone is something learned or demonstrated along the way. Count each separately.

Read RULES.md before acting. These procedures illustrate how to apply it. For amendments, check R9, record the authority and reconcile the current instructions before continuing. Start with the newest progress entry, current handoff and live state. In a Git project record `git status --short --branch` and `git rev-parse HEAD` from the working folder. Outside Git, save a dated snapshot and file fingerprints. Check who is still writing before resuming. If the folder is empty, label the first baseline as absent. Never invent a starting measurement.

| Work requested | Who does what |
| --- | --- |
| Factual status | A worker traces the source and its age. The coordinator checks the answer against it. |
| Recommendation | Independent evidence review below, including the best competing option. |
| Build or edit | One writer per output. Independent pieces can run together. Integrate before freezing the result. |
| Interrupted work | One worker checks the saved state, another reproduces the failure in a safe copy. Resume from the last demonstrated result. |

Keep raw logs in evidence files. Send back short reports with version, finding, pointer, limits and next action. Assign private or sensitive inputs only to authorized readers.

## 2. Decide whether the direction holds

For goals, roadmap, product, process, tools or other substantive choices, write a single neutral packet. Include the proposed action, strongest alternative including doing nothing, owner constraints, current version, original sources, a measurable expectation and a test that could reverse the choice. Date external sources and test a consequential assumption on a representative input.

```text
                          ┌─ Prover ──────┐
Same question + evidence ─┤               ├─ Fresh judge ─ Coordinator ─ Owner
                          └─ Disprover ───┘
```

Neither reviewer sees the other report. The judge checks both originals, traces the primary sources and reruns the key comparison. Support the proposal, reject it, revise it with conditions or defer it until a named measurement. Present both sides, your position, recommendation, personal choice in the owner's place, owner decisions, facts, inference and gaps. A materially revised proposal needs its own assessment.

## 3. Establish the result

Define checks before building. Capture baseline and candidate with the same inputs, units, method and environment. Use the original acceptance criteria or an approved version. Review changes to the criteria separately. Exercise the real entry point, a failure, the extreme case and a behavior that must remain intact. Save the exact failure step. Reproduce a defect before fixing it. Verify the test fails when the fix is removed in an isolated copy.

For an interface, check actual rendered views, keyboard access, relevant sizes and languages, intermediate state, completion and reload. A replay proves only what it exercises. A claim about a deployed service needs evidence from that service. For a document, open the delivered format, trace facts to sources, recalculate examples and follow the instructions. For data, compare totals, individual records, units, provenance, boundary values and repeat runs.

For software, run applicable build, lint, type and test checks from the accepted base rules. Fix flaky checks and record the cause. Never retry until green, silently skip or delete a check. Use invariant tests for properties that must always hold. In a migration run identical examples against both versions and maintain a small approved list of differences. For AI outputs, predeclare the evaluation set, baseline, repeated-trial rule and unacceptable regressions. Separate model variability from tool failures. Keep the actual failure records.

## 4. Review a frozen change

Pin the version, base, inputs, dependency identities, actual artifact and intended target. If work is uncommitted, include the complete diff and new files or fingerprint the whole snapshot. A commit alone cannot identify uncommitted work. Use **three fresh independent reviewers** on the same candidate. Every reviewer covers source and consumers, delivered experience, underlying behavior and goal. Give each one extra focus.

| Reviewer | Additional independent probe |
| --- | --- |
| 1 | Trace an assumption across an interface, file or source boundary. |
| 2 | Force a boundary, failure, recovery or incompatible earlier input. |
| 3 | Attempt the task as a first-time user under different realistic conditions. |

After all three report, a **fourth verifier** receives the originals, working evidence and same version. Check every issue independently, including issues on which everyone agrees. Check the actual acceptance proof even if nobody reports a defect. Preserve an unresolved contradiction. Each disposition needs a reason.

| Disposition | Next action |
| --- | --- |
| Confirmed | Builder corrects the cause and adds a regression check. Record the failing and passing versions. |
| Contradicted | Cite the experiment that contradicts the claim. Retain the original report. |
| Open | Record the missing fact, next experiment and owner. For an unreproduced medium or high issue send a fresh targeted refuter. Lack of reproduction alone does not settle the claim. |

The workbook also used “rejected” for contradicted and “unverified” for open. Rate severity by user impact. High means harm, a wrong core result or a blocked essential task. Medium means a material failure on a supported path. Low means a limited issue outside acceptance with a workable alternative. These descriptions are starter conventions. Never relabel an unmet requirement as debt to close the work.

### When to stop

The workbook default adopted here allows **up to three rounds**. Count the first three reviewers plus verifier as round one. A fresh review after corrections is the next round. Preserve the count across restarts. End early once required checks and reviews hold, there is no unresolved high or medium issue and any low follow-up is explicitly accepted with an owner and trigger. Required missing evidence or an adverse ruling keeps the item open. If unresolved after round three, give the owner the remaining impact, evidence and cost of another attempt. Only they can authorize round four or five. Do not auto-extend.

Architecture, security, data, releases and AI-answer changes require both flows, separate judges and a final ruling on the exact candidate and intended merge or delivery result. A judge can withhold readiness despite passing tests. Review any changed version, base, dependency or output again where affected. Stop if the final identity or permission cannot be established.

### If the tool has no subagents

Use separate fresh conversations with history and shared memory isolated, or independent human reviewers. Give each the same sanitized packet and only its own role. Keep the builder out of those reviews. Collect original reports, then open a new conversation for the judge. Record the actual method and any permissions it needs. With only one context, prepare the packets, record **review owed** and report what was checked directly. Never simulate independence or approve affected work.

## 5. Close and resume

Compare intended improvement, preserved behavior, failures and rework. Label each material measure improved, maintained, regressed or unmeasured. Preserve the cause only when the mechanism has been checked. Otherwise label it a hypothesis. Record nonblocking debt separately and give it a trigger. Close only the agreed scope.

Use [the checkpoint format](checkpoint.md) in PROGRESS.md. Update the roadmap, products, short README and lessons when their status changes. Explain every scope change with ID, action, reason and authority. Compare against the saved starting revision. Keep [CONTINUE.md](../CONTINUE.md) current after every decision, finding, review, run or permission change. Verify actual workers, outputs, private inputs, incomplete edits and cleanup before handing over. Only the authorized writer updates any external tracker. Queue dated changes if access is missing.

For Git projects a reusable convention is one working branch per challenge, small reviewed checkpoints into an integration branch and deliberate releases from a stable branch. Use the project's actual policy. Check the intended merge, get the required authority, then verify the resulting revision, tree, pipeline and delivered artifact. Do not carry merge or deployment permission from an example.

For repeated work, document and test one repeatable procedure before any schedule. Keep earlier outputs intact on failure. Track misses and false alarms. After the same miss twice, try to disprove the pattern, then propose a check and observe it before making it blocking. Retire conflicting instructions in the same edit.

Measure AI effort over comparable accepted outputs. Record elapsed time, team coverage, coordinator and worker tokens, cache, context compactions if available, failed attempts and rework. Compare matched trials under the same quality criteria and report exceptions. Missing counters stay unknown. Billable cost requires billing evidence. A shorter conversation alone does not establish savings.
