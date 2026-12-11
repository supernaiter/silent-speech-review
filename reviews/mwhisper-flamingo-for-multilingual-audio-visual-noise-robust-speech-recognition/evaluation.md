Evaluator: a language model separate from the writer

# Evaluation: mWhisper-Flamingo (arXiv:2502.01547)

Files evaluated: the slug's `.md`, `.json`, `.slots.json`, `verdict.json`, `extra.json`, `notes.json`, `.plan.json`, `claims.md`, and the M03 audit. No `linkedin.txt` in the work dir, so there was nothing to check there.

Gate run by the evaluator: check_review.py gives 0 FAIL, 0 WARN, body 6,914 characters (within 2,500-7,000).

Version: the source is arXiv v3. I checked arXiv v1 (3 Feb 2025): its Table I is the same (20.4 / 20.1 / 26.4), so the standing at first public is unaffected.

What holds up:
- The table numbers checked out: Tables I, II, III, A2; XLAVS-R Table 2, noisy AV 23.9 / 23.5 / 24.6 / 26.1; MoHAVE Table 7, 29.2.
- The averages are right: 34.6, 24.5, 28.8, about 21, 6.0 points / 23%, 18%.
- Prior, concurrent and later labels are right. Dates checked on arXiv: XLAVS-R 2024-03-21, Fast Conformer 2024-03-14, Whisper-Flamingo 2024-06-14, MoHAVE 2025-02-11 (concurrent).
- All six DOIs resolve to the right titles.

On the specific question of a later lower result: I searched the collection's later MuAViC users and the web. None reports a clean 8-language non-English average below 20.4%. The collection's later MuAViC users checked were:
- Zero-AVSR (2503.06273, concurrent): 29.9% non-English, recomputed from its Table 2 <!--calc-->.
- MoHAVE / the Kim 2025 dissertation: 29.2%.
- CoGenAV, MTC-AVSR (En-X translation only), M2S-AVSR, 2609.31961 (Spanish only).

"No later study reports lower" therefore stands.

## Findings

1. **Major. The standing leaves out the strongest prior result on the same test set.**
   - Text at fault: "was a new best for audio-visual models fine-tuned on the corpus's 1,141 hours, against 26.4% for XLAVS-R 2B" (Verdict, first sentence; also `standing.prior_best` in verdict.json and `short`).
   - Evidence:
     - Table I of the target lists Whisper large-v2 zero-shot at 21.3% non-English average on the same clean MuAViC test. Whisper (2022) is prior work and uses no MuAViC data at all.
     - The headline 20.4% is only 0.9 points better <!--calc-->, from one run. Whisper large zero-shot is better than mWhisper-Flamingo Medium on German (20.1 vs 22.0) and Greek (12.7 vs 14.0).
     - On the high-resource average, the prior Fast Conformer with extra videos reaches 9.7% against 10.1% here (Table I). The authors concede this ("except Fr and Pt", §III-B).
     - The 26.4% comparator is reached only by restricting the setting to "audio-visual, fine-tuned on 1,141 h". That restriction is legitimate, but it hides that the best prior number on this test is 21.3%.
   - Fix:
     - Keep "new best among audio-visual models fine-tuned on MuAViC (20.4 vs 26.4%)".
     - Add in the Verdict and in `standing.basis`: "on the same clean test, the off-the-shelf audio-only Whisper large-v2 scores 21.3% zero-shot (Table I), 0.9 points behind, and this paper's own audio-only fine-tuned Whisper medium scores 20.1%". Add the Fast Conformer 9.7% high-resource caveat.
     - Rewrite `short` so the reader learns that the margin over off-the-shelf Whisper is under one point.

2. **Major. The M03 "ahead (by result on the matched task)" is worded against the review's own evidence and bundles two designs.**
   - Text at fault: "It is ahead by result on the matched task, data and test", followed in the next sentence by "The sides are not label-matched: Whisper brings 680k hours of transcribed audio".
   - Evidence:
     - The comparison matches fine-tuning videos and test, not training data. The review says so itself.
     - The paper's own audio-only fine-tuned Whisper (20.1%) beats the audio-visual model (20.4%), and Whisper medium zero-shot (22.9%) already beats XLAVS-R 2B. So the clean result says nothing about the visual pathway or the fusion design.
     - Decoder modality dropout, the other half of the M03 cell, shows no clean gain at all: the authors state "performance differences between models in the clean results were minor" (§III-D). In noise it trails XLAVS-R.
     - Against prior work, the `ahead` is still defensible. It is a 6.0-point margin over XLAVS-R 2B on the same test and fine-tuning set, and it is also a first demonstration: no prior multilingual lip-based recognizer initialises from Whisper. But it is ahead for the initialisation only, and the margin over off-the-shelf Whisper is 0.9 points (finding 1).
   - Fix:
     - Replace the sentence with: "It is ahead as the first multilingual audio-visual recognizer initialised from Whisper, and by result over earlier audio-visual systems on the same fine-tuning videos and test (26.4 to 20.4%). The gain comes from Whisper's transcribed-audio pretraining, not from video: the audio-only fine-tuned model scores 20.1%."
     - In the table's M03 "This paper" cell, make clear that `ahead` rests on the initialisation and that the dropout alone is standard. The text already says this; the table cell does not.

3. **Minor. AV-HuBERT (ICLR 2022) is counted in a multilingual population that excludes English-only systems.**
   - Text at fault: "Three of the 20 use modality dropout, all before fusion into one encoder: AV-HuBERT [[6]], XLAVS-R and Fast Conformer". The Appendix also says "English-only systems the target cites are excluded by the setting rule".
   - Evidence:
     - arxiv-2201.02184 trains and tests on English LRS3 only. Its multilingual remark (Sec. 6) is a future-work statement, and the target cites it as [18], an English system.
     - The audit lists it among the 15 "none of these" priors.
     - Its multilingual use is MuAViC (arxiv-2303.00628), which the audit labels "no modality dropout stated", although MuAViC fine-tunes AV-HuBERT with its recipe.
   - Fix: either drop 2201.02184 from the population (19 prior studies; dropout 2 of 19; usual approach 14 of 19), or relabel MuAViC as inheriting AV-HuBERT's modality dropout and cite MuAViC instead of AV-HuBERT. Update the `.slots.json` counts (`n`, `matched`), the table and the Appendix to match.

4. **Minor. "15 start from no pretrained audio model" is wrong for systems built on AV-HuBERT.**
   - Text at fault: the M03 "Usual approach" line, and the table cell "No pretrained audio initialisation".
   - Evidence:
     - The MuAViC baseline and Intuitive Multilingual fine-tune pretrained AV-HuBERT, which includes a self-supervised audio stream.
     - The audit's own label is "AV or visual self-supervised encoder, English lip-reading transfer, or from scratch".
   - Fix: "15 start from an audio-visual or visual self-supervised encoder or from scratch, none from a large ASR model or an audio-only self-supervised model".

5. **Minor. The "all languages" overreach is stated imprecisely in the Verdict, and stronger counterexamples are left out.**
   - Text at fault: "Gains 'on all languages' in noise fail for Arabic (Table II)."
   - Evidence:
     - Arabic fails only for the small model (101 vs 101, -0.8% relative). The medium model improves Arabic from 96.4 to 95.3 (Table II).
     - Table A2 (medium) has clearer reversals for French: Babble (LRS3) at 10 dB 12.4 vs 12.7, Speech (LRS3) at 5 dB 12.9 vs 13.2, Babble (MuAViC) at 10 dB 12.6 vs 12.7, Music+Natural at 10 dB 11.8 vs 12.1 (fine-tuned Whisper vs mWhisper-Flamingo).
     - Spanish Speech at 10 dB is also a reversal: 8.9 vs 9.0.
     - These contradict "consistently outperforms audio-only Whisper on all languages in noisy conditions" (Abstract).
   - Fix: "Gains 'on all languages' in noise fail for Arabic with the small model (Table II) and for French at 5-10 dB in several noise types (Table A2)."

6. **Minor. An inference is marked as arithmetic, and the noisy comparison is attributed to one cause.**
   - Text at fault: "the training noise is the likelier cause of the gap <!--calc-->". Also in the Verdict: "in babble from the same corpus at 0 dB it stands below that prior".
   - Evidence:
     - `<!--calc-->` is meant for the reviewer's arithmetic, not for causal judgments.
     - XLAVS-R states 0 dB only for training noise (Sec. 4, "Noise Augmentation"). Its test SNR comes from MoHAVE's table caption, as `verification_status.open_items` itself notes.
     - The scorers also differ. XLAVS-R applies the Whisper text normalizer (Sec. 4). The target lowercases and strips punctuation except apostrophes (§III-A).
   - Fix: "a plausible cause is the training noise …" without `<!--calc-->`. Add "at 0 dB as reported by MoHAVE" for the XLAVS-R test condition, and name the scorer difference as a second unresolved factor.

7. **Minor. The scorer difference between papers is not raised for the clean standing either.**
   - Evidence:
     - The same Whisper large-v2 on the same clean MuAViC test is 21.3% non-English in the target (Table I) but 28.2% in MoHAVE's re-run (dissertation Table 4.7).
     - Fast Conformer reports Whisper Large at Es 7.6 / Fr 9.4 / It 8.7 / Pt 11.3 (Table 4), against 8.9 / 14.5 / 10.2 / 11.7 in the target.
     - So text normalisation and the language-token or decoding setup move WER by several points between papers. The 6-point margin over XLAVS-R probably survives, but it is a cross-paper comparison of copied numbers.
   - Fix: add one item under "Where the claims outrun the evidence", or extend the Questions: whether the language token is forced at inference (Fig. 1 shows a language token in the input), and which normaliser is used compared with the Whisper normaliser that XLAVS-R uses.

8. **Minor. Process vocabulary appears before the Appendix.**
   - Text at fault: "Of 20 earlier multilingual lip-reading and audio-visual recognition studies with source text" (M03 "Usual approach").
   - Fix: "Of 20 earlier multilingual lip-reading and audio-visual recognition studies," and leave the denominator detail in the Appendix.

9. **Minor. A concurrent multilingual Whisper-with-lips work is not named.**
   - Prajwal, Afouras and Zisserman, "Speech Recognition Models are Strong Lip-readers" (Interspeech 2024, doi:10.21437/Interspeech.2024-2290, concurrent).
   - It maps lip sequences into a frozen multilingual Whisper for visual spoken-language identification. The audit lists it as concurrent, but the M03 text does not mention it. It does not undo "first Whisper-initialised multilingual AVSR" (it is language identification, not recognition, and concurrent), but it is the closest concurrent use of multilingual Whisper with lip input.
   - Fix: one clause in M03, labelled [concurrent], or a mention in the Appendix.

10. **Minor. A reference is missing its pages.**
    - Ref 7 (Whisper-Flamingo, Interspeech 2024) has no page range. Crossref gives 2420-2424.
    - Fix: add the pages in the `.md` and the `.bib`.

Count: 10 findings (2 major, 8 minor).
