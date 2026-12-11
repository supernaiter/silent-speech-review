Evaluator: a language model separate from the writer

# Evaluation: MyoCodec (arxiv-2609-36687-myocodec)

Files checked: myocodec-a-streaming-neural-codec-for-electromyography.md, verdict.json, .slots.json, .json, both audits, claims.md, notes.json, plan.json, linkedin.txt. Sources: wiki text of the target (arXiv v1, sha256 096ef583…, matches the manifest) and of Lee et al. 2025 (isca-lee25d_interspeech), Scheck 2026, emg2speech (Gowda), Hwang 2026, GETS, X-Mask; arXiv v1 PDFs of TinyMyo (2512.15729v1, sha256 52031b7b…, identical to the value in the review JSON) and BioCodec (2510.09095); the public MyoCodec repository (raw files on main, fetched 2026-12-11); Crossref/DataCite for the DOIs.

Gates rerun: check_review.py 0 FAIL / 0 WARN, body 6,665 characters; verify_quotes.py 103 found, 0 missing, 23 unchecked.

Arithmetic checked and correct: 21.12 − 12.6 = 8.52; 27.77 − 21.12 = 6.65; 6.65 / 27.77 = 23.9%; 28.33 − 21.12 = 7.21; speech EMG (156 + 304) / 24,104 channel-hours = 1.9%. Prior/concurrent labels correct against first-public dates (target v1 29 Sep 2026; Lee 2025 May 2025; BioCodec 10 Oct 2025; emg2speech 28 Oct 2025; TinyMyo 5 Dec 2025; Scheck issued 30 Jan 2026; Wu 17 Dec 2024).

## Findings

**1. (major) The standing compares different conditions; it should be "no shared measure".**
Text at fault: Verdict sentence 1 "…against 12.6% that the same first author reported a year earlier for the offline Gaddy and Klein model, same recognizer, original 99-utterance test split [2] [3]: below the best at publication, and still so today"; verdict.json `standing.at_publication: "below the best"`, `prior_best: "12.6% …"`, `today: "12.6% …"`; `short` "behind an earlier offline 12.6% on the same corpus"; linkedin.txt "A year earlier the same first author reported 12.6% … : not a new best."
Evidence: Three of the five matching conditions differ. (a) Condition: the target is causal with 100 ms lookahead (Table 5 caption); the 12.6% system is offline. (b) Split: Lee et al. 2025 use the 99-utterance test set (Sec. 3.1); the target never names its test utterances (Appendix D; the review says so itself). (c) Scorer: both use Whisper large-v3, but Lee et al. score against MFA word transcriptions (Sec. 4.3). Their ground truth scores 8.6% (Table 2) against 3.76% in the target's Table 5, which shows that the reference text, the normalization or the utterances differ. Because the split is also unknown, the review's inference that the target's references are "if anything, easier to match" cannot be separated from a change of utterances. I looked for a matched causal prior to name instead. None exists: the five earlier causal or real-time studies in the review's own M13 population (Janke and Diener 2017, Diener 2018, Diener 2020 CSL-EMG Array, Gowda 2025, Scheck 2026) all use other corpora and metrics. Gowda uses a 22-channel corpus with human-transcribed WER on 60 audios. Scheck uses his own audible-EMG corpora and reports latency and MOS. Naming a "best causal prior" would therefore be no better matched. Later and concurrent Gaddy results (GETS 11.89%, Hwang 2026, Lee 2026v) use Whisper-medium, so the "today" field has no matched value either.
Fix: Set `at_publication: "no shared measure"`, `prior_best: null` and `today: null`. In `basis`, say that no earlier causal result exists on vocalized Gaddy EMG, and that the nearest offline figure, 12.6% (Lee et al. 2025, original 99-utterance split, MFA-transcript references, ground truth 8.6%), differs in causality, split and references. Rewrite Verdict sentence 1 along these lines: "On speech synthesized from vocalized Gaddy-corpus EMG, the paper's causal system reaches 21.12% WER (Whisper large-v3, 100 ms lookahead, split unstated) [1]; no earlier causal system was scored on this corpus, and the nearest offline figure, 12.6% on the original 99-utterance split against differently built references [2], is not a shared measure." Change `short` to something like "Causal EMG-to-speech at 21.12% WER with no matched earlier result (the nearest, offline and scored differently, is 12.6%); its lead over other EMG encoders is confounded by pretraining on that corpus." Change the LinkedIn line "…: not a new best." to "…, but offline, on a different split and against different reference transcripts, so the two are not directly comparable."

**2. (major) The M06 state-of-the-art cell uses a different condition.**
Text at fault: table row M06, "12.6% WER, vocalized, offline [2] (2025)", and the slots.json M06 `sota`. The M06 bold line "State of the art: 12.6% WER … offline …; the paper's 21.12% is causal and 8.52 points higher" carries the same problem.
Evidence: Rule 4 allows a state-of-the-art cell only for the same task and condition. As finding 1 shows, causality, split and references all differ.
Fix: Set slots.json M06 `sota` to "–". In the M06 bold line, describe 12.6% as the nearest offline figure under different references and split, not as the state of the art for this condition, and drop the "8.52 points higher" comparison, or label it explicitly as cross-condition.

**3. (major) The confound is stated as a proven attribution.**
Text at fault: Verdict "The paper's best evidence, a 6.65-point WER lead over TinyMyo under one shared causal decoder, is not attributable to the codec: MyoCodec was pretrained on the Gaddy corpus's training data …".
Evidence: The confound is real (Table 8 lists the Gaddy corpus in pretraining; TinyMyo v1 Sec. III-A.4 lists Ninapro DB6, DB7 and EMG2Pose only). But a confound shows that the gain cannot be separated between design and data. It does not show that the gain comes from the data. Unlabeled in-domain pretraining on the training partition is also a legitimate part of what a pretrained codec offers. The M06 section words this correctly ("share labels but not pretraining data"); the Verdict overstates it.
Fix: Replace with "…cannot be credited to the codec design: MyoCodec's pretraining included the Gaddy corpus (§2.3, Table 8), TinyMyo's included no speech EMG [4]."

**4. (major) The question about the split misreads the public code, and that code points to a sharper problem.**
Text at fault: Questions "does the public builder's 90/5/5 record split replace the official Gaddy split for pretraining?"; JSON `verification_status.open` "…the public builder defaults to a 90/5/5 record split."; notes t86.
Evidence: In `streaming_emg_codec/data/build_corpus.py` (`split_of`), the 90/5/5 record split applies to the dataset key `emg2speech`, which `readers.py` maps to `emg2speech/*_emg_2khz.h5`. That is the 31-channel ALS corpus of Gowda et al. (Table 8, "emg2speech (ALS)"), not the Gaddy corpus. The Gaddy corpus has its own reader, `read_gaddy` (readers.py, around lines 49-67). It applies the official `testset_largedev.json` test and dev sets only `if "voiced" not in fp`, so every file under a "voiced" directory is assigned to `train`. If this builder produced the released codec, then vocalized EMG recorded for the official test-set sentences entered codec pretraining, while the emg2speech task trains and tests on vocalized EMG (Appendix D). That would contradict §2.3, "codec pretraining used only the official training partition". This is an inference from the public code, not from the paper. Which recordings were actually used is not stated.
Fix: Replace the question with: "The public `read_gaddy` assigns every vocalized Gaddy file to the pretraining train split and applies the official test and dev lists only to silent files; were vocalized recordings of the emg2speech test sentences in MyoCodec's pretraining?" Add one bullet under "Where the claims outrun the evidence", worded as an inference with the code location, because it bears on both the 21.12% figure and the TinyMyo comparison. Correct t86 and the JSON `open` item to name the ALS corpus for the 90/5/5 split.

**5. (minor) The 12.6% system is attributed to the wrong work.**
Text at fault: "12.6% … for the offline Gaddy and Klein model … [2] [3]"; the reference [3] note "model scored in the standing comparison".
Evidence: Lee et al. 2025 Table 2 labels the row "GADDY ET AL. [10]", and their [10] is D. M. Gaddy, *Voicing Silent Speech*, UC Berkeley dissertation, 2022, not the 2021 ACL paper. Lee et al. trained it themselves on vocalized data only ("identical to [10]", Sec. 3.2; "focused only on vocalized", Sec. 3.1).
Fix: Write "Gaddy's model (2022 dissertation configuration), retrained by Lee et al. on vocalized data [2]". Keep [3] only for the Table 5 baseline row.

**6. (minor) Wrong location for the CPU timing.**
Text at fault: "0.482 ms per 20 ms frame on one GPU and 6.18 ms on one CPU thread (Table 7)".
Evidence: The Table 7 caption says "All measurements are obtained on a single NVIDIA RTX PRO 6000 Blackwell GPU". The CPU figures (3.27 + 2.91 = 6.18 ms) are in the Sec. 3.2 "Streaming inference" paragraph.
Fix: "(Table 7; CPU in §3.2)".

**7. (minor) A "next" item asks for something the paper already shows.**
Text at fault: "M13: report end-to-end algorithmic latency and WER at 0 to 40 ms lookahead against the earlier sub-20 ms system."
Evidence: Fig. 4 plots emg2speech WER and PFER from −40 to 200 ms lookahead for all four front ends. Only numeric values are missing.
Fix: "M13: tabulate the Fig. 4 WER at 0–40 ms lookahead and time the full EMG-to-waveform pipeline (front end, causal decoder, speech codec)."

**8. (minor) The M12 point goes beyond what rule 10 allows.**
Text at fault: claims bullet "emg2speech uses one speaker and reports no repeated runs; test split, utterance count and seeds are unstated"; next item "M12: score on the original 99-utterance test split with repeated runs".
Evidence: The unstated split does undo a named conclusion (the standing comparison, finding 1). Missing seeds do not: no named conclusion rests on a gap small enough for seed spread to overturn (6.65 and 7.21 points).
Fix: Keep the split point and tie it to the standing. Drop "no repeated runs" and "seeds", or name the conclusion they would undo.

**9. (minor) "emg2speech" is ambiguous.**
Text at fault: "emg2speech uses one speaker…" (claims bullet); "Which emg2speech test utterances…" (Questions).
Evidence: Reference [8] is a different paper titled emg2speech (Gowda et al.), and Table 8 also lists an "emg2speech (ALS)" corpus.
Fix: Write "the paper's Gaddy speech task (emg2speech)" at first use.

**10. (minor) The JSON limitation and the LinkedIn line could be read as test leakage, which the paper denies.**
Text at fault: JSON `en.limitations` "Pretraining includes the evaluation corpus"; linkedin.txt "MyoCodec was pretrained on the Gaddy corpus".
Evidence: §2.3 says pretraining used only the official training partition. The review body says "training data". Finding 4 would change this wording.
Fix: Write "Pretraining includes the evaluation corpus's training partition", and add the code caveat from finding 4 if it is adopted.

**11. (minor) The M13 state-of-the-art cell omits the deciding conditions.**
Text at fault: "Under 20 ms algorithmic latency [5] (2026)" (table and slots.json).
Evidence: Scheck's figure comes from his own audible-EMG corpora with MOS and intelligibility measures, not the Gaddy corpus or Whisper WER (dissertation, Abstract and Sec. 4.3.1). The rules require the cell to state the conditions that decide the result.
Fix: "Under 20 ms algorithmic latency, audible EMG, own corpora [5] (2026)".

**12. (minor) A citation lacks its pages.**
Text at fault: reference 3, Gaddy and Klein 2021.
Evidence: Crossref gives pp. 175–181. The DOI and title match. The other DOIs also check out: Lee 2025 (Interspeech 2025, 320–324), TinyMyo (TBME 2026, authors match), Scheck (DataCite, issued 2026-01-30), and the arXiv ids and titles of BioCodec, emg2speech and Wu 2024.
Fix: Add "175–181".

**13. (minor) The unchecked quotes: what they are and what was checked.**
Evidence: The 23 unchecked entries are 12 `unstated` and 6 `code_condition` entries on the target, plus 5 comparator entries without wiki text (TinyMyo y1–y4, BioCodec b1). I checked all 5 comparator quotes against arXiv v1, and all are present verbatim: "three publicly available datasets" (TinyMyo v1), "33.54 ± 1.12%", "testing is performed on silent data", "eight bidirectional Transformer Encoder blocks", and "BioCodec was pre-trained on the EMG modality using the emg2qwerty…". The pretraining datasets (DB6, DB7, EMG2Pose) and the 33.54% (Wav2Vec2 ASR, silent test, fine-tuned) are as stated. TinyMyo v3 rewords the encoder as "B bidirectional … blocks (B = 4 for …)", but nothing in the review rests on the block count. The 6 code entries were never checked by the gate (no `--code-dir`), and t86 turned out to be misread (finding 4).
Fix: Rerun verify_quotes.py with `--code-dir` on a shallow copy of the repository's `streaming_emg_codec/data/` and `configs/`, and correct t86.

LinkedIn text otherwise matches the review: 0.482 ms per 20 ms frame, 21.12% and 27.77% WER, 38.49% for the Gaddy and Klein row, causal synthesis since 2017, the sub-20 ms system and the next steps. It is affected only by findings 1 and 10.

Count: 13 findings (4 major, 9 minor).
