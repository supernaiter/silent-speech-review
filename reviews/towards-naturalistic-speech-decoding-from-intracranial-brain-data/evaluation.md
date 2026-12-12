Evaluator: a language model separate from the writer

# Evaluation: towards-naturalistic-speech-decoding-from-intracranial-brain-data

Target: Berezutskaya, Ambrogioni, Ramsey, van Gerven, EMBC 2022, doi:10.1109/EMBC48229.2022.9871301. Wiki source `papers/doi-10.1109-embc48229.2022.9871301/source/sc_text.txt` is the publisher's version (pp. 3100-3104, Radboud repository). I found no earlier preprint, so the first-public date of July 2022 and the window (prior before 2022-01-11) are correct.

## Points the caller asked about

**(1) M04 `ahead` and standing "first of its kind".** I searched for earlier film or movie-watching intracranial work that reconstructs or decodes acoustic or speech features:
- Berezutskaya et al. 2017 (J Neurosci) and 2020 (PLoS Comput Biol): encoding models of the film soundtrack. Berezutskaya et al. 2020 (Sci Rep): visual semantics. None reconstructs the soundtrack. The audit rightly excludes them.
- Berezutskaya et al. 2022 (Sci Data, the iEEG-fMRI film dataset, March 2022, [concurrent]): contains no decoder.
- Haufe et al. 2018 (NeuroImage, the *Dog Day Afternoon* film, ECoG, EEG and fMRI): inter-method correlation only, with no stimulus reconstruction.
- Isik et al. 2018 (movies, intracranial): decodes visual content only.
- Agravat, Hamilton et al. 2026 (movie clips, sEEG): encoding models only, and it is [later] anyway.

I found no earlier work that reconstructs speech or sound spectra from film-watching intracranial data. Envelope tracking with audiovisual talkers (for example Zion Golumbic 2013, MEG) falls under the exclusion rule. The `ahead` verdict and the standing therefore hold for now, with one open candidate (finding 3).

**(2) M06 `standard`.** Both precedents are real and correctly dated as prior.
- Akbari 2019 (first public June 2018): ECoG reconstructs the 256-unit bottleneck of an autoencoder trained on 80 h of speech, and its decoder turns that into sound. The wiki text confirms this.
- Wang 2020 (ISBI, April 2020): the full text is open at NSF PAR (par.nsf.gov/servlets/purl/10196072). It pre-trains a wGAN generator from i.i.d. Gaussian latent vectors on a corpus of 4,876 spoken words, then maps ECoG recorded while participants listen to words into that latent space. This is the GAN-Z design almost exactly. The verdict is right and in fact understated (finding 1).

**(3) The "today" figures.** Both are correct.
- Fodor 2024: Table 1 gives best validation MSE 0.6520 (subject 60). Only validation MSE is reported numerically.
- Li 2026: mel-spectrogram correlation 0.824±0.029 and WER 0.189 on TIMIT. Crossref lists eLife vol. 14, issued 2026-03-05. The bioRxiv preprint 2025.09.24.678428 dates first public to September 2025, which is correct. The same group's Dec 2024 bioRxiv (10.1101/2024.12.16.628596) is a separate paper.

## Findings

1. **major** (M06 section): "What is left is an adversarial generator with no encoder; no non-adversarial latent is tested."
   - Evidence: Wang et al. 2020 (full text, NSF PAR) also pre-trains an adversarial generator (wGAN) from Gaussian latents with no encoder at pre-training, then trains an ECoG encoder into that latent space. The sentence implies a residual novelty that the uncited prior already had. The review also takes Wang's design from the abstract only ("taken from its published abstract"), although the open full text was available.
   - Fix: replace with "Wang et al. pre-trained a Wasserstein GAN generator from Gaussian latents on spoken words and mapped heard-word ECoG into its latent space [5], the same design as GAN-Z; only the film data and the added discriminator-feature loss differ." Read the full text and log it as a deciding prior. Drop "taken from its published abstract" from the Appendix and from `verification_status`.

2. **minor** (Appendix M04/M06 population): "Prior studies: 10 unique, 9 classified".
   - Evidence: earlier heard-speech spectrogram reconstructions are missing. Examples are Wang, Wang and Flinker 2018 (arXiv 1811.02694, ECoG, heard words, WaveNet) and Holdgraf et al. 2016 (Nat Commun, ECoG spectrogram reconstruction). Santoro 2017 (natural sounds, fMRI) is left "unclassified" although its audio-only stimulus is evident from its abstract.
   - Effect: none of these is a film, so M04 and M06 stand. The denominators "of 9" are still undercounts.
   - Fix: add and decide these works, then restate the counts (for example "audio only N of N").

3. **minor** (M04 counterexample hunt, State of the art): "this 2022 test-set r = 0.64 is still the only test score".
   - Evidence: a University of Texas thesis, "Linear decoding models of rich audiovisual stimuli utilizing intracranial recordings" (repositories.lib.utexas.edu item 2dd8094d-…, Hamilton lab), maps intracranial high-gamma to the mel-spectrogram and pitch of children's movie trailers and reports "robust reconstructions". I could not establish its date (the repository refused access).
   - Effect: if it was issued before 2022-01-11, M04 `ahead` and the standing "first of its kind" fail. If it was issued later, the "only test score" claim for today may fail.
   - Fix: date it and decide it in the M04 audit. Otherwise word the today claim as "the only peer-reviewed or preprint test score".

4. **minor** (13-components table, M06 and M12 state-of-the-art cells): "TIMIT: mel r = 0.824" and "TIMIT: WER 18.9%".
   - Evidence: the rules allow state-of-the-art cells only for the same task and condition. Clean TIMIT sentences are not the film condition, and the target reports no WER.
   - Fix: set both cells to "–" and keep the TIMIT figures in the prose, labelled as a different condition.

5. **minor** (Claims section): "for the direct decoder pitch "was hard to detect", giving "zero values in many cases" (Fig. 5)".
   - Evidence: both quotes are from the Sec. IV.B text. Fig. 5 only illustrates them.
   - Fix: cite "(Sec. IV.B)".

6. **minor** (M06 section, credit to the authors): the authors state that the idea comes from their group's own GAN-latent decoding in vision: Seeliger et al. 2018, Dado et al. 2022, Le et al. 2021 (Sec. II, refs [12]-[14]). The review does not credit this.
   - Fix: add one clause saying the authors present GAN-Z as a transfer of their vision GAN-latent decoders (Sec. II). This supports `standard`.

7. **minor** (Claims section): "Sec. IV.B is headed ...".
   - Evidence: the stronger overreach is in the Abstract: "We show that the novel approach provides more accurate reconstructions compared to the baselines". Sec. IV.B itself reports Vanilla r = .64 > GAN-Z r = .49.
   - Fix: quote the Abstract sentence with its location.

8. **minor** (Verdict, last sentence): "Intelligibility and a decoder for a single patient remain unshown, since all 687 electrodes of 9 patients feed one model".
   - Evidence: pooling explains the missing per-patient result, but not the missing intelligibility test. Intelligibility is unshown because there is no listener or ASR test (Sec. V).
   - Fix: "Intelligibility is untested (no listener or recognizer test, Sec. V), and no single-patient decoder is reported, since all 687 electrodes of 9 patients feed one model (Sec. III.A)."

9. **minor** (process notes in Appendix and JSON):
   - Appendix: "the design of Wang et al. 2020, which is not in the collection, is taken from its published abstract".
   - `verification_status.open_items`: "are not confirmed from the full paper", "is the reviewer's calculation".
   - Evidence: these are process notes or excuses, which rules 3 and 4 ban.
   - Fix: remove them after reading Wang in full (finding 1).

Checked and correct: r values .64/.62/.49 with their SDs; the 23% relative loss (<!--calc--> is present; 0.15/0.64 = 23.4%); 687 electrodes (449 ECoG, 238 sEEG); SpecGAN retrained on 5.5 h of IFA and 3 h of FSD50K with a 300-d latent; 0.9-s 80-bin log-mel; 150 test fragments; 1000 shuffles; VAD "per each 30-second audio window"; no cross-validation; Akbari not cited for the latent design and Wang uncited; Mesgarani 0.60 ± 0.034 over 24 sentences; DOIs, venues and years of all 8 references, with Crossref checked for Wang and Li. Body is 6,819 characters. `short` is 183 characters with no slot codes. No pipeline words appear before the Appendix.

Count: 9 findings (1 major, 8 minor).
