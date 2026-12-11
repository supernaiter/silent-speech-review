Evaluator: a language model separate from the writer

# Evaluation: MindVoice (arxiv-2605-31173-mindvoice)

Sources checked: wiki source text of the target (arXiv v1, sha256 ab304e7a…, Tables 1–2, §5.1, §5.4, §6, Appendix A.1, A.3); BrainECHO arXiv v1 (2410.14971v1, downloaded and checked for every quoted passage); FESDE (isca-lee24c-e2eeeg); Geng et al. (isca-geng25b_interspeech); MEG-MASC dataset paper (arxiv-2208.12266-natmi); a whole-collection check for EEG/MEG papers that mention text-to-speech, TTS, Tacotron, FastSpeech, VITS, XTTS, CosyVoice, voice cloning or speaker embedding in the main text (54 records screened by title and matching passage); Crossref for all DOIs.

Confirmed correct: headline numbers (0.324 vs 0.188 MEG sentence split; 0.120 vs 0.103 EEG sentence split; Table 1); 72% and 17% relative gains (calc correct); noise-input row (MOS 3.98, WavLM 0.319, ASR-BERTScore 0.110; Table 2); w/o-Acoustic WavLM 0.732; w/o-Vocabulary 0.294; "mainly guaranteed by the pretrained TTS models" (§5.4); "new state-of-the-art baseline" (§6); Li et al. dual pathway bioRxiv 2025-09-25, eight months before 2026-05-29, not in the target's reference list; EEG-to-Voice (2512.22146) correctly [concurrent]; Auster et al. (2511.04691v1, 2025-10-28) correctly prior; BrainECHO v1 quotes for Whisper-base, N = 2048, beam 5 / repetition penalty 5.0 / no-repeat 2-gram, 33 of 49 Brennan participants, default subject/random splits, and the sentence-based split description in Appendix C all present in v1; FESDE originally used the N400 dataset, so the "no speech output on these corpora" claim holds (the only other listened-speech EEG waveform work found, the UEF 2026 thesis, also uses N400). DOIs for refs 2, 3, 6, 7 match titles and years.

## Findings

1. **major. The noise control is over-read: it undoes the quality (MOS) claim only, not the timbre claim, and ASR-BERTScore is not the only metric that separates signal from prior.**
   Text at fault: Verdict "Quality and timbre gains are not evidence of decoding"; M12 "This undoes the claimed quality and timbre gains (§5.1): with Gaussian noise as input the model reaches MOS 3.98 and WavLM 0.319 (Table 2), against 1.41 and 0.331 for FESDE on real MEG." and "Only ASR-BERTScore separates signal from prior (0.110 under noise against 0.441)"; M08 "so the timbre score mostly measures the TTS"; linkedin.txt "Fluency and voice come from the TTS; only the ASR-based score tracks the brain signal."
   Evidence: Table 2 (MEG, Random): with noise input HuBERT falls 0.829 to 0.243, WavLM 0.777 to 0.319, mel-MSE rises 0.445 to 1.061, MCD 10.01 to 11.25; only MOS stays high (4.35 to 3.98). The noise-input WavLM 0.319 is *below* FESDE's 0.331 on real MEG Random (Table 1), so the review's own numbers show the timbre advantage over FESDE requires the recording. The authors themselves report "significant drops across all metrics" without MEG (§5.4). What the ablations do show is that the timbre gain comes through the semantic stream (w/o Acoustic keeps WavLM 0.732, Table 2), i.e. the speaker-similarity score tracks decoded content rendered by the TTS, not a decoded voice.
   Fix: Verdict: "Perceived quality is not evidence of decoding: fed Gaussian noise, the model still scores automatic MOS 3.98, above every baseline on real recordings (at most 1.44, Table 1)." M12: restrict "undoes" to the quality claim; replace "Only ASR-BERTScore separates…" with "Every metric except MOS separates signal from prior (WavLM 0.319, HuBERT 0.243, ASR-BERTScore 0.110 under noise, Table 2)". M08: replace "so the timbre score mostly measures the TTS" with "so the timbre gain is carried by decoded content rendered by the TTS, not by the predicted voice (an inference)". LinkedIn: "Fluency comes from the TTS (MOS stays at 3.98 on noise); the voice-similarity gain comes from the decoded text, not the voice prompt."

2. **major (verdict survives with narrower wording). The M08 `ahead` rests on an absence the novelty search could not test, and its basis should be named precisely.**
   Text at fault: M08 "none voices decoded text with a TTS or predicts the voice from the signal (Appendix)"; Verdict "ahead as the first EEG or MEG system to voice decoded text through a voice-cloning TTS"; Appendix design row "speech synthesised from decoded text with a pretrained TTS 0" and the novelty check limited to "voice cloning or zero-shot TTS or voice conversion".
   Evidence: the novelty pattern cannot match plain text-to-speech. Earlier EEG systems that voice their decoded output through a TTS exist outside the listening population: El Gedawy et al., "Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding" (arXiv:2502.17465, Feb 2025; EEG-to-text on a reading corpus, output voiced with gTTS); Meunier et al., "A Conversational Brain-Artificial Intelligence Interface" (arXiv:2402.15011, 2024; EEG-selected answers voiced by Google Cloud TTS); Mohanchandra and Saha 2016 (doi:10.1007/s41133-016-0001-z; EEG-classified subvocalized words drive a speech synthesizer). None uses voice cloning or a signal-predicted voice prompt, and no earlier scalp EEG/MEG work in the collection does, so the literal claim holds; the new element is the voice prompt predicted from the recording, combined with text-to-TTS. Geng et al. [6] used the Single-Word-Production Dutch-iBIDS data, which is stereotactic (intracranial) EEG; the review does not say which signal [6] used, leaving open whether a scalp-EEG precedent for voice prediction exists (it does not). As a matched result (rule b), the MEG gain (0.324 vs 0.188) is large, but the EEG gain (0.017) has no run spread, so rule b supports MEG only.
   Fix: M08: "Among scalp EEG/MEG decoders, voicing decoded text through a TTS predates MindVoice (El Gedawy et al. 2025; Meunier et al. 2024, both without voice cloning), but none conditions the TTS on a voice predicted from the recording; that combination was shown only intracranially [3], with signal-predicted voice from stereotactic EEG [6]." State the `ahead` basis as (c) first scalp EEG/MEG demonstration of signal-predicted voice cloning plus (b) the MEG matched result; add the three priors as references and extend the Appendix novelty check to "text-to-speech/TTS" terms with the count.

3. **minor. Wrong table for the baseline MOS ceiling.**
   Text at fault: Verdict "above every baseline on real recordings (at most 1.44) (Table 2)".
   Evidence: 1.44 is FESDE EEG Sentence in Table 1; Table 2 has no baseline rows. On the matched MEG Random condition, the best baseline MOS is 1.41.
   Fix: "(at most 1.44, Table 1; 1.41 on the same MEG split)".

4. **minor. The MEG stimulus facts are missing and the "next experiment" already exists in the data.**
   Text at fault: "M08: several-talker stimuli, scoring whether the predicted voice matches the heard talker."; also the timbre discussion that cites only the Brennan narrator.
   Evidence: MEG-MASC audio was synthesised with Mac OS text-to-speech, three female voices (Ava, Samantha, Allison), changing every 5–20 sentences (Gwilliams et al., MEG-MASC, arxiv-2208.12266-natmi). So the voice-match test can be run on the existing MEG corpus (per-voice identification of the output), and the targets themselves are TTS speech of similar voices, which favours a TTS output on WavLM and MOS.
   Fix: replace the bullet with "M08: on MEG-MASC, whose stimuli switch among three synthetic voices, test whether the predicted voice identifies which of the three was heard"; add one sentence to M12 that the MEG ground truth is itself TTS speech in three similar female voices.

5. **minor. "the best and only speech-output result" contradicts the re-run baseline.**
   Text at fault: Verdict "the best and only speech-output result on these corpora at release and today".
   Evidence: FESDE and Vanilla re-runs in Table 1 are speech-output results on the same corpora.
   Fix: "the only published system evaluated for speech output on these corpora, and above the re-run FESDE baseline, at release and today".

6. **minor. Mean MOS presented as a property of every output.**
   Text at fault: "Since every output is fluent speech (MOS 4.35 on MEG)".
   Evidence: 4.35 is the mean automatic UTMOS score (Table 1, Appendix A.3); §6 and Appendix B.1 report collapsed fixed phrases.
   Fix: "Since outputs are fluent (mean automatic MOS 4.35 on MEG)".

7. **minor. BrainECHO preprocessing equivalence holds for EEG only; one quote differs from v1.**
   Text at fault: "the same 60 Hz notch, 0.5–99 Hz band-pass and 200 Hz resampling (Appendix A.1, A.4)"; notes p4 quote "bandpass-filtered".
   Evidence: BrainECHO v1 Preprocess: EEG "notch-filtered at 60 Hz and bandpass filtered between 0.5 and 99 Hz, and then resampled to 200 Hz"; MEG "notched at 50 Hz, filtered with 1∼58 Hz and resampled to 100 Hz", whereas MindVoice resamples MEG to 200 Hz (Appendix A.1). v1 has "bandpass filtered" without hyphen.
   Fix: "the same EEG preprocessing (60 Hz notch, 0.5–99 Hz band-pass, 200 Hz resampling)"; correct the quote to the v1 spelling.

8. **minor. BrainECHO reference lacks its DOI.**
   Text at fault: reference 4 (Findings of ACL 2025, 2762-2778, arXiv only).
   Evidence: Crossref: 10.18653/v1/2025.findings-acl.142, same title, pages 2762-2778, seven authors (Li, Song, Wang, Zhang, Liu, Zhang, Zhang), matching the listed authors; arXiv v1 lists five authors.
   Fix: add doi:10.18653/v1/2025.findings-acl.142 to the reference and refs.bib.

9. **minor. Body length at the cap.**
   Text at fault: body from "## Verdict" to "## Appendix".
   Evidence: 7,046 characters including the rendered components table (5,677 without it); the limit is 7,000 if the table counts.
   Fix: the cuts in findings 1 and 5 bring it under; otherwise trim the M06 section's codebook sentence.

Count: 9 findings (2 major, 7 minor).
