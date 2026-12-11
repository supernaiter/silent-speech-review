# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Gaddy and Klein 2021 train 80 epochs at peak learning rate 1e-3 with warm-up (training details); the target trains 100 epochs at 1e-4 (§III-B); SU-E2S used the authors' HiFi-GAN (Sec. 3.2), the target a HiFi-GAN of unstated data (§II-A). | Claims-outrun first bullet: epochs sentence replaced by learning-rate and vocoder causes, worded as an inference. |
| 2 | accept | SU-E2S Table 1 GT Audio WER 4.47% vs target Table I GT 2.9%; TAP-ETS re-scores Gaddy and Klein at 25.12% with Whisper-medium. | Verdict confound sentence ("about 4 points", pipeline figures); claims bullet; standing basis; verification_status; TAP-ETS added as [later] reference. |
| 3 | accept | The evidence offered is a design count (0 of 15); Table I shows all six diffusion variants beat the encoder on MOS (* or **) and FAD. | Verdict sentence 2, M06 verdict line and slots note now "ahead by design" with the repetition stated. |
| 4 | accept | Whole-collection search (8,947 texts, diffusion terms with EMG terms, main text): 27 matches; none first public before 2024-05 is an EMG synthesizer. | Appendix population bullet; audit population key (collection_search with match list). |
| 5 | accept | Target reference [2] is Diff-E (Interspeech 2023, EEG imagined-speech classification). | M06 section clause; Diff-E added to references. |
| 6 | accept | Both sides use the same DTW-aligned targets; only the diffusion side gets LJSpeech pretraining and 2,000 further epochs (§III-B). | M06 section: "not training-matched". |
| 7 | accept | GETS uses Whisper-medium and a guidance recognizer pretrained on LRS2/LRS3 and fine-tuned on Gaddy audio (Sec. 3). | State of the art line; M06 table cell. |
| 8 | accept | The 14 include unit-selection systems (Zahner 2014, Diener 2015). | Usual approach line. |
| 9 | accept | SU-E2S scored the June 2022 repository model with its HiFi-GAN (Sec. 3.2, footnote 4). | Claims bullet: "released (June 2022 repository)". |
| 10 | accept | Crossref: Nature 620, 1037-1046; ICASSP 2023 pp. 1-5. | refs.json pages. |

Standing unchanged (below the best at publication). One sentence citing DiffMV-ETS was removed for length, and its reference dropped.
