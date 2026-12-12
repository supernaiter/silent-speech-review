# Triage: neuromorphic-lip-reading-with-signed-spiking-gated-recurrent-units

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Jia et al. apply motif masks "into the recurrent connection at the hidden layer" (Methods); the target describes the group's own SpikGRU 2022 as a gated spiking recurrent unit with unsigned output (Sec. 2.1, Eq. 5-8). | M06 usual approach rewritten ("unsigned spikes with recurrent or stateful temporal units", 3 of 3 prior, SpikGRU counted); slots M06; M06 audit slug keys; Appendix names the four other target-cited priors |
| 2 | accepted | Kumarasinghe et al.: "Any temporal difference that reach either the positive or negative threshold value is encoded as a positive spike event". | M06 text, ref note, audit decision and keyword-check note; added to papers_read_in_full |
| 3 | accepted | LIPSFUS: "a data augmentation process has been carried out" by shifting and enlarging the temporal window. | M03 usual approach and Appendix (crop and flip 1, temporal window shift 1, none named 2); claims-outrun item on "less explored"; M03 audit |
| 4 | accepted | Transfer of RGB time masking [Ma 2022]; one run on the ANN; setting chosen on test accuracy (Table 4). | M03 verdict lowered to standard in text, slots, extra.json, verdict.json |
| 5 | accepted | Sec. 3.5: "SNNs also converge slower than ANNs"; Sec. 4.3 gives two explanations for 73.2%. | Verdict now leads with test-set selection; parity wording "shown only at unequal schedules", the authors' convergence reason credited |
| 6 | accepted | Table 5 states only the shared frontend. | "with the same frontend and setting" |
| 7 | accepted | 74.2% is SpikGRU+ (signed, one gate). | "signed output alone 74.2%, reset gate alone 70.6%, both 75.1%" |
| 8 | accepted in part | MSTP++ appears at 75.06% in TVTA Table 1; it is outside the collection, so it is cited through that table. | M03 state of the art; standing.basis; M03 audit note |
| 9 | accepted | Satterlee 2025 supported no claim. | Citation removed. M06 is now standard (see 12), so the earlier reads in the M06 topic table no longer gate a verdict |
| 10 | accepted | Sec. 4.2 gives 1.3x-31x; Sec. 5 gives 1.2x-31x. | Verdict cites Sec. 4.2 and Sec. 5 |
| 11 | accepted | Search wording before the Appendix. | "No earlier speech decoder signs its spikes (Appendix)"; "in the collection" removed from both usual-approach lines |
| 12 | accepted in part | The design (signed spiking recurrent output for speech) is new and gives the first spiking model above the best earlier ANN, but the 7.0-point effect is one run per variant compared on the test speakers, with no repetition across seeds or datasets. Under the repetition rule M06 is lowered to standard, and the text states both points. The ternary-spike work of Guo et al. is not in the collection and was not added. | M06 verdict in text, slots, extra.json, verdict.json |

Counts: 12 findings: 10 accepted, 2 accepted in part, 0 rejected.
