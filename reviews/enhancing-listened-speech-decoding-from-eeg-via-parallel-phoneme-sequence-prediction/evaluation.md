Evaluator: a language model separate from the writer

# Evaluation: Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction

Sources checked: the target (arXiv 2501.04844v1 text in the collection), FESDE (arxiv-2406.08644), SENSE (arxiv-2609.37601, collection v1; arXiv v3 re-checked, Table 1/2 numbers unchanged), Kapoor 2026 thesis (uef-20261375-listenss), MAD (collection copy is arXiv v2; v1 fetched from arxiv.org), NeuSpeech, Gaddy & Klein 2021, Anumanchipalli 2019, NeuroTalk (arxiv-2301.07173), Metzger 2023, the released code (`conformer/conformer/decoder.py`, `models.py`, `train.py`, `config_example.json`, `filelists/n400/`), Crossref for all five DOIs and the arXiv API for all ten arXiv IDs.

What holds up (no change needed):
- At publication the paper was the new best. It uses the same N400 data and the same held-out subjects (the released unseen-subject filelist starts with sub-23). The split sizes match FESDE's 7,200/720/800/80 (the filelists have 7,199/719/799/79 lines because the last line has no trailing newline). MCD is defined by the same Eq. 4, and Mel-Corr is scaled by 100 in both papers. Measuring the gain against FESDE's published best (11.45 dB from PT-AUDIO-EEG-FZ, 14.71 from PT-AUDIO-EEG) is correct and conservative. The paper's own FESDE retrain (11.84 / 13.97) is weaker than every FESDE configuration in FESDE's Table 1. The arithmetic holds: 11.45 − 10.18 = 1.27 and 27.10 − 14.71 = 12.39.
- The phoneme metric is reference-fed (teacher forcing). In `decoder.py` lines 518–539, `next_topk` sets `input_var = targets[:, di]` at every step. `models.get_next_topk` takes top-k over those logits. Sec. 4.B says "given the EEG signals and previous phoneme inputs" and justifies this by error accumulation without a language model. The code and the text agree.
- SENSE's numbers are correct: 10.44 / 31.18 / 1.0186 against 10.52 / 28.29 / 1.1610 on its "Both" split, over five seeds. WER is a fraction, so 1.1610 = 116%, and SENSE notes that "WER may exceed 1 due to insertion errors". The 1.28 dB figure is correct: 11.80 − 10.52.
- The Kapoor numbers 10.19 / 57.20 / 102.50% match the thesis's Table 6.2 and Table 6.4 for the unseen-both split.
- All DOIs and arXiv IDs resolve to the cited titles and authors: 10.1109/ICASSP49660.2025.10887915 (title, five authors, pp. 1-5), 10.21437/Interspeech.2024-223, 10.1038/s41586-023-06443-4, 10.21437/Interspeech.2018-1078, 10.18653/v1/2021.acl-short.23, and arXiv 2406.08644, 2609.37601, 1908.05743, 2406.01512, 2605.31173, 2403.01748, 2001.00501, 2006.01261, 2309.07701, 2501.04844. The thesis title matches its title page.
- Format: English only. Before the Appendix the text has no pipeline words; "wiki" appears only in the reference links. Three `<!--calc-->` markers cover the writer's own arithmetic. The body is under 7,000 characters by the gate's count (7,003 raw from `## Verdict`). `short` has no slot codes. The M12 section targets a named conclusion: the abstract's phoneme-decoding claim.

## Findings

1. **Major. A claim-outrun bullet is factually wrong.**
   - Text at fault: "No configuration leads on both" (M08), and the bullet "'Outperforms previous methods in both modalities' (Abstract): the speech lead is CB-0's and the phoneme lead CB-2's (Sec. 4, Tables II-III)."
   - Evidence: CB-2 alone beats both baselines in both modalities. On speech (Table II), CB-2 scores 11.21 / 11.11 / 11.28 dB against FESDE's 11.84 / 11.76 / 11.65, and 22.33 / 21.97 / 22.20 Mel-Corr against 13.97 / 13.65 / 13.05. It even beats FESDE's published best of 11.45 / 14.71. On phonemes (Table III), CB-2 beats both EEG2TEXT variants in all nine top-k cells. The abstract claim therefore holds for one configuration. What is true is that the best speech and the best phonemes come from different configurations. The authors say this themselves in Sec. IV-C: "We observe a trade-off in performances across modalities as the number of conformer blocks in the phoneme predictor increases."
   - Fix: Delete the bullet, or rewrite it as: the best speech (CB-0) and the best phonemes (CB-2) need different configurations, and the authors say so in Sec. IV-C. In M08, replace "No configuration leads on both" with "CB-2 beats both baselines in both modalities, but at 11.21 dB, against CB-0's 10.18 dB (Tables II-III); the authors report this trade-off (Sec. IV-C)".

2. **Major. The standing changes test condition between "at publication" and "today".**
   - Text at fault (Verdict sentence 1 and `verdict.json` `standing.today`): "today SENSE [later] reaches 10.44 dB and 31.18 on held-out sentences and subjects over five seeds, against 10.52 and 28.29 for its rerun of this model".
   - Evidence: The publication figure (10.18 / 27.10) is the unseen-speech split. The "today" figure comes from SENSE's "Both" split, while the paper's own CB-0 score on that split is 10.29 / 28.34. SENSE Table 1 has a matched row, "Audio": SENSE 10.44 / 28.50 against the FE-Phoneme rerun at 10.73 / 26.53 and FESDE at 11.71 / 19.14. The standing must compare like with like.
   - Fix: Give "today" on held-out sentences: "SENSE reaches 10.44 dB and 28.50 on held-out sentences over five seeds, against 10.73 and 26.53 for its rerun of this model". Optionally add the "Both" row as a second split. Apply the same change to `standing.today` and `standing.basis`. The M02 state-of-the-art line and table cell can keep the "Both" row only if they name the split.

3. **Major. "State of the art today" overlooks better same-split results in the thesis and quotes a row that is not its best.**
   - Text at fault: SENSE is named as state of the art (Verdict, M02 cell), while the Appendix reads "a 2026 thesis on the same splits reports 10.19 dB and 57.20 Mel-Corr on held-out sentences and subjects, with a 102.50% word error rate".
   - Evidence: Kapoor 2026, Table 7.2 (LaBraM full finetuning) reports 9.87 dB / 51.89 on unseen speech and 10.07 dB / 52.21 on unseen both. Table 6.2 reports 10.19 / 57.20 on unseen both. Every one of these beats SENSE's 10.44 / 28.50 (Audio) and 10.44 / 31.18 (Both) on MCD and Mel-Corr. As written, the review names a weaker result as the state of the art without saying why the stronger one is set aside.
   - Fix: Either name the thesis result as the best reported number with its conditions, or state the exclusion in one sentence of the body. Possible reasons: it is a master's thesis; its baseline row copies this paper's numbers and is not rerun; Ch. 7 adds a pretrained EEG foundation model (extra data); and the unseen-subject Mel-Corr of 83.48 is implausibly high. Check the thesis for seeds before calling it a single run. If you exclude it, quote 10.07 / 52.21 (unseen both) or 9.87 / 51.89 (unseen speech) as its best, not 10.19 / 57.20.

4. **Major. MAD's free-running number comes from a revision posted after the target.**
   - Text at fault: "MAD measured that inflation as 6.86 BLEU-1 free-running against 12.93 teacher-forced" (Verdict). The same figure feeds the M12 argument.
   - Evidence: The collection copy is arXiv v2, dated 26 Dec 2025, which is [later]. MAD v1 (3 Jun 2024), the version that was prior to the target, reports "MAD … 10.44" free-running against "MAD w/tf … 12.93" in Table 2. The abstract reads "outperforming the baseline from 5.49 to 10.44". The gap at the target's time was 2.49 BLEU-1, not 6.07. The Gaussian-noise control (3.87) was already in v1. The "inflation" framing has v1 support in the authors' own words: prior work is "dependent on teacher-forcing and disregard[s] the necessity of comparing results with noise-injected inputs, potentially resulting in an inflated assessment of system efficacy".
   - Fix: Use the v1 numbers: "MAD reported 10.44 BLEU-1 free-running against 12.93 teacher-forced and warned that teacher-forced, noise-free evaluation risks 'an inflated assessment' [6]". Alternatively, label 6.86 as the December 2025 revision. Update `claims.md` and `notes.json` to match.

5. **Major. The M12 state-of-the-art cell and line cite a different task.**
   - Text at fault: the M12 table cell "SENSE rerun, WER 1.0186 vs 1.1610, 2026", and the line "SENSE (2026) [later] reruns the N400 models over five seeds and scores the speech with Whisper-large: 1.0186 word error rate, 1.1610 for this paper's model".
   - Evidence: M12 compares how text or phoneme output is scored (with or without reference tokens) and which input controls are used. SENSE's WER is ASR intelligibility of the synthesized audio. It has no phoneme decoding and no noise or null input control (the "shuffled ESC" ablation permutes semantic targets, not EEG). Under the rules, a cell for a different task or condition must be "–". This SENSE figure is also not a free-running phoneme or text result.
   - Fix: Set the M12 cell to "–", or use a later listened-speech text decoder that scores free-running output with a noise control, naming its metric and condition. Keep the SENSE WER only as supporting evidence in the claims-outrun section.

6. **Minor. The SENSE ablation is cited without its split.**
   - Text at fault: "removing the CTC loss from SENSE costs 0.57 dB".
   - Evidence: The full SENSE model in Table 2 scores 9.93 / 32.07, which equals the "Subject" row of Table 1 (9.928 / 32.07). The ablation is therefore on the unseen-subject split, where removing CTC gives 10.50 / 27.24.
   - Fix: Write "removing the CTC loss from SENSE costs 0.57 dB and 4.83 Mel-Corr on held-out subjects".

7. **Minor. The 116% WER is used against this paper alone, and the WER units are mixed.**
   - Text at fault: "decoded speech that a rerun transcribes at 116% word error rate". Elsewhere the review writes "1.0186 Whisper word error rate" and "1.1610".
   - Evidence: The best later system is also above 100% (SENSE 101.86%; thesis 102.50%). SENSE itself writes "Absolute WER values near 1 nonetheless show that intelligibility-level reconstruction from EEG remains an open challenge". This caveat belongs to SENSE's authors and should be credited to them.
   - Fix: Write "116% word error rate (102% for the best later model, which its authors call an open challenge) [3]", and use one unit (%) throughout the text, table and `verdict.json`.

8. **Minor. The M02 usual approach omits neural precedents for phonemic supervision of synthesis.**
   - Text at fault: "On other signals the design is older: ultrasound [7] and EMG [8]."
   - Evidence: Gaddy & Klein 2021, which the review cites as [8], describes its own loss as following "prior work on related tasks of generating speech from ultrasound and ECoG sensors … (Tóth et al., 2018; Anumanchipalli et al., 2019)". Anumanchipalli 2019 uses place-manner targets derived from phonetic labels inside its intermediate articulatory layer. That is an on-path regression target, outside the topic rule, but it is a neural precedent. NeuroTalk (arXiv 2301.07173, Jan 2023) is EEG speech synthesis trained with a CTC loss through a frozen ASR on the generated speech. It uses spoken and imagined EEG and is outside the listened population. Neither changes the "ahead" verdict, which rests on the matched result (rule b), but the sentence implies the design had no EEG or ECoG precedent.
   - Fix: Add "ECoG synthesis used phonetic-feature targets [Anumanchipalli 2019], and EEG synthesis of spoken and imagined speech used a CTC loss through a frozen recognizer [NeuroTalk 2023]; neither puts a phoneme head on a shared encoder", and add both to the Appendix boundary list.

9. **Minor. The code evidence for M12 is stated more strongly than the repository supports, and one code fact is missing.**
   - Text at fault: "the released next_topk routine feeds the reference phoneme at every step (conformer/conformer/decoder.py)".
   - Evidence: No released script calls `get_next_topk` or `topk_search`, and no evaluation script exists. The body should therefore rest on the Sec. 4.B wording, with the code only consistent with it, as `verification_status` already says. Two further points are missing from the review:
     - Training runs the decoder free-running: `models.py` line 399 uses `teacher_forcing_ratio=0.0`. Evaluation feeds reference prefixes. The scored condition is one the model never saw during training.
     - The repository already contains a free-running beam-search path (`set_beam_decoder` / `topk_search`), so a free-running phoneme error rate was computable.
   - Fix: Write "Sec. 4.B scores the next phoneme 'given … previous phoneme inputs', and the released next_topk routine, the only top-k scorer in the code, feeds the reference phoneme at every step". Then add a question for the authors: "Training decodes free-running (teacher_forcing_ratio=0.0) and the repository includes beam search; why was Table III not scored with it?"

10. **Minor. The direction is wrong in a question for the authors.**
    - Text at fault: "why is it below the published 11.45 dB?"
    - Evidence: The retrain's 11.84 dB is higher, which means worse MCD.
    - Fix: Write "why is it worse than FESDE's published 11.45 dB, and even than FESDE's from-scratch VANILLA (11.67 dB)?"

11. **Minor. The matched-comparison sentence hides that FESDE's published best used pretrained modules.**
    - Text at fault: "The sides share data, splits, modules and iterations (Sec. 3.B)… Against FESDE's published best the lead is 1.27 dB".
    - Evidence: The share statement applies only to the paper's retrain. FESDE's best published configurations (-EEG-FZ and -EEG) start from a pretrained EEG module and an LJSpeech VITS speech module (FESDE Sec. 3.2). The target's released config sets `pretrained_audio` and `pretrained_eeg` to empty. The two best FESDE values also come from different configurations.
    - Fix: Add "FESDE's published best uses pretrained EEG and speech modules and takes MCD and Mel-Corr from two configurations, so the 1.27 dB lead is a conservative bar".

12. **Minor. The M02 state-of-the-art cell has no condition.**
    - Text at fault: "SENSE 10.44 dB, 31.18 Mel-Corr, 2026".
    - Evidence: These are held-out sentences and subjects (the "Both" split), averaged over five seeds, whereas the paper's headline is unseen speech. See finding 2.
    - Fix: Write "SENSE 10.44 dB, 28.50 Mel-Corr, held-out sentences, five seeds, 2026", or name the "Both" split explicitly. Revisit the cell after finding 3.

Count: 12 findings (5 major, 7 minor).
