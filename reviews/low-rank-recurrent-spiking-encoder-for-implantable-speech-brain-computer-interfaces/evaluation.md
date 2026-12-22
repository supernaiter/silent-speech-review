| Claim | Where checked | Assessment | Note |
|---|---|---|---|
| Three-bit PER: 18.78% versus 19.35% | [1], III-C | Correct | Quoted directly. |
| Full-precision PER: 17.70% versus 15.24% | [1], Table I | Insufficient evidence | Values appear, but the supplied excerpt lacks column headers. |
| External implant ranking remains unresolved | [1], II-D.2, III-D | Correct | Supported for energy–accuracy comparison; this does not establish accuracy standing. |
| Prioritize recurrent precision | [1], II-C, III-C | Insufficient evidence | Reasonable inference; the excerpts identify post-projection layers without isolating recurrent operations. |
| Combining three-bit accuracy with reported energy creates an unsupported operating point | [1], III-D | Correct | Authors explicitly separate these evaluations. |
| Eight-bit states; full-precision day-specific layer | [1], II-D.3 | Insufficient evidence | States supported; biases and normalization do not establish the day-specific layer’s precision. |
| Validation guided rank and recurrence selection | [1], III-D | Correct | Explicitly reported. |
| New-session ordering remains unresolved | [1], III-D; review inference | Correct | Seed consistency does not establish session generalization. |
| Visual/audiovisual systems represent the usual M06 approach | Appendix; [2], abstract | Insufficient evidence | Three adjacent-task studies do not establish typical intracortical decoding practice. |
| Memory/operation reporting represents usual M13 practice | Appendix | Insufficient evidence | The accepted 22/64 tally describes reporting, not a typical device or cost methodology. |
| BrainWhisperer uses low-rank day-specific corrections | [3], A.1 | Correct | Directly supported. |
| Delayed encoder reports PER 0.1235 | [4], III, Table II | Correct | Equivalent to 12.35%; superiority today is not established. |
| Rotating within-session folds prevent direct ranking | [4], II.C; [1], II-A | Insufficient evidence | Session-stratified five-fold evaluation alone does not specify within-session rotation. |
| Both compact models share rank 128 | [1], II-C | Insufficient evidence | Insufficient quote to verify both architectures completely. |
| Post-projection penalties: 3.8/4.1 and 0.8/1.1 points | [1], III-C | Correct | Directly quoted; totals agree with rounded endpoint differences. |
| All three seeds favor spikes | [1], III-C | Correct | Explicitly supported. |
| WER 11.23% versus 12.31% after rescoring | [1], III-C, II-D.2 | Insufficient evidence | Values and trigram decoding supported; additional rescoring is not established. |
| Liu excludes memory-access energy | [2], V-G | Insufficient evidence | Acknowledging memory consumption does not establish its exclusion. |
| Card establishes M13 state of the art | [5], Results | Insufficient evidence | Online decoding does not establish best device energy; no relevant metric/value supplied. |
| Large/compact encoder energy and WER comparisons | [1], Table I, II-D.2 | Insufficient evidence | Numerical sequences and frame duration appear; column headers are missing. |
| Publication/current standing; all-standard verdict | Verdict; component table | Insufficient evidence | An internal reversal does not identify the best earlier comparable result or today’s standing. |

Required fixes, ordered by impact:

1. Establish publication and current standing separately. If best-at-publication performance is established, assign at least one justified `ahead`; presently that premise is unproven.
2. Replace unsupported usual-approach and state-of-the-art labels with task-relevant evidence, including year, metric and value.
3. Supply missing headers and fuller excerpts for precision, rescoring, folds, architecture and memory exclusion.
4. Explicitly distinguish robustness from absolute performance: the spiking model starts worse. The review otherwise handles baseline strength and incompatible energy conditions.
5. Attribute validation selection and energy limitations as authors’ disclosures. No missed-citation accusation or first/only claim appears. Bibliography and concurrent timing remain unverified.

Procedure: **7/10**  
Final text: **6/10**
