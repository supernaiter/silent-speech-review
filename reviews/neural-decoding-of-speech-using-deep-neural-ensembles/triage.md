# Triage: Neural decoding of speech using deep neural ensembles

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | T12 (bilateral arrays, left arrays with lost spiking activity; Results) and T15 (Card 2024) are different data; the only matched anchor is the prior pipeline rerun in the same sessions, 33.7% (Fig. 2b; Discussion). | verdict.json standing: at_publication "no shared measure", prior_best = in-session rerun, other participants moved to basis; Verdict sentence 1; M06 table cell set to "–"; short rewritten. |
| 2 | accept | Card et al., long-term use (bioRxiv 10.1101/2025.06.26.661591, 2025; Nature Medicine 2026), target ref. 5: "more than 99% word accuracy (125,000 word vocabulary)" (Abstract); no ensemble of decoders found in its text. | Added to the M06 audit as a prior one-decoder open-vocabulary study (14 of 19, 5 of 19, 7 of 19); M06 State of the art line; new reference; slots n 19, matched 14; extra.json. |
| 3 | accept | Results: "All aggregation methods consistently improved upon the baseline across all four participants" (Fig. 5, includes ROVER); pseudoensemble gains 9.4-17.0% against 23.1-35.0% (Fig. 4). | Confound narrowed to the online arm in Verdict, M06 body and claims section. |
| 4 | accept | The text itself said the paper departs from the usual design. A new M13 audit over the same 19 prior online intracranial speech decoders found 0 hosting the decoder on cloud machines (only hit: a cloud TTS service used for stimuli in Kunz 2025); Card 2024 runs on "commercially available computers". | M13 verdict changed to ahead (first demonstration in this population); the authors' wider "first cloud-based BCI" claim is marked as going beyond it; new M13 audit and Appendix entry. |
| 5 | accept | Results: optimized replay used "three Qwen3-4B 44 fine-tuning checkpoints on a local GPU"; no WER is given for it; Fig. 3 caption: replay "under more suboptimal network conditions", credited to the authors. | M13 body; new question for the authors; State of the art line no longer names the target. |
| 6 | accept | Metzger 2022 and Silva 2024 averaged classifier ensembles online with sentence or phrase output at small vocabularies. | Verdict sentence on M06 restated at its true width. |
| 7 | accept | Jude 2025 Methods: "This resulted in a cross-session ensemble decoder" (one RNN with per-session input layers). | Appendix wording: "none combining independently trained decoders", with the Jude note; audit note. |
| 8 | accept | arXiv 2511.21740v1 PDF contains the 6.67%, 4.42% and 3.09% leaderboard rows. | Open item removed from extra.json; reference note says the table is in v1. |
| 9 | accept | Target ref. 28: J. Neural Eng. 22, 056026 (2025). | Reference note for Li et al. |
| 10 | accept | PMC first page lists Youkun Qian as first author; Kunz 2025 second author is Abramovich Krasa. | Audit merge key renamed qian2025; Kunz reference author corrected. |

Counts: 10 accepted, 0 in part, 0 rejected.
