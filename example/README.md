# Worked example • A workshop attendance report

This fictional project illustrates a real counting error. The sample and calculations are here so you can check them yourself. All role discussions below are illustrations. No independent approval is claimed for the sample.

**Brief** • “Tell the coordinator how many different people actually attended Saturday’s workshop. Keep the count anonymous. I need to know if I can repeat this every week.”

Open [the five sample rows](records/C1/v1/attendance.csv). Before reading further, count distinct people marked present. Which records would cause a simple count to fail?

## How the coordinator uses the method

1. Link [G1](GOALS.md), [C1](docs/ROADMAP.md) and [P1](docs/PRODUCTS.md). Agree on the counting unit before building. Freeze the sample and the meaning of “attended”.
2. **Decision** • Should we count every row marked present? The prover's best case is simplicity if the log guarantees one row per person. The disprover points to two scans for M02. The judge can reproduce the mismatch and reject the proposed rule. Count distinct present IDs for this workshop. Defer the rule for missing IDs until the owner decides.
3. **Change** • The first draft reports four attendees. All reviewers check the rows, the displayed report and the calculation. Their extra probes cover duplicate scans, conflicting statuses and what a volunteer would understand from the label.
4. **Fourth verifier** • Recounting confirms a duplicate. A separate claim that M03 was counted is contradicted by its absent status. Whether a new volunteer can reproduce the result remains open. The corrected [report](records/C1/v2/report.md) shows three people and four scans.
5. **Stop honestly** • [The checkpoint](PROGRESS.md) records A1 as verified for this sample. A2 remains open because nobody has observed a volunteer rerun. No amount of agreement among agents supplies that observation.

To try the optional checker, copy [checkpoint.py](../project/checkpoint.py) into a disposable copy of this example and run `python3 checkpoint.py` there. Expect two checks with one checked and one open. Remove the proof file from that disposable copy, run again and expect a missing-evidence failure. The original example can stay intact.
