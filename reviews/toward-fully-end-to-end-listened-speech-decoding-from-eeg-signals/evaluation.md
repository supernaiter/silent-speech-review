Evaluator: a language model separate from the writer

# Evaluation: toward-fully-end-to-end-listened-speech-decoding-from-eeg-signals (arxiv-2406.08644)

Sources checked: target text (arXiv v1, 12 Jun 2024, wiki arxiv-2406.08644/source/sc_text.txt); successor arXiv:2501.04844 Table II and Sec. III; SENSE arXiv:2609.37601 Table 1, Sec. 2 and Appendix A; MindVoice arXiv:2605.31173 Sec. 4-5; Neural2Speech arXiv:2310.04644 (wiki arxiv-2310.04644); Kapoor 2026 UEF master's thesis (wiki uef-kapoor26_thesis) Tables 6.2 and 7.2; the M08/M12 audits, notes.json, claims.md. All DOIs were resolved (Crossref) and all arXiv ids checked against the arXiv API; titles, venues, years, volumes and pages match.

Answers to the specific questions:
- Standing label: "no shared measure" is the right label. "First of its kind" would be wrong: acoustic speech had already been decoded from heard-speech scalp EEG (Krishna et al. 2020, MFCC plus Griffin-Lim; Clayton et al. 2020, WORLD features), and waveforms from listening brain recordings (Neural2Speech, ECoG, 2023-10). FESDE is only first on the N400 set, which the prose's "opened its benchmark" already says. Nothing earlier reports results on N400, so the label holds. The problem is "today" (finding 2).
- M08 count against Krishna 2020: no contradiction. Krishna 2020 predicts MFCC and turns it into audio with Griffin-Lim, so it has an intermediate acoustic feature and is counted correctly. The count is still wrong in a different way: a brain-signal precedent outside the scalp population exists (finding 1), and the denominator is off (finding 6).
- Successor and SENSE figures: 10.18 / 27.10 (successor Table II, CB-0, unseen speech) and 10.44 / 28.50 over five seeds, with the FESDE rerun at 11.71 / 19.14 (SENSE Table 1, "Audio" rows), match the sources. They are on different Mel-Corr scorers, and a stronger later result on the same split is missing (findings 2 and 3).
- M12 intervals: the pairs the section names do overlap. PT-AUDIO-EEG-FZ is 11.45 ± 0.10 and PT-AUDIO is 11.58 ± 0.12, which share 11.46-11.55. On Mel-Corr, 14.56 ± 0.70 and 14.71 ± 0.68 also overlap. The Verdict's generalisation to all five configurations is false (finding 4).

## Findings

1. **Major. False novelty claim for brain decoders, contradicted by a paper the target itself cites.**
   Text at fault:
   - Verdict: "is new for brain decoders (Appendix) but standard"
   - M08: "holds for brain recordings: none of the 6 earlier listened-speech decoders, and no earlier decoder of any brain signal, generates a waveform without an acoustic feature (Appendix)"
   - short: "waveform output is new for brain decoders"
   - The same wording appears in verdict.json, <slug>.json and row.json.

   Evidence: Neural2Speech (Li et al., arXiv:2310.04644 v1, 7 Oct 2023, ICASSP 2024; the target's ref. [5]) is a prior study under the ±6-month window. It decodes listened speech: ECoG recorded while participants "passively listened to 599 sentences" from TIMIT (Sec. 3.1.1). Its design is the same as FESDE's. An LSTM adaptor maps neural activity into the Wav2Vec2.0 speech-embedding space, and a pretrained HiFi-GAN generator "decode[s] speech waveforms from the encoded speech representations" (Abstract). The adaptor is trained with a mel loss on the generated output (Sec. 2.3), so it predicts no intermediate acoustic feature. That is the same neural-to-speech-latent-to-HiFi-GAN design. The whole-collection check in the M08 audit's novelty_check (13 records) missed it because its phrase set did not match "decode speech waveforms from the encoded speech representations".

   Fix:
   - Restrict the claim to scalp EEG: "new for scalp EEG; Neural2Speech had done it on listening ECoG in 2023".
   - Name Neural2Speech as the any-signal precedent in place of, or ahead of, the 2021 video work. It is the closer precedent: brain signal, same task.
   - Add it to the reference list and to the Appendix screen as excluded (intracranial) but deciding.
   - Keep the verdict at standard.
   - Rewrite `short`, for example: "first EEG-to-waveform decoder on the N400 set (11.45 dB MCD), since passed (9.87-10.44 dB); the design was already used on listening ECoG, and no EEG-free control shows the EEG drives the output."

2. **Major. "Today" misses a stronger result on the same split.**
   Text at fault:
   - standing.today: "Successor 10.18 dB and 27.10 on the same split [@lee2025phoneme]; SENSE 10.44 dB..."
   - Verdict sentence 1: "today it is superseded on the same split by its successor at 10.18 dB and 27.10 ... and by SENSE at 10.44 dB and 28.50"
   - M12: "SENSE (2026) reruns every N400 model"

   Evidence:
   - Kapoor (Master's thesis, University of Eastern Finland, May 2026; wiki uef-kapoor26_thesis) uses the same N400 split and the successor's code and scorer. Its baseline row reproduces the successor's 10.18 ± 0.11 / 27.10 ± 1.05.
   - Table 7.2 reports 9.87 ± 0.07 dB MCD and 51.89 ± 0.54 Mel-Corr on unseen speech (EEG foundation model, full finetuning).
   - Table 6.2 reports 10.87 ± 0.10 / 57.10 ± 0.79, and 5.63 dB on unseen subject.
   - The thesis is in the review's own screened include set (KAP26 in the M08 audit), yet it is never cited.
   - SENSE reruns only FESDE and FE-Phoneme, not "every N400 model".

   Fix: Add Kapoor 2026 [later] to standing.today and to the M08 state-of-the-art line as the lowest MCD on the split under the successor's scorer. Label it as an unrefereed thesis whose Mel-Corr scale jumps (52-83), and keep SENSE as the best five-seed, refereed-scorer comparison. Otherwise, state explicitly why a thesis is excluded. Change "every N400 model" to "FESDE and its successor".

3. **Major. The state-of-the-art gap uses wrong arithmetic and mixes scorers.**
   Text at fault: "FESDE trails by 1.0 to 1.3 dB and 13 to 14 Mel-Corr points<!--calc-->"

   Evidence:
   - From FESDE's own 14.71, the gaps are 27.10 - 14.71 = 12.39 and 28.50 - 14.71 = 13.79, so the range is 12 to 14, not 13 to 14.
   - More importantly, 28.50 is on SENSE's scorer. SENSE's own rerun of FESDE scores 19.14 Mel-Corr, not 14.71, and its rerun of the successor scores 10.73 / 26.53, not 10.18 / 27.10. Scores from different papers are therefore not like-for-like.
   - Within SENSE, the matched gap is 11.71 - 10.44 = 1.27 dB and 28.50 - 19.14 = 9.36 points.
   - Within the successor, it is 11.84 - 10.18 = 1.66 dB and 27.10 - 13.97 = 13.13 points.

   Fix: Report the gap within one scorer, e.g. "on SENSE's five-seed reruns FESDE trails by 1.27 dB and 9.4 Mel-Corr points; on the successor's scorer by 1.66 dB and 13.1 points<!--calc-->". In the Verdict, say that the successor's and SENSE's figures come from different scorers. Under SENSE's common scorer, SENSE leads the successor.

4. **Major. The Verdict overgeneralises the interval overlap.**
   Text at fault: "The ranking of the five training configurations sits inside the paper's own confidence intervals (Table 1)."

   Evidence (Table 1, unseen audio):
   - MCD: the best configuration's interval, 11.45 ± 0.10 (11.35-11.55), does not overlap PT-AUDIO-FZ, 11.71 ± 0.11 (11.60-11.82). It only touches VANILLA and PT-AUDIO-EEG at 11.55.
   - Mel-Corr: PT-AUDIO-FZ, 12.80 ± 0.71 (upper bound 13.51), lies below both PT-AUDIO-EEG (lower bound 14.03) and PT-AUDIO-EEG-FZ (lower bound 13.86).
   - So the frozen-speech-module configuration is separated from the top on both metrics, and only the top two or three overlap.
   - Separately, overlap of two per-configuration intervals over the same test pairs is not a test of the paired difference. Overlapping marginal intervals do not show non-significance.
   - The M12 section's specific claims are correct (11.45 ± 0.10 against 11.58 ± 0.12; 14.56 below 14.71).
   - The stronger argument is the retrain: the successor's FESDE at 11.84 dB lies outside every configuration's interval, so training-run spread exceeds the 0.13-0.26 dB gaps between the top configurations.

   Fix: Replace the sentence with, for example: "The named best configuration overlaps PT-AUDIO on MCD and trails PT-AUDIO-EEG on Mel-Corr, and a retrain of FESDE lands 0.39 dB worse<!--calc-->, larger than the gaps used to rank the pretrained configurations." In M12, drop the reliance on interval overlap as a test.

5. **Minor (confirmation, no change needed beyond finding 2).** The standing label is right.
   Text: standing.at_publication "no shared measure".

   Evidence:
   - Earlier acoustic decoders of heard speech from EEG exist, so the label "first of its kind" is excluded.
   - Krishna 2020 reports MCD 0.471 on four utterances; the notes record this with quotes from Sec. 1 and Sec. 2. That is a different dataset and scale, so no prior is comparable.

   Fix: none to the label. Optionally add Neural2Speech to `basis` as a listening-ECoG waveform decoder on other data.

6. **Minor. The denominator in the M08 absence claim is wrong.**
   Text at fault: "none of the 6 earlier listened-speech decoders ... generates a waveform without an acoustic feature"; Appendix "waveform with no intermediate acoustic feature 0 of 6".

   Evidence: Three of the six prior studies output text only and cannot produce a waveform, so the relevant design count is 0 of 3 acoustic decoders. The table already says "of 3". Krishna 2020's Griffin-Lim audio does not contradict the count, because it goes through MFCC, as the text says.

   Fix: Write "none of the 3 earlier acoustic decoders (6 listened-speech decoders in all)".

7. **Minor. MindVoice's evidence is merged with the N400 reruns.**
   Text at fault: "Later reruns transcribe FESDE output at a Whisper word error rate of 1.21 [4], mostly as 'short and semantically uninformative fragments' [6]."

   Evidence: MindVoice runs FESDE on the Brennan EEG and Gwilliams MEG datasets (Sec. 4) and transcribes with Qwen3-ASR (Sec. 5.2), not on N400 with Whisper. The WER of 1.2125 comes directly from SENSE Table 1, so the `<!--calc-->` marker is unnecessary.

   Fix: Rewrite as, for example: "...1.21 on N400 [4], and on another EEG set an ASR model returns mostly 'short and semantically uninformative fragments' [6]". Drop the calc marker.

8. **Minor. The M03 and M06 table rows contradict their own usual-approach cells.**
   Text at fault:
   - M03: "Pretrained VITS speech module and self-supervised EEG module" against usual "Supervised training from scratch", verdict standard.
   - M06: "S4 EEG encoder, flow connector, HiFi-GAN" against usual "Regression to acoustic features plus vocoder", verdict standard.

   Evidence:
   - Both rows describe a departure from the stated usual approach, yet carry `standard` with no audit (matched null).
   - The latent bridge into a pretrained speech decoder is the actual mechanism of the M08 change, and Neural2Speech (finding 1) is a prior of exactly that bridge. That supports `standard`, but the cells as written do not.

   Fix: Either treat M06 together with M08, citing Neural2Speech as the precedent for the latent bridge, or reword the usual-approach cells so they agree with `standard`, for example "pretrained speech generator plus neural adaptor (Neural2Speech 2023)".

9. **Minor. The Appendix uses a banned wording variant.**
   Text at fault: "Whole-collection full-text check for direct waveform generation from brain recordings (main text)".

   Evidence: writer_lessons.txt bans "full text" in published text, and the hyphenated form is the same phrase.

   Fix: Write "Whole-collection keyword check (main text) for direct waveform generation from brain recordings".

10. **Minor. The M12 state-of-the-art cell is not a result.**
    Text at fault: table cell "SENSE five-seed reruns, 2026 [4]".

    Evidence: The format requires a result on the same task and condition, or "–".

    Fix: Use "SENSE rerun of FESDE: 11.71 ± 0.04 dB, five seeds, WER 1.21 (2026) [4]", or "–".

11. **Minor. The population screen skips decoders the target cites.**
    Text at fault: Appendix, "works the target cites screened by the same rule". The named exclusions omit Neural2Speech [5], Angrick 2019 [9] and Défossez 2023 [6].

    Evidence: writer_lessons.txt requires every decoder the target cites to receive an include or exclude decision. Neural2Speech, which is intracranial, would have exposed finding 1.

    Fix: List them as excluded, with reasons (intracranial; intracranial; retrieval/classification). Flag Neural2Speech as the any-signal precedent.

12. **Minor. A dataset confound is missing that would support the EEG-free control point.**
    Text at fault: "The lead over the baseline pits a speech generator against a regression network with no EEG-free reference".

    Evidence:
    - The N400 stimuli are "synthesized, gender-neutral English speech utterances" (successor Sec. III.A), and the speech module is pretrained on single-speaker LJSpeech.
    - The unseen-subject split reuses training sentences (target Sec. 3.1), yet scores the same as unseen audio (11.46 against 11.45 dB).
    - A generator producing a sentence-average output of one synthetic voice could therefore reach these MCD values without using the EEG.

    Fix: Add one bullet under "Where the claims outrun the evidence", citing the successor's dataset description and Table 1.

Count: 12 findings (4 major, 8 minor).
