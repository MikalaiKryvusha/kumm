# KAIF improvement request: make the general mechanism the deliverable and individual outcomes its acceptance tests

kaif-fp: plan-task + TESTING_FRAMEWORK + fable-judge :: example-passes-without-valid-general-mechanism :: v2.11
**Delivered upstream:** https://github.com/MikalaiKryvusha/KAIF/issues/240
**Autocapture:** KAIF 2.11 · KUMM · programming · Russian · English skills and Russian contour · origin · Codex on Windows · 15 December 2026
**Dedup attestation:** Local `rg -li 'premature|3.attempt|three.attempt|three fail|earliest|first observable|counterexample|research.*before' bugs/KAIF` found 35 and 40, different mechanisms. Open origin issues searched via GitHub search_issues for `"3 attempts"`, `"research" "attempts"`, `"earliest" "evidence"`, `"first observable"`, `"temporal" "test"`, `"трёх попыток"` and `"контрпример"`. #202 covers diagnostic interference, #160 recording knowledge. Related #201 requires an executable remedy. No match on both surface and failure.

Additional dedup checks on the mechanism itself: local `rg -li 'mechanism.*(optimal|outcome)|generalization|механизм.*конечн' bugs/KAIF` found no match. Open issue searches for `"mechanism" "outcomes"`, `"mechanism" "optimal"`, `"generalization" "invariant"` and `"механизм" "конечное состояние"` returned only #226 on consolidation.

## Principle

**When building a system, the mechanism itself is the requested end result.** The states it produces are examples and evidence. A correct example without a general mechanism for the requested domain is a failed task.

Start with the user's rules. Define the range of valid inputs, what may vary, what must always hold, who owns each decision and when it must be final. Record the expected result for specified inputs before running the implementation. For a generator, the source of randomness is an input too. Fix the draws for reproducible examples and check the distribution separately.

Prefer a proven mechanism. Twenty minutes of focused research can prevent twenty hours of patching the wrong code, engine or SDK. This is a priority, not a timer. Research precedents, primary sources and version differences before choosing the design. Compare viable designs against the same required behavior, failure cases and cost constraints. Prefer the simplest correct option that meets the measured budget. Generality is bounded by the user's actual problem. A one-off request does not justify building a framework.

A mechanism earns acceptance when the same rules predict the required results across that domain and remain reliable when interrupted. Verify the first state that must be valid, another input chosen independently of the demonstration, boundaries, invalid inputs, retries, recovery and the relevant resource cost. A counterexample rejects the design immediately. Preserve the failed premise and evidence across sessions. At three unsuccessful cycles at the latest, stop fixes and investigate the underlying system in depth.

## Gap

The canon already says “I find the proven path before inventing my own.” The bug framework also says “If after **three iterations** of "targeted fix → build → test" the bug is NOT fixed — STOP”. I failed to apply both. A passing final snapshot allowed the work to advance even though the same trace disproved the required order. Related experiments were treated as separate wins and the underlying failed assumption survived handovers. Another reminder alone would not have stopped this.

## Field evidence

A factory had to receive complete construction inputs before creating a game object. In a controlled run five objects were already in the game before receiving their individual properties. Two excerpts from the same observation, shortened to omit unrelated data:

- First observation of one object, literal status `absent` for the individual record, with live default values already present.
- Ten seconds later, same object, individual record present, final values correct.

The first entry had an existing reference and default values. The second showed a successful assignment. Later save and reload comparisons passed, as did a review of those narrow claims. A test compared only rows containing a completed record. It silently excluded the very row capable of refuting the design. The experimental rollout was withdrawn.

A second example is enforcing a maximum of four equipped items. The fifth item activated an effect for one frame before being removed. The final count was four. A data import that publishes an invalid row and then repairs it has the same failure mode.

## Proposed change (smallest that closes the gap)

Put this principle in PHILOSOPHY and carry it through plan-task, plan-epic, TESTING_FRAMEWORK, fable-method, fable-judge and resume. Make the mechanism verdict the completion decision. A passing example alone must never set that verdict. Use the existing plan, test evidence and independent review.

- **Before code**, state the supported inputs and variations, the rule producing the results, who owns each decision and when, invariants, failure behavior, and the relevant cost limit. A test example illustrates the rule. Cite a proven implementation or document the limits of the search and what must be verified experimentally.
- **Before expansion**, the reviewer picks a different valid input, an edge and a failure outside the author's demonstration. Identify the real entry point, follow the decision to its first consumer, and demonstrate that a change in data produces the corresponding result without changing the algorithm. Check a relation between cases where useful. A small exhaustive space can be checked in full. Use independent expectations. Neither reproducing the implementation in the test nor counting green examples demonstrates generality.
- **Assess efficiency in context.** Compare feasible approaches against the same required behavior and workload. Name what grows with input size and what can be done once. Measure the limiting resource on the actual path. Prefer the least complex correct solution meeting the budget. No claim of global optimality without evidence.
- **At acceptance**, keep separate fields for example, mechanism and cost. An observed example remains valid evidence for that example. The completion gate rejects a missing, contradicted or unverified required mechanism even when the example succeeds. A mechanism that fails the requested result also fails. Report the first counterexample and retain it across handover.

**Predictability and resilience are part of the mechanism verdict.** State the outcome expected from specified inputs before the run. For randomized systems include the random choices or seed and their version among the inputs. Verify the allowed distribution separately. Simulate interruption before, during and after a side effect. A repeated request must converge to the declared outcome, retain previous decisions where required, avoid duplicate effects, and leave the last valid state recoverable. A new independent request must still be free to differ. Check the real persistence boundary when recovery across restarts is required.

For lifecycle-sensitive mechanisms, the following is one concrete way to exercise this check:

1. For a requirement involving order, identity, atomicity or an irreversible first effect, add a short block to the existing task. Name the invariant, earliest forbidden observation, exact observation point and what would disprove the proposed approach. Record one precedent with version, source location and the assumption it actually establishes. A previous-version example is a lead until the target is checked.
2. Before implementation expands beyond one vertical case, require the independent reviewer to attack that assumption. Let the reviewer see the whole ordered trace, including absent, rejected, pre-init and intermediate records. A successful end-state check may prove a narrower claim. It cannot certify the invariant. A missing observation point is UNKNOWN. A counterexample rejects this approach immediately.
3. Give the harness an explicit way to record a completed failed cycle against the same task and invariant, with a run ID, tested hypothesis and evidence. Persist this in project state, keyed by the invariant rather than by chat, filename, worker or implementation name. Deduplicate reruns of one report. Do not count ordinary shell errors or infer a failed hypothesis from an arbitrary exit code.
4. Have resume, the planning check, the existing run gate and the completion check consume this state. On a disproven premise or three unsuccessful cycles switch to research. Permit investigation, instrumentation and preservation of evidence. Refuse the next blind implementation cycle, scope expansion and acceptance until new source evidence explains the failure and a different falsifiable hypothesis is recorded. Keep the prior trace and history. No requirement to spend a fixed amount of time browsing.

## Expected effect and its check

Run the following as a deployment regression through the real task, review and resume path.

- A hard-coded sample result and a correct general implementation pass the original example. The former must fail the mechanism verdict on a different valid input. A type table or data-driven lookup legitimately covering a finite domain must remain admissible.
- With a controlled random stream, interrupt immediately after roll one, change the live inputs and retry the original request. The original decision is preserved. Lose the acknowledgement after publishing and retry. Exactly one object exists. Test the same class on a payment or import with a lost reply. Independent requests with the same input are distinct.
- Two implementations produce the same correct values. One scans the entire domain every frame, the other only processes changes. With an explicit workload and frame budget, reject an observed overrun and leave unmeasured cost unverified. Do not mandate a particular algorithm when both satisfy the task.
- Given `ready → construct → publish`, a complete trace passes. Move construct before ready while preserving the exact final values. The validator must reject the change. Remove ready and expect UNKNOWN. Duplicate a publication and undo it before the last snapshot. The final snapshot still cannot pass.
- A broken premise on the first attempt stops expansion immediately. For inconclusive failures record two distinct failed runs, then change session and reviewer. The next distinct failure enters research. Attempt four is refused. Replaying a report, renaming a file or adding a URL without explaining the failed premise does not advance the task.
- Exercise an ordinary end-state-only task as a control. No lifecycle ceremony or arbitrary counter should appear there.

## Local remediation

The affected installation was restored. The local task now states the pre-construction contract, retains the failing ordered trace, and separates the offline constructor check from gameplay acceptance. A source comparison found separate creation paths for placed and list-generated objects. KUMM now records the principle and self-check in its local PHILOSOPHY, with a matching rule for independent reviews. The cross-session enforcement proposed here is still pending. No claim that a written rule alone prevents recurrence.
