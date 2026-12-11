Evaluator: a language model separate from the writer

# Evaluation: Tongue2Speech (isca-sonkar26_interspeech)

Sources checked: target text (wiki `papers/isca-sonkar26_interspeech/source/sc_text.txt`), TaL corpus paper (`arxiv-2011.09804`, Sec. 3.1-3.2, Tables 5-6), TaLNet (`doi-10.1609-aaai.v35i16.17693`), Zheng 2023 (`arxiv-2304.05574`), Conformer-U2S (`isca-ibrahimov25_interspeech`), Mandarin TNSRE 2025 (`doi-10.1109-tnsre.2024.3520498`), Shandiz PhD thesis 2023 (`doi-10.14232-phd.11818`), SVTS (arXiv 2205.02058, Sec. 2.1), Crossref records for the cited DOIs. Whole-collection search for ultrasound + Transformer/Conformer/self-attention: no further ultrasound-to-speech study with self-attention found beyond those in the audit.

Confirmed correct: 15.93%, 24.15%, 36.46%, 99.26%, 99.08% (Table 1); 31.64% and the 95/5 utterance-level split; 27.62-46.07% after fine-tuning; 19.17M parameters; TaL Table 6 "Tongue 2.99 27.9" on TaL1 Days 2-6, ESPnet recognizer "not trained on audio data from the target speakers", natural WER 0.5% (TaL1) and 3.5% (TaL80); TaLNet natural WER 3.55%; quotes from Sec. 1, Sec. 5 and the Conformer abstract; DOIs for [1], [2], [3], [4], [6], [7], [9], [10] match their titles.

## Findings

1. **Major. M06 "ahead by design" rests on an unstated narrow boundary; the same design is the standard visual-speech encoder.**
   Text at fault: "The changed component, a 3D convolutional front end feeding a six-layer self-attention encoder, is ahead by design: none of 38 earlier ultrasound-to-speech studies uses it (Appendix)" and "A 3D front end feeding a multi-layer self-attention stack is absent from all 38 earlier studies (Appendix), so the design is ahead."
   Evidence: within ultrasound-to-speech the 0 of 38 holds (no counterexample found: the Mandarin TNSRE study uses a 2D-CNN plus 1D convolution, Zheng 2023 and TaLNet use 3D CNN encoders with a Tacotron-style forced-attention decoder, the Shandiz thesis has 3D-CNN/ConvLSTM only, Conformer-U2S has one Conformer block on 2D frames). But the identical pipeline, a 3D convolutional stem feeding a multi-block Conformer, regressing mel spectrograms with an L1 loss and rendered by a neural vocoder, is SVTS (Mira et al., Interspeech 2022, arXiv 2205.02058, Sec. 2.1: "a visual encoder composed of a 3D convolutional stem followed by a standard 2D ResNet-18 ... and (2) a conformer"), and a 3D-conv front end plus Transformer encoder has been the lip-reading default since 2018 (Afouras et al., "Deep Audio-Visual Speech Recognition"). rules.txt requires following the any-signal precedent rule for novelty or justifying a narrower boundary explicitly; the Appendix does neither, and the text presents the design as new without saying it is a transfer.
   Fix: keep `ahead` only as a first application to ultrasound (rule c) or by result (rule b), and say so in one sentence: "The encoder is the 3D-stem plus Conformer design of video-to-speech synthesis (SVTS, 2022); none of 38 earlier ultrasound-to-speech studies uses it (Appendix)." Add the boundary justification (ultrasound images differ from lip video in geometry and frame rate) to the M06 Appendix entry, and cite SVTS as prior.

2. **Major. The M12 natural-reference count is wrong: 5 of 6, not 4 of 6.**
   Text at fault: "4 of 6 earlier recognizer-scored studies report the recognizer's error on natural speech" (Verdict), "4 of those 6 report its error on the natural recordings" (M12), "Natural-speech reference reported in 4 of the 6" (Appendix), slots.json M12 `matched: 4`, and the audit candidate entry for `arxiv-2304.05574` (`natural_speech_recognizer_reference: "not stated"`).
   Evidence: Zheng 2023, Sec. 4.3: "For reference, the mean WER of all the vocalized natural recordings in the test set was 4.110%, and the mean WER of the reference speech of test silent utterances mentioned above was 10.246%."
   Fix: change all counts to 5 of 6, cite [5] among the natural-reference studies, and update the audit entry and `dated_counts`. The `behind` verdict still holds and is stronger.

3. **Major. The ~99% baseline analysis misses that the authors' own 3D-CNN also collapses, with per-day WERs identical to Conformer-U2S. This weakens the re-implementation inference.**
   Text at fault: "both external baselines are re-implementations near 99% WER (Table 1), so the working comparisons are the authors' own variants" and "a collapse on a multi-speaker [sic: multi-session] speaker with more data points to the re-implementation."
   Evidence: Table 1, 3D-CNN WER column: 100.00 / 98.47 / 100.00 / 98.67 / 99.28, overall 99.26. This is identical on every day to the Conformer-U2S column, and STN-CNN also gives 99.28 on Day 6. The 3D-CNN is the authors' own "purpose-built" variant (Sec. 5), not a re-implementation. Its MSE (3.155) is the worst in the table. So three of six baselines are unintelligible, not two. Identical WERs across different networks point to degenerate output (near-empty transcripts) and are an internal inconsistency in their own right. The authors group it with the failures themselves (Sec. 6.1, "Systems relying solely on convolution or weak temporal aggregation (3D-CNN, Conformer-U2S, STN-CNN) produce near-saturated WER"). Because their own simple model fails the same way, the collapse may lie in the shared training or evaluation pipeline, not only in the re-implementations.
   Fix: "Three of the six baselines, the two re-implementations and the authors' own 3D-CNN, sit at 99.1-99.3% WER, and Conformer-U2S and 3D-CNN give identical WERs on all five days (Table 1); only three baselines produce intelligible speech." Word the re-implementation point as an inference, and add a question for the authors about the identical columns.

4. **Minor. `ahead` does not state the repetition that supports it (rules.txt: a single-participant study must state its form of repetition).**
   Text at fault: M06 section, which gives only the overall 15.93 vs 24.15.
   Evidence: the lead over the skip variant holds on each of the five sessions (Day 3: 14.96 vs 15.61; Table 1) and in the TaL80 pooled split (31.64 vs 33.23; Table 2). Both runs are unrepeated, and the Day 3 and TaL80 margins are small.
   Fix: add "the lead holds on all five sessions (smallest 0.65 points, Day 3) and on TaL80 (1.6 points), one run each<!--calc-->."

5. **Minor. M12 `behind` names the reviewer's own comparison, not a conclusion of the paper.**
   Text at fault: "Without Whisper Medium's WER on the natural test audio, 15.93% cannot be set against 27.9% with its 0.5% ceiling [2]: behind the best comparable work."
   Evidence: the paper never compares with TaL's 27.9%. SKILL.md: M12 is raised "only when the missing element changes a conclusion of the paper". The conclusion that the missing natural reference does undo is the authors' claim of "high-fidelity reconstruction with WERs of 16% ... demonstrating that natural sounding and intelligible U2S is achievable" (Sec. 1).
   Fix: name that claim as the undone conclusion, and keep the TaL comparison as the consequence.

6. **Minor. The second headline number (31.64%, multi-speaker) has no standing anchor.**
   Text at fault: the standing covers TaL1 only; the multi-speaker section gives only the split.
   Evidence: TaL 2021 Table 6 reports tongue-only TaL80 synthesis at 56.5 ± 11.0% WER (75 speakers, per-speaker fine-tuning, xaud test, ESPnet, natural 3.5%). That is a different protocol, so it is not like-for-like, but it is the earlier tongue-only multi-speaker value.
   Fix: one clause: "the earlier tongue-only TaL80 value, 56.5% (TaL 2021, per-speaker fine-tuned, shared-prompt test) [2], is not on the same split."

7. **Minor. A prior TaL tongue-plus-lip synthesis study scored by a recognizer is missing from the population.**
   Evidence: Zheng, Ai, Ling, "Speech Reconstruction from Silent Lip and Tongue Articulation by Diffusion Models and Text-Guided Pseudo Target Generation", ACM Multimedia 2024, doi:10.1145/3664647.3680770. It is not in the collection, and it falls within the M06/M12 inclusion rule ("with or without lip video"). The project page reports ASR-scored WER.
   Fix: add it as a prior without source text to both denominators (39), classify its recognizer scoring as M12 "yes", and leave the natural reference unclassified unless the paper is obtained.

8. **Minor. Citation [5] venue is wrong.**
   Text at fault: "*arXiv preprint*, 2023. arXiv:2304.05574".
   Evidence: Crossref shows it as ICASSP 2023, doi:10.1109/ICASSP49357.2023.10096920.
   Fix: give the ICASSP 2023 venue and DOI and keep the arXiv id. Update the .bib entry the same way.

9. **Minor. Citation [6] lacks pages.**
   Evidence: Crossref doi:10.21437/SSW.2025-24, pp. 157-162.
   Fix: add the pages.

10. **Minor. Process note in the reference list.**
    Text at fault: ref. 1 "Proceedings paper; no preprint found."
    Fix: delete "no preprint found".

11. **Minor. Unmarked own arithmetic in JSON.**
    Text at fault: verdict.json `standing.basis` "so the 12-point difference is not a matched comparison" (27.9 − 15.93).
    Fix: write "the difference" or mark it as the reviewer's calculation, as the body does.

12. **Minor. The paraphrase is stronger than the paper.**
    Text at fault: "Nor is personalization neglected (Sec. 2)".
    Evidence: the paper says personalization "has received relatively little attention in U2S synthesis".
    Fix: "Personalization has more precedent than 'relatively little attention' (Sec. 2) suggests: ...".

13. **Minor. The usual-approach count for M06 misclassifies one study.**
    Evidence: the Mandarin TNSRE study passes per-frame features through "three 1D convolution layers" over the frame sequence before upsampling. That is a learned temporal layer over frames, but it is coded "no". Juanpere and Csapó 2019 (CNN+LSTM by title, no source text) is unclassified.
    Fix: recount (14 of 34) or state the boundary (1D temporal convolution excluded) in the Appendix.

Count: 13 findings (3 major, 10 minor).
