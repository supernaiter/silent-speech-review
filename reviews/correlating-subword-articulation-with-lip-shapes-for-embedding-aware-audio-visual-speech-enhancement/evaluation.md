Evaluator: a language model separate from the writer

# Evaluation: arxiv-2009.09561 (Chen et al., MEASE)

Target text checked: wiki papers/arxiv-2009.09561/source/text.txt (arXiv v1, 2020-09-21; arXiv lists only v1). Comparators checked in their own source text: Wu et al. 2019 (arxiv-1904.03760), Saenko et al. 2009 (rs-19574628-saenko), Abdelaziz et al. 2013 (isca-abdelaziz13-twinhmm), Chern et al. 2022/2023 (arxiv-2210.17456). Audit tables in the `.audit/` folder recounted from their candidate lists.

## What holds (no change needed)

- Standing "no shared measure": holds. Within the collection, only the target pairs TCD-TIMIT with the NOISEX-92 test noises it uses (Destroyer Engine, Factory1, Babble). Earlier TCD-TIMIT AV enhancement work (Gabbay et al. 2018; Morrone et al. 2018, arxiv-1811.02480) uses other splits and interferers. The same group's later uses of MEASE (arxiv-2309.08348 and the MISP papers) report on MISP, not on this test. Labelling the re-implemented VEASE-word (LRW) as the stand-in for the usual design is fair.
- Headline numbers: correct. VEASE-word gets 2.16 PESQ and 66.26% STOI at -5 dB (Table 2). MEASE gets 2.29 and 68.96% (Table 3), and 3.42 / 93.64% at 15 dB. The `short` value of +0.13 PESQ is correct.
- Derived numbers: all correct. Place over phone is 0.03–0.07 PESQ across SNRs. Place over word is 0.01–0.05, and STOI at 15 dB favours words (92.98 against 92.96). MEASE over cMEASE is 0.02–0.08 (0.02 at -5 dB, 0.08 at 15 dB). The Table 4 leads at 5 dB are as stated: VEASE ahead by +0.05 Labial, +0.01 Mid, +0.03 High, and AEASE ahead in Dental by 0.23 (2.21 against 1.98).
- Counts: they match the audit tables. There are 37 prior includes, 14 concurrent and 29 excluded. M02: hand-crafted 21 + enhancement-loss-only 9 = 30/37, word-level 4, face recognition 2, phone 1, articulatory 0. M06: inside the network 16/37, statistical or mapping 15, recogniser-driven 3 (Kolossa 2012, Abdelaziz 2013, Zeiler 2016), variational 3. The figure "16 of the 22 deep-learning ones" matches the 2017-on subset (21 dated 2017–2019 plus the 2018 TASLP masking paper). The concurrent window (2020-03 to 2021-03) is correct for v1 2020-09.
- Priors exist and say what the review says. Wu et al. 2019 Table 3 (3 speakers, gLN) gives CI-phone 9.41 against word 8.25 dB Si-SNR, and Table 4 has CD-phone below CI-phone. Saenko et al. 2009 trains lip-image classifiers for lip opening, rounding and labiodental features. Twin-HMM: a coupled AV HMM finds the state sequence that selects the synthesis statistics.
- Early-fusion confound: accurate. §3.4 says EA and EV are "extracted by using fA and fV trained independently". MEASE's fused stream (2-layer BiGRU, §3.2) is trained on place labels from pre-trained streams. Fig. 8 therefore does not isolate the fusion stage. The authors do not raise this themselves, so presenting it as the review's own finding is correct.
- Citations: all nine external DOIs match their titles, venues, years and pages; the Neural Networks DOI gives 143:171–182 (2021).

## Findings

1. **major. The Table 4 rebuttal is contradicted by the same table.**
   - Text at fault: "Leads this small, from one run each and two test speakers, show no place-specific pattern."
   - Evidence: the review cites only the 5 dB column. At 0 dB, VEASE also leads AEASE in Labial (1.81 vs 1.75), Mid (2.29 vs 2.21) and High (1.99 vs 1.95), plus Velar (1.68 vs 1.64). AEASE leads in Low, Retroflex, Coronal, Glottal and Dental. So the same three places the authors name (§4.4) favour the visual embedding at both 0 and 5 dB. "No place-specific pattern" overstates the case.
   - Fix: "The leads are small (0.01–0.05 PESQ at 5 dB) but recur for Labial, Mid and High at 0 dB too; with one run each and two test speakers, a per-place split this fine cannot be called complementarity without repeated runs or a significance test." This is about the same length.

2. **minor. Wrong description of Wu et al.'s finding (Verdict, `verdict.json` position, `.json` expert_take_long).**
   - Text at fault: "extends Wu et al.'s finding that coarser phone classes beat words".
   - Evidence: phones are finer units than words. Wu found CI-phones better than words and better than CD-phones (§3.3.1–3.3.2). "Coarser" applies only to the CI-against-CD comparison.
   - Fix: "extends Wu et al.'s finding that phone targets beat word targets, and context-independent phones beat context-dependent ones".

3. **minor. M02 precedents leave out the authors' own speech-attribute line.**
   - Text at fault: "the idea has two precedents."
   - Evidence: the target takes its 10 place units and the CI-phone mapping "as in [48, 49]" (§2.4, Table 1 caption). These are Siniscalchi and Lee's articulatory-attribute detectors from the senior author's group, and the place-and-manner attribute line is cited as [33–35] (§1). By the same-group-priors rule, these are earlier designs that train classifiers on place classes, though on audio.
   - Fix: add "and the place inventory itself comes from the senior author's earlier audio attribute detectors (refs. 48–49 of the target)". Keep it length-neutral by trimming the State-of-the-art sentence.

4. **minor. The Saenko quote is used out of context.**
   - Text at fault: "trained lip-image classifiers on articulatory features "always visible in the image"".
   - Evidence: Saenko et al. write that they "use features associated with the lips, since they are always visible in the image". "Always visible" refers to the lips: the features were chosen because they are lip features. That is the opposite of the target's place classes, which include velar and glottal.
   - Fix: "trained lip-image classifiers only on lip features (opening, rounding, labiodental), chosen because the lips are "always visible in the image"". The existing clause on velar and glottal classes then reads as the contrast.

5. **minor. The review flags a confound in the target but not the same confound in the prior it leans on.**
   - Evidence: in Wu et al., the word embedding is trained on LRW and the CI-phone embedding on the LRS2 pre-train set (§3.2–3.3.1). This is the same label-versus-domain confound the review raises against the target in §4.3.
   - Fix: add a few words, e.g. "(word on LRW, phones on LRS2, so the same confound)".

6. **minor. The early-fusion confound is stated correctly but incompletely.**
   - Evidence: Middle-i models also pass EV and EA through one shared-weight stack sE ("sE(·) in Equation (23) has the same params as that in Equation (24)", §3.4). MEASE does not impose this. Fig. 8 therefore differs from MEASE in two ways besides the fusion stage.
   - Fix: in the claims-outrun bullet, add "and forces both embeddings through one shared-weight stack (Eqs. 23–24)".

7. **minor. Table cells.**
   - M13 is "Not stated" yet judged "standard"; the verdict vocabulary has "not reported" for this.
   - The M09 and M10 Usual-approach cells read "Confirmation" and "Correction", which are slot names, not designs.
   - Fix: set M13 to `not_reported` in `slots.json` and the `.json` verdict map. Set the M09/M10 `field` to "None" or "–".

8. **minor. Process notes and a wrong field in the `.json`.**
   - Text at fault (verification_status): "target read in the arXiv v1 version, journal version not compared table by table" and "Fig. 8 values are not given in the text and are not used".
   - Evidence: these are process notes (writer lessons: strip them from JSON).
   - A second error: `en.speaker` = "Not stated" is wrong. The paper splits by speaker: 57 training speakers, 2 unseen test speakers (§4.1).
   - Fix: drop or reword the two verification_status values as plain facts, e.g. "Fig. 8 gives no numeric values". Set `en.speaker` to "Speaker-independent: 57 training, 2 unseen test speakers".

Note on length: the body before the Appendix is about 6,960 characters. Fixes 3–6 must be offset by trims (for example, the M02 State-of-the-art sentence) to stay under 7,000.

Count: 8 findings (1 major, 7 minor).
