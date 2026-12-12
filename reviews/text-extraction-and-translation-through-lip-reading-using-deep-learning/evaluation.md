Evaluator: a language model separate from the writer

# Evaluation: text-extraction-and-translation-through-lip-reading-using-deep-learning

Target: doi-10.14569-ijacsa.2024.01506156 (IJACSA 15(6), June 2024). The source in the wiki folder is the publisher PDF of the target itself (thesai.org, sha256 5dafb257...), so the version is right. The work dir holds no linkedin.txt and nothing from it, which is correct because the target is not on arXiv.

## Checked and confirmed

- **Table I copies LipNet Table 1.** Confirmed. All 8 rows (method, dataset, size, output, accuracy) match LipNet arXiv:1611.01599 Table 1 row for row. The sentence before the table in the target ("The 'Size' column indicates the number of utterances used by the authors for training. While the GRID corpus includes full sentences, Gergen et al. (2016) focused on the simpler task ...") paraphrases LipNet's Table 1 caption. No entry in the target's 25 references is LipNet. Ref [11] is Jethanandani & Tang, "Adversarial attacks against lipnet ..." (SPW 2020), which is a different paper. The table itself cites nothing.
- **"Hypothetical" paper.** Confirmed. §IV presents "Deep Multimodal Lip Reading and Translation" as a "groundbreaking research paper" and ends: "In conclusion, the hypothetical paper "Deep Multimodal Lip Reading and Translation" represents a monumental achievement ...".
- **Placeholder.** Confirmed. §V: "The system demonstrated an average processing time of [insert time metric]".
- **Other quotes.** These all match the target: the 75% (§V); the §I claim "surpasses the performance of existing state-of-the-art lip reading systems when tested on a standard benchmark dataset"; "diverse accents and variable lighting conditions"; "a substantial enhancement in transcription accuracy"; "successful real-world deployments in educational, communication, and accessibility settings"; and the limitations sentence on lighting, accents and "non-standard lip movements". The attention-based sequence-to-sequence model is in §I, the 3D CNN + RNN in §V/§VI, and the Transformer MT in §VI.
- **Arithmetic.** "75% is below 5 of the 8 accuracies in Table I" is correct (83.0, 91.4, 94.1, 86.4, 95.2). For MixSpeech Table 2, the cascade is 12.7/11.3/11.5/13.2 and the AV-HuBERT end-to-end model is 14.2/12.6/12.9/14.8. The differences are 1.5/1.3/1.4/1.6, so "1.3 to 1.6 on all four pairs" is right. "15 months earlier" (arXiv v1 March 2023 to June 2024) is right.
- **Other numbers.** AV-TranSpeech V-only En-Es 25.0 BLEU on LRS3-T matches its Table 2 (row 6). MixSpeech 18.5 En-Es V-only on AVMuST-TED matches its Table 2. MuAViC reports A and AV input only (Tables 2 and 3), as the review states.
- **DOIs.** Crossref confirms 10.1109/ICCV51070.2023.01442 as MixSpeech (ICCV 2023, pp. 15689-15699), 10.21437/Interspeech.2023-2279 as MuAViC (pp. 4064-4068) and 10.14569/IJACSA.2024.01506156 as the target. 10.1109/CVPR52733.2024.02580 is AV2AV (CVPR 2024, pp. 27315-27327) and is correct, but it appears only in the M08 population records. It is not among the review's references, which is acceptable for a concurrent work that the text does not cite.
- **Format.** The body from the first heading to the Appendix is 6,977 characters, counted the way the length gate counts. That is within the limit, but with only 23 characters to spare. No pipeline vocabulary appears before the Appendix. The `short` field has no slot codes. There is no M12 section. State-of-the-art cells are "–" except M08.

## Findings

1. **Major. The cascade argument ignores a concurrent counterexample in the same population, and the "today" line is narrowed to one corpus.**
   - Text at fault (Verdict): "the best of them measured exactly this cascade and found it 1.3 to 1.6 BLEU worse than an end-to-end model".
   - Text at fault (M08): "The design the paper proposes is the cascade MixSpeech built as its baseline ... and the end-to-end model beat it by 1.3 to 1.6 BLEU on all four language pairs".
   - Text at fault (verdict.json `today`): "the best result in the collection remains 18.5 BLEU English to Spanish on AVMuST-TED".
   - Evidence: VSP-LLM (arXiv:2402.15151, February 2024) is [concurrent]. It is one of the 6 concurrent works the M08 population includes. Its Table 2 (MuAViC En-X, lip video only) gives:
     - Cascaded (AV-HuBERT + MT): En-Es 22.4 BLEU, average 19.2.
     - End-to-end AV-HuBERT: En-Es 21.7 BLEU, average 18.8.
     - VSP-LLM: En-Es 22.7 BLEU.
   - So on a second TED-based lip-translation benchmark the cascade is not worse than end-to-end. Lip-only En-Es translation also reaches 22.7 BLEU, above the 18.5 the review presents as the field's level.
   - The `behind` verdict can still stand on protocol grounds: the paper scores no translation, while 3 of 3 prior systems do. The prose, however, treats cascade inferiority as settled.
   - Fix (Verdict and M08): say "MixSpeech, the best prior work, measured this kind of cascade 1.3 to 1.6 BLEU below an end-to-end AV-HuBERT model on AVMuST-TED [3]; a [concurrent] study found the reverse on MuAViC (22.4 against 21.7 BLEU En-Es) [VSP-LLM]".
   - Fix (`today` and the M08 State of the art line): add "[concurrent] VSP-LLM, 22.7 BLEU En-Es from lip video alone on MuAViC (different corpus)".
   - Fix (references): add VSP-LLM labelled [concurrent].
   - Keep the `behind` verdict and rest it explicitly on the missing translation score.

2. **Minor. It is unclear which end-to-end model beat the cascade, and "exactly this cascade" overstates the match.**
   - Text at fault: "the end-to-end model beat it by 1.3 to 1.6 BLEU" (M08), and "measured exactly this cascade" (Verdict).
   - Evidence: the 1.3-1.6 gap is between the cascade and the end-to-end AV-HuBERT baseline, not MixSpeech. MixSpeech beats the cascade by 2.8-5.8 BLEU<!--calc-->. MixSpeech's cascade uses an AV-HuBERT lip reader trained on LRS3. The target describes a 3D CNN + RNN lip reader.
   - Fix: write "an end-to-end AV-HuBERT model beat it by 1.3 to 1.6 BLEU" and "measured a cascade of the same kind (lip reader, then Transformer translation)".

3. **Minor. The LipNet figure is described imprecisely.**
   - Text at fault: "the 95.2% sentence-level GRID accuracy of LipNet" (Verdict, verdict.json `position`).
   - Evidence: LipNet's text calls it "95.2% sentence-level word accuracy, in a overlapped speakers split". It is 1 − WER (4.8%, LipNet Table 2), not the proportion of sentences recognised correctly.
   - Fix: write "LipNet's 95.2% word accuracy on GRID sentences (overlapped speakers)".

4. **Minor. AV-TranSpeech is cited by its preprint, but it was published.**
   - Text at fault: ref 5, "*arXiv preprint*, 2023. arXiv:2305.15403". The same citation appears in the .bib and .json. Also verification_status: "AV-TranSpeech is cited by its arXiv version (2023-05)."
   - Evidence: Crossref lists "AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation", Proceedings of the 61st Annual Meeting of the ACL (Volume 1: Long Papers), pp. 8590-8604, doi:10.18653/v1/2023.acl-long.479.
   - Fix: cite the ACL 2023 version with that DOI, keep the arXiv id, and remove the verification_status line.

5. **Minor. "LipNet is not in the reference list" will draw an objection unless it is qualified.**
   - Text at fault: "yet LipNet is not in the reference list".
   - Evidence: the reader will find "lipnet: End-to-end sentence level lipreading" inside ref [11]'s title. That entry is Jethanandani & Tang's adversarial-attack paper (SPW 2020), not LipNet, and neither it nor any other entry is cited at Table I.
   - Fix: write "yet neither the table nor the reference list cites LipNet; the only entry naming it, [11], is a 2020 paper on adversarial attacks against LipNet".
   - Keep the edit length-neutral, because the body is only 23 characters under the 7,000 limit.

Count: 5 findings (1 major, 4 minor).
