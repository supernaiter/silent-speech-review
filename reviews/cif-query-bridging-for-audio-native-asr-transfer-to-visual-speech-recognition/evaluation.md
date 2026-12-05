# Evaluator: a language model separate from the writer

Review: "CIF-Query Bridging for Audio-Native ASR Transfer to Visual Speech Recognition" (arXiv 2611.32697v1, first public 2026-11-24). Checked against the target's full text and PDF, the full texts of VALLR-Pin, Ma et al. 2022, LipFormer, SIFLip, Cascade-free, CMLR, Lip2Vec, Kim et al. 2023, UASR-LLM, MMS-LLaMA, FastLR and JEP-KD, the claim table, the notes, the slots, the verdict, the extra metadata, the plan, and the three topic tables against the published versions.

Findings: 17 (major 2, medium 6, minor 9).

## Findings

### 1. Major: M03 says projector pretraining is the only factor whose interval excludes zero; CTC's does too
- Location: M03 section, last paragraph ("Projector pretraining is the one transfer component whose interval excludes zero").
- Evidence: Sec. 3.3 gives two intervals that exclude zero. Projector pretraining: "Pretraining lowers test CER from 8.2196% to 7.9923% (paired 95% CI [−0.3270, −0.1282])". CTC: "whereas CTC lowers residual-model test CER by 0.0852 points ([−0.154, −0.014])". Both are measured on the residual-adapter model. So the sentence is false as written.
- Fix: "Projector pretraining (8.2196% to 7.9923%) and Stage-3 CTC (−0.0852 points, [−0.154, −0.014]) are the two ablated factors whose intervals exclude zero, both measured with the residual adapter (Sec. 3.3)." This is about the same length.

### 2. Major: the zero-layer ablation is read as proof that the decoder carries the gain
- Location: Verdict ("Table 2 places almost all of the 3.81-point gain over native Paraformer before the bridge"); the position field of the verdict and the reviews row ("zero bridge layers already give 8.08%, so the decoder carries the gain, as the authors concede"); LinkedIn text ("The paper's own ablation puts almost all of the gain in the decoder").
- Evidence: the zero-layer row of Table 2 is labelled "direct CIF" in Fig. 2. It still feeds CIF queries through the linear adapter into the Qwen3-ASR projector and the LoRA-tuned decoder, with beam 8. It therefore differs from native Paraformer in the decoder, the CIF-query interface, the adaptation and the search, all at once. The native baseline is not in Table 2. The figure 3.70 of 3.81 points (11.78 − 8.08) is the reviewer's subtraction across two tables and is not marked "(inference)". The authors themselves say the comparison "does not isolate the CIF-query bridge" (Sec. 3.2), and that the gain "likely reflects primarily the Qwen3-ASR decoder and its linguistic prior" (Sec. 4).
- Fix (Verdict): "The two cross-attention layers account for 0.11 of the 3.81 points (inference, Table 2); no run separates the decoder from the CIF-query interface, as the authors concede (Sec. 3.2, Sec. 4)." Apply the same wording to the position field and to the LinkedIn text, for example "the two-layer bridge adds 0.11 points; the paper does not separate the decoder's share".

### 3. Medium: the 40 million hours belong to the audio encoder, which this system does not use
- Location: M03 section ("Qwen3-ASR reports 40 million hours of pretraining, with overlap with CMLR unknown (Sec. 3.2)"); notes entry t10.
- Evidence: Sec. 3.2 says: "Qwen3-ASR reports 40 million hours for AuT and 3 trillion tokens for Omni pretraining [14]. The stages are distinct, and their corpus inventory and overlap with CMLR are unknown". Earlier in Sec. 3.2 the paper says Qwen3-ASR's "audio encoder is unused". Attributing the 40 million hours to "Qwen3-ASR pretraining" in general implies that the decoder used here saw 40 million hours of speech.
- Fix: "The decoder side comes from Omni pretraining (3 trillion tokens; the 40-million-hour AuT stage trains the unused audio encoder), with overlap with CMLR unknown (Sec. 3.2)." Update the text of t10 to match.

### 4. Medium: disclosures the authors made themselves are presented as the reviewer's findings
- Location: Verdict, sentences 3–4; the first two bullets of "Where the claims outrun the evidence".
- Evidence: the beam mismatch is stated by the authors in Sec. 3.2: "It obtains 11.78% CER with beam size one, compared with 7.97% for our transferred system with beam size eight." They repeat it in Sec. 4: "the native comparison changes the decoder, adaptation, and beam search, so it measures the complete transfer system and does not isolate the bridge's causal contribution." On CMLR standing, Sec. 3.2 says: "Our 7.97% is not a data-matched claim of superiority." The overreach lies in the Abstract and the Conclusion (Sec. 5), which both repeat "under the same (test) split and scoring protocol" with no mention of the beam. The body text does not hide it.
- Fix: in the Verdict, add "as Sec. 3.2 discloses" after the beam clause. Rewrite the bullet as "The Abstract and Conclusion compare 7.97% with 11.78% 'under the same test split and scoring protocol', leaving out the beam 1 versus beam 8 difference that Sec. 3.2 and Sec. 4 state." Optionally note that Sec. 3.2 itself disclaims superiority on CMLR.

### 5. Medium: same-group priors are not named, and the CIF novelty sentence goes beyond its evidence
- Location: Verdict ("CIF as the query source is new among 72 prior pretrained-decoder studies (Appendix)"); M06 "Usual approach" ("CIF in none of the 72"); M03 section; the design-check note in the appended M06 table entry.
- Evidence:
  - VALLR-Pin is by the same group (arXiv 2512.20032v2, 29 Dec 2025, the same five authors). It is inside the 72-study pretrained-decoder set, and it already combines a Paraformer-structured lip reader with a LoRA-tuned LLM (Sec. III-A: "SANM encoder based on the Paraformer architecture"; Sec. III-C). Its text never names CIF, so the CIF pattern cannot count it, even though Paraformer's length predictor is CIF (inference). Its interface to the LLM is N-best text plus pinyin, not CIF states. That is the real difference, and it should be stated.
  - JEP-KD (Sun, Yang, Qin 2024, arXiv 2403.18843, in the wiki) is a second same-group earlier design: it distills a pretrained ASR encoder into the VSR encoder. The rules ask for same-group priors to be counted. The review names JEP-KD only as a Table 1 row.
  - No recall sample and no wiki-wide full-text step stands behind the "new" wording; the count is a name pattern over the 740-study population.
  - The appended M06 design-check note says no CIF hit "pairs CIF with a pretrained LLM or ASR decoder". The MISP-Meeting paper (Luo et al. 2025) uses a pretrained Paraformer-large, which contains CIF, as an AVSR back end. That note is therefore inaccurate.
- Fix:
  - Verdict: "No pattern match among the 72 uses CIF outputs as decoder queries (Appendix); the same group's VALLR-Pin [6] paired a Paraformer lip reader with a LoRA-tuned LLM through N-best text."
  - M03: add one clause naming JEP-KD as a same-group earlier transfer of ASR knowledge.
  - Appended note: change it to "none uses CIF outputs as queries into a separate pretrained decoder".
  - To make room, cut "26% WER on LRS3" from the Lip2Vec clause, since that English WER figure is not compared with anything.

### 6. Medium: Table 1's Ma et al. values are best-of-ten figures, not means
- Location: M06 "State of the art" ("with 1,459 h of audio-visual pretraining, 8.00% (Table 1)"); the M12 section.
- Evidence: Ma et al. Table 3 gives a mean ± std over ten runs and a best value. CMLR only: 9.1±0.05, best 9.1. 879 h: 8.2±0.06, best 8.1. 1,520 h: 8.1±0.05, best 8.0. The target's Table 1 lists 9.10 / 8.10 / 8.00, which is the "Best" column. The target's 7.97% comes from one seed. The like-for-like reference for the AV-pretrained system is therefore a mean of 8.1. Ma et al. are already cited [7] for the ten-run spread, so this costs few characters and strengthens the M12 point.
- Fix: "8.00% best of ten runs (mean 8.1±0.05) with 1,459 h of audio-visual pretraining [7]". In M12, add a clause: "Table 1 quotes Ma et al.'s best runs against one seed."

### 7. Medium: the M12 "behind" verdict sits beside a usual-approach count that the target matches; the bootstrap intervals get no credit
- Location: 13-components row M12 (usual approach "No run spread; of 14 prior CMLR (pattern match 10)"); M12 "Usual approach" and verdict sentence; Verdict sentence 5.
- Evidence:
  - The verdict is met by the speaker-split condition. LipFormer (2023, 9 training and 2 test speakers, "Note the speakers are non-overlap"), SIFLip (2025-06, 32.16%) and Cascade-free (2026-03, s2 and s6 held out, 38.23%) are three prior studies, all read, with SIFLip the best. The three-paper rule therefore holds for speaker split.
  - The variability leg rests on one study (Ma et al.).
  - The count shown in the table, 10 of 14 with no variability term, is the design the target shares. The row therefore reads as "typical of the field" next to "behind".
  - The topic's own variability pattern counts "bootstrap" and "confidence interval". The target reports paired utterance-bootstrap intervals (Sec. 3.3, Fig. 2), so on that leg it would rank with the 4 of 14 that name a variability term, not the 10 that do not.
  - The two unseen-speaker values use different held-out speakers: SIFLip follows LipFormer's split; Cascade-free holds out s2 and s6. They are not like-for-like.
- Fix:
  - Table cell: "Seen-speaker split; unseen-speaker test in 6 of 14 prior CMLR (pattern match), 3 read".
  - M12 verdict: "behind on speaker split, against the best comparable work (LipFormer, SIFLip, Cascade-free, all prior and read; best SIFLip 32.16%); its bootstrap intervals exceed the 10 of 14 that report no variability, short of Ma et al.'s ten-run spread."
  - Verdict: say "the 11 test speakers are all training speakers", not "all 11 speakers are in the test set".

### 8. Medium: the entries appended to the three published topic tables carry chronology and usual approaches that contradict this review
- Location: in each of the three reused topic tables, the tally entry added under this review's slug.
- Evidence:
  - All published keys are unchanged, and candidates and earlier reads are kept, so append-only holds.
  - The new per-review tally entries, however, copy the table-wide state of the art and usual approach with their earlier timing labels:
    - M03 gives arxiv-2607.29112 (2026-07) as "later". For a 2026-11 target it is [concurrent].
    - M12 gives Cascade-free 38.23% (2026-03) as "later". For this target it is prior.
    - Their usual approaches (hybrid CTC/attention 131 of 740; end-to-end or full fine-tuning 193 of 407; 2 of 3) contradict this review's own usual-approach entries in the same tables (36 of 72, 33 of 72, 10 of 14).
  - The M12 state-of-the-art text in the component metadata says "earlier entry: Cascade-free 38.23% … (2026)". That reads as earlier in time, but Cascade-free is later than SIFLip.
- Fix: in the per-review tally entries, restate the state of the art and its timing relative to 2026-11 (SIFLip 32.16% prior for M12; VALLR-Pin 7.89% prior for M03 and M06), or drop the fields that duplicate published keys. Change "earlier entry" to "also prior". Leave the published tally and ledger_tally untouched.

### 9. Minor: Kim et al.'s ASR-pretrained decoder is a baseline, not their method
- Location: M03 "Usual approach" ("Kim et al. initialize a lip-reading decoder from an ASR-pretrained one [3]").
- Evidence: Kim et al. Sec. 4: "Pre-training of decoders. This baseline is to evaluate the effectiveness of pre-training of decoders on audio-text paired data … We denote this method as ASR Pre-train."
- Fix: "Kim et al. test an ASR-pretrained decoder as a baseline [3]".

### 10. Minor: "lightweight" is located wrongly, and the M13 cell overstates what is missing
- Location: "Where the claims outrun the evidence", bullet 4 ("'Lightweight' (Abstract, Sec. 1)"); M13 row ("No parameters, compute or latency").
- Evidence:
  - "lightweight" appears only in the Abstract. Sec. 1 says "compact" and "small adapter".
  - The paper gives no parameter count anywhere, which confirms the not-reported verdict.
  - It does give the dimensions from which one can be derived: 512-d, two layers, eight heads, fourfold FFN, adapter 512 → 1024. It also gives part of the training compute: four GPUs, 8 + 4 + 1 epochs.
- Fix: "(Abstract)". Change the cell to "No parameter count, GPU time or latency".

### 11. Minor: the depth-trend overreach is in the Conclusion, against the authors' own caveat
- Location: "Where the claims outrun the evidence", bullet 3 (located "Sec. 3.3").
- Evidence: "a consistent bridge-depth trend" is in Sec. 5. Sec. 3.3 already says "the test CI [−0.223, +0.005] includes zero". Sec. 4 says "The test interval nevertheless includes zero, and depth also changes capacity and optimization."
- Fix: "The Conclusion's 'consistent bridge-depth trend' (Sec. 5) contradicts the authors' own caveat that its interval includes zero (Sec. 3.3, Sec. 4)."

### 12. Minor: the interval needs its type stated
- Location: M06 section ("with test interval [−0.223, +0.005] (Sec. 3.3)").
- Evidence: the interval is a paired 95% utterance-bootstrap CI over 10,000 resamples, computed for two fixed trained models (Fig. 2 caption; Sec. 3.3). It reflects test-set sampling only, which the authors note: "they exclude seed variability".
- Fix: "paired bootstrap 95% interval [−0.223, +0.005]".

### 13. Minor: VALLR-Pin's conditions go beyond what VALLR-Pin states
- Location: M06 and M03 "State of the art"; the slots cells for M03 and M06; LinkedIn ("on the same test set").
- Evidence:
  - VALLR-Pin Table II lists only "Ma's model 9.10" and "+ Pinyin-Guided Refinement 7.89". Sec. III-D says the "dual-decoding structure and two-stage LLM Refinement" were both integrated into Ma's model, so 7.89% is dual decoder plus refinement.
  - The CMLR split and the visual training data for this experiment are not stated. "CMLR-trained" and "same test set" follow from the 9.10 matching Ma et al.'s CMLR-only result (inference).
  - Authorship and date check out: the target cites v1 with four authors and a different title, and the review cites v2 (29 Dec 2025, five authors identical to the target). VALLR-Pin is prior either way.
- Fix: "dual-decoder and pinyin-guided refinement of Ma et al.'s CMLR model (9.10%, inference from the matching value)". LinkedIn: "on CMLR".

### 14. Minor: M11 misses the asymmetric scoring
- Location: M11 row ("Official CMLR transcripts, normalized"; standard); Questions.
- Evidence: Sec. 3.1 says "references are normalized for spaces, annotations, punctuation, and Latin characters, while hypotheses only have special tokens and ASR/thinking prefixes removed". The Table 1 prior values come from papers with their own scoring, so the cross-paper column is not on one protocol. The native-versus-transfer pair does share scoring.
- Fix: add a question: "Are Table 1's prior CERs rescored with your asymmetric normalization?" To save characters, drop "How far do CIF lengths drift in Stage 3?", which the authors already raise themselves in Sec. 4.

### 15. Minor: the Appendix read lists and recall figures do not match the topic tables
- Location: Appendix, all three topics.
- Evidence:
  - "Known-item recall 1.0" for M06 and M03 is the value stored in the published tables from earlier reviews' seed sets. This review names no seeds.
  - M12 lists [9] (CMLR) as read in full, but the M12 table has no read entry for it; only notes entry c21 supports it.
  - Eleven named papers are read in full, against the usual budget of about 8.
- Fix: drop the recall figures or name their seed set. Add the CMLR read entry to the M12 table.

### 16. Minor: the projector count needs its upper-bound wording in the body
- Location: M06 "Usual approach" (36 of 72).
- Evidence: the projector pattern matches "projection layer" and "linear projection" anywhere in the text, related-work mentions included. The table note calls this an upper bound. The body labels the tier as pattern match but does not say "mentions" or "upper bound".
- Fix: "(pattern match, mentions, upper bound; Appendix)".

### 17. Minor: "neither reports a spread" needs a qualifier
- Location: M06 "State of the art" ("neither reports a spread").
- Evidence: the target reports paired bootstrap intervals for ablation differences (Fig. 2) but no interval or seed spread for its 7.97% headline. VALLR-Pin reports none.
- Fix: "neither headline value carries a seed spread or interval".

## Verified without change
- VALLR-Pin: 7.89% CMLR CER (Table II, over Ma's 9.10). The target cites it as [10] in Sec. 1 and leaves it out of Table 1, while Table 1 lists the authors' own JEP-KD (14.26%). The same five authors in v2. Prior.
- MMS-LLaMA: speech-rate predictor setting the query count; the authors concede the point in Sec. 1 ("Dynamic query allocation is therefore not unique to our approach").
- Depth ablation: Table 2 gives 8.0820 / 7.9721 test CER. The interval [−0.223, +0.005] is in Sec. 3.3 and is a paired utterance bootstrap. The 1.4% relative change is correct arithmetic.
- Counts: LoRA 33 of 72 and projector 36 of 72 match the tables. Lip2Vec, Kim et al. and UASR-LLM are absent from the target's 20 references.
- M12 counts: 10 of 14 and 6 of 14 match the table. LipFormer's 9/2 non-overlapping split and its 11-speaker official test set (20,418 sentences) are confirmed. SIFLip 20.55% / 32.16% are confirmed. Cascade-free 20.38% / 38.23% with s2 and s6 held out are confirmed. Ma et al. 9.1±0.05 over ten runs is confirmed. The CMLR 7:1:2 random split is confirmed.
- Target numbers: beam 1 for 11.78% and beam 8 for 7.97% (quote exact); 1,459 h with 8.00% (Sec. 3.2, Table 1); no parameter count anywhere in the text or PDF.
- Bibliography: all DOIs and arXiv ids resolve to the cited works.
- Topic tables: the three tables are append-only, and the published tally and ledger_tally are unchanged.
- Wording: none of the banned words, no non-English script, and no process notes in the review or the JSON fields. LinkedIn text is factual and not promotional, apart from findings 2 and 13.

## Length
The body is at 6,958 of 7,000 characters. Findings 1, 3 and 9 cost about the same length as the text they replace. Findings 5, 6 and 7 add about 250 characters. That can be offset by dropping the Lip2Vec LRS3 figure and the CIF-drift question (finding 14), and by shortening the Verdict's beam clause once the authors are credited (finding 4).
