Evaluator: a language model separate from the writer

# Evaluation: Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion (Shah, Shah & Patil, Interspeech 2018)

Target checked against the wiki copies isca-shah18b_interspeech and isca-shah18b-gannam (same article, ISCA archive text, pp. 3157-3161; the pid doi-10.21437-interspeech.2018-1565 does not exist in the wiki, both copies are the target itself). Comparators read: isca-shah24-namssl / arxiv-2407.18541 (Shah 2024), arxiv-2412.18839 (Shah et al., MultiNAM), isca-meenakshi18_interspeech, isca-gonzalez17-magdeep, arxiv-2209.06337, and reference lists of arxiv-2303.01639 and arxiv-2307.03168. All 15 DOIs were resolved against the DOI registry.

## Points the caller asked about

- "First adversarially trained murmur converter" (M02 ahead): holds. No NAM, whisper or body-conducted converter with an adversarial term first public before 2018-03 was found in the wiki or in the reference lists of the target and of later NAM papers; the authors make the same claim themselves (Sec. 1). The verdict text, however, does not state the basis consistently or name the repetition (finding 2).
- Pascual 2018 [15]: correctly [concurrent]. arXiv 1808.10687 v1 is 2018-08, IberSPEECH 2018-11; the target is first public 2018-09. But it is not "the only other" adversarial whisper converter of the window (finding 3).
- 35.67 / 65.5 / 69.3: correct and correctly called listener WER. Sec. 3.3 and Table 1: 31 listeners transcribed utterances; WER = (I+D+S)/T. 65.5 - 35.67 = 29.83 matches the paper's "absolute reduction of 29.83"; 69.3 - 65.5 = 3.8 is marked as own arithmetic.
- Shah 2024 at 42.57%: correctly framed as not matched (Whisper-ASR scorer, 13% random split, voiced output). The condition list omits the extra training data that produces 42.57 (finding 4), and the statement that no later work re-tests an adversarial mapping on this corpus is wrong (finding 1).
- Weak-baseline criticism: accurate. Table 1 has no GMM row; the only baseline is the DNN with "the same DNN architecture along with the same hyper parameters, which is used in the generator" (Sec. 3.3); Sec. 3.2.2 states that "as the number of training utterance increases, the objective scores predicted by the DNN deteriorates significantly". The degradation is in objective scores (MCD, PESQ; Fig. 3), not WER, and the Verdict should say so (finding 5).

## Findings

1. **Major.** Text at fault: "no later work on this corpus re-tests an adversarial mapping" (M02, State of the art); Appendix: "3 studies name the corpus besides its 2012 release (the target and two [later] works of the same first author)"; audit note "no later result on this corpus with listener transcription or with whisper output" is fine, but the adversarial claim is not.
   Evidence: the review's own state-of-the-art paper [2] (Shah 2024, Table 1, "Recognition performance of synthesized speech using only the CSTR NAM TIMIT Plus database") lists "DiscoGAN [13] ... 6.65" and "Mspec-Net [13] ... 8.19" MCD, with [13] = Malaviya, Shah, Patel, Munshi, Patil, "MSpec-Net: Multi-domain speech conversion network", ICASSP 2020, pp. 7764-7768. So a later work (different first author, same lab) ran an adversarial DiscoGAN converter on CSTR NAM TIMIT Plus. The corpus count misses that study.
   Fix: replace with "A later study from the same lab ran a DiscoGAN converter and MSpec-Net on this corpus and reported only MCD (6.65 and 8.19 dB, as listed in [2]); no later work on the corpus reports listener WER." Add Malaviya et al. 2020 as a [later] reference; update the Appendix count to 4 studies (target, Malaviya 2020, Shah 2024, Shah et al. MultiNAM) and say that the Malaviya study is known through [2]'s Table 1.

2. **Major.** Text at fault: Verdict "The one changed component, the adversarial objective, is ahead by design"; M02 section "Ahead, as a first demonstration."; no sentence names the repetition behind the `ahead`.
   Evidence: the two sentences give different bases (design vs first demonstration). The strict rule requires an `ahead` on a single-participant study to state which other form of repetition supports it. The paper has one: GAN beats the DNN at every symmetric context length (0-11 frames, Fig. 2a-b, Sec. 3.2.1), on PESQ for the asymmetric contexts (Fig. 2d), and on both objective scores once training exceeds the smallest sets (Fig. 3, Sec. 3.2.2), with 31 listeners in Table 1.
   Fix: use one basis in both places ("ahead as a first demonstration of the design") and add one sentence: "The gain repeats across all six context lengths in Fig. 2 and across training-set sizes beyond the smallest in Fig. 3, with 31 listeners, but on one speaker and one run per system, so the design is shown to work while its size is unsettled."

3. **Minor.** Text at fault: "the only other adversarial whisper converter is [concurrent] [15]"; Appendix "[concurrent] (2018-03 to 2019-03): 3 studies, 1 adversarial [15]."
   Evidence: N. J. Shah, M. Parmar, N. Shah, H. A. Patil, "Novel MMSE DiscoGAN for Cross-Domain Whisper-to-Speech Conversion", Machine Learning in Speech and Language Processing (MLSLP) Workshop, 2018 (held September 2018, Hyderabad), is an adversarial whisper-to-speech converter by the same group in the same window. It is cited as [53] in arxiv-2303.01639 and as [8] in arxiv-2307.03168. Pascual 2018 is correctly concurrent.
   Fix: "the other adversarial whisper converters of the period are [concurrent]: [15] and the same group's MMSE DiscoGAN (MLSLP 2018)"; Appendix: 4 concurrent studies, 2 adversarial. The `ahead` is not affected because both are concurrent.

4. **Minor.** Text at fault: "42.57% WER from a sequence model with regression and CTC losses, scored by the Whisper recognizer on a 13% random split against simulated voiced speech [2]".
   Evidence: in Shah 2024, 42.57 is Table 2 ("with data augmentation applied", train database "LJNAM + NAM"). The same model without the extra data reaches 48.83 (Table 1). WER is computed from Whisper-ASR transcripts against the text; simulated speech is the training target and the MCD reference, not the WER reference. Raw-NAM WER under the same kind of recognizer on this corpus is 66.99% (arxiv-2412.18839, Sec. II), which gives the reader a scale next to the target's 69.3% listener figure.
   Fix: "42.57% WER (48.83% without the simulated LJSpeech-derived NAM data) from a sequence model with regression and CTC losses, trained toward simulated voiced speech and scored by the Whisper recognizer on a 13% random split; raw murmur scores 66.99% under that recognizer, against 69.3% for listeners here." Mirror this in verdict.json `standing.today` and the audit `state_of_the_art` note.

5. **Minor.** Text at fault: Verdict "the only baseline is the authors' network, which removes 3.8 of the 69.3 WER points of raw murmur and worsens with more training data"; Claims section "a regression network that degrades with more parallel data points to a training problem, which inflates the adversarial gain."
   Evidence: Sec. 3.2.2 and Fig. 3 show that the DNN's objective scores (MCD, PESQ) worsen; WER was measured only at 400 training utterances. "Which inflates" states an inference as fact. Sec. 3.3 also supports the point directly: the DNN reuses the generator's hyper-parameters.
   Fix: "...and whose MCD and PESQ worsen as training data grow (Fig. 3)"; "...points to a training problem, which likely inflates the adversarial gain; the DNN reuses the generator's hyper-parameters rather than its own tuning (Sec. 3.3)."

6. **Minor.** Text at fault: Verdict "With one speaker"; What the field needs next "the corpus holds one"; Questions "How many speakers does the corpus subset contain"; slots M01 note "speaker count not stated in the paper"; M01 cell "One female speaker".
   Evidence: the target does not state the speaker count or sex. Shah 2024 (Sec. 4) and arxiv-2412.18839 (Sec. II) state "421 sentences spoken by a female speaker". The review asserts one speaker and also asks about it.
   Fix: cite [2] for "one female speaker" where it is first stated and drop the speaker-count question (keep the multiple-runs half).

7. **Minor.** Text at fault: table M12 "Listener WER on eight sentences each".
   Evidence: Sec. 3.3 says subjects transcribed "eight randomly played utterances from the original NAM and whispered speech (WHSP), and predicted whispered speech using the DNN and the GAN-based systems". It is unclear whether that means eight per system or eight in total, and the review asks this itself in Questions.
   Fix: "Listener WER on eight randomly played utterances (allocation per system unstated)".

8. **Minor.** Text at fault: "One speaker, one training run per system, no significance test (Secs. 3.1-3.3)".
   Evidence: Fig. 4 shows MOS with 95% confidence intervals (Sec. 3.3). There is no test on WER or the objective scores.
   Fix: "no significance test on WER or the objective scores; only MOS carries 95% confidence intervals (Fig. 4)".

9. **Minor.** Missing credit for the authors' own claim: the review asserts the first demonstration in its own voice.
   Evidence: Sec. 1: "To the best of authors' knowledge, this is the first attempt of its kind to apply GANs for NAM2WHSP conversion."
   Fix: quote it in the M02 section and say that the review's population confirms it against prior work.

10. **Minor.** Text at fault: "10 of the 12 murmur or whisper converters first public before 2018-03 fit a GMM or GMM-HMM mapping ... the other 2 use signal processing"; Appendix prior population of 12.
    Evidence: the prior population holds only two whisper converters (Morris 2002, McLoughlin 2013). The concurrent Meenakshi 2018 (wiki isca-meenakshi18_interspeech, Sec. 1, refs [8]-[12]) names other prior whisper converters: Janke, Wand, Heistermann, Schultz, Prahallad, "Fundamental frequency generation for whisper-to-audible speech conversion", ICASSP 2014, a DNN mapping that Meenakshi uses as baseline; Ahmadi et al. 2008 (analysis-by-synthesis); McLoughlin et al. (formant-derived pitch, ACM TACCESS). None is adversarial, so the `ahead` stands. The denominator and the "usual approach" wording do change, because DNN regression mappings for whisper conversion existed before the target.
    Fix: add these studies to the prior population, or state that whisper converters known only through citations are excluded. Reword the usual approach to "mostly GMM mappings fitted by maximum likelihood, with a DNN regression mapping for whisper since 2014".

11. **Minor.** Wording. Body: "The credited pair is label-matched" is jargon; write "The comparison is controlled: generator and baseline share architecture, data and features (Sec. 3.1)". Appendix: "pattern match" appears twice; the writer lessons reserve it for the rendered tier label, so use "keyword matches". "(confirmed, earlier count of this table)" reads as a process note; drop the parenthetical or write "(confirmed)".

Checked without findings: all 15 DOIs and the 7 arXiv ids match their titles, venues, years and pages. Prior, [concurrent] and [later] labels are right for [7] (ICASSP 2018-04), [8], [9], [10] and [15]. The 18.5% human WER for Wu 2022 and the MCD values 5.84 / 5.74 / 5.56 dB for Gonzalez 2017 match their tables. The 54.2% relative MOS gain matches the target. Body length is 6,761 characters before the Appendix. English only; no slot codes in `short`; state-of-the-art cells are "–" throughout; no M12 overreach.

Count: 11 findings (2 major, 9 minor).
