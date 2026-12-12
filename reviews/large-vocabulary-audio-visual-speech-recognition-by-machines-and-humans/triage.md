# Triage: Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Sec. 3 does not separate "better trained models" from full decoding; the 24% and 34% relative gains sit on different audio-only baselines (48.10% vs 38.5%). | M06 now reads "ahead by result, a 9.6-point lead on the same test set, though the audio-only system improved by as much", with what remains open stated; "because" removed from the Verdict. Verdict stays ahead under rule (b). |
| 2 | accept | Lin and Harte Sec. IV-A: the best-WER system has the lowest effective SNR gain, so a gain below 6 dB is not a ranking. AVSP 2003 Sec. 5.4 is the only later result on this corpus. | standing.today in both verdict files, Verdict section, linkedin.txt; Lin moved to the M12 line with its caveat (notes l4). |
| 3 | accept | M12 is the listener benchmark; machine-only gains belong to M06. | M12 state-of-the-art cell set to "–"; the 8 dB figure is in the M06 cell and line; M12 line names the consonant (2009) and syllable (2024) studies. |
| 4 | accept | 10 of 26 prior recognizers are visual-only; Sec. 1 scopes the claim to word level; refs. 2 and 11 compare models and listeners on noisy vowels. | M12 text and field cell now "0 of 16 audio-visual"; audit design_counts_prior adds the 0 of 16 count; ref. 2 (Teissier 1999) added to the Appendix and to the audit's outside-collection list. |
| 5 | accept | Sec. 2 uses "the automatic speechreading system reported in [14]"; Sec. 3 compares against [14]. ICASSP 2001 is within the concurrent window. | M06 names ref. 14 as [concurrent] and notes its noisy figures are the workshop's lattice-rescoring numbers (notes t43). |
| 6 | accept | Sec. 5: "notice the use of FMN and matched training for the latter". | Limitation bullet now credits the authors before adding the 4 dB clean-trained figure (notes t44). |
| 7 | accept | Workshop Sec. 5.1.3 states 24%; own arithmetic gives 23.1%. | 24% attributed to the workshop's statement, calc marker kept only on computed values; different baselines noted. |
| 8 | accept | Rising-SNR order applies only to the 30-utterance five-SNR study. | Verdict now "listeners on 50 utterances of one speaker at -0.5 dB and 30 elsewhere, heard in rising-SNR order". The section sign is kept in that sentence because the gate splits sentences after "Sec." and would separate the absolute wording from its grounding. |
| 9 | accept | The reference builder leaves the label off only the first-cited reference; the draft cited the workshop report before the target, so the target received [concurrent] and the gate warned. | The Verdict's first sentence now cites the target first; the target is reference 1 with no label and the WARN is gone. |
| 10 | accept in part | The read-budget WARN comes from the reused M06 topic table, which already lists earlier reads; the new reads are those needed for M12 and the comparators. Movellan 1995 is logged outside the collection. | No reads removed; the read-budget WARN is left as the accepted warning. |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
