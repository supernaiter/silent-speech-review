Evaluator: a language model separate from the writer

# Evaluation: Deep Speech Synthesis from Multimodal Articulatory Representations (arXiv:2412.13387)

Source checked: the arXiv v1 text (17 Dec 2024) in the wiki folder `papers/arxiv-2412.13387/source/text.txt`. It is the target article. Comparators read: arxiv-2307.02471 (Wu 2023, Table 4 and Sec. 2), isca-otani26_interspeech (Tables 1-2, Secs. 4.1, 4.4, 5), isca-otani23_interspeech, doi-10.18653-v1-w19-1703 (Cao 2019), arxiv-2102.03786 (EMA2S), arxiv-2312.13603, and the M03 audit candidate list. MRI2Speech (arXiv 2412.18836) was checked on its arXiv abstract page.

## Checks that pass

- Standing at publication. The 33.4% vs 69.5% comparison is matched: same speaker, same 12 sentence test utterances, same Whisper Large scorer, both from Table 3 of the target. The review labels the 2023 paper's own figure as CER on all 25 utterances, and verdict.json gives the re-run's CER (48.2%) as well. With a 36-point gap, and the unimodal 50.9% also far below 69.5%, "new best" holds even without repeated runs. The earlier MRI results the reviewer found (Otani 2023 on ATR503 and USC-TIMIT, Csapó 2020, Yu 2021) use other speakers and corpora, so none of them is a matched prior.
- Otani 2026. The figures are correct: Table 2, read speech, 4.5-11.1% dWER over 4 held-out test speakers; rtMRI image input; USC 75-speaker corpus. Wu 2023 [19] confirms the target's speaker comes from that same Lim et al. corpus, so "same corpus" is right. The "[later]" label is right.
- 18.6 / 17.4 / 36.0 points. 69.451 - 50.865 = 18.586 and 50.865 - 33.434 = 17.431 (Table 3). Both are marked <!--calc-->.
- 7.9 hours. It is in Sec. 4.1.1 and Table 1.
- Table 4 MOS. Bi-modal (no deep feature loss) scores 3.46 ± 1.01 against unimodal 3.51 ± 0.96. This is the only cell in Tables 3-4 where a multimodal row trails the unimodal row, so the contradiction with the Sec. 5 quote is real. Quotes from the abstract, Sec. 4.5 and Sec. 5 match the text.
- Missing estimated-EMA rows. Sec. 4.2 and Sec. 4.5 mention these runs, and neither table has them. The criticism is correct.
- M03 "ahead by design". The 68-study population (58 one-sensor, 10 simultaneously recorded and fused, 0 pooled) and the read deciding priors are consistent with the audit. EMA2S (one sensor plus paired spectrogram features) and Cao 2019 (separate PMA and EMA models) are described correctly. I found no counterexample: no earlier synthesis study (before 2024-06, or before Dec 2024) trains one model across separately recorded datasets of different articulatory sensors. Style-A2S (2312.13603) pre-trains on an audio TTS corpus and then EMA, which is one sensor. TaLNet and its 2023 follow-up fuse ultrasound and lips recorded simultaneously. The nearest cross-modality pooling of separate datasets I know of is in EMG recognition with unpaired audio, which the inclusion rule excludes (recognizers).
- Citations. The DOIs for Wu 2023, Wu 2022, Scheck 2023, EMA2S, Hueber 2011 and Cao 2019 resolve to the stated titles and venues. Otani 2026's DOI matches the ISCA record in its source manifest.
- Format. Body (Verdict to before Appendix) is about 6,700 characters. English only. I found no banned wording outside reference link labels. All state-of-the-art cells are "–".

## Findings

1. **Major. The claim that adding EMG worsens MRI results is misstated, and the review's own numbers contradict it.**
   - Text at fault (body): "For MRI, adding EMG makes WER worse (41.3% with and 39.0% without the loss, against 33.4% and 39.2% bi-modal, Table 3)". The LinkedIn post repeats this as "adding EMG makes MRI results worse".
   - Evidence: Table 3. Without the deep feature loss, tri-modal is *better* than bi-modal on WER (39.005 vs 39.239) and on CER (21.361 vs 21.938). Tri-modal is worse only with the loss (WER 41.326 vs 33.434). On MCD, SpeechBERTScore and MOS, tri-modal without the loss is slightly worse than bi-modal.
   - Fix: "For MRI, adding EMG helps only marginally without the loss (39.0% vs 39.2% WER) and hurts with it (41.3% vs 33.4%), Table 3". In linkedin.txt, replace "adding EMG makes MRI results worse" with "adding EMG does not help MRI and hurts the best configuration".

2. **Major. The state-of-the-art sentence in M03 names the wrong "best MRI result".**
   - Text at fault: "Under other conditions the best MRI result is 4.5-11.1% dWER on held-out speakers from image input, with no second sensor (2026)".
   - Evidence, prior work: Otani et al. 2023 (isca-otani23_interspeech, in the M03 population as one-sensor, prior) reports 0.7% WER on the single-speaker ATR503 Japanese rtMRI database (Azure ASR, Sec. 5).
   - Evidence, concurrent work: MRI2Speech (Shah et al., arXiv 2412.18836, 24 Dec 2024, ICASSP 2025) reports 15.18% WER on USC-TIMIT MRI and 11.71-23.11% on unseen speakers. It goes through text, which may put it outside this setting.
   - Evidence, metric and subset: 4.5-11.1% is dWER on the read-speech subset only. Per-speaker overall dWER in Otani 2026 Table 1 is 8.2-23.5%. dWER is scored against ASR transcripts of the original audio with Parakeet, not against true transcripts with Whisper.
   - Fix: "Under other conditions, on the same 75-speaker corpus, image input reaches 4.5-11.1% read-speech dWER (ASR of the original audio as reference) on four held-out speakers (2026) [3]; single-speaker rtMRI of a different corpus and language reached 0.7% WER earlier (Otani et al. 2023)". Add "read-speech" to the Verdict clause as well. verdict.json already has it.

3. **Minor. The whole 18.6-point gap is credited to "the decoding path".**
   - Text at fault: "18.6 of the 36.0 points come from the decoding path" (and "carries more than half of the headline gain", the M06 note, and the short summary).
   - Evidence: the unimodal encoder-decoder and the Vocoder [4] baseline differ in more than the decoding path (Sec. 4.1.2, 4.2). The new system has a speech-unit intermediate, a decoder trained on VCTK, and 155 rather than 170 points, MRI upsampled to 100 Hz and audio at 16 kHz. The baseline maps 83.3 Hz MRI directly to 20 kHz.
   - Evidence: the abstract's "transfer learning methods" can fairly include training the decoder on a separate audio corpus (Sec. 3.3). So "the abstract credits all 36 points to transfer learning" is only an overreach with respect to multimodal pre-training.
   - Fix: "18.6 of the 36.0 points come from the change from the earlier vocoder to the unimodal encoder-decoder pipeline (speech-unit decoding path and preprocessing) and 17.4 from multimodal pre-training<!--calc-->". Say that the abstract's attribution is unclear rather than wrong.

4. **Minor. The tri-modal loss effect is stated without its metric scope.**
   - Text at fault: "the loss helps bi-modal but hurts tri-modal training".
   - Evidence: in tri-modal rows the loss hurts WER and CER (41.3 vs 39.0; 26.4 vs 21.4). It improves MCD (8.336 vs 8.396), SpeechBERTScore (0.731 vs 0.726) and MOS (3.30 vs 3.11).
   - Fix: "on WER and CER, the loss helps bi-modal but hurts tri-modal training".

5. **Minor. The MOS argument compares gaps to rating spreads.**
   - Text at fault: "every MOS gap in Table 4 lies inside the stated spreads of about one point from 100 ratings<!--calc-->".
   - Evidence: if the ± is a per-rating SD, the standard error of a 100-rating mean is about 0.1. For the largest gap to unimodal (3.69 vs 3.51), the standard error of the difference is about 0.13, so the gap is about 1.4 SE<!--calc-->: not significant, but not "inside a one-point spread" either. The review's own question asks whether ± is an SD.
   - Fix: "no MOS gap in Table 4 exceeds about 1.5 standard errors of the difference if ± is the per-rating SD over 100 ratings<!--calc-->".

6. **Minor. The basis says the 2023 vocoder is the only earlier system on this speaker.**
   - Text at fault (verdict.json `basis`): "The only earlier system scored on this speaker is the group's 2023 vocoder".
   - Evidence: Wu 2023 Table 4 also scores two CBL baselines on this speaker (84.7% and 84.2% CER). HiFi-CAR was the best of three.
   - Fix: "The best earlier system on this speaker is the group's 2023 vocoder (69.2% CER on all 25 test utterances, against 84.2-84.7% for two baselines in the same paper), re-run by the authors...".

7. **Minor. The 69.2% CER clause in the Verdict invites a false match with 69.5% WER.**
   - Text at fault: "against 69.5% for a re-run of that system (Table 3), whose own paper reported 69.2% CER on all 25".
   - Evidence: the matched CER of the re-run on 12 utterances is 48.2% (Table 3). The near-identical 69.2/69.5 pair is a coincidence of different metrics and test sets.
   - Fix: add "(48.2% CER on the 12)" after "re-run of that system", or drop the 69.2% clause from the Verdict and keep it in verdict.json.

8. **Minor. The data-volume figure uses the whole corpus.**
   - Text at fault: "pre-training adds 7.9 hours of EMA speech".
   - Evidence: 7.9 h is the whole HPRC corpus. Pre-training uses its 85% train split (10,935 of 12,865 utterances), roughly 6.7 h<!--calc-->. The tri-modal runs add the 3.9-hour EMG corpus too.
   - Fix: "adds the HPRC EMA corpus (7.9 hours in total, 85% used for training) and, in tri-modal runs, 3.9 hours of EMG speech".

9. **Minor. The "ahead" verdict does not state its form of repetition.**
   - Text at fault: M03 "Ahead by design." The paragraph gives MRI and EMG results but never says how the rule on repetition is met for single-speaker targets with no repeated runs.
   - Fix: add "The gain repeats across two target sensors, each a different speaker and dataset (MRI, Table 3; voiced EMG, Table 4); there are no repeated runs."

10. **Minor. linkedin.txt matches the standing except where findings 1 and 3 apply.**
    - Text at fault: "18.6 of the 36 WER points come from the new decoding path (speech units plus a vocoder trained on audio)" and "adding EMG makes MRI results worse".
    - Fix: apply the wording from findings 3 and 1. The standing ("the best result on this speaker when it appeared", Otani 2026 as later work under other conditions) is consistent. If the dWER sentence stays, add "on read speech".

Count: 10 findings (2 major, 8 minor).
