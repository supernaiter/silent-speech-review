Evaluator: a language model separate from the writer

# Evaluation: cross-subject-decoding-of-human-neural-data-for-speech-brain-computer-interfaces

Target checked against the J. Neural Eng. 23 046018 text (wiki pid doi-10.1088-1741-2552.ae8576, source/sc_text.txt; publisher version received 2026-03-09, published 2026-07-14) and the bioRxiv v1 JATS text (doi-10.64898-2026.02.27.708564, posted 2026-03-02). Comparators read at the deciding passages: Brain-to-Text '24 report (arXiv 2412.17227), Feghhi et al. 2025 time-masked Transformer (arXiv 2507.02800 v2), BIT (arXiv 2511.21740 v5), LightBeam (arXiv 2603.14002), Burchi & Timofte (WACV 2023), GUA-Speech (arXiv 2312.07254), Makin et al. 2020 (pmc-10560395-makin), Singh et al. 2025 (doi-10.1038-s41467-025-63825-0), Kunz et al. 2025 (doi-10.1016-j.cell.2025.06.015). check_review.py run here: 0 FAIL, 0 WARN, body 6,924 characters.

Verified as correct: Table 2 values (19.7/17.4/11.06; 10.2/7.34/6.70; 17.6/14.54/10.9; 9.6/7.57/6.39; 16.1/14.54/10.3; 9.1/6.67/5.9); Table 10 five-seed PER (18.05 to 15.08, 9.68 to 9.15, SDs) and "beyond the seed spread"; Table 1 hidden sizes; Table 5 trial counts and 23/28 test words; Table 7 sweep optimum equal to headline PER; Table 3 Kunz T12 sentence PER 16.5/24.7/32.3; the 14.54% tie under Sec. 3.1's "relative WER reduction"; the authors' own caveats (Sec. 3.1 confound, Sec. 4 "focused evaluation of stability") credited to them; organisers' 9.7% and top entrant 5.8% (2412.17227 Sec. 1); BIT '25 table "RNN (Baseline) 6.67%" and "BIT Cascaded + Ensemble 1.76%"; LightBeam 5.01% mean over 10 seeds with 10 seed candidates merged by Llama 3.1 8B; Burchi & Timofte and GUA-Speech both state Inter CTC residual modules "to relax the conditional independence assumption"; neither is in the target's reference list. Dating: LightBeam (2026-03) and BIT (v1 2025-11) are correctly [concurrent] for a 2026-03-02 first public; Levin (2026-01-14) and Fogg (2026-07-27) correctly [concurrent]; Spalding (2025-08-21) correctly prior (window boundary 2025-09-02). DOIs/arXiv ids checked against the registry: WACV56688.2023.00229 (pp. 2257-2266), Interspeech.2026-2947 (pp. 861-865), 10.64898/2026.07.23.739430, 10.64898/2026.01.12.699110, 10.1101/2025.08.21.671516, s42256-023-00714-5, s41586-023-06377-x, NEJMoa2314132, ae8576 all match titles, venues and years.

## Findings

1. **Major. Standing anchor on '24 is not the best prior result.**
   Text at fault (Verdict sentence 1; verdict.json `standing.prior_best` and `short`): "behind both the best earlier entry (5.8%) and the organisers' own baseline (9.7%)"; "trails the best earlier 5.8%".
   Evidence: Feghhi et al., "Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding", arXiv 2507.02800 (first public 2025-07, prior; already in this review's own M03 population), Table 1: "Time-Masked Causal Transformer ... 5.68 w/ Llama 3.1 8B" on the benchmark test split of 1,200 sentences (Sec. 3.3). BIT Table 1 lists it as the leaderboard entry "Feghhi et al. (2025) + Ensemble 5.68%" and calls it "the prior 5.68%". The best earlier '24 holdout result at the target's first public is therefore 5.68%, not 5.8% (5.77%).
   Fix: replace "best earlier entry (5.8%)" by "best earlier result (5.68%, Feghhi et al. 2025, ten-seed ensemble merged by a fine-tuned Llama 3.1 8B)", cite it as a new reference, and update `standing.prior_best`, `standing.basis` and `short` ("trails the best earlier 5.68%"). The standing label "below the best" is unchanged.

2. **Major. The 11.06% vs 9.7% finding omits an independent reproduction that matches 11.06%.**
   Text at fault (Verdict last sentence; "Where the claims outrun the evidence", bullet 1; M12 note in slots.json; Questions bullet 1): "its Willett competition baseline (11.06%) is not the organisers' 9.7%"; "holds on the competition sets only against the listed Willett row of 11.06%; the organisers report 9.7% for the same baseline ... The paper rescores with OPT-125M (Sec. 2.3), where teams on this benchmark use OPT 6.7B".
   Evidence: Feghhi et al. 2025 (arXiv 2507.02800, Table 1 and App. E) retrain the benchmark's baseline unidirectional GRU over 10 seeds on the same '24 holdout with the 5-gram plus OPT 6.7B rescoring ("we set K = 100, β = 0.5, and ran OPT6.7B in 8-bit") and get 11.12 ± 0.13% (mean ± SEM). The paper's 11.06% thus sits on a ten-seed reproduction of the same baseline even with the larger rescorer; the organisers' 9.76% leaderboard value is a single submission that this reproduction does not reach. The OPT-125M point therefore does not explain the 11.06/9.7 gap. Against the reproduced baseline the pooled 10.3% is about 0.8 points better<!--calc-->, larger than the reproduction's spread (SD ≈ 0.41 from SEM 0.13, n = 10)<!--calc-->, though from one run.
   Fix: rewrite the Verdict clause and the claims bullet as: "The Willett competition baseline (11.06%) matches a ten-seed reproduction of the benchmark GRU with OPT 6.7B rescoring (11.12 ± 0.13%) [Feghhi 2025], so 'outperforms' holds against the reproduced baseline but not against the organisers' 9.7% submission." Keep the OPT-125M point only as a separate note that the pooled arm's WER might improve with the larger rescorer; drop the implication that 11.06% is an understated baseline. Narrow the question to whether 11.06% is the authors' own rerun.

3. **Major. M03 "ahead (first demonstration)": the closest earlier designs are misnamed; a sentence decoder with cross-participant transfer exists since 2020.**
   Text at fault (Verdict sentence 2; M03 section paragraph 2; Appendix "Deciding priors read"): "the closest earlier designs pool MEG listeners [5] or classify phonemes from μECoG [6]"; "Neither decodes open-vocabulary sentences from Utah arrays".
   Evidence: Makin, Moses & Chang, Nature Neuroscience 23:575-582, 2020 (doi 10.1038/s41593-020-0608-8; wiki pmc-10560395-makin) decode sentences from ECoG with an encoder-decoder and show "decoding with limited data can be improved with transfer learning, by training certain layers of the network under multiple participants' data"; pretraining on participant b reduces participant a's WER by about 17% (Results, Fig. 3a). Under this review's own M03 boundary ("fine-tuning a model from another participant counts as pooled") this is the same design for sentence decoding, earlier and closer than Défossez (perception, segment identification) or Spalding (phoneme classification). Singh et al., Nature Communications 16:8749, 2025 (doi 10.1038/s41467-025-63825-0, online 2025-10-01; check its preprint date before labelling) pool sEEG from several participants in a "group model" with a shared recurrent layer that lowers phoneme-sequence PER for each subject. Neither is cited by the target. Multi-participant intracortical sentence decoding before 2025-09 was not found (Kunz et al. 2025 decode per participant array), so `ahead` (c) can stand only for the narrower capability.
   Fix: read Makin 2020 at the transfer-learning passage, add it (and Singh 2025 if prior) as deciding priors in the M03 audit and References, and reword: "Pooling labelled data across participants for sentence decoding goes back to ECoG transfer learning (Makin et al. 2020, closed 30-50 sentence sets); the paper is the first to do so for open-vocabulary decoding from intracortical arrays (Appendix)." Keep `ahead` (c) with that capability named; state in the M03 section that public T15 data appeared only in 2025 and that concurrent work [3], [12] did the same within months.

4. **Minor. '25 standing compares across decoding setups and omits concurrent leaderboard values at first public.**
   Text at fault (Verdict sentence 1; `standing.basis`): "on the '25 holdout its 5.9% edges the benchmark baseline (6.67%)"; "the '25 score is 0.77 points under the benchmark baseline".
   Evidence: BIT App. H: the 6.67% row "uses a single RNN encoder with a 5-gram LM, labeled 'UCD-NPL causal RNN + 5gram'", i.e. no LLM rescoring; the paper's 5.9% uses 5-gram plus OPT-125M (Sec. 2.3). BIT Table 2 also lists organiser entries at 4.42% (RNN-TTA pseudo-ensemble) and 3.09% (RNN ensemble), and BIT at 4.06%/1.76%, all [concurrent] and public before the journal version.
   Fix: say "edges the organisers' causal RNN with 5-gram decoding only (6.67%)" and add that concurrent '25 entries already stood at 3.09% (organisers' ensemble) and 1.76% when the paper appeared.

5. **Minor. "on these recordings" is wrong for two of the three concurrent works.**
   Text at fault (M03 section): "the cross-participant work on these recordings is [concurrent] [3], [12], [11]".
   Evidence: the M03 population is defined as decoders of the T12 (B2T '24) and T15 (B2T '25) recordings; Levin et al. [12] and Fogg et al. [11] train on other BrainGate participants' recordings (five and six users), not only these two benchmark sets.
   Fix: "the cross-participant intracortical work is [concurrent]: [3] on these recordings, [12] and [11] on other BrainGate participants".

6. **Minor. A concurrent work is labelled as a prior in the audit and JSON.**
   Text at fault (M03 audit `read_fulltext_…` entry for pmc-12871243-xbrain with role "prior"; `<slug>.json` verification_status `read_prior` includes "pmc-12871243-xbrain").
   Evidence: Levin et al. was posted 2026-01-14, inside the ±6-month window; the review body correctly tags it [concurrent].
   Fix: change its role to "concurrent" (or "context") and remove it from `read_prior`.

7. **Minor. M06 population boundary and the acoustic origin of the design.**
   Text at fault (Appendix M06): "Inclusion rule: speech decoders from non-acoustic input … Prior with the design: 4 unique studies".
   Evidence: Burchi & Timofte (AVEC), Dai et al. 2024 and the multilingual AVSR model (arXiv 2405.12983) are audio-visual recognisers whose inputs include audio; Burchi & Timofte themselves credit the feedback design to audio ASR ("conditioning intermediate encoder block features on early predictions", Sec. 2, i.e. self-conditioned CTC). The verdict `standard` is unaffected and arguably stronger.
   Fix: state the boundary as "video or non-acoustic input, audio-visual models counted when they report a visual-only configuration", and add one clause in the M06 section that the design originates in acoustic ASR self-conditioned CTC (as credited by [7]).

8. **Minor. A target-cited decoder on T12/T15 recordings has no include/exclude decision.**
   Text at fault (Appendix M03 population, "9 prior").
   Evidence: Kunz et al., Cell 188 (2025) (target ref. [18]; wiki doi-10.1016-j.cell.2025.06.015) decodes inner and attempted speech of T12 and T15 (plus T16, T17), with decoders fitted "separately for each behavior for each participant array". It is absent from the candidate list.
   Fix: add it with a decision (include as one model per participant, giving 10 prior, or exclude as a different recording set with the reason) and update the counts and the M06 denominator consistently.

9. **Minor. M03 Appendix count lacks the unclassified number.**
   Text at fault (Appendix M03): "Counts: 1,526 slot-filled unique studies; 19 pattern match (unique studies). Usual design among the 9 prior …".
   Evidence: writer lessons require every count to give its denominator and the number unclassified; the M06 entry does ("0 unclassified"), M03 does not.
   Fix: add "every candidate decided, 0 unclassified" (or the true number) to the M03 entry.

10. **Minor. "unchanged from the first preprint" rests on a table image.**
    Text at fault (Verdict sentence 1): "(Table 2, unchanged from the first preprint)".
    Evidence: the stored v1 text holds Table 1 only as a graphic (708564v1_tbl1); its prose confirms 19.7→17.6 PER, 17.4→14.5 WER and Card 9.1/6.67, but not the competition WERs 10.3 and 5.9. The JSON records the v1 PDF hash, so the writer may have seen the image.
    Fix: keep only if notes.json records the v1 Table 1 locator with the competition column; otherwise write "(Table 2; the held-out values match the first preprint)".

10 findings: 3 major, 7 minor.
