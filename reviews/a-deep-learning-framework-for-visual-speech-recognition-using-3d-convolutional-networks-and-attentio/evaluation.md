Evaluator: a language model separate from the writer

# Evaluation: A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms (ijcisim-2026-2986 / ijcisim-2986-3dconv)

Checks run: version check (both wiki pids hold the same PDF, md5 da2aab76…; text is the IJCISIM 18(6s) version of record, pp. 782-796); check_review.py 0 FAIL / 1 WARN (read budget 19 > 8, acceptable), body 6,896 characters; verify_quotes.py 52 found, 0 missing; every number in the body checked against the target text; DOIs checked against Crossref (target, Jeon, user-dependent padding, Hearing Lips, Stafylakis, WLAS all match title, authors, venue, year); topic audits compared with `origin/main` of silent-speech-review (3e88557, 2026-12-11 11:03).

Confirmed correct: standing label "no shared measure" (own 28/2/3 split, test speakers unnamed, Sec. 3, 4.1, 5); Jeon et al. 5.059% WER on held-out speakers 1, 2, 20, 22 with CTC beam search (Sec. 4.1, 4.6, Table 2); LipNet 11.4% with a character 5-gram LM; LCANet 3.0% WER overlapped; user-dependent padding 11.12% unadapted; 1.1 points / 27% relative; 75 frames → ~4,200 fps vs 18 ms per frame; "blue/due", "place/play"; the paper's own LRS2/LRS3 caveat credited to Sec. 7; no [concurrent] or [later] population study beats 5.059% unadapted (LinProVSR, MALipNet, NAVIR, landmark-guided 10.21%, SIFLip 6.23%, LipFormer 9.64% all checked or higher).

## Findings

1. **Major — standing and state-of-the-art lines omit the adaptation condition.**
   Text: "lower than the best earlier unseen-speaker figure, 5.059% on LipNet's held-out speakers 1, 2, 20 and 22 [[2]], which still stands today" (Verdict); "The lowest unseen-speaker GRID WER, then and now, is 5.059% (2021)" (M06); verdict.json `standing.prior_best` / `today`.
   Evidence: on the same four held-out speakers, prior work reports lower WER when it uses labelled adaptation data from the test speakers: Separable Hidden Unit Contributions (Luo et al., BMVC 2023, arXiv 2310.05058, in the review's own population) 3.59% with 5 min (Table 6; unadapted 9.59%, unsupervised adaptation 6.99%); prompt tuning (Kim, Kim, Ro 2023, arXiv 2302.08102, in the population) 3.8% with 5 min; user-dependent padding [4] itself 5.67% with 5 min. The target uses no adaptation, so these are not matched and "no shared measure" stands, but "best earlier unseen-speaker figure" and "then and now" are false as written.
   Fix: write "the best earlier unseen-speaker figure without adaptation to the test speakers, 5.059% …"; add one clause that speaker-adapted decoders reach 3.59% on the same split with 5 minutes of labelled test-speaker video (Luo et al. 2023), a different condition. Same qualifier in the M06/M12 State-of-the-art lines, slots `sota`, verdict.json `standing`, and both audits' `state_of_the_art_<slug>` condition.

2. **Major — the M06 usual-approach sentence describes the 31 wrongly.**
   Text: "31 of 45 earlier GRID decoders pass 3D-CNN or ResNet features to a recurrent or convolutional back end with no learned weighting over time steps".
   Evidence: the 31 "no learned attention" records include at least 12 that use no 3D-CNN or ResNet: HMM/CHMM systems (isca-shao06, isca-barker07, isca-gan07, isca-lan09, isca-kolossa10, doi-10.1155-2011-294010, isca-gergen16), LSTM on frames (arxiv-1601.08188), deep RNN AVSR (arxiv-1611.02879), domain-adversarial feed-forward + LSTM (arxiv-1708.01565), convolutional autoencoder (arxiv-1805.12371), Gabor features + LSTM (pmc-7761847). The count is a "no learned attention" count, not a 3D-CNN count.
   Fix: "31 of 45 earlier GRID decoders, from HMM systems to LipNet's spatiotemporal convolutions, Bi-GRU and CTC [5], learn no weighting over time steps"; or give the 3D-CNN/ResNet subset with its own count. Same wording in the audit `usual_approach_<slug>.design`.

3. **Major — population decisions contain errors that change the denominators shown in the Verdict, table and slots.**
   - arxiv-2204.01265 (Multi-modality Associative Bridging through Memory) is included as a "GRID text decoder", but on GRID it only does lip-to-speech synthesis scored by STOI/ESTOI/PESQ (Sec. 4.2); its lip reading is LRW/LRW-1000. The M12 table's published decision of another review excludes it for this reason.
   - isca-kolossa10-manychmm reports a GRID result for an audio-only RASTA-PLP model (99.3%) in a GPU CHMM implementation paper; another review's published decision excludes it as "audio features only".
   - asee-45521-tensorflow-vsr never names GRID (dataset described only as "recordings … with alignment data"); two published decisions exclude it as "evaluation corpus not named".
   - isca-qu19 (LipSound) and arxiv-2112.04748 (LipSound2) are counted among the 14 attention designs, but their attention is in a video-to-mel synthesizer whose output goes to an audio recognizer; the review's own rule counts weights learned by "the recognizer". At minimum state this boundary; another published decision excludes qu19 as "speech synthesis followed by an audio recogniser".
   - arxiv-1906.12170 carries the reason "GRID text decoder cited by the target"; the target's reference list does not cite it (Margam et al. 2019 is absent), and `cited_decisions_<slug>` does not list it either.
   Fix: exclude 2204.01265 (and kolossa10 and asee, or state why they stay against the other published decisions), relabel or bound LipSound/LipSound2, correct the 1906.12170 reason, and recompute: prior population ≈ 42, attention ≈ 12–14, none ≈ 28–30. Update Verdict ("14 of 45"), M06 usual-approach line, table cell, slots `n`/`matched`, both audits' tally keys and the Appendix. The verdict `standard` is not affected.

4. **Major — the M12 topic table in the work dir is stale against `origin/main` and would erase published keys.**
   Evidence: `origin/main:components/M12/grid-sentence-lipreading-protocol.json` holds keys from three reviews published 10:49–11:03 (LipCoordNet; Lip Reading Using CNNs; Vision-Based Hybrid 3D-CNN and Bi-LSTM: `decisions_*`, `inclusion_rule_*`, `known_item_recall_*`, `state_of_the_art_*`, `usual_approach_*`, `tally_*`) that the work copy lacks; its `read_fulltext` lacks 8 published entries (arxiv-1806.06053, arxiv-2102.06657, arxiv-1708.01565, arxiv-2302.08102, doi-10.3390-e22121367, arxiv-2003.03983, doi-10.64388-irev9i6-1713196, doi-10.3126-joeis.v4i1.81574) and `used_by` lacks 3 slugs. The M06 table is current.
   Fix: re-copy the M12 table from `origin/main` and append only this review's slug-suffixed keys, `arxiv-2208.04498` to `read_fulltext`, and this slug to `used_by`; rerun audit_tally.

5. **Minor — M12 usual approach has no count.**
   Text: "Earlier GRID decoders compare WER within a shared split" (M12 Usual approach); table cell "WER on a shared GRID split" with no count; slots M12 `matched_tier` "confirmed (read deciding studies)" with `n`/`matched` null.
   Evidence: several of the 45 do not use a named shared split (e.g. pmc-9844948 random 10% split; doi-10.3126-joeis one held-out speaker; many 2024–2025 journal entries name none). "Usual" is not shown.
   Fix: count how many of the prior population report on LipNet's held-out or overlapped split and give "n of N", or reword to "The strongest earlier GRID decoders report WER on LipNet's held-out speakers …" and state in the Appendix how the behind rule is met (three read: LipNet, Jeon, user-dependent padding; best: Jeon).

6. **Minor — LCANet described as "the same" stack.**
   Text: "LCANet with the same 3D-CNN, Bi-GRU and attention-CTC stack [3]".
   Evidence: LCANet is plain 3D-CNN + highway + Bi-GRU with a cascaded attention-CTC decoder over Bi-GRU states (arXiv 1803.04988, Sec. 3); the target uses a 3D ResNet-18, puts pooled attention before the Bi-GRU and decodes with plain CTC.
   Fix: "LCANet, with a 3D-CNN, Bi-GRU and CTC stack and attention in a cascaded decoder [3]".

7. **Minor — M06 prose and verdict pull in different directions.**
   Text: "The paper's module is weaker: …" followed by "Verdict: standard."
   Fix: add the reason it is not `behind` (e.g. no matched result isolates the module, and its output still feeds a standard Bi-GRU-CTC decoder), or argue `behind` by design against WLAS, LCANet and 3D-FPA with LCANet named as the best read.

8. **Minor — two quotes are cut so that they say more than the source.**
   Text: residual errors are not "decoding errors only" (Sec. 7); source: "are primarily due to decoding errors only". WLAS: "to select the appropriate period of the input visual" sequence; source: "… of the input visual and audio sequences".
   Fix: quote "primarily due to decoding errors only"; quote the WLAS sentence in full or paraphrase without quotation marks.

9. **Minor — the Fig. 6.2 point is drawn from the text only; one more concrete check is available.**
   Text: "the figure is not a confusion matrix of GRID test transcripts".
   Evidence: the words come from the text of Sec. 6.3 describing Fig. 6.2. Sec. 6.4 also says that the demo (Fig. 6.3) transcribes "A cat"; "cat" is not in GRID's vocabulary either.
   Fix: "the text describing Fig. 6.2 (Sec. 6.3) names two words outside GRID's fixed vocabulary [5], as does the demo output "A cat" (Sec. 6.4), so neither shows GRID test transcripts".

10. **Minor — the reference-list point is incomplete.**
    Text: "The reference list gives wrong authors for speaker-adaptive padding and Hearing Lips [4], [9] and includes unrelated entries".
    Evidence: the target's [11] gives Jeon et al. as Sensors vol. 21, no. 24, p. 8360 (actual: 22(1), 72; Crossref issued 2021-12-23), and [6] gives Auto-AVSR to "P. Ma, K. R. Prajwal, T. Afouras, A. Zisserman".
    Fix: add "and a wrong volume and article number for Jeon et al. [2]" (the bibliography note "Cited by the target as [11]" could also say "with another volume and page"). Optional: LCANet's DOI 10.1109/FG.2018.00088 can be added to [3].

Format: English only; no banned or pipeline words before the Appendix; none in JSON values (only field names `wiki_commit`, `review_basis: full_text`); `short` has no slot codes; no M12 seed objection; state-of-the-art cells only on M06/M12 for the headline task. Prior/concurrent labels correct (target online 2026-07-10; no [concurrent]/[later] source cited in the body).

Count: 10 findings (4 major, 6 minor).
