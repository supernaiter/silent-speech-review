# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | NeuroAiR §II-A (arXiv 2308.03555 v1): 100 sets of the 26 letters, each letter its own prompted trial, rests after every five sets; order within a set not stated. It is an executed 26-letter scalp EEG prior (44.04%, 31 channels, 10 participants, 10-fold). | standing.at_publication "below the best", task/paper/prior_best/today/basis, short; Verdict sentence 1; M04 text without the drift argument; M04 audit note and SOTA metric; notes na2/na5/na6; slots M04 note; linkedin.txt |
| 2 | accept | Target §IV-A1b, Eq. 5: total loss 0.35 cross-entropy + 0.65 trajectory contrastive loss; ResNet-18 trajectory encoder in training only (§IV-A1a). Crell and Mueller-Putz record finger kinematics with motion capture alongside EEG. | slots M02 "Pen trajectory, contrastive, training only", standard; 5.87-point sentence moved to the Verdict as M02; M06 note; notes t38, cr5; extra verdicts |
| 3 | accept | Same sources as 1; Crell shuffles its ten letters (cr2). | M04 paragraph now gives: all 26 executed letters existed, shuffled order is routine, result below 44.04%; verdict kept standard |
| 4 | accept | arXiv 2503.11202 v1 (2025-03, concurrent): onset knowledge crucial; Fp1, Fp2, T8, TP10, P8 alone about 24% on NeuroAiR data; one eye component 85.6% on the Pei task. | refs ravishankar2025decoding; notes ra1-ra4; Verdict last sentence; claims bullet on gamma; Appendix population; M04 audit candidate; linkedin.txt |
| 5 | accept | Target §V-C: cue 2000 ms, then writing within 3000 ms; Wang 2018 decodes viewed letters at 180-380 ms after onset. | Cue bullet reworded to the end of the cue display and its eye movements; Wang used only for letter identity being visible in EEG; question to the authors kept |
| 6 | accept | Ullah and Halim abstract 95.2% (imagery); Sen et al. 2025 abstract 89.83%, each letter recorded continuously to a metronome. | Verdict sentence 1, standing.today, M04 state of the art; refs sen2025lowlatency; notes se1, se2 |
| 7 | accept | Tables III and IV share the BART-large rows (t17); Table V BART-base at K = 3 repeats the no-curriculum row (t20); BART-base WER 113.22 / 76.22 / 53.54. | M07 calls the curriculum gain unconfirmed; inconsistency bullet adds Table V; linkedin.txt |
| 8 | accept | The component departs from 0 of 6 examined decoders and has no comparison with per-step coupling or decoded-sentence evidence. | M07 reason replaced ("not supported well enough to call", discards per-letter confidence); "borrowed" removed |
| 9 | accept in part | Wording accepted: the audit population is the decoders examined, and Feng decodes syllables. Speier 2012 and Kindermans 2012 were not added because they are not in the wiki corpus, and the direction does not change. | "6 of 6 earlier decoders examined" in the Verdict, M07, M12 and slots; linkedin.txt says "per-step" |
| 10 | accept | §V-F1 says only that all stories are in the test set; the fine-tuning corpus is not named. | M12 sentence reworded |
| 11 | accept | Eq. 6 averages over the samples of each letter; pooling across participants not stated (t37). | M12 sentence made conditional; question to the authors on Eq. 6 |
| 12 | accept | The target claim concerns EEG handwriting; Ullah is visual imagery. | Claims bullet cites NeuroAiR alone |
| 13 | accept | The cite: candidates in the M04 audit carried exclude with an unknown-signal reason. | Set to include with reasons; Ravishankar added as concurrent; audit re-tallied |
| 14 | accept | No own arithmetic in those sentences; 28 is stated in §V-A (32 recruited, four removed). | Stray markers removed; t23 text gives 28; only 5.87 keeps the marker |
| 15 | accept | Follows from 1, 7 and 9. | linkedin.txt rewritten with the 44.04% comparison, per-step wording, Tables III-V, and Ravishankar; link to the review's own page |

Counts: 14 accepted, 1 accepted in part, 0 rejected.

Gates after the fixes: check_review 0 FAIL, 1 WARN (read budget, 11 papers read in full); verify_quotes 56 found, 0 missing; audit_tally passes for M04, M07 and M12. claims.md and compact.md were rebuilt, and every claim row is mapped to notes or the audit.
