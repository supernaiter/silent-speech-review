Evaluator: a language model separate from the writer

# Evaluation: Optimal Transport-based Semantic Alignment for LLM-based AVSR (arxiv-2607-09001-otalign)

Sources checked: target text (wiki papers/arxiv-2607-09001-otalign/source/text.txt, Sec. III, Tables I-V, Sec. IV); Yang et al. Interspeech 2025 (isca-yang25e_interspeech/source/sc_text.txt, Table 1, Sec. 3.1); MMS-LLaMA (arxiv-2503.11315, Tables 1, 3, 5); Whisper-Flamingo (arxiv-2406.10082, Table 3, Table A2); AVUR-LLM (arxiv-2603.03811, Tables 1-2); DLAV-SE (arxiv-2501.13375); arXiv abstract of 2309.13650; Crossref for all five DOIs; arXiv pages for 2309.13650, 2501.09291, 2510.22961, 2603.03811, 2607.09001.

## Findings

1. **Major: standing should be "below the best", not "level with the best".**
   Text at fault: verdict.json `standing.at_publication: "level with the best"`; `short`: "Level with the best 433-hour LRS3 systems".
   Evidence: Yang et al. 2025 is prior (Interspeech, Aug 2025; target first public 2026-07-10). It uses the same task and condition: LRS3, "We follow AV-HuBERT [23] to create a 433h training set, 1h validation set, and 1h test set" (Sec. 3.1), the same AV-HuBERT Large visual encoder, and clean test. It reports AVWhisper-LoRA Large V2 at 0.56% clean (Table 1, normal-resource 433 h). The same table also reports TS-Whisper-LoRA at 0.59%. Both are below the target's 0.71%. The review states this itself ("trail the lowest earlier 433-hour clean value, 0.56%"). It then sets the gap aside as "likely another scorer", based on Yang's audio-only 0.54% against Whisper-Flamingo's 1.0%. That argument is not decisive. The target does not state its own text normalisation either (the review's own question 3). If an unknown scorer were enough to exclude a result, the review could not claim the target beats MMS-LLaMA either. Noise conditions differ (Wham versus NOISEX), but clean does not. The paper's headline is a state-of-the-art claim that includes clean speech. So on the matched clean condition the result is below the best prior value. At −5 dB NOISEX the only matched prior is MMS-LLaMA, where the review itself calls the result a tie.
   Fix: set `at_publication: "below the best"`. Set `prior_best: "0.56% clean, AVWhisper-LoRA Large V2 [@yang2025avwhisper], same LRS3 433 h split, clean test"`. In `basis`, say the result is level with MMS-LLaMA at −5 dB NOISEX and 0.15 points behind Yang on clean<!--calc-->. Make the first Verdict sentence, `short` and LinkedIn say "below the best prior clean result (0.56%)". The scorer remark can stay as an inference in "Where the claims outrun", worded for both sides ("neither paper states its normalisation").

2. **Major: the "today" value is not the best today.**
   Text at fault: Verdict "today the [concurrent] AVUR-LLM [4] reports 0.75% clean"; `standing.today`.
   Evidence: 0.75% (AVUR-LLM, Table 2) is higher than the target's own 0.71% and than Yang's 0.56%, so it is not the state of the art today. Its −5 dB value (6.3%) uses MUSAN babble (Sec. 4.1, "babble noise from the MUSAN dataset"), which is not the target's NOISEX condition. The M02 "State of the art" line has the same problem: it presents a worse concurrent number as the best.
   Fix: `today`: "0.56% clean [@yang2025avwhisper] (prior, still the lowest 433-hour clean value found); no matched NOISEX −5 dB result better than 7.16%". Mention AVUR-LLM only as a [concurrent] system at 0.75% clean, and do not call it the state of the art.

3. **Major: the M12 `behind` verdict and the conclusion it claims to undo rest on a composite row the paper does not print.**
   Text at fault: "the headline mixes three settings picked per column, two of which lose at −5 dB to an MMS-LLaMA ablation row (M12, behind)"; "This undoes 'consistently outperforms several advanced methods' (Sec. III.D)"; "Verdict: behind (best comparable work): all three prior papers read take each headline row from one configuration"; the slots M12 choice "Best cell per condition from three settings".
   Evidence: Table V prints three separate rows, setting 1, 2 and 3. Each row comes from one configuration at every SNR. There is no combined "best cell" row. The only text about it is "The results of our proposed methods are highlighted in gray with different parameter settings" (Sec. III.D). The review assembled the per-column composite itself (see finding 4). The target therefore meets the condition the review says the three priors meet, so the `behind` rule (≥3 earlier works meeting a condition the target does not) fails. The named conclusion is not undone either. Setting 3 alone (7.16 / 2.34 / 1.11 / 0.73) beats every comparator row in Table V: Whisper-Flamingo 19.8 / 5.0 / 2.1 / 1.5, LLaMA-AVSR 16.4 / 4.2 / 2.3 / 0.90, and MMS-LLaMA 7.44 / 2.66 / 1.30 / 0.95. It also beats MMS-LLaMA's better variants on the same NOISEX test: frequency 5 in Table 5 (7.28 / 2.91 / 1.22 / 0.92), the Table 1 headline (0 dB 2.4, clean 0.9), and multimodal attention in Table 3 (0 dB 3.03, clean 0.87). "Settings 1 and 2 lose at −5 dB" is true but does not affect a claim that setting 3 satisfies. What remains is that the settings were "selected empirically" (Sec. III.D) with no stated use of the 1,200-utterance validation set (Sec. III). The margins are also small with no spread: 0.12 points at −5 dB against frequency 5<!--calc-->.
   Fix: change M12 to `standard`, since no spread is the field norm (63 of 295 prior studies have a variability keyword, as an upper bound), or to `not_reported` for selection data. Remove the M12 section unless it is rewritten to undo a named conclusion that actually fails. The state-of-the-art claim (Sec. I, Abstract) is undone by finding 1 (0.56% clean) rather than by the configuration issue. Rewrite the Verdict's third sentence accordingly, and drop the "Table V's best cells" framing.

4. **Minor: the review's own comparison picks best cells per column, which is the practice it criticises.**
   Text at fault: Verdict "the best cells, 0.71% WER clean and 7.16% at −5 dB ... beat ... MMS-LLaMA ... on clean speech (0.87%, Sec. 5.2.2), tie it at −5 dB (7.28%, Table 5)".
   Evidence: 0.71% is from setting 1 and 7.16% from setting 3. MMS-LLaMA's 0.87% is its multimodal-attention fusion variant (Table 3; noisy 3.03%), while 7.28% is the concatenation, frequency-5 variant (Table 5). The 0.16-point clean "beat" against the 0.12-point −5 dB "tie" is also asymmetric when no spread is given.
   Fix: compare one configuration on each side. For example, setting 3 (0.73% clean, 7.16% at −5 dB) against MMS-LLaMA frequency 5 (0.92%, 7.28%) or against its 433-hour Table 1 row (0.9% clean). Use the same word for both margins.

5. **Minor: the closest same-group precedent is cited, so "a same-group precedent goes uncited" is misleading.**
   Text at fault: `short` "a same-group precedent goes uncited"; Verdict "the same group's uncited DLAV-SE [5] did this"; LinkedIn "that paper is not cited".
   Evidence: the target cites Lu et al. ASRU 2023 ([18] in the target; [7] here, arXiv:2309.13650). Its abstract describes a training-time OT coupling that transforms "a latent acoustic representation for matching the context-dependent linguistic features encoded by the PLM" in a CTC recognizer. That is closer to M02 than DLAV-SE, which is an enhancement model, because it is a recognizer. The `standard` verdict stands, but the closest precedent is the cited ASR paper. DLAV-SE adds the visual stream and is the one left uncited.
   Fix: "the authors' own cited OT alignment of acoustic features to PLM embeddings for CTC ASR [7], and their uncited audio-visual extension for enhancement [5], already did this". Drop "uncited precedent" from `short`, or qualify it ("an audio-visual precedent").

6. **Minor: "no loss term is ablated" overstates.**
   Text at fault: Verdict "That the gain comes from semantic alignment rather than regularisation is untested: no loss term is ablated, no spread given."
   Evidence: Table V's "no align" row removes the whole alignment loss, and Table IV sweeps its weight α. What is missing is a separate ablation of the transport and contrastive terms, and a non-semantic control.
   Fix: "the transport and contrastive terms are never separated, and no non-semantic auxiliary loss is tried".

7. **Minor: unclear wording.**
   Text at fault: "The gain over the same system without alignment, label-matched (one added loss), is 20% relative".
   Evidence: "label-matched" is undefined. The arithmetic is correct ((0.89−0.71)/0.89 = 20%; (8.34−7.16)/8.34 = 14%).
   Fix: "Against the same system without the alignment loss (Table V), the gain is 20% relative clean (setting 1) and 14% at −5 dB (setting 3)".

8. **Minor: an internal inconsistency was missed that bears on spread.**
   Text at fault: none (an omission). Questions for the authors only cover α = 0.1 against the bucket row.
   Evidence: Table IV α = 0.3 gives 7.92 / 2.36 / 1.08 / 0.71. Table V setting 2 (α = 0.3, s̃ = 0.5, λ = 0.1) gives 7.96 / 2.26 / 1.07 / 0.76. If Table IV keeps λ = 0.1 as in Sec. III.B (the paper does not say), the same configuration differs by 0.05 clean and 0.10 at 0 dB. That is the size of the margins over MMS-LLaMA.
   Fix: add this to the question on Table IV, worded as an inference about run-to-run variation.

9. **Minor: banned word in a JSON value.**
   Text at fault: `<slug>.json` `cutoffs` (both topics): "the target (three wiki ids) and one survey excluded".
   Fix: "the target (three entries) and one survey excluded".

10. **Major: the LinkedIn post repeats findings 1 and 3 in public wording.**
    Text at fault: "the headline row combines the best cell of three hyperparameter settings, chosen per column. Two of those settings lose at -5 dB to the MMS-LLaMA row"; and "The lowest earlier 433-hour clean value is 0.56%", which does not say this is below the paper's 0.71%.
    Evidence: there is no combined headline row (Table V), and setting 3 beats every printed comparator at every SNR (finding 3). The post leaves readers to infer the standing.
    Fix: "On clean speech it is below the best earlier 433-hour result (0.56%, Yang et al. 2025); at −5 dB babble it is level with MMS-LLaMA. Its three settings were tuned without a stated validation protocol and margins are about 0.1 points with no spread." Remove the combined-row sentence. Also see finding 5 for the "not cited" sentence.

Checked and correct: all table values quoted from the target (Tables I-V), MMS-LLaMA Table 1/3/5 values, Whisper-Flamingo Table A2 beam-15 MUSAN values (19.8 / 5.0 / 2.1 at −5/0/5 dB, 1.5 clean) and its Table 3 caption quote, DLAV-SE quotes and authorship (Lu and Tsao), the relative-gain arithmetic, the α-sweep values, the prior/[concurrent] labels (2510.22961 is 2025-10, prior; 2602.19316 and 2603.03811 are [concurrent]), all five DOIs (Crossref titles match, including Interspeech.2025-606 for Yang, although the wiki manifest says 2025-1431), and all arXiv ids. Body length is 5,445 characters without the table. No slot codes appear in `short`. No transport-to-text counterexample was found among the AVSR or VSR sources that match "optimal transport" or "Sinkhorn".

Findings: 10 (4 major: 1, 2, 3, 10; 6 minor).
