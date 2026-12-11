Evaluator: a language model separate from the writer

Date: 2026-12-11. Review evaluated: high-fidelity-neural-speech-reconstruction-through-an-efficient-acoustic-linguistic-dual-pathway-fra.md with verdict.json, slots.json, the M06 audit, notes.json, plan.json and extra.json. Sources checked: target VoR text (wiki pmc-12962650-hiresrecon, eLife JATS); eLife reviewed preprint v1 (prod--epp.elifesciences.org/api/preprints/109400v1, built on bioRxiv 10.1101/2025.09.24.678428v1 posted 2025-09-25; file sha256 a6e65e6ae4af2da62286561cd98b8b65f0ec9535c589f5a4365f28abfab15cf0; bioRxiv itself returned 403); Neural2Speech (arxiv-2310.04644); Li et al. 2024 bioRxiv (doi-10.1101-2024.12.16.628596); Liu et al. 2023 (pmc-10256166-tonal-synth); Moses et al. 2016 (pmc-5031534-nsr); Crossref records for all seven DOIs. Gate re-run: 0 FAIL, 0 WARN, body 6,910 characters.

Checks that passed:
- First-public numbers: reviewed preprint v1 (= bioRxiv v1) gives the same headline values as the VoR: WER 18.9 ± 3.3%, PER 12.0 ± 2.5%, MOS 3.956, R² 0.824; acoustic path 74.6% / 28.1% / 2.878; linguistic path 17.7% / 11.0% / 4.822 / 0.627; "37.4%" and "599"/"499" also appear in v1. The standing uses first-public numbers. The noise-replacement control, the two-to-three-times limitation, the "error correction" caveat and the 219/92-word answer were added in revision. The review evaluates the VoR, so those points are fair, but see finding 7.
- Precedents: Liu et al. 2023 lists Yuanning Li as an author ("a team that included the senior author" is correct). It combines decoded tone and syllable labels with input from nondiscriminative electrodes into one mel spectrogram (Fig. 2D); the description is right. The target's reference list cites neither Liu 2023 nor Card 2024 ("two of them uncited" is right). Card 2024 (medRxiv 2023-12) is prior work, and its quote matches.
- 27 of 30: the audit has 30 prior decoders, each with a decision, and the design labels match the counts. But see finding 4 on duplicates.
- Same data: no other result on the nine-participant TIMIT-listening ECoG set turns up among the group's papers or the later candidates. The same-group items are a STAR Protocols Mandarin text decoder, a Mandarin dataset, and encoding studies. No closer listening-ECoG reconstruction beats 12.0%. "No later result on these recordings" holds.
- DOIs: all seven resolve to the stated titles, venues and years (Neural2Speech ICASSP 2024 pp. 2200-2204; Card NEJM 391(7):609-618; Metzger Nature 620:1037-1046; Liu Sci Adv 9(23) eadh0478; Akbari Sci Rep 9:874; eLife 14 RP109400, VoR 2026).
- Numbers checked against the paper: 12.0, 18.9, 28.1, 74.6, 17.7, 0.824/0.627, 3.956/4.822, 2.878, 92/219 (42.0%), 70/20/10, 599/499, 28.6 and 71.6 [2] all match. "About 14 minutes" (70% of 20) is marked <!--calc-->.
- Format: English only; no pipeline words before the Appendix ("prep" matches only "preprint"); `short` has no slot codes; M12 has no section of its own.

## Findings

1. **Major: the standing compares PER values from two different phoneme scorers.**
   - Text at fault (Verdict sentence 1, verdict.json `short`, `standing.prior_best`, and the M06 table cell): "reaches 12.0% phoneme error rate … against 28.6% PER for the group's earlier acoustic-only decoder on the same recordings"; "Best result on its ECoG heard-sentence data: 12.0% phoneme error vs 28.6% before"; and in the M06 section, "close to Neural2Speech's 0.286 PER on these data".
   - Evidence: the recognizer that produced 28.6% scored the clean original speech at 18.9 ± 8.2% PER ([2], Results; Neural2Speech Sec. 3.2.2: "the raw speech PER = 0.189"). The target's recognizer scores the original speech with −5 dB added noise at 6.0 ± 1.5% PER (Results, "The acoustic and linguistic performance"). The two scorers differ by a factor of about three on near-clean speech, so 12.0 vs 28.6 is not like-for-like. The writer's own verification_status admits the recognizer differs, but the Verdict, `short` and table still present the comparison as matched.
   - Further error: `standing.basis` says "the paper's own acoustic pathway reproduces the earlier 28.1% PER". The earlier value is 28.6%, and 28.1% under the stronger scorer is not a reproduction of it.
   - Fix: state the standing on matched scorers. Use the within-paper comparison (acoustic path 28.1% → 12.0% under one scorer), or the prior's own ceiling (28.6% against its 18.9% clean-speech floor). Say explicitly that the published 28.6% used a recognizer that scores clean speech at 18.9%. Set the M06 State of the art cell to "–", or name the scorer on both sides. Drop "close to Neural2Speech's 0.286". Correct `standing.basis`.

2. **Major: the M06 `ahead` is credited to the merged design, but the gain comes entirely from the word-decoder plus text-to-speech pathway, and the only matched comparison is internal.**
   - Text at fault: the section heading "M06 Decoding: acoustic and linguistic pathways merged by voice cloning", "Verdict: ahead, by result on a matched condition", and the slots note "By result on the same recordings".
   - Evidence: the linguistic path alone has WER 17.7% and PER 11.0% (Results, "The linguistic pathway"). The merged output is worse on both (18.9%, 12.0%). The authors say the output's phoneme error structure "is largely inherited from … the pre-trained text-to-speech (TTS) model" (Fig. 4 legend). Rule (b) requires beating a published prior value on a matched condition. Because of finding 1, the prior is not matched; the only matched comparison is against the paper's own acoustic path, so the evidence rests on an internal ablation. The design that carries the gain, decoded text voiced by text-to-speech, is Card 2024 [4], which the review itself cites.
   - Fix: keep `ahead` only under rule (c), or under (b) with the result stated on the paper's own matched baseline. Name the component that earns it: the first word-token decoder plus text-to-speech applied to heard-speech ECoG, at 11.0% PER under the paper's scorer. State that fusion adds R² and nothing to intelligibility. Rename the slot choice and note so the `ahead` is not attributed to the voice-cloning merge.

3. **Minor: a possible sentence-text overlap between training and test is raised but not tied to the verdict it threatens.**
   - Text at fault: "Results give 599 sentences, Methods 499 [1]" and the question "Does any test sentence's text also occur among the training trials?"
   - Evidence: 599 trials drawn from 499 TIMIT sentences, split at random by trial (Methods), leaves room for about 100 repeated sentence texts across splits <!--calc-->. A word-token decoder can exploit such repeats, and the authors' overlap check counts words, not sentences (Author response). This is the M12 issue that could undo the `ahead` in finding 2.
   - Fix: add one sentence linking the 599/499 gap to possible sentence repeats across the random split, and name the M06 result it would undo.

4. **Minor: two reports of one experiment are counted as separate priors, and the state-of-the-art entry cites the later of the two.**
   - Text at fault: Appendix "acoustic only 27" of 30, and reference [2] labelled the state of the art.
   - Evidence: Neural2Speech (arXiv 2023-10) and Li et al. 2024 (bioRxiv 2024-12) report identical values: PER 28.6 ± 11.0% (0.286 ± 0.110), best participant 26.1 ± 10.3%, raw speech 18.9 ± 8.2%. They are the same participants, split and decoder. The rules require repeated reports to be deduplicated.
   - Fix: merge them, giving 26 of 29 acoustic-only. Cite the first report, Neural2Speech 2023-10, for 28.6% PER, and keep [2] for the listener word-recognition figure of 71.6%.

5. **Minor: a perceived-speech linguistic decoder on the same paradigm is missing as context for the word pathway.**
   - Text at fault: "The paper adds a word-token decoder voiced by pretrained text-to-speech".
   - Evidence: Moses et al. 2016 (J Neural Eng, 10.1088/1741-2560/13/5/056004, pmc-5031534-nsr) decoded phoneme sequences from ECoG while participants heard the same 499 TIMIT stimuli, scored by PER. Moses et al. 2018 classified heard TIMIT sentences in real time. Their PERs are far higher, so the standing is safe. They are excluded from the population only because they produce no audio, yet they are the prior work for decoding linguistic units from heard TIMIT in the same paradigm.
   - Fix: add one sentence naming Moses 2016 as the prior linguistic decoder for this paradigm, or state the exclusion in the Appendix.

6. **Minor: the 37.4% attribution is the reviewer's own arithmetic but is not marked; the paper's own 58% figure is not used.**
   - Text at fault: "The claimed '37.4% improvement in MOS scores over conventional methods' (Discussion) is over the paper's own acoustic path (2.878)", and "PER 28.1% to 12.0% (57% relative<!--calc-->)".
   - Evidence: 3.956 / 2.878 − 1 = 37.5%. This fits but is inferred, since the paper does not say which baseline. The paper states "PER drops by 58%" (Results, voice cloner).
   - Fix: add <!--calc--> to the 37.4% sentence and word it as an inference ("matches the gain over the acoustic path"). Quote the paper's 58% or note that the 57% is computed from the group means.

7. **Minor: the version is not stated, and some criticisms apply only to the revised text.**
   - Text at fault: the "real-time" conflict bullet and the noise-control bullet.
   - Evidence: the two-to-three-times limitation and the noise-replacement control (Fig. 3 supp. 3) are absent from reviewed preprint v1 and were added in the 2026 revision. At first public, "enabling real-time speech reconstruction" stood with no latency stated at all. The criticism holds against the VoR, but the review never says which version it judges.
   - Fix: state once (Appendix or bibliographic line) that the VoR is reviewed and that the headline numbers are unchanged from the 2025-09 preprint. Alternatively, phrase the real-time point as unsupported in v1 and contradicted in the VoR.

8. **Minor: the MOS cost of merging is stated without the authors' explanation.**
   - Text at fault: "merging adds spectral similarity and costs naturalness" and "lower MOS (3.956 vs 4.822)".
   - Evidence: the authors note that the linguistic path's MOS (4.822) exceeds the ground truth (4.234) because Parler-TTS was trained on cleaner speech than TIMIT (Fig. 3 legend). Part of the "cost" is the loss of an above-ground-truth artefact.
   - Fix: credit the authors' note and compare the merged MOS with the ground truth (3.956 vs 4.234) as well.

9. **Minor: slots.json gives `n` where `matched` is null.**
   - Text at fault: M01–M05 and M07–M13 carry `"matched": null` with integer `n` values (for example M01 n 3882, M05 n 7329).
   - Evidence: the rules say "int n only when matched is set". These n values are slot-filled totals, not design counts.
   - Fix: remove `n` from every slot whose `matched` is null.

10. **Minor: the Card precedent is worded more strongly than its quote.**
   - Text at fault: "decoded text was already spoken in a cloned voice [4]".
   - Evidence: the quote is "text-to-speech software designed to sound like his pre-ALS voice". The M06 section uses this wording, but the Verdict says "cloned".
   - Fix: use "in a voice built to sound like the participant's pre-ALS voice" in the Verdict.

Count: 10 findings (2 major, 8 minor).
