Evaluator: a language model separate from the writer

# Evaluation: Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones (doi-10.1109-tim.2025.3583386)

## Sources checked

- **Target paper:** the copy held under both wiki ids, which is the arXiv:2504.13921 v1 PDF (SHA-256 fa4736fc…). Pages 2, 5, 6 and 7 were rendered to read Fig. 1, 4, 5 and 6.
- **Journal version:** the IEEE TIM accepted manuscript "TIM-25-01227" from the University of Cambridge repository (https://api.repository.cam.ac.uk/server/api/core/bitstreams/0d87f867-5edb-4c1a-a0fa-99387d485d30/content). The PDF is dated 2025-06-16.
- **Comparison papers:**
  - Maier-Hein et al. 2005 (PDF in the wiki)
  - Raugas et al. 2010
  - Meltzner et al. 2008
  - Wu et al. 2024
  - SilentWear (arXiv 2603.02847)
  - Kurotaki et al. (arXiv 2608.27048 and the Research Square v1)
  - AESSI (arXiv 2609.21436)
  - Dong et al. 2024 (author PDF)
  - Srivastava et al. 2024, QuietSync (Microsoft Research PDF)
  - Shafiq et al. 2024 (wiki)
- **Citations:** every DOI was checked against Crossref and every arXiv id against arxiv.org.

## What checked out

- **Numbers from the target:**
  - 96%, 76.5% and "nearly 40%".
  - The 80/20 split, the 3-s windows and the silver paste (Sec. IV).
  - The 5% steps in Fig. 4, which match 20 test samples per class.
  - The ±2.7-point interval: 1.96·√(0.96·0.04/200) = 2.72.
- **Numbers from the comparison papers:**
  - Maier-Hein: 97.3% and 76.2% (abstract and Table 1). Three speakers, seven gel Ag/AgCl channels, within-session round robin, 1,600 test samples per speaker.
  - Raugas: 95.13% over nine speakers on 65 words.
  - SilentWear: 77.5 ± 6.6% silent, with four subjects, eight commands and three days.
  - Kurotaki: 97.2 ± 1.3% on 30 words with three subjects. It is later work, first public 2025-11-07.
  - AESSI: 92.24% on 25 sentences, with three seeds.
- **M12 tally:** the member labels in the audit add up. 15 test on trials from the training recordings, 1 after repositioning, 1 under electrode shift and 8 are not resolved, for 25 in total.
- **Citations:** all 14 DOIs and all six arXiv ids match their titles, venues and years.
- **Timing labels:** Meier et al. (2025-09-26) is correctly [concurrent]. SilentWear, Kurotaki and AESSI are correctly [later].
- **Format:**
  - The body is 6,977 characters under the checker's rule.
  - There is no Japanese and no pipeline vocabulary before the Appendix.
  - `short` contains no slot codes.

## Findings

1. **Major: the review is labelled as the journal article, but it evaluates arXiv v1 only and misses author statements added in the journal version.**
   - **Text at fault:**
     - The header line ("IEEE Transactions on Instrumentation and Measurement · 2025 · doi:10.1109/TIM.2025.3583386").
     - "Headphone contact changes between wearings and with head movement; the split contains neither, and speaker overlap is not stated (Sec. III.A)."
     - "The authors themselves call the vocabulary and participant pool limited (Sec. IV)."
     - The figure locations "Fig. 5" and "Fig. 6".
   - **Evidence:** the accepted manuscript has 11 pages and about 60k characters of text, against 37k for v1. It adds the following:
     - Table I, a comparison with Deng, Ullah, Tan, Li and Wang.
     - A photograph of the device (Fig. 2) and a gravimetric check of coating uniformity.
     - An SNR comparison of filter types, and a static-versus-head-movement SNR test (18.9 dB against 12.7 dB).
     - Training and validation loss curves over 70 epochs (new Fig. 6), and a mean AUC of 0.98.
     - A longer limitations passage: "While this work focuses on demonstrating technical feasibility and model robustness under controlled settings, we acknowledge the need for broader validation ... a follow-up protocol involving over 20 participants ... to rigorously assess cross-user generalization, inter-session variability, and the real-world readiness of the proposed system."

     The figure numbers also change between versions: v1 Fig. 4, 5 and 6 become Fig. 5, 8 and 9. The rules call for a version check, and caveats the authors state themselves must be credited to them.
   - **Fix:**
     - Keep the standing on the v1 numbers, which are unchanged (96%).
     - Either mark the cited locations as "arXiv v1" or switch them to the journal numbering.
     - In M12, credit the authors with stating that inter-session variability and cross-user generalization remain untested (journal Sec. IV). Note that the journal adds a measured SNR drop under head movement (18.9 to 12.7 dB) but still reports no accuracy under movement or after re-donning.
     - Record the URL, retrieval time and SHA-256 of the accepted manuscript in the work-folder metadata.

2. **Major: Fig. 6 shows error bars on every bar, which contradicts "one run".**
   - **Text at fault:**
     - M06: "the gain over ResNet (Fig. 6) comes from one run with unreported baseline settings (Sec. III.D.1)".
     - "Superiority over single-channel and non-adaptive baselines (Abstract) rests on one split with unreported baseline settings (Fig. 6, § III.D.1)."
   - **Evidence:** on rendered page 6 of v1, every bar in Fig. 6 has an error bar. 1D SE-ResNet is about 96 ± 2 and 1D ResNet about 88.5 ± 4. The paper never says what the bars represent (seeds, folds or subjects). The single 80/20 split is accurate; "one run" is not.
   - **Fix:** write "the gain over ResNet (Fig. 6) carries error bars of unstated origin on one 80/20 split, and the baseline settings are not reported". Add a question to the authors asking what the error bars represent.

3. **Major: the M05 section and the concurrent list leave out QuietSync, the closest system with the same form factor.**
   - **Text at fault:** "The earmuff is thus the first worn object with every electrode dry to report word results (Appendix) …", and the list of concurrent exclusions in the Appendix.
   - **Evidence:** Srivastava, Winters, Gable, Wang, LaScala and Tashev, "Whispering Wearables: Multimodal Approach to Silent Speech Recognition with Head-Worn Devices", ICMI '24, 4–8 November 2024, doi:10.1145/3678957.3685720.
     - It mounts "novel, foam-based, dry electrodes (ExG)" on headphones, glasses and a VR face interface.
     - It recognizes 12 silent commands from 9 participants: 94.2% user-dependent with IMU fused, and 84.3% from ExG alone (Sec. 7).
     - It was first public on 2024-11-04, five months before the target's 2025-04-11, so it is [concurrent].

     Because `ahead` is judged against prior work only, QuietSync does not remove that verdict. It is still the nearest design: dry electrodes on consumer headphones, used for silent words. Two things separate it from the target. It fuses IMU signals, and it pools electrodes across form factors.
   - **Fix:**
     - In the M05 section, add QuietSync as [concurrent] with a one-sentence contrast.
     - Add it to the Appendix concurrent exclusions and to refs/bib.
     - Consider it as a worn-object comparison in the M05 state-of-the-art sentence.

4. **Major: the `ahead` capability rests on an electrode property that, by the review's own account, the paper does not state.**
   - **Text at fault:**
     - "none of 25 earlier surface-EMG word classifiers reports results from a worn object with every electrode dry".
     - "The earmuff is thus the first worn object with every electrode dry …".
     - "Two limits are the paper's own: the text leaves the material of the reference and ground unstated (Sec. II.A.2), and no accuracy is reported against attached electrodes on the same words (Sec. II.A.1)."
   - **Evidence:**
     - Fig. 1 draws REF and GND on the earmuff but gives no material.
     - Sec. II.B.1 says only that "the earmuff-integrated textile electrodes do not have adhesive fixation".
     - The review's contrast with Wu et al. 2024 depends on exactly this point, since Wu used a wet mastoid reference. So "every electrode dry" is an inference from Fig. 1, not a reported fact.
     - "The paper's own" also attributes two of the reviewer's findings to the authors. The paper does not state either of them as a limitation.
   - **Fix:**
     - Restate the first demonstration in terms of what the paper reports: "the first silent-word results from dry sensing electrodes built into a worn object". Wu et al. 2024 classified voiced words only, and AlterEgo reported results with conductive paste only. This claim holds whatever the reference material is.
     - If "every electrode dry" is kept, mark it as an inference ("REF and GND are drawn on the earmuff, Fig. 1").
     - Replace "Two limits are the paper's own" with "Two gaps remain in the paper".

5. **Minor: the standing calls the target level with Raugas 2010, whose conditions do not match, and omits a closer ten-word anchor.**
   - **Text at fault:** "… and with 95.13% on 65 mouthed words [[3]]".
   - **Evidence:**
     - Raugas used a vocabulary 6.5 times larger, with session-dependent models per speaker. Equal accuracy on 65 words is the stronger result, so "level" overstates the target against it.
     - Maier-Hein reports 97.3% speaker-dependent, within session, with gel electrodes and 1,600 test samples per speaker. The target pools four subjects with dry electrodes. Its gap to Maier-Hein lies inside the ±2.7-point interval, so "level" is defensible there once the conditions are named.
     - Meltzner et al. 2008, which is in the population, reports 96.7% on ten mouthed digits.
   - **Fix:** write "level with the best ten-word results (97.3% [2]; 96.7%, Meltzner 2008), below 95.13% on a 6.5-times larger vocabulary [3]", or drop Raugas from "level".

6. **Minor: the 25-study population misses earlier surface-EMG closed-set classifiers that are in the collection, so the denominators are too small.**
   - **Evidence:**
     - Shafiq et al. 2024, IEEE Access, doi:10.1109/ACCESS.2024.3356597, online 2024-01-22. Subvocal words with vocabularies of 70 and 96 words, recorded with four Delsys electrodes taped to the face. The best subject reaches 98.6% on 70 words (Table 2). The ten-word averages over ten subjects are in Table 3, which is an image and was not read.
     - doi-10.1109-tnsre.2023.3266299 (2023): high-density arrays on adhesive tape, 33 phrases, a 60/20/20 split with five-fold cross-validation.
     - doi-10.1088-1757-899x-1062-1-012055 (2021): facial EMG, five Acehnese words, four subjects.
     - Dong et al. 2024 cite their own earlier silent-speech study with dry nanowire facial EMG (their ref. 45). That study is not checked.

     All of these use attached electrodes, so neither `ahead` nor the absence claim changes. The counts do change, to at least 24 of 28 attached and about 17 of 28 tested on trials from the training recordings. Shafiq should also be checked as a standing anchor.
   - **Fix:** add these studies, recount them, and update the Appendix, slots.json and the audit tally.

7. **Minor: Dong et al. 2024 is labelled [concurrent], but it is prior work.**
   - **Text at fault:** "Concurrent; online 2024-10; cited by the target as ref. 20. [concurrent]".
   - **Evidence:** Crossref gives an online date of 2024-10-01. That is more than six months before 2025-04-11, since the window opens on 2024-10-11. The study uses a self-adhesive facial patch with four ionic-gel electrodes and reports 91.5% keyword accuracy under five-fold cross-validation.
   - **Fix:** relabel it as prior and count it as attached electrodes tested on trials from the training recordings.

8. **Minor: the M05 state of the art compares results across different protocols and metrics.**
   - **Text at fault:** "the paper's 96% on ten words stays above the fully dry neckband of 2026, 77.5% silent balanced accuracy …", and the table cell "77.5%, eight commands, worn neckband".
   - **Evidence:**
     - SilentWear reports balanced accuracy with a rest class and per-subject models, using cross-validation over sessions recorded on three different days.
     - The target reports plain accuracy on one random split of pooled samples.
     - State-of-the-art cells require the same task and condition.
   - **Fix:** name the protocol difference ("on a harder multi-day protocol"), or set the cell to "–" and keep the comparison in the prose only.

9. **Minor: the objection to "nearly 40%" has little weight.**
   - **Text at fault:** "The single-channel decline of 'nearly 40%' does not say whether it is points or relative (§ III.D.1)."
   - **Evidence:** in Fig. 6, single-channel SE-ResNet is about 57% against 96%. That is about 39 points and about 41% relative, so both readings come to roughly 40.
   - **Fix:** drop the bullet, or replace it with the real gap: the "best-performing single channel" is chosen without any stated selection data.

10. **Minor: the question about the checkpoint should cite where the validation set appears.**
    - **Text at fault:** "What validation data selected the checkpoint in Algorithm 1 …".
    - **Evidence:**
      - Algorithm 1 (v1 p. 5) says "Evaluate accuracy on validation set".
      - The journal version adds validation loss curves (journal Fig. 6).
      - Sec. III.A defines only an 80/20 train/test split.
    - **Fix:** ask "Algorithm 1 and the loss curves use a validation set that Sec. III.A does not define; was it carved from the 80% or taken from the 20% test split?"

## Count

10 findings: 4 major and 6 minor. The majors are:
1. A version mismatch with author caveats left uncredited.
2. "One run" contradicted by the error bars in Fig. 6.
3. QuietSync, a concurrent dry-electrode headphone system, missing.
4. "Every electrode dry" resting on a reference material the paper does not state.
