# Triage of the independent evaluation (SparseVSR)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | SynthVSR (arXiv 2303.17200, Mar 2023, [concurrent]) Table 2: Conformer-LARGE, 3,068 h + 3,652 h synthetic, no LM, 18.2%; 16.9% with LM. Overlapping authors (Ma, Chen, Petridis, Pantic). | Verdict sentence 1 reworded to "beat the best prior"; SynthVSR added to the references, the claims section, standing.basis and short. at_publication stays "new best", defined against prior work. |
| 2 | accepted | Secs. 2.2.3 and 3.3 give 10 rounds of 10% and 50 epochs each; Table 1 at 10%: one-shot LTH 39.11 vs LRR 37.40 vs dense 39.30; Sec. 4.3: dense 8-bit QAT for 75 extra epochs, 20.3%. | Extra-epoch count (own arithmetic), the Table 1 LTH/LRR contrast and the QAT dense control added to the claims section; question 1 replaced. |
| 3 | accepted | Pruning a sentence-level lip reader is a design difference, and the deciding prior (Zhou et al. 2022) was read. | The M06 verdict sentence is now "ahead by design", citing the Appendix count. |
| 4 | accepted | BASE-S was tested only on LRS3 (Table 1) and BASE-L only on 3,068 h (Table 2). | Verdict and M06 sections now say "two configurations". |
| 5 | accepted | Table 2: 10% sparse gives 19.5%; MSRS Table 1 uses random initialisation on the same 3,068 h. | M06 state-of-the-art line, table cell and slots.json sota rewritten. |
| 6 | rejected | arXiv 2301.01456 v1 is 4 Jan 2023. The review and its population date every study by month (window: prior before 2023-01), and at month granularity 2023-01 falls inside ±6 months of 2023-07. Changing only this one label would break the shared rule. No count or verdict depends on it, because it is a from-scratch design. | Label kept as [concurrent]. |

Counts: 5 accepted, 0 accepted in part, 1 rejected.
