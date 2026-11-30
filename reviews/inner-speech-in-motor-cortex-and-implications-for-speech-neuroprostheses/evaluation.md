# Evaluator: a language model separate from the writer

Target: Kunz et al., "Inner speech in motor cortex and implications for speech neuroprostheses", Cell 188(17):4658–4673.e17 (2025), doi:10.1016/j.cell.2025.06.015; preprint bioRxiv 10.1101/2024.10.04.616375 v1 (posted 2024-10-05, as "Representation of verbal thought in motor cortex...").
Date: 2026-11-30. Sources checked: wiki `papers/pmc-12360486-innercell/source/text.txt` (Cell author manuscript, BioC, with STAR Methods and legends; the target itself), `papers/doi-10.1101-2024.10.04.616375/source/text.txt` (bioRxiv v1), and the wiki source texts of Card 2024, Wandelt 2024, Angrick 2021, Zhang 2025/2026, Milsap 2019, Luo 2023, Proix 2022, Soroush 2022, Moses 2019, Metzger 2022, Tang 2023; Crossref and arXiv for every reference DOI or id.

Version check: the target folder holds the Cell article (DOI, title, author list and pages match Crossref). The bioRxiv v1 holds three participants (T12, T15, T16), online inner-speech sentences at 50 words only (24%, 14%, 33% WER; "first demonstration of an online, continuous inner speech decoder"), and offline imagery-silenced training (10 seeds). It has no 125,000-word sessions, no keyword gate and no T17. The Appendix dating (M03 and M04 from 2024-10; keyword gate and 125,000-word sessions from the journal version) is correct.

## Findings

### Major

**1. The Verdict says only T15's decoder retrained through evaluation. T16's 125,000-word decoder also did.**
- Location: Verdict, last sentence ("Only T15's decoder retrained through evaluation and had rescoring"). The same claim is in `verdict.json` `position` and in the row's `expert_take_long` ("Only T15 retrained on cued text through evaluation").
- Evidence: STAR Methods, Session Design: "T16's 125,000-word vocabulary decoder also utilized online training in which the cued sentences were used as ground truth to retrain the model, but only after those sentences had been decoded online" and "T16 had online retraining only for the 125,000-word vocabulary evaluation blocks". The review's own claim table, row 15, quotes this passage. The bullet in "Where the claims outrun the evidence" is correct only because it limits itself to the 50-word decoders.
- Fix: "At 50 words only T15's decoder retrained through the evaluation block and only T15 had transformer rescoring. At 125,000 words both T15 and T16 retrained on evaluation sentences after decoding them (STAR Methods)." The 26–54% range then also mixes protocols. Add this to the bullet and to the question about frozen decoders.

**2. M03's usual approach is framed wrongly, and the authors' own statement of the baseline gets no credit.**
- Location: M03 "Usual approach" line; 13-components table, M03 row ("Rest or silence class, 16 of 80"); `slots.json` M03 `field`/`usual`.
- Evidence: Results: "This differs from current state-of-the-art BCIs that use only attempted speech ("imagery-naive" training)". The authors name the baseline that the target departs from. The review instead gives a rest or silence class as the "usual approach". That design is in 16 of 80 studies (20%), so it is not the usual design, and a rest class built from idle periods is a different design from imagery-naive training. The prose line ("separate modes, if at all, with a separate classifier") fits the 8 of 80 count even less.
- Fix: make the usual approach "training on the target mode only (imagery-naive), as the authors state (Results)". Keep 16 and 8 of 80 as the pattern-match tallies of the alternatives. Set `matched` to null unless an imagery-naive count exists.

**3. The closest known prior for M03 was missed by the pattern and was never read or named.**
- Location: M03 section and Appendix M03 ("Known-item recall 0.5 (2 seeds)"; deciding priors [8], [9]).
- Evidence: the M03 audit lists the missed known item as `doi-10.1038-s41467-019-10994-4`, which is Moses et al. 2019, Nat Commun 10:3096. That paper ran a real-time ECoG speech-event detector trained to separate question perception from answer production, so a non-target speech mode was handled inside the online decoder (wiki source: "real-time speech event detection, predicting which time segments of the neural activity occurred during question perception ... or answer production"). The two priors the review read, Proix and Soroush, are offline mode classifiers. With recall at 0.5, the "0 of 80" absence holds only as far as the closest priors have been read. Under the `ahead` rule, the named deciding priors must have been read.
- Fix: read Moses 2019 and name it as the deciding prior. It gives the non-target mode (perception, not imagery) its own class rather than silence, and it involves no imagined speech, so the `ahead` verdict probably survives. Say that in one sentence.

**4. The published `verdict.json` position and the row `expert_take_long` do not match the review, and they compare across metrics.**
- Location: `verdict.json` `position`; `<slug>.json` / `<slug>.row.json` `expert_take_long`.
- Evidence: both say "26-54% WER against 90.2% word accuracy". That sets WER against accuracy without conversion, which the rules do not allow, while the review's Verdict uses 9.8% WER. Both also repeat the T15-only error from finding 1.
- Fix: regenerate both from the corrected Verdict.

### Minor

**5. Card's 9.8% WER is a reported value, so it should not be marked as an inference, and the comparison can be made like-for-like.**
- Location: Verdict ("9.8% WER (inference), from 90.2% word accuracy ... in the same group's ALS participant").
- Evidence: Card 2024, Results: "decoded the participant's attempted speech with a Copy Task word error rate of 9.8% (95% CI, 4.1% to 16.0%)". Card's participant is T15, the same person as the target's T15 (notes p5). The day-two figure is the most favourable yardstick for inner speech. The 125,000-word inner-speech sessions (2024-12 to 2025-01) trained on earlier attempted data and T15's personal-use sentences. Card reports 2.5% WER for T15 by session 15 and through 8 months.
- Fix: "against 9.8% WER (95% CI 4.1–16.0%) for attempted speech by the same participant, T15, on his second day [4], and 2.5% once trained (Card, Results)". Drop "(inference)" and the conversion. The direction of the claim holds.

**6. Proix 2022 is described with the wrong number of participants.**
- Location: M03 "Usual approach" ("listening, overt and imagined speech discriminated in 13 ECoG patients [8]").
- Evidence: Proix Fig. 2 legend: "Discrimination among tasks (listening vs overt vs imagined) ... for study 1". Methods: "study 1: 4 participants". The 13 patients are all three studies together.
- Fix: "in 4 ECoG patients (study 1 of 13 patients)".

**7. Wandelt is dated by its preprint but described by its journal version.**
- Location: M04 ("decoded six words and two pseudowords online at 79% and 23% in two participants [2]"); ref 2.
- Evidence: Crossref gives the medRxiv 10.1101/2022.11.02.22281775 title as "Online internal speech decoding from single neurons in a human participant" (one participant). The two-participant figures come from the Nature Human Behaviour version of 2024-05-13. That date falls inside the ±6-month window (2024-04 to 2025-04), so those figures are [concurrent].
- Fix: describe the 2022 preprint as the prior (one participant, eight items online), or tag the two-participant figures [concurrent]. The verdict is unaffected. The reference could note that the preprint's title differs.

**8. M04 does not name the two boundary works that decide the sentence-level claim.**
- Location: M04 section; Appendix M04 ("word error rate and online 3 (... an offline fMRI semantic decoder ...)").
- Evidence: Tang et al. 2023 (Nat Neurosci, doi:10.1038/s41593-023-01304-9, in the ledger as one of the 5 WER papers) decoded imagined story-telling into word sequences offline in fMRI. That is the closest prior on imagined sentences. Metzger et al. 2022 (Nat Commun, doi:10.1038/s41467-022-33611-3) decoded sentences online from *silently attempted* speech. The review excludes it through its definition of inner speech, but never says so. Listing an "offline" decoder inside a "word error rate and online" tally also contradicts itself.
- Fix: in the M04 section add one sentence: "Imagined sentences had been decoded only offline and semantically (fMRI, [Tang 2023]), and online sentence decoding from silent speech used attempted articulation [Metzger 2022]." Relabel the Appendix count as a pattern match whose three hits are not online inner-speech decoders.
- I searched for an earlier work with the same design (online decoding of inner or imagined speech into open sentences before 2024-04): Moses 2019/2021 (overt or attempted), Martin 2014/2016 (offline), Proix 2022 (offline), Soroush 2022 (detection), Angrick 2021 (unintelligible synthesis), Wandelt 2022/2024 (eight items), Metzger 2022/2023 (silent attempt), Tang 2023 (offline fMRI), and EEG imagined-speech works (closed-set or offline). None found. The M04 `ahead` verdict stands.

**9. The Verdict's denominators are called "imagined-speech decoding studies" but contain other decoders.**
- Location: Verdict ("none of 125 prior imagined-speech decoding studies"); Appendix M09 ("keyword or wake word 2 (a lip-reading paper ...)").
- Evidence: the M04 pids include `applsci-13-11787-lipsync` (closed-set and WER) and an EMG articulation study. The 79 "closed-loop intracranial" M09 decoders include a lip-reading paper.
- Fix: "none of 125 pattern-matched prior decoder studies". Alternatively, drop the non-imagined hits and restate the counts.

**10. M03 is dated 2025 although it was public in 2024-10.**
- Location: M03 "State of the art" ("its 2025 offline result"); table ("This paper only (2025), offline").
- Evidence: bioRxiv v1 already reports imagery-silenced training with 10 seeds ("dots indicate 10 RNN training seeds", v1 Fig. 6C).
- Fix: "2024 (preprint), 2025 (journal)". Also say "30 test sentences per participant": the paper says "The test sets consisted of the final 30 sentences collected for each participant".

**11. The block-offset inference runs against the paper's normalisation.**
- Location: "Where the claims outrun the evidence", bullet 5 ("block offsets may help it (inference)").
- Evidence: STAR Methods: "For each block, within each electrode, mean threshold crossing rates and spike band power was subtracted from each sample". Also: "When trials are interleaved within a block, any differences in mean between behaviors is preserved when performing block-wise mean subtraction". Block-wise recording plus mean subtraction removes mean offsets, including the motor-intent shift, rather than handing them to the decoder.
- Fix: "Imagery-silenced training was tested only on block-wise data with block-wise mean subtraction. Whether it holds on interleaved trials, where the motor-intent offset is preserved, and under online rolling normalisation, is untested (inference)." Alternatively, drop the bullet.

**12. The repetition at 125,000 words is not stated in the Verdict.**
- Location: Verdict ("it repeats in three participants ... 26–54% WER at 125,000 words").
- Evidence: STAR Methods: sessions t15.2024.12.15, t16.2024.12.18 and t15.2025.01.05, with 15, 29 and 25 evaluation sentences. That is two participants and three sessions. Three-participant repetition holds only at 50 words.
- Fix: "repeats in three participants at 50 words; the 125,000-word result rests on two participants (three sessions, 69 sentences)".

**13. The M09 state-of-the-art cell and the closest online gating prior.**
- Location: 13-components table, M09 SOTA ("Offline ECoG keyword spotting (2019)"); M09 "Usual approach".
- Evidence: the prose says the target's 98.75% (79 of 80 trials) is the only online inner-speech keyword figure, while the table gives an older offline study as the state of the art. Metzger 2022, a closed-loop intracranial speech BCI before 2025-02, started the speller from a silent speech attempt ("speech-detection model identified this start signal") and stopped it with an attempted hand movement. That is a closer online gating prior than Milsap and is probably the Appendix's "explicit switch". The "cue trials" part of the usual approach has no count.
- Milsap 2019 is described correctly: offline analysis with causal models, overt CV syllables, "5 keyword detections with two false-positives across 60 utterances". Luo 2023 is described correctly: "activate the BCI system (by issuing three enter commands in a row)".
- Fix: SOTA cell: "This paper, online, one participant (98.75%, 80 trials); earlier: offline ECoG KWS [5], command-sequence activation [10]". Name Metzger 2022 in the M09 usual-approach line. The `standard` verdict is fine under the "not supported well enough to call" clause, but say that this is the reason.

**14. Soroush 2022 should cite its journal version.**
- Location: ref 9.
- Evidence: Crossref lists the published version: NeuroImage 2023, doi:10.1016/j.neuroimage.2023.119913. The same group also has an NER 2023 overt/mouthed/imagined discrimination paper (doi:10.1109/NER52421.2023.10123716).
- Fix: cite the NeuroImage version, with the bioRxiv as preprint.

**15. Process notes appear in a published JSON field.**
- Location: `<slug>.json` `verification_status`.
- Evidence: "all notes.json quotes found in the source text of the cited wiki folders"; "preprint v1 compared for component dates". Both describe the internal workflow and name internal files. `<slug>.row.json` has no `verification_status`. Nothing similar was found in the .md body, the references or the Appendix beyond the mandated tallies.
- Fix: replace with neutral status values, for example `{"target": "full text, Cell version and bioRxiv v1", "quotes": "verified against source", "dois": "resolved"}`.

**16. The year of [7] is inconsistent.**
- Location: M04 SOTA ("[7] (2025)") against ref 7 ("ICLR 2026, 2026").
- Evidence: arXiv 2511.21740 was first posted 2025-11-21; v5 carries "Published as a conference paper at ICLR 2026". Values checked: Table 6, "BIT (MLP Projector) 16.39% 13.61%", headed "validation WER"; the review's "validation half used for model selection" is accurate and fair.
- Fix: write "(arXiv 2025; ICLR 2026)". Optionally note that the test-set numbers are given only in Fig. 2B.

## Claim check

| Claim | Where checked | Result | Note |
|---|---|---|---|
| 24% / 14% / 33% WER at 50 words (T12/T15/T16) | Cell Results, Fig. 3D; bioRxiv v1 | correct | CIs [18.5,28.0], [9.9,20.2], [21.8,41.1] |
| 26–54% at 125,000 words, T15 and T16 | Cell Results | correct | three sessions, two participants (finding 12) |
| 15 / 29 / 25 evaluation sentences | STAR Methods, Vocabulary | correct | |
| 98.75% (93.23–99.97%), 80 trials, 43.45% WER, one session (t12.2024.12.19) | Results; STAR Methods; Fig. 7E | correct | |
| 10 seeds, 30 test sentences, three participants (M03) | STAR Methods, offline evaluation | correct | 30 per participant (finding 10) |
| Attempted better for T15/T16, on par for T12 (Fig. 3E) | Results | correct | |
| Rescoring only for T15 | STAR Methods, Language model | correct | |
| Only T15 retrained through evaluation | STAR Methods, Session Design | wrong | T16 at 125k too (finding 1) |
| T15 hybrid motoric inner speech and imagined listening | STAR Methods (paper's typo "t15.2025.12.15") | correct | |
| Preference for inner speech; no effort or rate scale | Results; Discussion | correct | |
| Card 90.2% / 9.8% | Card Abstract; Results | correct value | 9.8% is reported, not inferred (finding 5) |
| Wandelt 79% / 23%, 8 items, chance 12.5% | Wandelt Abstract | correct | two-participant version is [concurrent] (finding 7) |
| Angrick: one participant, real-time, not intelligible | Angrick | correct | |
| Zhang 16.39% / 13.61% validation WER | Zhang Table 6; Sec. 4 | correct | [later] correct |
| Proix 13 ECoG patients for task discrimination | Proix Fig. 2 legend; Methods | wrong | 4 (finding 6) |
| Soroush 7 sEEG participants, per-mode detectors | Soroush Methods | correct | |
| Milsap 2019, Luo 2023 descriptions | sources | correct | |
| Appendix tallies (125/69/5/0; 80/16/8/0; 79/9/2/2/0; recalls 1.0/0.5/0.67) | audit JSONs | match audits | denominators are pattern-matched (finding 9) |
| Dating (v1 vs Cell) | bioRxiv v1 text; Crossref | correct | except the M03 year (finding 10) |
| DOIs | Crossref, arXiv API | all resolve | metadata match; Soroush has a journal version |

## Scores

- Procedure: 6/10. The audits, dating and quotes are solid. A known prior that the pattern missed (Moses 2019) was left unread for an `ahead` verdict.
- Final text: 6/10. The numbers are accurate. One factual error on the target sits in the Verdict, the M03 usual approach is misframed, and the published JSON fields are stale.

What holds: every target number, the Appendix dating, the fair use of Zhang's validation figures, and the credit given to the authors' preprint claim and to their concession that M03 is untested online.
