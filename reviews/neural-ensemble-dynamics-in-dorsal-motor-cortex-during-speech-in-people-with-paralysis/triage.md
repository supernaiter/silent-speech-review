# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| H1 | applied | Wilson et al. 2020 (doi 10.1088/1741-2552/abbfef) passages read: medial-array audio correlations, tuning-fork artifact, LRR 29.3% to 25.8%, pre-voice 34.8% vs 54.9% (18 classes), neural-onset realignment 12.9% relative drop, "acoustic contamination ... most likely improves classification performance"; Roussel et al. 2020 Abstract (high-gamma and above). Both [later]. | Verdict sentence 4; claims-outrun items "Acoustic contamination" and "Onset alignment"; notes w1-w7, r1; M12 audit read_fulltext |
| H2 | applied | Tankus 93% on five vowels exceeds T5 84.6%; T8 vs Ramsey ranked raw accuracy across class sets. | M06 evidence paragraph: only the like-sized ten-word prior (Kellis) is compared; smaller class sets are not ranked |
| H3 | applied | Target Abstract ("an area not previously implicated in speech"), Discussion ("only a first step", worse decoding in T8). | Verdict sentences 1 and 3; M05 evidence paragraph |
| M4 | applied in part | Willett Extended Data Fig. 3: Gaussian naive Bayes on threshold-crossing rates 0-1000 ms after the go cue. The 2% chance level is not stated in the Willett text, so it is not used. | M06 State of the art line now names conditions and says the gap reflects site, participant and task, not M06; slots M06 sota cell |
| M5 | applied | Target Discussion: remapping due to tetraplegia named as an unanswered question, judged unlikely. | M05 evidence paragraph |
| M6 | applied | Target Methods: prompts played via computer speakers; Fig. 2 - figure supplement 2: breath modulation argues against micromotion. | Claims-outrun "Acoustic contamination", credited as the authors' partial controls |
| M7 | applied | Fig. 3 legend quotes (t72 above chance; t79 shuffle min/mean/max). | claims.md rows 1 and 26; "seed" dropped |
| M8 | applied | Matthews 2012 Sec. 4.4 read: 5-fold cross-validation within each recording date; Tankus 14 sessions on different days, pooled units; Guenther online continuous formants. | M12 Usual approach sentence; M12 audit note_heldout and read_fulltext |
| L9 | applied | Target Introduction: arrays placed in hand-knob cortex for arm and hand BCI. | M05 Usual approach |
| L10 | applied | Bouchard et al. 2014 (pmc-4166154-vowelvsmc) is a vSMC vowel-acoustics decoder like Conant 2018. Matthews 2012 reanalyses the Brumberg participant: kept as a separate report of the same implant. | Population 21 decoders; all counts recomputed (surface 16 of 21, LDA 9, ventral mentions 15); Appendix |
| L11 | applied | Kellis Methods 2.5: nearest-centroid classification. | M06 Usual approach names nearest centroid |
| L12 | applied | Widened full-text scan (dorsal premotor, dorsal precentral, area 6d, PMd) over 2,470 texts first public 2018 or earlier: 6 hits, all imaging, perception or review. | M05 audit prior_tally.whole_wiki_fulltext_widened; Appendix |
| L13 | applied | Leave-one-out is deterministic. | Variability item drops "seed" |

Verdict changes: none (M05 ahead, M06 standard, M12 standard). The "small closed set" usual-approach wording was removed (class-set size read for 7 of 21 only).
