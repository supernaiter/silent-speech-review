# Evaluator: a language model separate from the writer

Review: transformer-based-neural-speech-decoding-from-surface-and-depth-electrode-signals (Chen et al., J. Neural Eng. 22:016017, 2025; doi:10.1088/1741-2552/adab21; bioRxiv 10.1101/2024.03.11.584533).
Date: 2026-12-04. Checked against the target full text (doi-10.1088-1741-2552-adab21/source/text.txt, SHA-256 matches extra.json), the named papers' source texts, the four audits, the published topic tables and Crossref.

Summary: 3 high, 9 medium, 10 low.

Checked and correct (no action): bioRxiv posted 2024-03-14 (Crossref), so the window is about 2023-09-14 to 2024-09-14; the same-group NMI preprint (posted 2023-09-17) is correctly [concurrent], three days inside the window; the Wang preprint (posted 2021-12-07; PNAS 2023) is correctly prior. No concurrent or later work is counted as prior. PCC 0.825 vs 0.804 vs 0.785, STOI+ 0.309 vs 0.264 (+0.045, +17%), 0.825 to 0.838 in 39 participants, 0.837 vs 0.831 with P = 0.12/0.06/0.27, 0.765 unseen, 0.817 abstract, 0.318 in Sec. 3.4, top-5 selected "based on CC on subject-specific experiments", synthesizer "pre-trained using the speech signal of the participant" (Fig. 1), 449 ECoG + 238 sEEG (Berezutskaya 2022, listening), Singh 45%/57% PER, MiSTR 0.91 all match their sources. All ten DOIs resolve to the stated titles and venues. No Japanese/Chinese characters, model names or banned words in the .md, verdict, slots, plan, extra, refs, row, bib or this review's audit entries. Body 6,974 characters by the gate (limit 7,000). Gate: 0 FAIL, 1 WARN (read budget from reused tables).

---

## 1. High: the state-of-the-art line for M05 and M06 (MiSTR 0.91) is not a neural-only result, and "per-participant" is not in the source
- Location: M05 "State of the art"; M06 "State of the art"; 13-components table M05 row; notes s1; audit M05 `state_of_the_art`, M06 `state_of_the_art_<slug>`.
- Evidence: MiSTR §2.1.3 builds a "multi-modal representation that captures both neural and acoustic aspects of speech production" and takes F0 from "the Harvest algorithm", which estimates pitch from a speech waveform. The published review of the same authors' chapter (reviews/brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction) already states that if Harvest reads the audio, target information enters the input. The MiSTR text says "10-fold cross-validation" and "trained in 90% of the data" but never says the models are per participant. The notes s1 condition "per-participant" has no quote behind it. Its metric is mel-spectrogram PC on the Verwoert Dutch dataset, while the target's metric is spectrogram PCC through its own differentiable synthesizer on a 50-word English task. "On another task" does not tell the reader any of this.
- Fix: name the conditions that decide the result: possible acoustic input (F0 via Harvest), split not stated per participant, Dutch word reading, mel PC. Either replace MiSTR with a neural-only depth decoder from the M05 candidates or keep it with these conditions and "not like-for-like". Drop "per-participant" from the text, notes s1 and the audit metric string.

## 2. High: verdict.short and the Verdict credit MEG and fMRI with a precedent for M05 that neither has
- Location: verdict.json `short` (also row `en.summary`, `expert_take_short`); Verdict sentence 2.
- Evidence: verdict.short reads "...mixed surface and depth input (M05) and a shared decoder (M03) are standard; MEG and fMRI had them first." Verdict sentence 2 reads "each change is standard, because sensor-position attention [2] and leave-one-subject-out decoding ... [3] came earlier in MEG and fMRI". Neither [2] nor [3] has anything to do with combining surface and depth contacts. The M05 section bases its verdict on an intracranial listening study [8] and on the attribution confound.
- Fix: limit the MEG/fMRI precedent to M06 and M03. State the M05 reason separately: the 2022 intracranial listening decoder pooled ECoG and sEEG, and the 39-participant gain mixes strips, extra grids and unknown-location contacts.

## 3. High: "the published table counts 370 pooled-training studies" turns a mention count into a design count
- Location: M03 paragraph after "State of the art"; Appendix M03.
- Evidence: in the M03 audit, 370 is `string_match_unique` for the regex `subject[- ]specific (layer|...)|cross[- ]subject|multi[- ]subject|across (participants|subjects)|pooled`. That is a mention-level pattern count over all years (2016–2026 pids). The same table's own usual design is `per_subject_model`, n = 90 of 379. So the table does not show 370 pooled-training studies.
- Fix: write "370 unique studies match the pooled-training mention pattern (pattern match, all years, upper bound)". Better, give the number dated before 2023-09 that actually pool training. The novelty argument already rests on Brain2Word [3], which is enough.

## 4. Medium: the 15-study intracranial synthesis population is incomplete
- Location: Verdict ("All 15 prior..."); M03, M05, M06 and M12 usual-approach lines; Appendix population; slots `n`/`matched`; extra.json `decoder_population`.
- Evidence:
  - (a) Angrick et al., "Online speech synthesis using a chronically implanted BCI in an individual with ALS" (pmc-11053081-als-ecog-synth / doi-10.1038-s41598-024-60277-2). It is in the 218-candidate M05 audit, and its text states "a previously available preprint posted on medRxiv on July 1, 2023". That makes it prior: surface ECoG, one participant, closed-loop synthesis. It was dropped, probably because of the 2024 journal year.
  - (b) Martin et al. 2014, "Decoding spectrotemporal features of overt and covert speech from the human cortex" (doi-10.3389-fneng.2014.00014, pmc-4034498-*). It reconstructs "spectrotemporal auditory features of self-generated overt speech" from ECoG and meets the inclusion rule, but the ledger pattern misses it.
  - (c) The target's own reference "Synthesizing speech from ECoG with a combination of transformer-based encoder and neural vocoder" (Shigemi et al., ICASSP 2023, June 2023) is an ECoG production-synthesis decoder. It is not in the wiki and is not named.
- None of the three changes the 0-counts (all are per-participant, grid or channel-vector, within-participant splits), but the denominators and the M05 split do change: surface ECoG about 10–11 of 17–18.
- Fix: add (a) and (b) to the population, and name (c) through the target's citation, labelled as such. Then update every "15", "8 of 15", the slots `n`/`matched` and extra.json.

## 5. Medium: all-years counts carry the "usual approach" and novelty arguments
- Location: M06 ("25 of 98 layout-heterogeneous decoders match that design (pattern match, all years, Appendix)"); Appendix M05 (85/55/46 of 180, all years); M03 (370).
- Evidence: the M06 published table's `usual_approach` pids are 2026 papers (arxiv-2603-02255-mebm, arxiv-2603.02254, arxiv-2606.14120-faconformer, arxiv-2608.01481-megmasc, arxiv-2608.22420). The rule is to judge the usual approach at the target's time, never with all-years counts. The "(all years)" label is honest, but the sentence still uses 25 of 98 as evidence that "the design is older".
- Fix: split each reused count into prior, [concurrent] and [later] (before 2023-09-14, up to 2024-09-14, after). For M06, say how many of the 25 are prior. Défossez [2] alone settles the precedent.

## 6. Medium: the M12 verdict gives a reason that is not one of the rule's clauses, and its setting differs from M03's
- Location: M12 section, "Verdict: standard. The participant folds are a real addition, but all tests use the same 50 words".
- Evidence: the review finds 0 of 15 priors hold out participants, and the 5-fold participant cross-validation over 43 ECoG participants is repetition. Under the `ahead` rule the only open question is the deciding priors. M03 uses the any-signal precedent Brain2Word ("all subjects except one", fMRI); the reused M03 table also holds Halme and Parkkonen 2018 (MEG, leave-one-subject-out). M12 cites neither and argues from vocabulary overlap instead. Vocabulary overlap affects what the result shows, not whether the design is new.
- Fix: apply one setting definition. Either cite the Brain2Word/MEG leave-one-subject-out precedents in M12 (standard by the same any-signal boundary as M03 and M06), or keep the intracranial boundary and justify `standard` under "not supported well enough to call". In that case the deciding confound is the participant-specific synthesizer pretrained on the test participant's speech (Fig. 1), with the shared 50 words second. Say which clause is met.

## 7. Medium: the M05 verdict leans on a perception study the population excludes and does not say which rule clause applies
- Location: M05 "Usual approach" and verdict paragraph.
- Evidence: the population definition removes "listening-only" studies, yet the M05 precedent is Berezutskaya 2022, a movie-listening decoder [8] (notes p6, p7). Notes p7 also says its data "were concatenated across all subjects", which pools electrodes as features of one shared stimulus, not one decoder applied to different participants. The rules say to exclude perception studies when the setting is production, or to justify a wider boundary explicitly.
- Fix: state the boundary ("precedent counted from any task, following the published-review practice") or drop [8] as the precedent. Base `standard` explicitly on the clause "difference not supported well enough to call": 0 of 15 prior production decoders combine contacts, but the 39-participant gain is not attributable to depth, and depth-only is a separate 9-patient cohort.

## 8. Medium: the authors' own caveats are presented as the reviewer's findings
- Location: Verdict last sentence ("Depth-only decoding rests on 9 patients against another cohort (Sec. 3.4)"); M05 section; "What the field needs next" (M05 multi-subject sEEG).
- Evidence: Sec. 3.4 says itself: "Note that the decoding from 64 ECoG grid electrodes is from a different patient cohort consisting of 43 participants" (notes n3). Sec. 4 says: "although our experiments on the multi-subject model only considered the ECoG grid data, we expect similar trends when using ECoG plus non-grid data or non-grid data only" (notes t27). Neither is credited.
- Fix: credit both to the authors with their locations, for example "the authors note the grid comparison is from a different cohort (Sec. 3.4)". Then give the reviewer's point: no within-patient depth-only ablation in the 39 hybrid patients, and the multi-subject claim is untested on depth contacts although the title and abstract feature depth electrodes.

## 9. Medium: "no significant gain" criticises a claim the authors do not make
- Location: Verdict ("pooling 15 participants gives no significant gain on seen participants (Fig. 4)"); M03 ("Seen participants gain no significant PCC"); "Where the claims outrun" (Pooling bullet).
- Evidence: the authors claim only parity. The abstract says "yielded comparable results (PCC = 0.837) as 15 models trained individually", and Sec. 3.5 says "showed similar performance with the subject-specific model ... with no statistically significant d[ifference]". Listing P = 0.12/0.06/0.27 under "claims outrun the evidence" misstates their claim.
- Fix: report the authors' parity claim first, then the reviewer's point. A non-significant test with 15 participants does not establish equivalence: no equivalence margin or test is given. And parity on seen participants does not support the subject-agnostic deployment claim.

## 10. Medium: absence claims about later work have no search behind them
- Location: M06 "State of the art" ("No later intracranial acoustic decoder in the population encodes positions"); M03 ("no later study reports unseen-participant acoustic reconstruction"); M12 ("No later unseen-participant acoustic result exists in the population").
- Evidence: the population is defined as first public before 2023-09, so "later ... in the population" is empty by definition. The Appendix reports no later-period count or pattern for position-coded or held-out-participant acoustic decoders.
- Fix: run the M06 and M12 patterns on the period after 2024-09 and report the counts, then make the claim with "(pattern match, Appendix)". Otherwise drop the absence sentences and leave the State-of-the-art line to the best matching later result.

## 11. Medium: two internal inconsistencies on the evaluation protocol are not reported
- Location: "Where the claims outrun the evidence", Numbers bullet; M12.
- Evidence:
  - (a) The abstract says "an average PCC = 0.765 in leave-one-out cross-validation", but Sec. 3.6 describes 5-fold cross-validation run separately by sex (notes t17, n4).
  - (b) Sec. 3.3 gives the 39-participant grid baseline as "PCC = 0.825, STOI+ = 0.318, MCD = 2.341", the same PCC and MCD as the 43-participant cohort in Sec. 3.2 (0.825, 0.309, 2.341). Sec. 3.4 then compares the sEEG cohort with "0.318" while calling it the 43-participant cohort. The likeliest explanation is that a 39-participant value was reused, which also makes the M05 baseline 0.825 in 39 participants doubtful (inference).
  - (c) The Discussion says "over 43 unseen participants", but the single-subject baseline is evaluated on 22 + 19 participants (Sec. 3.6).
- Fix: add (a) and (b) to the Numbers bullet, with Sec. 3.3 named alongside Sec. 3.4, and add a question to the authors on which cohort the 0.825/0.318 grid baseline in Sec. 3.3 covers.

## 12. Medium: the "first" claim is quoted partially, and the authors' own acknowledgement of prior multi-participant intracranial work is not credited
- Location: M03, "The authors' 'to our knowledge, we are the first' (Sec. 4) holds only for intracranial speech".
- Evidence: the full sentence is "To our knowledge, we are the first to design a framework that goes beyond subject-specific training without using subject-specific layers." The sentence before it says: "We are one of the few studies (...) demonstrating speech-decoding models trained across multiple participants. However, these other prior works embed subject-specific layers..." (notes t24 cites refs 11, 31, 43; 31 is Makin et al. 2020). "Holds only for intracranial speech" leaves open whether the review means the full claim or only multi-participant training.
- Fix: quote the claim in full, credit the authors' acknowledgement of earlier intracranial multi-participant decoders with subject layers, and name them through the target's citation. Then state the scope the claim survives: intracranial, no subject layers, neural-input stage only. Brain2Word [3] breaks it outside intracranial recordings.

## 13. Low: the reused M06 and M12 tables give the target's own preprint as state of the art with timing "prior", and the M12 audit has no entry for this review
- Location: M06 and M12 audit `state_of_the_art`, `tally.state_of_the_art`; `deciding_priors_note`.
- Evidence: both top-level `state_of_the_art` entries are doi-10.1101-2024.03.11.584533 (0.765, "prior"). The review appended `state_of_the_art_<slug>` for M03 and M06 but not for M12, so the M12 tally names the target itself.
- Fix: append `state_of_the_art_<slug>` to M12 (append-only), with the best later held-out-participant result or an explicit null and a reason.

## 14. Low: table and text disagree on M06 state of the art
- Location: 13-components table M06 row (sota "–"); M06 text (MiSTR [6]).
- Fix: either put the corrected later result (see finding 1) in slots M06 `sota`, or remove the MiSTR sentence from M06.

## 15. Low: some wiki versions are missing from the references
- Location: references [6] and [10] (`refs.json` pid lists).
- Evidence: MiSTR also exists as isca-alradhi25_interspeech. Its wiki manifest DOI 10.21437/Interspeech.2025-2241 is wrong; Crossref gives 2025-1334, as the review uses. Singh et al. also exist as pmc-12488916-distdec, -distdecode, -disttl, -tlseeg and -transfersp.
- Fix: add these pids so the versions are merged.

## 16. Low: notes.json carries leftover entries that do not belong to this review
- Location: notes.json c1–c21; s1.
- Evidence: c1–c21 cover arxiv-2509.24700, arxiv-2512.15830 and doi-10.1109-embc58623.2025.11253269, all 2025 papers labelled role "prior" and never cited. s1's condition "per-participant" is not in its quote (see finding 1).
- Fix: delete c1–c21 or relabel them [later] with no role, and correct s1.

## 17. Low: process wording in the Appendix and component lines
- Location: M06 "Usual approach" ("designs checked"); Appendix ("designs checked in method passages", "(published table, reused)").
- Fix: write "design counts (pattern match, unique studies)" and "published topic table, appended". These describe the data rather than the procedure.

## 18. Low: the spread and seed wording needs tightening
- Location: Questions ("What are the per-participant spreads and seeds?"); M06 ("with no seeds reported (Sec. 3.2)").
- Evidence: Figs. 2–6 show one dot per participant, so spreads are shown in the figures but no numeric spread (SD or IQR) is given in the text. Seeds are missing from Sec. 2.3 and Secs. 3.5–3.6 (notes t39), not only Sec. 3.2.
- Fix: write "no numeric spread reported (figures only)" and "no seeds or repeated runs reported (Secs. 2.3, 3.5–3.6)". Never state a run count.

## 19. Low: the M12 usual-approach wording does not fit two of the priors
- Location: M12 "Usual approach" ("The 15 priors split trials within participants").
- Evidence: Guenther 2009 and Angrick 2021 (closed loop) are evaluated online, not with an offline trial split.
- Fix: write "13 split trials within participants, 2 evaluate online; 0 hold out participants". Recount after finding 4.

## 20. Low: "the equal-subject comparison of [10] is missing" reads as a missed citation of [later] work
- Location: end of the M03 section.
- Fix: rephrase as a next experiment, for example "no pooled model is compared with a subject-specific model trained on matched data, the comparison a later sEEG study [10] makes". Or move it to "What the field needs next".

## 21. Low: the M13 usual-approach cell does not match the slot
- Location: 13-components table M13 row ("Offline").
- Fix: give the device and cost default ("clinical intracranial monitoring implants"), not the evaluation mode.

## 22. Low: the population cut-off is coarser than the window
- Location: Appendix and extra.json `window` ("before 2023-09"; "[concurrent] 2023-09 to 2024-09").
- Evidence: the window starts at 2023-09-14 (bioRxiv posted 2024-03-14). Work posted 2023-09-01 to 2023-09-13 would be prior but is counted as concurrent. No such work was found, so nothing changes now.
- Fix: state the cut-off as 2023-09-14.

---

Top findings: 1 (MiSTR state of the art is not neural-only or like-for-like), 2 (verdict.short credits MEG and fMRI for M05), 3 (370 mention count called pooled-training studies), 4 (population misses Angrick 2023 preprint, Martin 2014 and the target-cited Shigemi 2023), 6 and 7 (M12 and M05 verdict reasoning versus the rule), 8 and 9 (authors' own caveats and parity claim not credited).
