# Response to the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Neural2Speech (arXiv:2310.04644v1, 7 Oct 2023; ICASSP 2024), the target's ref. [5]: ECoG while participants "passively listened to 599 sentences"; a pretrained speech autoencoder decodes "speech waveforms from the encoded speech representations" with a HiFi-GAN generator; an adaptor maps neural activity into that space. Prior under the window. | Verdict, M08 section, short, standing basis, M06/M08 table notes, Appendix, M08 audit (screen additions, novelty check, read entries), references |
| 2 | accept | Kapoor 2026 thesis Table 7.2: 9.87 dB on unseen speech; baseline row copied from the successor ("The baseline results were taken from [8]"). SENSE reruns only FESDE and the successor. | Verdict sentence 1, M08 state of the art, M12 state of the art, standing.today, Appendix |
| 3 | accept | Gaps restated within one scorer: SENSE 11.71-10.44 = 1.27 dB, 28.50-19.14 = 9.36; successor 11.84-10.18 = 1.66 dB, 27.10-13.97 = 13.13. | Verdict, M08 state of the art, audit state_of_the_art key |
| 4 | accept | Table 1: PT-AUDIO-FZ (11.71 ± 0.11; 12.80 ± 0.71) separated from the top; top configurations differ by 0.13-0.26 dB, less than the 0.39 dB retrain shift. | Verdict last sentence, M12 section |
| 5 | accept (no change) | Label "no shared measure" kept; Neural2Speech added to basis. | standing.basis |
| 6 | accept | Design count is over the 3 acoustic decoders. | M08 section, Appendix, audit design_counts |
| 7 | accept | MindVoice runs FESDE on other EEG/MEG corpora; SENSE gives 1.2125 directly. | Verdict sentence on transcription; calc marker dropped |
| 8 | accept | M06 usual cell names the speech-latent adaptor precedent; M03 note cites the pretrained-generator precedent. | slots.json M03, M06 |
| 9 | accept | Wording changed to "keyword check (main text)". | Appendix |
| 10 | accept | Cell now gives the SENSE rerun of FESDE: 11.71 dB, five seeds, word error rate 1.2125. | slots.json M12 |
| 11 | accept | Cited decoders now listed: Neural2Speech, Angrick 2019 (intracranial), Defossez 2023 (retrieval), Willett and Metzger (intracortical, ECoG). | Appendix, M08 audit screen additions |
| 12 | accept | Successor Sec. III.A: "synthesized, gender-neutral" stimuli; target Sec. 3.1: train set 7,200 pairs from 18 subjects, held-out subjects hear training sentences; Table 1 11.46 vs 11.45 dB. | Where the claims outrun the evidence |

Counts: 12 findings; 11 accepted with changes, 1 accepted with no change needed; 0 rejected.
