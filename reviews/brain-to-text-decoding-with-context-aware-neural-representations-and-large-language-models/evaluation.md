Evaluator: a language model separate from the writer

# Evaluation: Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models (arxiv-2411.10657)

Checked against: target text (wiki arxiv-2411.10657, arXiv v1 16 Nov 2024), Brain-to-Text '24 report (arxiv-2412.17227), Benster et al. (arxiv-2403.05583), LightBeam (arxiv-2603.14002), BIT (arxiv-2511.21740), Herff et al. 2015, Schultz and Wand 2010 (doi-10.1016-j.specom.2009.12.002), Meltzner et al. 2018 (doi-10.1088-1741-2552-aac965), the M06/M07 audits, arXiv abstract pages and Crossref for every DOI and arXiv id. check_review.py: 0 FAIL, 1 WARN (read budget 11/8), body 6,881 characters.

Points checked and found sound: standing "new best" (5.77% vs 8.93% LISA; no earlier published B2T '24 entry was lower; the 8.26% TeamCyber entry was also above 5.77%); "today" 5.01% (LightBeam, noncausal Transformer + fine-tuned Llama 3.1 8B GEC, mean of 10 seeds, "establishing a new SOTA relative to published results"; BIT reports 5.10%; no lower published holdout value found in the collection); Fig. 4 arithmetic (8.39 − 6.13 = 2.26, 6.13 − 5.90 = 0.23, 8.39 − 5.90 = 2.49); Table 2 range 8.06–8.70 vs 9.46; Table 6 values; 120 vs 100 epochs (App. A.6); Benster fine-tuned on 600 sentences; Herff quote; M07 "ahead by design" against LISA (Benster feeds transcriptions only, the target adds phonemes; the B2T '24 report itself says the step "is unique in that it inputs both the text transcriptions and the decoded phonemes"); all DOIs and arXiv ids match their titles; venues and years correct; prior/concurrent/later labels of [7]–[10] correct (Feng 17 Jun 2024 and Fiedler 16 Jan 2025 inside ±6 months; Ryoo 5 Jun 2025 and Feghhi 3 Jul 2025 later).

## Findings

1. **major — M06 "ahead … by design" rests on a narrower boundary than the field comparison allows.**
   Text: "no earlier neural text decoder used context-dependent output units (Appendix)" (Verdict) and "Verdict: ahead, by a matched result beyond the seed spread across two encoders and by design (Appendix)" (M06).
   Evidence: the component comparison runs across every signal type. Context-dependent output units are long-standing in silent-speech recognizers: Schultz and Wand 2010 (EMG, "Modeling Coarticulation in EMG-based Continuous Speech Recognition", bundled context-dependent phonetic features built with a context decision tree, Sec. 3.3–3.4), which the target itself cites (Sec. 2, ref. list), and Meltzner et al. 2018 (sEMG, "data driven triphone models"). The writer's own audit records this cross-signal precedent (absence_check cross_signal_note) but the body never states or justifies the brain-only boundary. The design is therefore not new; what is new is its first working use on intracortical recordings.
   Fix: drop "by design". Write: "Context-dependent units are standard in acoustic and EMG recognizers (Schultz and Wand 2010, cited by the target); the paper is the first brain-signal decoder to use them, after Herff et al. set them aside for lack of data [5]. Verdict: ahead as a first demonstration on intracortical recordings." Add Schultz and Wand 2010 to the references and the Appendix boundary.

2. **major — "matched result" contradicts the review's own confound.**
   Text: "Verdict: ahead, by a matched result beyond the seed spread across two encoders" vs. "the diphone model trains 120 epochs against 100 (App. A.6)".
   Evidence: App. A.6: "up to 100 epochs for single phoneme learning (NPTL baseline), 120 epochs for diphone learning"; the same section also sets "Stride size … W = 14 for diphone experiments", while Sec. 4.3 claims DCoND-L "uses the same backbone, RNN decoder and LMs, as NPTL". Rule (b) needs a matched condition; neither training length nor (possibly) input patching is matched, and a re-tuned monophone GRU reaches 8.00% [3]. The 1.2-point PER gain cannot be called matched.
   Fix: remove "by a matched result" and keep the verdict on finding 1's first-demonstration ground; say "the gain over the 100-epoch baseline exceeds the seed spread on two encoders but is not training-matched". Add the W = 14 setting to the "Sec. 4.3 credits the gain…" bullet and to the last question ("What does the monophone baseline reach with 120 epochs and the same input window?").

3. **minor — "level with" understates the monophone result.**
   Text: "a re-tuned monophone GRU … reaches 8.00% [3], level with the paper's 8.06%."
   Evidence: 8.06% is DCoND-L's best single run (Table 1); its five-seed mean is 8.39 ± 0.22 (Table 4). The 8.00% monophone value is below the diphone mean.
   Fix: "reaches 8.00% [3], below the diphone model's five-seed mean of 8.39% and level with its best run (8.06%)."

4. **minor — inference stated as fact.**
   Text: "the design of Benster et al., here fine-tuned on more sentences" (Verdict, verdict.json position, expert_take_long).
   Evidence: Sec. 4.3 says only "all available training examplars"; the review's own question asks how many sentences were used.
   Fix: "here fine-tuned on 'all available training examplars', presumably more than Benster et al.'s 600 sentences."

5. **minor — M06 state-of-the-art cell is not same-condition.**
   Text (table/slots): "PER 14.39%, validation partition, no language model [6] ([later])"; body: "the 0.95-point gap is not like-for-like".
   Evidence: BIT-All (Table 4 of [6]) is validation PER after pretraining on extra intracranial data; the target's partition is unnamed. The format rule allows a state-of-the-art cell only for the same task and condition.
   Fix: either set the cell to "–" or name the extra pretraining data in cell and text ("validation partition, pretrained on additional intracranial data, no language model").

6. **minor — the target is labelled [concurrent] in its own reference.**
   Text: reference 12 "… Target. arXiv v1, 16 Nov 2024. [concurrent]".
   Fix: remove "[concurrent]" from reference 12.

7. **minor — design counts lack denominators in slots.json.**
   Text: M06 and M07 `"n": null, "matched": 2`; table "Single-phoneme CTC (2)", "n-gram then LLM rescoring or merging (2)".
   Evidence: the Appendix gives "2 of 2" for both. With n null the table shows a count without denominator.
   Fix: set `"n": 2` for M06 and M07.

8. **minor — 8.93% attributed to a paper that reports 8.9%.**
   Text: "against 8.93% for the best earlier published system [1]".
   Evidence: Benster et al. state "reaching a record 8.9% WER on the held-out competition data"; 8.93 is the leaderboard value quoted in the target's Table 1.
   Fix: "against 8.93% (leaderboard value; 8.9% in [1])".

9. **minor — timing of the competition entries.**
   Text: "When it was posted in November 2024 …" and "the 8.26% second-place entry … [concurrent]".
   Evidence: the report [3] says the competition "officially ended on June 1, 2024" and "the top entrant achieved a 5.8% word error rate"; both the target's 5.77% and TeamCyber's 8.26% were public on the leaderboard by then. The [concurrent] label for 8.26% is right only if dated by the leaderboard, not by the December 2024 report; the standing holds either way.
   Fix: "First public on the competition leaderboard by June 2024 and posted in November 2024, …"; in the Appendix, date the 8.26% entry by its leaderboard submission (before 1 June 2024).

10. **minor — M07 absence claim should be bounded.**
   Text: "no earlier system gave the merging model decoded phonemes (Appendix)".
   Evidence: phoneme-augmented error correction of recognizer output predates the target in acoustic ASR (PATCorrect, "Non-autoregressive Phoneme-augmented Transformer for ASR Error Correction", arXiv:2302.05040, Feb 2023). Within the collection no neural or silent-speech decoder does it, so the verdict stands.
   Fix: "no earlier brain or silent-speech decoder gave the merging model decoded phonemes".

Findings: 10 (2 major, 8 minor).
