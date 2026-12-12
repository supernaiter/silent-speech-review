Evaluator: a language model separate from the writer

# Evaluation: On the Audio-visual Synchronization for Lip-to-Speech Synthesis (arxiv-2303.00502 / cvf-niu23-slts / cvf-niu23-slts-avsync)

Sources checked: the target in both versions (arXiv text, tables numbered 1-7 with Offset-R² columns; the ICCV text, tables numbered 1-5 with GRID-4S-Async and no R² columns), VCA-GAN (arxiv-2204.01726), RobustL2S (arxiv-2307.01233), Hegde et al. 2023 (arxiv-2403.01087), Hegde et al. 2022 (arxiv-2209.00642), Kefalas et al. (arxiv-2306.15464, arxiv-2307.16584), Gaddy & Klein 2020 (arxiv-2010.02960) and 2021 (arxiv-2106.01933), the Janke KIT dissertation (doi-10.1109-taslp-2017-2738568 source), the 30 concurrent and later systems in the review's own population, and Crossref for all ten DOIs.

Verified as correct: every Table 2 number quoted (a-STOI, w-WER, k-WER, R²), the 0.044/0.016/0.116 alignment effects, 0.661/0.584/0.596/0.757/0.738/0.566/0.583, PESQ 1.931 vs 2.008, MOS 1.858/2.042/4.267, the 70k iterations and batch 24, the 61 shifts within ±300 ms, the 90/5/5 split, about 80 ms chemistry lag, "no available ground truths" (§5.3), ICCV GRID-4S-Async k-WER 8.67% to 4.25%. All ten DOIs and the arXiv ids match their titles, venues, pages and years. The concurrent label of RobustL2S (arXiv 2023-07) and the prior label of Varshney et al. (arXiv 2022-06) are right. No later video-to-speech system in the population corrects training offsets. linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/on-the-audio-visual-synchronization-for-lip-to-speech-synthesis as required. No banned or pipeline words appear before the Appendix.

## Findings

1. **Major. The "today" state of the art on recorded references misses a later, higher TCD-TIMIT result, and the review leaves out SLTS's own recorded-reference score.**
   Text: verdict.json `standing.today` "best on recorded references 0.596, RobustL2S"; M12 **State of the art:** "On three-speaker TCD-TIMIT, RobustL2S (2023) [concurrent] reaches 0.596 STOI on recorded references [8]".
   Evidence: Hegde, Mukhopadhyay, Jawahar, Namboodiri, "Towards Accurate Lip-to-Speech Synthesis in-the-Wild", ACM MM 2023 (doi:10.1145/3581783.3611787, first public October 2023, so [later]). It is in the review's own population as a later system. Its Table 1 gives TCD-TIMIT lip speakers, Lip2Wav setting: STOI 0.61, ESTOI 0.42, PESQ 1.34, which is above RobustL2S's 0.596. SLTS's own STOI on the recorded TCD-TIMIT-LS references is 0.606 (arXiv Table 2, vanilla column), so on recorded references SLTS is about level with the later system. It leads VCA-GAN (0.584) by only 0.022 and RobustL2S by 0.010<!--calc-->.
   Fix: in `standing.today` and the M12 State of the art line, write: "best on recorded references 0.61 STOI, Hegde et al. 2023 [later], against SLTS's own 0.606 on recorded references (Table 2); 0.661 on self-re-timed references remains the highest reported." Add the paper to References with the [later] label. The headline "new best" at publication still holds, because 0.606 beats 0.584 on recorded references, and the review should give 0.606 as that support.

2. **Major. The GRID-4S "level" judgment uses the wrong yardstick and is too generous.**
   Text: Verdict "its GRID-4S 0.757 against 0.738 [3] is only level"; M12 "On GRID-4S the lead over Kim et al., 0.019 STOI [3], is below that alignment effect"; `standing.basis`.
   Evidence: Tables 5-7 re-time the test references with SLTS's own DSM offsets (§5.6). They do not use the frontend's best-of-61 shift that produced VCA-GAN's +0.044. The matched yardstick is SLTS's own re-timing gain. On GRID-4S that gain is 0.703 to 0.757 (+0.054; Table 2 vanilla against Table 5). On TCD-TIMIT-LS it is 0.606 to 0.661 (+0.055), and on chemistry 0.215 to 0.757<!--calc-->. On recorded references SLTS's GRID-4S STOI is 0.703. That is below Kim et al. (0.738), Lip2Wav (0.731) and VCA-GAN (0.724) as published, but the splits differ. So on GRID-4S no lead is shown, and SLTS is lower on recorded references, not "level". The same yardstick shrinks the TCD-TIMIT lead from 0.077 to 0.022, which still stands. The chemistry sentence "the leads stand" holds only on re-timed references: on recorded references SLTS scores 0.215 against Hong et al.'s 0.566, which is the data-offset effect the authors describe.
   Fix: replace the "level" wording with: "on GRID-4S no lead is shown: 0.757 is on references re-timed by its own offset module, a re-timing worth 0.054 to SLTS itself, and on recorded references it scores 0.703 against 0.738 [3] (different random splits)". In M12, measure each lead against SLTS's own re-timing gain (0.054, 0.055), not VCA-GAN's frontend gain. Keep the TCD-TIMIT judgment with the 0.022 recorded-reference lead. Say that the chemistry comparison is only meaningful after re-timing.

3. **Major. The M02 "ahead by design" claim narrows the setting to video without saying so, misses the closer EMG precedent, and conflicts with the cross-signal precedent used for M12.**
   Text: Verdict "0 of 23 earlier video-to-speech systems estimate and undo the offset of their training pairs"; M02 "The nearest earlier design is outside video: Gaddy and Klein align silent EMG to vocalized audio targets by dynamic time warping refined with a partially trained model [9], across two recordings"; Appendix "named in the text"; short "with an offset correction no earlier system had".
   Evidence: Gaddy & Klein, "An Improved Model for Voicing Silent Speech", ACL 2021 (arXiv 2106.01933, prior; §2.3) computes the loss on silent EMG by running DTW between the model's predicted features and the vocalized target at every training step. It then takes "the mean of aligned pairwise distances". This aligns the output to a training target of unknown timing inside the loss, which is the principle the review credits to the DSM ("shifts its output before the loss, assuming nothing about the recorded pair"). The 2020 paper's framing in the review is accurate, but the 2021 paper is closer and is not named. rules.txt says novelty counts precedents from any signal unless a narrower boundary is justified explicitly. M12 already applies that rule: it is "standard" because of an EMG precedent [5]. M02 instead counts only video (EMG decoders sit among the 17 "other sensors" excluded), and the Appendix gives no reason for the narrower boundary. The real design difference does hold up: a learned, single, bounded shift predicted from lip and audio embeddings, used to correct asynchrony within co-recorded pairs, instead of a monotonic warp across separate recordings.
   Fix: state the boundary. In M02, write: "First in video-to-speech (0 of 23); in EMG-to-speech, Gaddy and Klein already aligned predictions to targets of unknown timing inside the loss by DTW at every step [2021 ref]. What is new is a learned single offset per clip for co-recorded pairs, which keeps the frame-level loss and needs no parallel recording." Keep "ahead by design" only with that justification in the text and in the Appendix inclusion rule, or downgrade if the boundary cannot be justified. Change the short line to "...with an offset correction no earlier video-to-speech system had". Cite Gaddy & Klein 2021 (ACL 2021, doi:10.18653/v1/2021.acl-short.23, arXiv:2106.01933).

4. **Minor. The word-error range mixes metrics.**
   Text: "word error falls 24% to 41% on all three corpora".
   Evidence: the 41% is GRID-4S k-WER (4.92 to 2.92). GRID-4S w-WER falls from 15.33% to 12.83%, which is 16% (Table 2)<!--calc-->.
   Fix: write "k-WER falls 41% on GRID-4S (w-WER 16%) and w-WER 24-25% on TCD-TIMIT-LS and chemistry".

5. **Minor. The chemistry comparison is the best Lip2Wav case, and the authors' own caveat is not credited.**
   Text: M12 "chemistry (0.757 against 0.566 for Hong et al. [11], lead 0.191 against 0.116) the leads stand".
   Evidence: §5.6 (arXiv; ICCV §5.5) states "On dl and eh, SLTS performs similarly or slightly worse than the SOTA work [10]". On dl, SLTS scores 0.565 against Hong et al.'s 0.576 (Table 7 / ICCV Table 5).
   Fix: add "on two of five Lip2Wav speakers (dl, eh) SLTS is level or behind, as the authors state (§5.6)".

6. **Minor. The M11 row contradicts the body.**
   Text: the table row "M11 Reference construction | Self-re-timed references (Tables 5-7) | Recorded references | – | standard".
   Evidence: the body treats self-re-timed references as a departure from the usual design and as the main confound. A row whose choice differs from the usual approach, with no stated reason for "standard", reads as an error.
   Fix: give the row a note ("departure; assessed under M12"), or fold it into M12 and set M11 to the recorded-reference design the authors also report (Table 2 vanilla columns).

7. **Minor. The M12 evidence leaves out the precedent's own warning.**
   Text: "EMG-to-speech scoring already aligned output to reference by DTW before mel-cepstral distortion [5]".
   Evidence: in Ch. 6, Janke writes that DTW alignment improves MCD, so "it would be unfair to compare" aligned MCDs with unaligned ones, and he applies DTW-MCD to every compared condition. Tables 5-7 do what the precedent warns against. This strengthens the M12 conclusion.
   Fix: add one clause: "and the same work warns that comparing aligned with unaligned scores is unfair [5], which Tables 5 to 7 do".

8. **Minor. Mixed version numbering and the R² argument.**
   Text: "DSM accuracy rests on agreement with the frontend (R² 0.862, 0.796, 0.982, Table 2)"; table references throughout.
   Evidence: Table 2, Tables 5-7, §5.6 and the R² columns follow the arXiv numbering. The ICCV version (the cited DOI) numbers the main table as Table 1 and the comparisons as Tables 3-5, and it drops the R² columns entirely, so it reports no DSM accuracy check at all.
   Fix: say once, in the header line or at first use, that tables and sections follow the arXiv numbering. Add "the ICCV version drops the R² check".

9. **Minor. Body length is at the cap.**
   Evidence: the body from Verdict to Appendix is 7,027 characters with the `<!--calc-->` markers and 6,961 without.
   Fix: if check_review.py counts the markers, trim about 30 characters. Applying finding 2 can make the M12 paragraph shorter.

Count: 9 findings (3 major, 6 minor).
