Evaluator: a language model separate from the writer

Evaluation of the review of arXiv:1803.04840 (Van keirsbilck, Moons, Verhelst, 2018). Date: 2026-12-12.
Sources checked: target text (wiki papers/arxiv-1803.04840/source/text.txt, v1, sha256 1100df3e...), Abdelaziz & Kolossa 2014, Potamianos & Neti 2000, Talaat & Hassan 2025, Whisper-Flamingo Table 3, NTCD-TIMIT 2017 (wiki texts), the two topic audits, notes.json, slots.json, verdict.json, linkedin.txt; Crossref for all 15 DOIs; web search for earlier compute reporting in lip reading.
Gate rerun: check_review.py 0 FAIL, 1 WARN ("77 papers read in full besides the target"); body 6,838 characters.

## Findings

### 1. (major) M12 verdict contradicts the review's central finding
Text at fault (table row): "| M12 Evaluation | Midpoint-frame accuracy per reference segment vs an HMM baseline | Error of decoded sequences | – | standard |"
Evidence: the review's Verdict and its first "claims outrun" bullet rest on this component. They say the scoring is not comparable and the state-of-the-art claim does not hold. The row then calls it `standard`, while its own "Usual approach" cell names a different design (error of decoded sequences). SKILL.md defines `standard` as "matches the usual approach". The review-format M12 rule allows a section or `behind` when the missing element "undoes a named conclusion", and here it undoes the abstract's "over 14 percentage points better than the state-of-the-art". Segment classification with known boundaries does have precedent (Potamianos & Neti 2000, "the toy problem of audio-visual phonetic classification", which the review itself cites). So either reading is possible, but the row as written is self-contradictory.
Fix: choose one. (a) Mark M12 `behind`. Audit it against at least 3 earlier TCD-TIMIT or TIMIT-style AV phone or viseme recognisers that decode sequences, e.g. Harte & Gillen 2015 and Sterpu & Harte AVSP 2017 (isca-sterpu17_avsp, which has no source text in the collection). Read and name the best one, then state the yardstick. (b) Keep `standard`, but change the Usual-approach cell to "segment classification or sequence decoding" and add a note: the protocol is legitimate, but it is not the protocol of the baseline it is compared against. Option (a) fits the review's argument better.

### 2. (major) The standing conclusion rests on how the baseline was scored, which nobody read, and it leaves out the authors' own wording
Text at fault (Verdict): "while the 59% and 44% it beats come from the corpus paper's HMM baseline [1], [2], so the "over 14 percentage points" claim does not rank the system". Also in "claims outrun": "so "over 14 percentage points" (Abstract) and "up to 16%" (§6) compare different measurements."
Evidence: extra.json verification_status states that Harte & Gillen 2015 "has no source text in the collection; its baseline values and scoring are taken as the target reports them". The target never says how the baseline was scored. It even calls the visual baseline "viseme classification accuracy ... using HMM-based classifiers" (§4). It also says it skips decoding "for more direct comparison of network performance" (§3). Both are fairness points the review should report before criticising. The protocol is clearly different on the target's side: reference boundaries, midpoint frame, no decoding. On the baseline's side, "different measurement" is an inference. It is a strong inference, because an HTK HMM recogniser decodes sequences, but the review states it as fact. The "claims outrun" bullet ("not stated to be scored on the same segments") is the honest form, and the Verdict goes beyond it.
Fix: read Harte & Gillen 2015 §IV-V (IEEE TMM, doi 10.1109/TMM.2015.2407694). If it confirms continuous HTK recognition scored with insertions and deletions, quote it and keep the conclusion. If not, rephrase as: "the paper does not show the HMM baseline was scored on the same reference segments; an HMM recogniser decodes sequences, so the margin is not shown to rank the system<!--calc-->". In both cases, add one clause crediting the authors' "classification" wording (§4) and their reason for skipping decoding (§3). verdict.json `standing.basis` and `short` need the same change.

### 3. (major) The M06 verdict gives a reason the cited prior does not support
Text at fault: "Weighting each stream by how certain it is (§5) is the design of Abdelaziz and Kolossa, whose MLP maps reliability measures to frame-dependent weights". In the Verdict: "a trained network setting per-frame stream weights from stream confidence was published in 2014 [3]".
Evidence: Abdelaziz & Kolossa 2014 differs from the target on every axis that defines the design.
- Inputs: hand-designed model- and signal-based reliability measures, against the subnetworks' learned outputs.
- Training: regression on oracle stream weights found by EM, against end-to-end training on the task loss.
- What is weighted: one scalar exponent per stream on coupled-HMM log-likelihoods, against a weight vector over concatenated neural features (Fig. 7).

The review admits as much ("The new part is weighting learned features inside the network"). The M06 audit's own `usual_approach` note says "no prior decoder read weights the streams' learned features from those features inside the recogniser". Under SKILL step 4 (a), that is the ahead-by-design condition, as far as the 81-prior keyword-match population allows. `standard` can still be defended under rules.txt, because the gain appears once: one corpus, one noise type, no matched-training control, no repeated runs. If that is the reason, the review has to say so.
Fix: rewrite the reason, e.g. "The idea of confidence-driven per-frame weighting is from the reliability line [11], [3]; applying it to learned features inside the network has no read prior (Appendix). It stays standard because the gain is shown once, on one corpus and one noise type, and is not matched for noise training." Change the Verdict sentence and the slots note ("Per-frame learned weighting predates it (2014)") to match.

### 4. (major) M13 state of the art is a different task, which breaks the same-task rule for the table cell
Text at fault (table): "Over 40 FPS, under 500 MB on an embedded board (2025) [8]". In the text: "a [later] visual speech model runs at over 40 FPS in under 500 MB on a Jetson Xavier NX (2025) [8]".
Evidence: Talaat & Hassan 2025 (SignKeyNet) is evaluated on MIRACL-VC1, "10 individuals ... 10 distinct words". That is isolated-word visual-only recognition on a 10-word vocabulary, not audio-visual phone recognition on continuous speech. Rule 4 of the evaluation brief allows state-of-the-art cells only for the same task and condition, otherwise "–". As the line for "cost is now measured on devices", it is also weak. The review already cites stronger later cost reports: Ryumin et al. 2023 ([16], audio-visual recognition timed on mobile devices), MobiVSR and MobiLipNet ([9], [10]).
Fix: set the M13 table cell to "–". In the text, use an audio-visual on-device result such as Ryumin 2023 [16], with its device, timing and task taken from its text, or say that no later work reports cost on this task. Drop or demote Talaat 2025.

### 5. (minor) M06 state of the art is not the best entry in the table it cites
Text at fault: "a [later] ViT front end trained on 90k hours reaches 2.9% WER against 6.1% audio-only (2022, tabulated in 2024) [12]".
Evidence: Whisper-Flamingo Table 3, the same NoiseX babble 0-SNR column, lists "LP Conformer [28] NoiseX - 100k - - 0.9 1.9", i.e. 1.9% noisy AVSR WER, lower than 2.9%. The review itself says word error on LRS3 gives no gap to this paper.
Fix: cite the best entry, 1.9% (LP Conformer, 100k h, as tabulated in [12], no audio-only noisy value). Alternatively keep 2.9/6.1 and say explicitly that it was chosen because it is the best entry with an audio-only pair.

### 6. (minor) The scope and tier of the M13 absence claim are overstated
Text at fault (Appendix): "Usual design, no inference cost reported: 132 of 132 for FLOPs." JSON tier: "confirmed (design labels on reading, unique studies)". Body: "none of 132 earlier lip-reading and AVSR decoders gives a FLOP count".
Evidence: The audit note says the zero comes from keyword matches ("no prior or [concurrent] decoder matches FLOPs, MACs, multiply-add or multiply-accumulate in its main text"), not from reading all 132 papers. Synonyms such as "operations per second", "MIPS", "computational complexity" and "real-time factor" are not covered. The claim may well hold: I found no pre-2017-09 FLOP or MAC counts in the collection, and a web search found only hardware or smartphone lip-reading timing work outside the collection (e.g. a 2009 smartphone lip-reading system, IRI 2009; an embedded lip-tracking front end, Eurospeech 2003, under 4 MHz CPU), none of which reports FLOPs. Two further points:
- The target's own reference [21] (Yuan et al. 2006, "Speech recognition on DSP: issues on computational efficiency") shows that this kind of accounting was established in embedded audio ASR. The target uses it to estimate the baseline's size.
- The 2 "timed on named hardware" priors are bounded to the collection.

Fix: label the tier in the Appendix as "keyword matches over the main text (FLOP, MAC, multiply-add), matches checked", and list the synonyms that were not covered. Add one clause in the M13 section: "accounting common in embedded audio ASR (the target's reference 21), first applied here to lip reading and AVSR". `ahead` by design stands within that scope.

### 7. (minor) Wrong baseline for the "0.49-point loss"
Text at fault: "Against video alone the gain is 7.5 points at 0 dB<!--calc-->, with a 0.49-point loss on clean audio<!--calc-->".
Evidence: 76.19 − 75.70 = 0.49 is the loss against the audio-visual network without attention (Table 3), not against video alone (51.02). Table 3 also labels that column "40dB", not clean, and Fig. 6 shows 76.16 where Table 3 gives 76.19. That is an internal inconsistency in the paper worth one clause.
Fix: "Against video alone the gain is 7.5 points at 0 dB<!--calc-->; against concatenation it loses 0.49 points at 40 dB<!--calc--> (Table 3; Fig. 6 shows 76.16)."

### 8. (minor) "Four fused systems"
Text at fault: "repeated over the TIMIT sweep, three CNN front ends and four fused systems".
Evidence: Table 3 lists four systems. Two of them are audio-only and visual-only, so only two are fused.
Fix: "and the four systems of Table 3".

### 9. (minor) Two scoring descriptions misstate the paper
Text at fault: "the video branch sees only that frame (§4)" and "Boundaries come from the reference transcript, so no insertion or deletion is possible (§3)".
Evidence: §4 says "only the image frames corresponding to the middle of each phoneme interval ... are processed". The CNN-LSTM therefore sees the sequence of midpoint frames of the whole sentence, not one frame. The no-insertion point is the reviewer's inference; §3 does not say it.
Fix: "the video branch sees only the midpoint frame of each reference interval (§4)". Also: "...from the reference transcript (§3), so insertions and deletions cannot occur<!--calc-->."

### 10. (minor) Wording about noise retraining is inconsistent between sections
Text at fault (M06 section): "Only the attention network was retrained "with varying levels of additive white noise" (§5)."
Evidence: the source sentence is "The network is first trained with clean audio, then retrained with varying levels of additive white noise to enable the AN to learn...". "The network" is ambiguous between the attention network and the full model. The Verdict's "only the attention network is described as retrained" is the accurate form. The question to the authors already covers this.
Fix: write "Only the attention network is described as retrained ..." in the M06 section too.

### 11. (minor) Unsupported absence claim about later work
Text at fault (Verdict): "and no later result uses this protocol".
Evidence: no Appendix count or search supports it. verdict.json `standing.today` is null and its `basis` repeats the claim.
Fix: drop the clause, or back it with an Appendix count of later TCD-TIMIT lipspeaker results and their protocols.

### 12. (minor) The 77-read WARN, Appendix padding and process wording
Text at fault (Appendix): "earlier reads in the topic table, all [later]: [16], [17]"; "reliability-rule prior [11] from the topic table reads"; "non-decoders removed on reading; versions merged by title, key and a merge list".
Evidence: the WARN comes from the reused append-only topic tables: 13 read entries in M13 and 145 in M06, which give 77 unique papers. The rules accept that. The review's own reads are 8 (4 per topic), within budget. Of the cited works:
- Used in the argument: [9], [10], [11].
- Cited only to list earlier reads from the topic table: [16] Ryumin 2023 and [17] SwinLip 2025. That is padding.

"Removed on reading", "a merge list", "topic table reads" and the JSON tier "design labels on reading" are process notes.
Fix: either drop [16] and [17], or use [16] as the M13 state-of-the-art line (finding 4) and drop [17]. Rephrase the Appendix as plain data, e.g. "non-decoders excluded; versions merged", "reliability-rule prior [11]".

## Checked without findings
- Every number in the M13 section matches Tables 1-3 and §3/§6: 4.14e9, 485.77, 41.91, 1.05e9, 27.39, 39.90, 82.04/80.98, "six times". The calculation 30 × 1.12e9 = 3.36e10 against §6's "30 · 10^9" is correct and is a real inconsistency in the paper.
- Verdict numbers are right: 75.70, 58.55, 59/44, 42.03, 51.02, and 58.55 − 42.03 = 16.52.
- Abdelaziz 2014's 23.72% relative error reduction on GRID is quoted correctly, as is Potamianos 2000's "toy problem" wording.
- Dating is right: v1 2018-03-13; Petridis 2018 (arXiv 1802) and Wand 2018 (arXiv 1804) are [concurrent]; Zhou 2019 (arXiv 1811) is [later]; Stafylakis 2017 (arXiv 1703) is prior.
- Standing has no stronger matched result that the review missed. NTCD-TIMIT (Abdelaziz 2017) explicitly excludes the 3 lipspeakers, so it is not a matched comparator.
- All 15 DOIs resolve to the stated titles and years on Crossref. Saitoh 2011 has an ISCA URL.
- linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/resource-aware-design-of-a-deep-convolutional-recurrent-neural-network-for-speech-recognition-throug, which matches the slug. Its content matches the Verdict, so it will need the same edits if findings 2, 3 or 11 change the Verdict.
- English only; no pipeline words before the Appendix; `short` has no slot codes; body is 6,838 characters.

Count: 12 findings (4 major, 8 minor).
