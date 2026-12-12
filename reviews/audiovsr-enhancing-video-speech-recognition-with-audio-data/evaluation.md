Evaluator: a language model separate from the writer

# Evaluation: AudioVSR (EMNLP 2024, acl-2024emnlp858-audiovsr)

Source checked: the wiki source text is the EMNLP 2024 proceedings article (pp. 15352-15361), the target itself. Comparators checked against their own text: RAVEn (arXiv 2212.06246, Table 2), Lip2Vec (2308.06112), USR 2.0 (2602.19316, Tables 2 and 7), USR (2411.02256), OpenSR (2306.06410, Table 2), SynthVSR (2303.17200, Tables 2-3), u-HuBERT (2207.07036, Tables 2, 3, 15), He et al. 2023 (Sensors), Zinonos et al. 2023 (2303.09455), MixSpeech (2303.05309), Kim et al. 2024 (2401.09802). BRAVEn (arXiv 2404.02098 v1, submitted 2 Apr 2024) was fetched from arXiv. All 10 DOIs resolve to the stated titles and pages. All 12 arXiv ids match their titles. Body length under the gate's count is 6,951 characters. No banned wording found in the .md, verdict.json, slots.json or <slug>.json.

## Findings

1. **major. Standing misses BRAVEn, and "the same labelled hours" leaves out the condition that decides the comparison.**
   Text: "today the same labelled hours give 21.5% [[4]] [later]" (Verdict, also `short` and `standing.today`).
   Evidence: BRAVEn (Haliassos et al., ICASSP 2024, arXiv 2404.02098, first public 2024-04) is a prior. Its table gives LRS3 VSR at 433 labelled hours as follows: 26.6% with 1,326 unlabelled hours (1,759 in total), no self-training and no LM; 23.6% with 2,649 unlabelled hours and no self-training; 20.9% with self-training and no LM; and 20.1% with an LM. USR 2.0's Table 7 lists the same "BRAVEn w/ ST 433 2,649 ✓ 20.1". So a prior result at the same labelled hours (20.9% without an LM) was already better than the "today" figure of 21.5%. The writer's matched condition is correct: 433 labelled hours, LRS3 plus English VoxCeleb2 (1,759 h), no LM. Under that condition RAVEn's 24.4% remains the best prior and USR 2.0 Large's 21.5% the best today. The prose, however, states only the labelled hours.
   Fix: in the Verdict, `short` and `standing`, write "433 labelled and 1,759 total pre-training hours, no language model" for both the prior and today. Add BRAVEn [prior] to the standing basis: 26.6% at matched data without self-training (AudioVSR's 26.0% is level with or ahead of it), and 20.9% / 20.1% with 2,649 unlabelled hours, which is a different condition. USR [concurrent, 2024-11] can be named at 22.3% (Large, LRS3+Vox2, as listed in USR 2.0 Table 2).

2. **major. The zero-shot standing and the blanket rejection of the state-of-the-art claims ignore the paper's own AVSR row.**
   Text: "zero-shot on LRS2 it trails the same group's OpenSR" and "The claims of three new state-of-the-art results ... fail against work the paper cites or tabulates" (Verdict). Also "The state-of-the-art claim of Sec. 1 is contradicted by Table 2, where OpenSR leads in lip reading".
   Evidence: Table 2 has two rows for each system: "Opensr ✓ ✓ ✓ 6.3" and "Our Method ✓ ✓ ✓ 5.4". With audio-only training and audio-visual inference, AudioVSR leads OpenSR by 0.9 points. Sec. 4.3 claims to surpass the comparator "in Audio-Visual Speech Recognition (AVSR)". The zero-shot claim is therefore half-supported in the paper's own table, even though audio dominates that test.
   Fix: say that the zero-shot lead holds only for AVSR (5.4% vs 6.3%, where audio carries the result) and fails for lip reading. Narrow the Verdict sentence to "the lip-reading state-of-the-art claims (zero-shot and full-shot) and the cross-language claim fail". Keep the AVSR caveat that audio is present at test.

3. **major. The "tables disagree" finding and the matched-hours comparison with OpenSR misread Table 1's setting.**
   Text: "The tables disagree: 40.8% (Table 1) against 39.8% (Table 2) for audio-trained lip reading on LRS2". Also "The paper's 40.8% (29 hours) and 37.6% (224) trail OpenSR's 39.2% and 36.0% at the same LRS2 audio hours". The M12 cell says "tables disagree".
   Evidence: Table 1 is the data-inflation experiment. Its rows train on video: "Authentic data (hrs)" means recorded LRS3 video (30 or 433 h), and "Synthetic data (hrs)" means Wav2Lip video rendered from LRS2 audio (29 or 224 h). Row II, with synthetic video alone, gives 109.2. Table 2's AudioVSR row has training ticked only under "a" (audio). These are two different methods, so 40.8 against 39.8 is not a contradiction. The real conflict is between Table 2 (39.8%) and Table 5 Exp. I (25.0%). Both are audio-only fine-tuning tested on LRS2 video. The same comparison also means AudioVSR's Table 1 rows use 30 or 433 h of labelled LRS3 video that OpenSR's zero-shot rows do not use. The conditions are therefore not matched, but in AudioVSR's favour, so "trails" holds a fortiori.
   Fix: change the claims bullet to "Table 2 (39.8%) and Table 5 Exp. I (25.0%) report audio-only fine-tuning tested on LRS2 video and differ by 14.8 points<!--calc-->". Keep 40.8 against 39.8 only as two methods. In M03, add "although AudioVSR also trains on 30 h / 433 h of labelled LRS3 video". Optionally note that 25.0% equals OpenSR's full-shot LRS2 result (224 h video + 224 h audio, OpenSR Table 2), and add this to the questions.

4. **minor. The multilingual population omits a prior cross-family decoder.**
   Text: "12 of 22 earlier multilingual lip-reading and audio-visual decoders span two or more language families".
   Evidence: Kim et al., "Efficient Training for Multilingual Visual Speech Recognition" (arXiv 2401.09802, 2024-01, prior) is in the wiki. It pre-trains one VSR model on nine languages including Arabic ("En, Es, It, Fr, Pt, De, Ru, Ar, El"). The audit's candidate list excludes it as "the target" and bins it as later. Both labels were carried over from another review's key, not decided for this target.
   Fix: include it as a prior: 13 of 23 span two or more families. Its pre-training is unit-to-text, not self-supervised, so the "2 with self-supervised pre-training" count stays.

5. **minor. The rejection of "first to consider language families" is attributed to the wrong sources.**
   Text: "... and of being the first to study language families fail against work the paper cites or tabulates (Appendix)".
   Evidence: the work that already studied language relatedness in visual speech pre-training is Zinonos et al. 2023 ("using languages which are more similar yields better results"). The target does not cite it. The Appendix only gives counts and contains no such argument.
   Fix: "the first-to-study-families claim fails against Zinonos et al. [7], which the paper does not cite". Drop "(Appendix)" or point to the M03 section.

6. **minor. The Sec. 4.3 quote is attached to the wrong table.**
   Text: "Sec. 4.3 calls the Table 2 result 'on par with (Shi et al., 2022)', but the system there is OpenSR."
   Evidence: the sentence reads "As shown in Tab. 1, our approach achieves performance on par with (Shi et al., 2022) in VSR and surpasses it in AVSR". Table 1 contains neither Shi et al. nor any AVSR result. Only Table 2 has a VSR/AVSR comparison, and that comparison is with OpenSR.
   Fix: "Sec. 4.3 cites Tab. 1 for a VSR and AVSR comparison with Shi et al. (2022); Table 1 has neither, and the only such comparison (Table 2) is with OpenSR."

7. **minor. The description of the Fig. 2 repetition is wrong.**
   Text: "repeated only through four random samplings at 50% (Fig. 2)".
   Evidence: the Fig. 2 caption reads "We tested ... 10%, 30%, 50%, and 70%. For each proportion, We randomly selected features four times". Only the improvement claim is stated for 50%.
   Fix: "four random samplings at each of four ratios, with an improvement in all four only at 50% (Fig. 2)".

8. **minor. The u-HuBERT figure is a standard deviation, not a spread.**
   Text: "the 0.29-point spread u-HuBERT reports over five LRS3 lip-reading runs [[10]]".
   Evidence: u-HuBERT Table 15 gives "29.57 ± 0.29". This is the mean ± standard deviation over five fine-tuning runs of a model fine-tuned on 433 h of audio-visual speech, tested on video.
   Fix: "a standard deviation of 0.29 points over five fine-tuning runs (V-WER, u-HuBERT Table 15)".

9. **minor. The M03 state-of-the-art table cell mixes two conditions.**
   Text: "16.9% LRS3 with generated video and LM [[9]]; 21.5% at 433 h [[4]]".
   Evidence: 21.5% uses no generated video, and 16.9% uses 3,068 labelled hours. For the label-matched condition the review itself argues, the relevant generated-video figure is SynthVSR Base at 28.4% (438 labelled hours, no LM, 3,652 synthetic hours). AudioVSR's 26.0% is lower than that figure, with a larger encoder and different pre-training.
   Fix: keep one condition per cell. For example: "16.9% with generated video, 3,068 labelled h and LM [9]; at ~433 labelled h without LM, 28.4% [9]". Move the 21.5% figure to the prose.

10. **minor. The pseudo-labelling comparison needs its condition.**
    Text: "RAVEn moving from 27.8% to 24.4% [[2]]".
    Evidence: the figures are correct (RAVEn Table 2, Large, 1,759 h unlabelled, 433 h labelled, no LM). AudioVSR's pre-training data for Table 4 are not stated; Sec. 4.4 says "Indo-European dataset exceeds 1700 hours". The match is therefore an inference.
    Fix: add "at the same 1,759 pre-training hours, assuming AudioVSR's Sec. 4.4 pre-training applies to Table 4".

Checked and correct: 26.0 / 28.6 / 32.1 (Table 4); the 2.6-point and 9% relative gain; 43.3 → 40.8 against the text's "2.3%"; 132.9 / 50.6 / 25.0 / 25.6 (Table 5); 61 h and "exceeds 1700 hours"; the quote "no video data in the target domain is involved in the training phase"; OpenSR 39.2 / 36.0 at 29 / 224 h; OpenSR missing from the target's reference list; Table 4 rows I-IV matching SynthVSR Table 2 (33.6, 31.5, 30.7, 26.9, with Auto-AVSR 19.1 and SynthVSR 16.9 also listed there); He et al. VO 55.0 → 61.5 with Wav2Lip (no help); u-HuBERT 39.4% with LibriSpeech fine-tuning; Lip2Vec 26.0; Zinonos 15.8 vs 22.6 CER; MixSpeech CMLR 11.1%; the tallies of 9 of 496 (5 + 1 + 3, every inclusion listed) and of 12 of 22 apart from finding 4; the authors' two-family limitation (Sec. 5); the SynthVSR DOI 10.1109/CVPR52729.2023.01803 (Crossref: SynthVSR, pp. 18806-18815; .01806 is "Post-Processing Temporal Action Detection").

Count: 10 findings (3 major, 7 minor).
