# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | RAVEn Table 1: with self-training, Large, 1,759 h / 30 h, 24.8% VSR WER without a language model (23.8% with one, Sec. 4.2); USR Table 4: 26.9%. Under the review's own task definition these beat 30.2%. | Verdict sentence 1; standing now limited to 433 h unlabelled / 30 h, Large (33.2%, 33.3% with WavLM alone, against 40.5%); today and basis rewritten; short; linkedin.txt |
| 2 | accept | Ensemble rows include iFLYTEK-speech, a supervised recognizer (Sec. 4.1); Lip2Vec's wav2vec 2.0 maps to 32 characters (Lip2Vec Sec. 3). | Verdict gives 33.2% (both teachers) and 33.3% (WavLM alone); "without transcripts" dropped; short and linkedin.txt name the 433 h condition |
| 3 | accept | Target Tables 1-2: Lip2Vec 55.4% (Large, 433 h / 30 h), VATLM 48.0% with 3,846 h extra audio (Base); AV2vec-MLM 34.4% against 34.3% (Base, 433 h / 433 h); AV-data2vec 37.4% against 31.5% (Large, 433 h / 433 h). | M02: outside-data comparators decide ahead; AV-data2vec gap called not data-matched; repetition stated (holds at 433 h unlabelled except Base 433 h labels; not at 1,759 h) |
| 4 | accept | u-HuBERT Table 15 gives standard deviations at 433 h fine-tuning; USR 2.0 Table 13 gives ±0.5 and ±0.7 over three seeds at 30 h. | Claims section: 0.6-point lead within seed spread; wording changed to standard deviations |
| 5 | accept | BRAVEn (arXiv:2404.02098, ICASSP 2024, DOI 10.1109/ICASSP48485.2024.10448473) in USR Table 4: 43.4%, 30.8%, 26.6%; no record in the collection; not cited by the target. | Added to references, population (20 prior; regression 9; momentum teacher 5; same-corpus targets 13) in both audits under slug keys and Appendix |
| 6 | accept | USR Table 4: 26.9% at Large, 1,759 h / 30 h. | M02 state of the art line |
| 7 | accept | Afouras et al. abstract: KL divergence between student and teacher posteriors, on unlabelled video. | M03 section sentence; Appendix and M02 audit outside-population note |
| 8 | accept | 26.2% against 26.0% is at 1,759 h unlabelled; at 433 h / 433 h Large the lead is 5.9 points. | Verdict last sentence: condition named, worded "which suggests" |
| 9 | accept | Sec. 4.1 says "proprietary speech data" for a supervised model; transcripts not stated. | Verdict: "proprietary speech for a supervised recognizer" |
| 10 | accept | Target Table 1 lists RAVEn Large 1,759 h / 30 h at 33.1%; RAVEn Table 1 reports 32.5% and 24.8% with self-training. | New bullet in "Where the claims outrun the evidence" |
| 11 | accept | Table 5 is Base with the iFLYTEK-speech teacher only. | Verdict ("Base ablation") and claims bullet "(Table 5, Base, iFLYTEK-speech teacher)" |
| 12 | accept | (a) body was at the cap; (b) duplicated count in M02 cell; (c) tie shown as one usual design in M03. | Body now 6,895 characters; M02 field without the count text; M03 field "No single usual design (units 8, regression 9, contrastive 3 of 20)", matched null |
| 13 | no change | Citation check with no errors. | – |

Counts: 12 accepted, 0 accepted in part, 0 rejected (finding 13 needed no change).
