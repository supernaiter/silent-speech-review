Evaluator: a language model separate from the writer

# Evaluation: improvement-to-a-nam-captured-whisper-to-speech-system (doi-10.1016-j.specom.2009.11.005)

Work dir: /home/user/lw/improvement-to-a-nam-captured-whisper-to-speech-system/ (local fallback).

Sources checked: the journal accepted manuscript the writer fetched (HAL hal-00459973v1, sha256 a60969ae..., matches extra.json); the Interspeech 2008 version (wiki isca-tran08_interspeech, sc_text.txt); Speech Prosody 2008 [2] (wiki doi-10.21437-speechprosody.2008-25); Interspeech 2009 [7]; Ardaillon 2022 [6]; Meenakshi and Ghosh 2018 (wiki isca-meenakshi18-whisper2neutral); Crossref for every DOI cited. Version note: the wiki folder doi-10.1016-j.specom.2009.11.005/source holds the Interspeech 2008 HAL copy (hal-00333288), not the journal; the writer correctly used the journal manuscript instead and recorded URL and sha256.

Numbers verified as correct against the journal: 9.15 / 9.17 / 10.90 (Table 2), the 0.48-point maximum mixture spread within a row (PCA window 2: 10.77 vs 10.29), 6.83 -> 7.34 dB (Table 3, LDA, 16 mixtures), 6.8% vs 9.2% (Table 1), 8.45% / 8.05% (Table 4), 7.01 dB at w = 0.25 and 5.99 -> 5.77 dB, 12.95% video-only (Table 5), F = 1.23 p < 0.303, 36.21% / 23.84%, F = 2.62 p < 0.079, 11.67% -> 39.83% (Sec. 5.3.4), the quotes "significantly higher", "significantly helps", "very significant", "significant improvement", "all parametric streams"; "slight improvement" and F = 23.41 / 74.89 in [2]; "accurate but unpractical", 5.69 -> 5.56 dB and 36.31% in the 2008 version; [7] 5.99 -> 5.77 and 6.58 -> 6.4 dB; [6] "above 91%" on the central 50% of frames. All eight DOIs match title, venue and year in Crossref. Body 6,820 characters; no CJK; no banned wording before the Appendix.

## Findings

1. **Major — standing "today" rests on a false absence claim, and the "prior best" figure is mis-attributed.**
   Text: "no later study reports this measure (Appendix), so it has no comparator today" (Verdict; also verdict.json `standing.basis`: "no later study reports F0 difference on whispered input"; M06 State of the art: "No later study reports F0 difference on whispered input").
   Evidence: Meenakshi and Ghosh, "Whispered speech to neutral speech conversion using bidirectional LSTMs", Interspeech 2018, doi:10.21437/Interspeech.2018-1487 — a candidate the writer's own population includes as [later] — defines "percentage change in the predicted and the original pitch" as the mean over voiced frames of |f0_o - f0_p| / f0_o x 100, computed from whispered input. It is reported per subject (six speakers, four folds, with standard deviations) in Fig. 6A, on a log scale. This is in substance the target's normalized F0 difference. It is not a matched comparator: a different corpus and microphone, a log-scale plot only, and no numeric table. But it is a later study that reports the measure. Separately, `standing.prior_best` attributes "10.90% for the same group's earlier system" to [@tran2008predicting], yet [2] gives its F0 error only as a plot (Fig. 3) plus correlation coefficients (Table 2: 0.493-0.499 test). The figure 10.90% first appears in the target itself (2008 version, Table 1; journal, Table 2) as an in-paper baseline.
   Fix: Change the Verdict to say that the 9.15% improves on the authors' own baseline (10.90%, their [concurrent] Speech Prosody system re-run in Table 2), and that no earlier publication reports this measure numerically. For today, cite Meenakshi and Ghosh 2018 as [later] work that reports the same voiced-frame percentage F0 difference on whispered input, but only as a log-scale plot, on six other speakers and a different microphone, so it is not like-for-like. Set `standing.today` to say that. Attribute 10.90% to the target's Table 2, not to [2].

2. **Major — a [concurrent] paper is counted among the "seven earlier converters", and M06's "ahead by result" rests on it.**
   Text: "Both changed components are ahead of the seven earlier converters" (Verdict); "Of 7 earlier converters ..., 2 predict F0 ... the authors' own split ... [[2]] [concurrent]" (M06 Usual approach); "Verdict ahead, by result on the same speaker and by design" (M06); table "of 7 prior (2)"; Appendix "prior = first public before 2008-03 plus the authors' Speech Prosody paper of 2008-05".
   Evidence: Speech Prosody 2008 was held 6-9 May 2008 (Crossref issued 2008-05-06), and the target was first public at Interspeech 2008 on 22 September 2008. That is 4.5 months apart, inside the ±6-month window, and the review's own reference list labels [2] [concurrent]. Rule 7 and the eval rules require `ahead` to be judged against prior work only. Without [2], 6 prior converters remain, and only Toda and Shikano 2005 [3] predicts F0 from the input (90 ms PCA segment). The 10.90% baseline that the "by result" claim beats is [2]'s system.
   Fix: Take [2] out of the prior denominator in both topics: M06 becomes F0 predicted from the input 1 of 6 prior (Toda 2005), and M05's denominators change too (see finding 4). Keep M06 `ahead` by design only: no prior F0 predictor used more than 90 ms. Either drop "by result on the same speaker" or restate it against the prior design. The target's Fig. 4 and [2]'s Fig. 3 show the split system beating Toda's original joint GMM on this corpus, but only as plots, and the window comparison in Table 2 is within the authors' own system. Remove the "plus the authors' Speech Prosody paper" exception from the Appendix rule, or justify it explicitly while still labelling the paper [concurrent] in the counts.

3. **Minor — the M05 sensor cell asserts a NAM microphone for the Japanese corpus, which the paper does not state and which the review itself asks about.**
   Text: table "NAM microphone plus 142 face beads (Japanese corpus)"; slots.json M05 choice; JSON `en.sensor`; versus Questions "Which microphone recorded the Japanese whisper of the audiovisual corpus (Sec. 5.1)?".
   Evidence: Journal Sec. 5.1 says only that the bead positions were captured "in synchrony with the acoustic signal sampled at 16000 Hz". The 2008 version (Sec. 4.1) and [7] (Sec. 3.1) give no microphone either.
   Fix: Change the cell to "Whispered audio (microphone not stated) plus 142 face beads (Japanese corpus)". Keep the question.

4. **Minor — the "one sensing channel, 6 of 7" count misclassifies Ouisper.**
   Text: "6 of 7 earlier converters use one sensing channel, ... articulatory and lip signals with no acoustic input [[4]]"; Appendix "articulatory or lip signals only 3 (Kaburagi 1998, Ouisper 2007, Toda, Black and Tokuda 2008)".
   Evidence: Ouisper [4] combines an ultrasound probe and an optical lip camera, which is two sensing channels, as the review's own reference note says ("ultrasound and lip video"). Engwall 2005 [5] is also multi-channel. With [2] removed (finding 2), the prior population is 6, and 4 of 6 use a single channel: Toda 2005, Nakagiri 2006, Kaburagi 1998, and Toda, Black and Tokuda 2008.
   Fix: Recount as "one sensing channel, 4 of 6 prior; two multimodal articulatory systems without acoustic input (Ouisper, Engwall)". Update the table count, slots.json (n = 6, matched = 4) and extra.json. The M05 verdict is unaffected: 0 of 6 add face motion to an unvoiced acoustic input.

5. **Minor — the M06 split of the 7 is misreported in the body.**
   Text: "the other 5 predict no F0 or take it as input (Appendix)".
   Evidence: The audit and the Appendix give 4 with no F0 prediction or F0 given as input, and 1 not classified (Toda, Black and Tokuda 2008).
   Fix: Write "4 predict no F0 or take it as input and 1 cannot be classified". After finding 2 this becomes 1 / 4 / 1 of 6.

6. **Minor — "The F0 gain belongs to the window, not to LDA" overstates the null.**
   Text: Verdict "The F0 gain belongs to the window, not to LDA: at equal window LDA moves the error from 9.17% to 9.15%".
   Evidence: In Table 2, 9.17% is PCA with 16 mixtures and 9.15% is LDA with 8 mixtures. At equal mixtures in the 450 ms row, LDA vs PCA is 9.44 -> 9.15 (8), 9.17 -> 9.22 (16), 9.32 -> 9.25 (32) and 9.31 -> 9.37 (64). In the 90 ms row LDA is lower at every mixture count, by 0.11 to 0.36 points (for example 10.90 -> 10.58 at 16). So LDA helps a little at short windows and not at long ones. The 9.17 vs 9.15 comparison is the authors' own (Sec. 4.5.1, "does not significantly improve").
   Fix: Write "Most of the F0 gain comes from the window: ... LDA lowers the error by at most 0.36 points at 90 ms and by nothing consistent at 450 ms<!--calc-->", and credit the 9.17/9.15 comparison to the authors.

7. **Minor — the window length is given from the journal only, though standing and novelty are dated to the 2008 version.**
   Text: "a 450 ms F0 input window (M06)"; table "F0 from 450 ms LDA segment".
   Evidence: The first public version (Interspeech 2008, Sec. 3) describes the same frame-interval sweep with the same 10.90 -> 9.15 result as running "from the phoneme size (~100 ms) to the syllable size (~350 ms)". The journal (Sec. 4.5.1) calls the same setting "90 ms" to "450 ms".
   Fix: Add one clause, e.g. "the largest window (frame interval 5; about 350 ms in the 2008 version, 450 ms in the journal)", so that the first-public claim matches the first-public text.

8. **Minor — the Verdict states as fact what the Questions section asks.**
   Text: Verdict "depend on a weight picked on the 40 test sentences (Tables 4 and 5)"; Questions "Were the visual weight and dimension chosen on the 40 test sentences?".
   Evidence: Sec. 5.3.1 says only that the weight was "empirally set at 0.25". No development set is described, and every weight is reported only on the 40-sentence test set (Sec. 5.3). The selection on test data is a well-founded inference, but the paper does not state it.
   Fix: Write "depend on a weight that, with no development set described, was chosen among results reported on the 40 test sentences".

9. **Minor — the authors' own disclosure is presented as the review's finding.**
   Text: "The voicing network is not new here: the same 6.8% against 9.2% voicing error and the same listening statistics ... appeared four months earlier [[2]]".
   Evidence: Journal Sec. 4 opens with "This section is described in more details in Tran et al. (2008)."
   Fix: Credit the authors: "As the authors note (Sec. 4), the voicing network and its listening test come from [2]; ...". Also write "four and a half months" or "in May 2008".

10. **Minor — a prior converter outside the collection is missing from the population.**
    Evidence: Denby, B., Stone, M., "Speech synthesis from real time ultrasound images of the tongue", Proc. ICASSP 2004, doi:10.1109/ICASSP.2004.1326078 (Crossref confirmed). It is a pre-2008 converter from silent articulatory input to audible speech, it fits the review's inclusion rule, and it uses a single sensing channel. It does not flip either verdict: it has no face motion with acoustic input and no long F0 window. It does change the denominators.
    Fix: Add it as a prior, either with no source text or read from the publisher; classify its F0 handling; update the counts in the Appendix, the table and slots.json.

11. **Minor — the row JSON carries wrong "Not stated" fields.**
    Text: `en.speaker: "Not stated"`, `en.mode: "Not stated"`, `en.session: "Not stated"` in improvement-to-a-nam-captured-whisper-to-speech-system.json.
    Evidence: Sec. 4.1 names "a native male speaker of French" and Sec. 5.1 "a native Japanese speaker". The mode is whisper captured by a NAM microphone (French corpus).
    Fix: Set speaker to "Speaker-dependent; one French male and one Japanese speaker", mode to "Whispered (unvoiced)", and session to "–".

12. **Minor — an Appendix count sits under the wrong topic.**
    Text: In the M05 entry, "7,345 unique studies slot-filled for M06 in the earlier topic table".
    Evidence: This is the M06 topic-table total. It also has no bearing on the M05 population of 78.
    Fix: Move the count to the M06 entry, or delete it.

Checked with no finding: the M05 first demonstration. No converter before 2008-03, in the collection or in the target's reference list, adds face or lip motion to an unvoiced acoustic input. Heracleous et al. 2009/2010 is later and is recognition only. Milner and Almajai 2007 works on noisy voiced speech. Engwall 2005 adds measured pitch to articulation, not to an unvoiced signal. The review states a repetition for the spectral gain: the same direction in the 2008 split, and every weight of 0.75 or more beats audio-only at dimension 20. Labels and DOIs for [1]-[9] are correct, and [7] is correctly [later] (September 2009).

Count: 12 findings (2 major, 10 minor).
