Evaluator: a language model separate from the writer

# Evaluation: vision-based-silent-speech-recognition-using-hybrid-3d-cnn-and-bi-lstm-architecture

Work dir: /home/user/lw/vision-based-silent-speech-recognition-using-hybrid-3d-cnn-and-bi-lstm-architecture/ (storage fallback). Target text: wiki papers/doi-10.64388-irev9i6-1713196/source/sc_text.txt plus PDF p. 2301 (Table I is an image; I checked its rows: HMM 38.5/22.1, 2D-CNN+LSTM 23.8/12.3, 2D-CNN+Bi-LSTM 21.4/10.8, 3D-CNN+LSTM 19.2/9.1, proposed 17.06/7.12). Gate rerun: check_review.py gives 0 FAIL, 1 WARN (read budget), body 6,731 characters.

Checked and correct: all quotes ("superior performance", "speaker-independent partitioning", "3D-CNNs followed by Bi-GRUs and CTC loss", "intrinsic visual ambiguity limit", "significantly simplify the recognition task", 30-40%); M03/M05/M13 facts (70 epochs, MediaPipe 96 x 96 grayscale, 8.2M parameters, 12/40 FPS); LipNet 11.4/13.6/26.7% WER and 6.7% CER; Margam 8.6%/1.3%; Jeon 5.059%/1.011%; arithmetic 3.46, 0.42, 2.2 points, 3.4 times, 55.7%; 20.3/11.1/28.3% match Table I. DOIs: target, Jeon (Sensors 22(1) 72, online 2021-12-23), Metipatil (CSEIJ 15(1) 83-93) and arXiv ids match their titles.

## Findings

1. **major — the headline figures are an earlier paper's figures, and the review does not say so.**
   Text at fault: Verdict sentence 1, "the paper's 17.06% word error rate on held-out GRID speakers [[1]] was below the best earlier ...". The same claim appears in `standing`, `short`, M06 "State of the art" and M12.
   Evidence: Khatiwada, Pokharel, Rawal, Maharjan, "Lip Reading Using Convolutional Neural Networks", *Journal of Engineering Issues and Solutions* 4(1), 187-198, doi:10.3126/joeis.v4i1.81574. It was accepted on 2025-07-12 and published on 2025-07-21 according to Crossref, about five months before the target (IRE 9(6), December 2025; Crossref date 2025-12-31). Its Sec. 3.3.3 and Abstract report "Average WER: 0.1706" and "Average CER: 0.0712" on "50 samples of unseen speaker data".
   - **Same figures.** These are the target's 17.06% WER and 7.12% CER, identical to four significant figures in both metrics.
   - **Different authors.** Khatiwada et al. are at Khwopa College of Engineering, Nepal. The target's authors are at KCC Institute, Greater Noida.
   - **Different system and protocol.** Khatiwada et al. describe Conv3D layers of 128, 256 and 75 filters, two BiLSTM layers, a 41-unit softmax, "categorical cross-entropy" and 50 epochs. They train on 2 speakers with an 80:20 split and test on one held-out male speaker. The target describes 64/128/256-filter blocks, one BiLSTM layer, CTC and 70 epochs. Its split is 80/10/10 over 34 speakers.
   - **No citation.** The target does not cite Khatiwada et al. (its references are [1]-[8]). A web search found no third source for the pair.

   The direction is fixed by the dates. The target presents as its own system's result the WER/CER pair that Khatiwada et al. published five months earlier for a different network and test set. Every number derived from 17.06 inherits this: the 44.3/20.3/11.1/28.3% gains, the Table II 4.34- and 2.14-point contributions, and the standing.

   Fix: state the identity as a fact with both citations, labelled [concurrent] (it falls inside the ±6-month window). For example, in Verdict sentence 1: "The paper's headline pair, 17.06% WER and 7.12% CER on GRID [1], is identical to the pair Khatiwada et al. published in July 2025 for a different network (two BiLSTM layers, cross-entropy, 50 epochs) tested on 50 videos of one unseen speaker [n]; the paper does not cite that work, and its described 80/10/10 split and CTC model cannot have produced a result it shares to four digits with another system." Then:
   - Set `standing.at_publication` to a value saying the result cannot be attributed to the described system. Rewrite `short` around this fact.
   - Add a "Where the claims outrun the evidence" bullet and a question: "Which experiment produced 17.06% and 7.12%, and why do they equal Khatiwada et al.'s figures?"
   - Keep the comparison with 5.059%/11.4% only as conditional ("even taken at face value").
   - Add Khatiwada et al. to the M06 concurrent same-design works and to the references, with its review link once published. The JOEIS review in progress (/home/user/lw/lip-reading-using-convolutional-neural-networks/) should cite the target as the [later] paper repeating its pair.

2. **major — "lowest today" ignores lower results on the same held-out speakers.**
   Text at fault: "5.059% is still the lowest unseen-speaker figure today (Appendix)" (Verdict). The same claim is in `standing.today` ("remains the lowest unseen-speaker figure") and in M12 ("still the lowest unseen-speaker figure").
   Evidence: the review's own M06 population contains three speaker-adaptive works on LipNet's held-out speakers 1, 2, 20 and 22:
   - Kim et al. 2022, User-dependent Padding (arXiv 2208.04498): 5.67% WER with 5 minutes of adaptation and 4.65% with all adaptation data.
   - Kim et al. 2023, Prompt Tuning (arXiv 2302.08102), Table 5: 4.17% with "Add" prompts and 3.80% with A+P+C, both with 5 minutes of adaptation.
   - Learning Separable Hidden Unit Contributions (arXiv 2310.05058), Table 6: 3.59% with 5 minutes of adaptation.

   All of these use labelled adaptation data from the test speakers, so they are not the same condition as Jeon's. Without that qualifier, though, the sentence is false.
   Fix: write "the lowest figure without adaptation to the test speakers". Add one clause such as "speaker-adaptive systems that fine-tune on a few minutes of each test speaker reach 4.65% (2022) and 4.17% (2023) [n][m]". Apply the same qualifier in `standing.today`, the M06/M12 state-of-the-art cells and the Appendix SOTA lines.

3. **minor — "below the best" reads as "better" for an error rate.**
   Text at fault: "was below the best earlier visual-only unseen-speaker result, 5.059% [[2]], and below LipNet's 2016 figures".
   Evidence: 17.06% is numerically above both. For WER, "below" is read as better.
   Fix: write "worse than (higher than)". After finding 1, this becomes a conditional sentence anyway.

4. **minor — the M12 usual approach has no count.**
   Text at fault: "**Usual approach:** earlier decoders of this family test on LipNet's held-out speakers 1, 2, 20 and 22 and list published GRID results beside their own". The Appendix also says "No design count for this slot".
   Evidence: the `behind` rule is met formally: LipNet, Margam and Jeon are three earlier comparable works, all read, and the best (Jeon) is named. However, "usual" is asserted without a denominator, and the family includes Cherif 2024 and Metipatil 2025, whose protocol is not used.
   Fix: count over the M06 population how many earlier GRID sentence decoders test held-out speakers and how many of those use 1/2/20/22. The JOEIS review reports that all 12 of 33 that test unseen speakers hold out four or more. Give that count with its denominator. With finding 1, the stronger M12 reason is that the reported test cannot be matched to the described split.

5. **minor — the M06 denominator mixes tasks.**
   Text at fault: "14 of 34 earlier GRID text decoders with a stated network" / "Five of the 14 use a BiLSTM".
   Evidence: the 34 include several studies that are not sentence-level lip-reading decoders:
   - isolated-word classifiers: Wand et al. 2016, Wand & Schmidhuber 2017;
   - HMM recognisers: Gergen 2016, the ISPRS GMM-CHMM/DNN-HMM system;
   - an audio-visual cocktail-party recogniser: Chao 2016;
   - a video-to-speech synthesis system followed by an audio recogniser: LipSound 2019, although the stated inclusion rule excludes synthesis.

   The 14 and 5 are correct design counts for this population (I recounted them from the audit). The `standard` verdict stands, but the denominator understates the family's share among sentence-level decoders.
   Fix: either restrict the denominator to sentence-level visual decoders and recount, or state in the Appendix that the 34 include word-level and audio-visual systems. Drop LipSound under the stated synthesis exclusion.

6. **minor — the 44.3% discrepancy can be explained, not only questioned.**
   Text at fault: "17.06% is a 55.7% relative reduction, not the stated 44.3%" and the question "which value yields the 44.3% reduction?".
   Evidence: (38.5-17.06)/38.5 = 55.7%, so the review is right. 17.06/38.5 = 44.3%: the paper's "44.3% relative WER reduction" (Sec. IV.C; repeated in the Abstract and Sec. V) is the remaining fraction of the HMM WER, not the reduction.
   Fix: add "44.3% is the ratio 17.06/38.5<!--calc-->" and change the question to ask how the HMM baseline was built.

7. **minor — process note in JSON.**
   Text at fault: `verification_status.open_items` contains "Table I values are printed as an image in the article PDF." (extra.json and <slug>.json).
   Evidence: this describes how the source was read, not a gap in the paper.
   Fix: delete the item. Replace it with the finding-1 open item, for example "The 17.06%/7.12% pair equals Khatiwada et al. 2025".

8. **minor — "What the field needs next" builds on the reported 17.06%.**
   Text at fault: "M12: results on LipNet's held-out speakers and the overlapped split, with LipNet, Margam et al. and Jeon et al. in the same table."
   Evidence: given finding 1, the first need is a result that traces to the described system: logs or code, test-speaker identities and utterance counts.
   Fix: put that first, then the matched-split comparison.

8 findings: 2 major, 6 minor.
