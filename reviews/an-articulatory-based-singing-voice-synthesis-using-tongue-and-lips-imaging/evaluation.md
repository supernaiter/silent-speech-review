Evaluator: a language model separate from the writer

Evaluation of the review of Jaumard-Hakoun et al., "An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging", Interspeech 2016 (pid isca-jaumardhakoun16_interspeech). Date 2026-12-11.

What was checked: the target text in full (source/text.txt, ISCA PDF, page 1467 DOI line), every number and quote in the body against it, all 12 DOIs against the DOI registry, the three audits, and counterexample hunts for both `ahead` verdicts (wiki search for pre-2016 ultrasound autoencoder / deep belief / Boltzmann work; web search for earlier singing synthesis driven by measured articulation and for earlier same-group work; the same group's Ultrafest VI 2013 paper, HAL hal-01136931).

Confirmed correct (no change needed):
- Target DOI 10.21437/Interspeech.2016-385 matches the paper's own first page and the registry; the manifest value 10.21437/interspeech.2016-1049 belongs to another Interspeech 2016 paper ("An Interaural Magnification Algorithm ..."). The correction is right and is consistently applied in md, bib, json and row.
- Hueber & Bailly, CSL 36:274-293: DOI 10.1016/j.csl.2015.03.005 is right (registry title matches); the wiki folder id doi-10.1016-j.csl.2015.09.008 does not resolve as a DOI. The review prints the correct DOI; the wiki link label is only a folder name.
- All other DOIs (Zhang 2021 IEEE Access 9:13076-13082, authors Jianyu Zhang, Pierre Roussel, Bruce Denby; Birkholz 2007-743; Hueber 2007 ICASSP 366140; Wei MTAP 75(9):5223-5245; Csapó Sensors 22(22) 8601; Tatulli ICASSP 2017 7952701; Hueber 2010 Specom 52(4):288-300; Interspeech 2011-239; 2012-225) match title, venue, year and pages.
- Numbers: 4.3 vs 5.2 dB, -1.9/-2.3 differential MOS, 84 listeners, 43,413 images, 723.55 s, 35000/5000 split, 60/40 MLP split, 30x33 pixels, 60 Hz, Table 1 (4.6/4.3/4.5 dB), 12 LSF, 0.9 dB = 17% relative, 3,413 unaccounted frames, 0.6 dB worst-size margin: all correct against the paper or correct arithmetic marked <!--calc-->.
- Quotes "confirm", "too indirect and noisy", "synthesized with residual source", "satisfying quality" are verbatim. The listening-test reading (the samples DAE.wav/Eigen.wav/Ref.wav were all excited with the LPC residual) is a correct reading of Sec. 5.2.
- Format: English only; body before the Appendix about 6,800 characters (inside 2,500-7,000); no slot codes in `short`; no pipeline words before the Appendix; no M12 section. Chronology labels: Tatulli 2017 (ICASSP, 2017-03) [concurrent] against first public 2016-09 is borderline but inside the window; Zhang 2021 and Csapó 2022 [later] correct; Wei MTAP (online 2015-11) and Hueber & Bailly (2015) prior correct.
- M04 counterexample hunt: no earlier singing synthesizer driven by measured articulation was found (wiki, web, same-group Ultrafest VI 2013 and i-Treasures capture papers, which only describe capture and contour extraction). The first-demonstration `ahead` holds; see finding 4 for its weak denominator.

## Findings

1. **Major. M06 `ahead` rests on a mischaracterized prior; a closer earlier design is missed.**
   Text at fault: M06 "1 an ultrasound-only autoencoder [5]"; References [5] "Prior; ultrasound-only PCA and autoencoder compression (M06)"; Appendix "ultrasound-only autoencoder 1"; Verdict "a deep autoencoder with a layer shared by the tongue and lip streams, absent from the 10 earlier ultrasound-to-acoustic studies".
   Evidence: Wei et al. were never read; the review takes their design from one line of Csapó 2022. Their conference version, Wei, Fang, Zheng, Lu, He, Dang, "Mapping between ultrasound and vowel speech using DNN framework", ISCSLP 2014, doi:10.1109/ISCSLP.2014.6936700 (2014-09), states in its abstract: "We use Bimodal Deep Autoencoder algorithm based on RBM to learn the relationship between speech and articulation ... We propose a mapping from ultrasound tongue image to acoustic signal with a revised Denoising Autoencoder". The MTAP 2016 journal version [5] carries the same design. So an RBM-stacked bimodal deep autoencoder with a shared layer (the Ngiam design [7]) plus a denoising autoencoder had already been used for ultrasound-to-acoustic mapping two years before the target. Its shared layer joins ultrasound and speech audio, not tongue and lips. The target's remaining novelty is narrower: the two streams joined in the shared layer are two articulatory image streams (tongue and lips), and the setting is singing. The ISCSLP 2014 paper is missing from the population, and [5] is described wrongly.
   Fix: add Wei 2014 (ISCSLP) as a prior (merge it with [5] as one design or count it as a version), read at least its abstract and method, and correct [5] to "RBM bimodal deep autoencoder shared between ultrasound and speech, denoising autoencoder for the mapping". Restate M06: "an RBM bimodal autoencoder had been used for ultrasound-to-acoustic mapping [Wei 2014]; joining the tongue and lip streams in the shared layer is new (0 of 10)". Keep `ahead` only under that narrower design, or downgrade it to `standard` if the writer judges that tongue+lips vs ultrasound+audio pairing is a minor variant. Also change "the shared-layer front end comes from audio-video work [7]" to name Wei as the in-field precedent.

2. **Major. The "today" half of the standing rests on an abstract sentence whose comparator is unclear.**
   Text at fault: Verdict "a [later] same-group model on the same data reports lower distortion and also predicts the pitch"; M04/M06 State of the art cells "Same data, lower LSF distortion (2021)"; verdict.json `standing.today`.
   Evidence: only Zhang 2021's abstract was read (audit read_fulltext loc "Abstract"). It says distortion "is reduced compared to that in an earlier study using handcrafted features and multilayer perceptrons on the same data set". The target uses learned deep-autoencoder features, not handcrafted ones. The comparator may be the target's EigenTongue/EigenLip arm (5.2 dB) or another study, not the 4.3 dB system. No value is given in the abstract. The open-access PDF at IEEE did not download here, so the comparator is still open. In context the Verdict sentence implies the later model beat this paper's 4.3 dB, and that is unsupported.
   Fix: read Zhang 2021 (CC-BY, gold OA) for its dB value and the reference it compares against. Then either give "X dB vs 4.3 dB [2]", or reword: "a [later] same-group model on the same data predicts F0 and voicing from the images as well and reports lower distortion than an earlier MLP study on those data [2]". The table cells should carry the value or "–".

3. **Minor. The same group's earlier autoencoder work on ultrasound is not counted as a prior.**
   Text at fault: M06 Usual approach; Appendix M06 "none an ultrasound study before 2016-03".
   Evidence: Jaumard-Hakoun et al., Ultrafest VI 2013 (HAL hal-01136931), Sec. IV-V, trained RBM-stacked deep autoencoders on ultrasound frames reduced to "30x33 pixels" (the target's input size) with a shared ultrasound+contour representation, and followed with ICPhS 2015 ("Tongue contour extraction from ultrasound images based on deep neural network"). These target contours, so the M06 inclusion rule excludes them. Still, they are the direct lineage of the target's autoencoder and input size, and the rules say same-group priors must be counted.
   Fix: add one sentence to M06, e.g. "The autoencoder and the 30x33 input come from the group's own contour-extraction work (2013, 2015); what is new is the acoustic target and the tongue-lip shared layer". Put the citation in References as prior.

4. **Minor. The M04 first-demonstration claim has a denominator of 1, and its deciding prior was read only at the abstract.**
   Text at fault: "0 of 1 earlier singing synthesizer uses measurement"; Appendix "Read: [3] (Abstract)".
   Evidence: the inclusion rule ("from a model of articulation") also covers earlier articulatory singing synthesizers that are not in the population, e.g. Cook's physical-model singing synthesis (SPASM/Singer, early 1990s), which was controlled by parameters, not measured articulation. These would raise the denominator without changing the verdict, since no counterexample with measured articulation was found. The rules say deciding priors are read in full, not at the abstract.
   Fix: say "0 of the earlier articulatory singing synthesizers (Birkholz 2007 and Cook's physical-model work)" or bound the population explicitly to studies with source text available. Read Birkholz Sec. 2-3 and record that location.

5. **Minor. An inference is stated as a fact.**
   Text at fault: "RBM size was chosen on spectral distortion '(see section 5.1)', computed on the test frames".
   Evidence: Sec. 3.2 refers to Sec. 5.1 for the measure only. Sec. 5.1 says the quality measures were estimated on the 5000 test examples. The paper never says that Table 1 used the test set. The equal 4.3 dB values make the reading likely, but it is still an inference, and the review itself asks the question ("Was Table 1 computed on the test set?").
   Fix: "... apparently on the test frames, since the best Table 1 value equals the Table 2 result<!--calc-->".

6. **Minor. The M03 note contradicts the M12 point.**
   Text at fault: slots.json M03 note "Hidden sizes chosen on validation error."
   Evidence: Sec. 4.2 says this for the MLPs only. Sec. 3.2 and Table 1 choose the RBM 1 size on spectral distortion, which the review itself flags.
   Fix: "MLP hidden sizes chosen on validation error; RBM size chosen on spectral distortion".

7. **Minor. A table cell and denominators are inconsistent.**
   Text at fault: M08 State of the art cell "F0 and voicing predicted from images, same data (2021)"; M06 "10 earlier ultrasound-to-acoustic studies" vs M08 "Of 7 earlier ultrasound-to-acoustic studies".
   Evidence: the M08 cell names a capability but gives no result, while the rules want a result on the same task or "–". The two denominators describe the same population under the same name. The Appendix does not say that the 3 studies with no source text (Denby 2004, Denby 2006, Wei) are dropped from M08 or why.
   Fix: put "–" in the M08 cell, or a value once finding 2 is settled. In the M08 Appendix add "7 of the 10 prior studies of the M06 population, the 3 without source text excluded", or name M08's population "7 studies with source text".

Count: 7 findings (2 major, 5 minor).
