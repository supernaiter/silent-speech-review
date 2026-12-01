# Triage of the evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied (verdict change M05 standard → behind) | Target Sec. 2.1: "the lip video was not used in the current study". Sec. 5: "Adding multimodal articulatory data (e.g. video of the lips) is also expected to increase the naturalness". Lip input in 8 of 8 prior studies, already in the image-features audit. The authors give no tongue-only rationale, so the behind rule applies (≥3 read priors). | slots M05 (field "Ultrasound with lip images, of 8 prior", 8/8 confirmed, behind); Verdict, last sentence; claims bullet 5; notes t41; extra.json verdicts; verdict.json |
| 2 | applied | Crossref: 10.1007/s11042-015-3038-y, MTAP 75(9):5223–5245, online 2015-11-03. Wiki doi-10.3390-s22228601 text l.134–136 describes 64×48 ultrasound input compressed with PCA and autoencoders. Not cited by the target and not in the wiki. | refs wei2016mapping and csapo2022optimizing; Verdict ingredient list; Appendix population paragraph (labelled as described by the citing paper, not read in full); notes w1; audit reference_list_outside_ledger |
| 3 | applied | Target Sec. 1: Diener et al. [16], a DNN from EMG; Abstract: "so far only a few researchers have applied DNNs for this task". Wiki: isca-bocquelet15-dnnsynth (abstract: DNN from EMA to spectral trajectories, white-noise vocoder) and doi-10.1371-journal.pcbi.1005119 (DNN trained on EMA). | M06 section ("the authors note earlier DNN work (Sec. 1)"); Appendix: boundary sentence, Diener 2015 outside the ledger, cross-signal list [5], [12], [13]; audit cross_signal_priors and boundary; notes q1, q2 |
| 4 | applied (M08 stays behind) | Target Sec. 2.2 states the F0 assumption, and Sec. 5 cites voicing work [7]. Hueber 2011 l.402–410 cautions about indirect relations and corpus effects. Count: 3 avoid test excitation, 2 copy it (Hueber 2012, Jaumard-Hakoun 2016). | Verdict M08 sentence; M08 body and verdict line; audit M08 note; notes t43, p13 |
| 5 | applied in part (M12 stays behind) | Hueber 2010 Sec. 5.3: "transcription is 100% correct, independently of the recognition stage, and is in no way meant to be an evaluation". Transcription from image input is 2, so the verdict now rests on held-out scoring (4 of 8). Rejected: "largest listener panel". Jaumard-Hakoun 2016 ran listening tests with 84 subjects (Sec. 5.2), so the 23-listener panel is credited instead as the first MUSHRA in the population. | M12 usual approach and verdict line; Verdict M12 sentence; Appendix M12 counts (2 + 1 oracle); audit M12 design_counts and note; notes s6 |
| 6 | applied | Tongue2Speech Sec. 6.2: 81 speakers pooled with a 95/5 utterance split; after fine-tuning, held-out speakers score 27.62–46.07%. | M06 and M12 state-of-the-art lines ("the paper reports no WER"); table M12 cell; audit state_of_the_art metric; notes c6, c7 |
| 7 | applied | The method is in Target Sec. 2.4 (l.181), and Sec. 3 credits [10] for "11 050 Hz ... and 12-order MGC-LSP". Jaumard-Hakoun Sec. 4.1 selects among autoencoder features per LSF by OFR. | M06 body sentence; notes t44, j10 |
| 8 | applied | Target Sec. 4.2.2: "most of the samples were intelligible, especially the shorter utterances"; the F0 caveat is in the same Sec. 5 sentence. | Claims bullet 3; notes t42 |
| 9 | applied, corrected | The M06 usual-approach text already split the two designs 3/3. The merged field label and the Verdict wording are now changed. Lineage check: all 8 priors, not 7, have Hueber or Denby as an author, since Jaumard-Hakoun 2016 includes Denby. | slots M06 field "Non-network mapping, of 8 prior"; Verdict M06 sentence; Appendix lineage sentence; audit common field lineage |
| 10 | applied | Per-speaker training is stated; data size, split and runs are not. | slots M03 cell "Not reported (data size, split, runs)"; en.json limitations |
| 11 | applied (no edit) | The review already uses 10.1016/j.csl.2015.03.005. The wiki is read-only. | none; extra.json bibliography already records the folder-id mismatch |
| 12 | applied | Denby 2006 is not in the wiki. Jaumard-Hakoun 2016 Sec. 6: "predict LSF values using an MLP as in [9] and [4]", where [9] is Denby et al. 2006. Hueber 2007 Sec. 3.1.1 describes its tongue-contour input. Content is known only through these citing papers. | Appendix population paragraph (outside the ledger, via [4]); audit reference_list_outside_ledger; notes j11 |

## Changed sentences

- **Verdict, M06:** "M06 is standard: it departs from the non-network mapping of 6 of the 8 earlier ultrasound-to-speech studies (Appendix), but MLP regression from tongue images [2], a deep network on ultrasound vowel images [3], correlation-ranked inputs [4] and deep regression from articulography [5] came first."
- **Verdict, M08:** "The output (M08) is behind: F0 is copied from the recording, as the authors state (Sec. 2.2), while three earlier systems synthesized without the test utterance's excitation."
- **Verdict, M12 and M05:** "Evaluation (M12) is behind: scores come from the model-selection set, while four earlier studies scored held-out data. Lip video, used by all 8 earlier studies, is recorded but unused (M05 behind; Sec. 2.1)."
- **M06, state of the art:** "Tongue2Speech (2026, [later]) learns a 3D spatio-temporal encoder with a Transformer: 15.93% Whisper-Medium WER for one speaker [10]; the paper reports no WER."
- **M06, body:** "... and the authors note earlier DNN work (Sec. 1). The correlation-based selection (Sec. 2.4) has a precedent in a paper they cite for vocoder settings (Sec. 3), which ranks autoencoder features by linear correlation with each output [4]; ..."
- **M06, verdict line:** "Verdict: standard; every ingredient has a prior, with one speaker and no repeat runs reported."
- **M08, body:** "Natural excitation suits ranking spectral mappings, as Hueber et al. used it [8], but not absolute quality. The authors cite voicing prediction (Sec. 5): 0.82 frame accuracy from images [7], partly corpus effects by its authors' account. Verdict: behind the best comparable work [7]; 3 of 8 earlier studies meet the condition; 2 copied excitation."
- **M12, usual approach:** "... 2 have listeners transcribe speech synthesized from images [7] [9] (a third, from correct phone labels [6]), and 0 use MUSHRA (Appendix). ... then runs the first MUSHRA here, 23 listeners (Sec. 4.2.2)."
- **M12, state of the art:** "Whisper-Medium WER (2026): 15.93% for one speaker, 31.64% for speakers seen in training, 27.62–46.07% for held-out speakers after fine-tuning [10]; no WER in the paper."
- **M12, verdict line:** "Verdict: behind; four earlier studies scored held-out data (Appendix)." The sentence quoting "we did not test intelligibility directly" was removed for length.
- **Claims, bullet 2:** the standard deviations were dropped for length.
- **Claims, bullet 3:** "'Intelligible' (Sec. 5) rests on free comments in a naturalness test (Sec. 4.2.2), with natural F0, as the authors note."
- **Claims, bullet 5:** "Lip video is unused (Sec. 2.1); the authors expect it to aid naturalness (Sec. 5)."
- **Appendix, population paragraph:** adds the boundary, lineage, Diener 2015, Denby 2006 and Wei 2016 (via [11], 2022, [later]).
- **Appendix, M06 network:** "Cross-signal (EMA DNN): [5], [12], [13]."
- **Appendix, M12 counts:** "listener transcription from image input 2, from correct phone labels 1".

## Gates

- check_review: 0 FAIL, 1 WARN. The warning is the read budget, caused by reused published tables.
- Body length: 6,998 characters. References: 13.
- verify_quotes: 106 found, 0 missing.
- audit_tally: all 4 audits pass.
- claims.md: 48 claims.
- compact.md: regenerated.
