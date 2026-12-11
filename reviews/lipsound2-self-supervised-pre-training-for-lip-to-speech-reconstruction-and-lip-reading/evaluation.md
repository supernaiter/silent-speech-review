Evaluator: a language model separate from the writer

# Evaluation: LipSound2 (arxiv-2112.04748)

Scope: <slug>.md, verdict.json (identical to <slug>.verdict.json), <slug>.slots.json, <slug>.json, both audits, claims.md. Target text checked: arXiv v2 (wiki source, sha256 c5bfe9aa…) and arXiv v1 (fetched 2026-12-11; Tables IV, VI and VII and Sec. IV-C3 give the same values as v2; v1 has no parameter column, so the 8.5M figure exists only in v2/TNNLS). check_review.py run by the evaluator: 0 FAIL, 1 WARN (read budget), body 6,801 characters.

Things checked and confirmed:
- Same split. LipSound2 follows the GRID unseen-speaker setup of Vougioukas et al. [33] (Sec. V-A2). Mira et al. use all 33 speakers with "a 50-20-30 % split ratio similarly to [33, 53]" (Sec. VII; test set 9,982 clips). Kefalas et al. 2023 use the same split (9,946 test clips). Vid2voc's unseen row (PESQ 1.23, ESTOI 0.227) is from its own paper, and LipSound2 copies it exactly.
- ESTOI scorer agreement. Kefalas 2023, Table VII, re-scores Vougioukas 2018 at ESTOI 0.198 and Vid2Voc at 0.227. These are the same values LipSound2's Table IV lists. On this split, ESTOI looks comparable across papers. PESQ does not: Vid2Voc moves from 1.23 to 1.26, Vougioukas from 1.24 to 1.26, and Mira from 1.47 to 1.37.
- No earlier, higher ESTOI on the unseen split. Mira 2021 reports STOI only (0.523) and gives no ESTOI. Lip2Wav's 0.535 (its Table 1) and its "unseen test split" are held-out utterances of four seen speakers (Sec. 5.1), so they are not unseen speakers. The GAN-based system (Vougioukas 2019) reports PESQ 1.24 and STOI 0.445 on unseen speakers. Vid2voc reports 0.227. The concurrent systems are also lower: VCA-GAN (NeurIPS 2021) 0.336 / 1.372, SVTS 0.318 / 1.40, VCVTS 0.330 / 1.417 on its own split.
- M03 "none of 15 earlier video-to-speech systems pre-trained on external audio-visual data". I checked the per-study decisions (15 prior: Vid2Speech, Ephrat 2017, Lip2AudSpec, Le Cornu 2015/2017, Kumar 2018, Lipper, Hush-Hush, Vougioukas 2019, LipSound, Lip2Wav, vid2voc, Mira 2021, Oneata 2021, arXiv 2104.14467). I also checked the comparator lists of the Kefalas 2023, AV2A 2023 and Sheng 2023 tables. None of them pre-trains the video-to-speech network on an external audio-visual corpus, and I found no counterexample among the video-to-speech systems in the wiki dated before 2021-06. The 157.49 h LRW figure (Mira Table I) and SVTS's ">1,500 hours" LRS3+VoxCeleb2 (Sec. 1) check out.
- M06 comparison numbers. STFC 1.3% WER on GRID (Zhang et al. ICCV 2019, Table 3) uses the LipNet split ("We followed the dataset division in [3]", [3] = Assael et al. LipNet), beam search width 5, and no external LM. That is below LipSound2's 1.9 and 1.5 (Table VI). The 22.0% CER on CMLR is "CTCH [9] - CMLR 61 - 22.0" in Ma et al. 2022, Table 3. JEP-KD (arXiv 2403.18843) gives 22.01 for the same system. That is below 25.03 and 22.93 (Table VII). LipSound's 2.525% WER and its LibriSpeech-pretrained recognizer fine-tuned on generated spectrograms also check out (Interspeech 2019, Sec. 4).
- Quotes ("state-of-the-art performance on both GRID and TCD-TIMIT", "highest scores on both PESQ and ESTOI", "around 100M parameters", "well in the existing range of numbers of parameters"), section locations (III-F, IV-C3, IV-C4, V-A1, V-A2, V-B1, VI, VII), and Mira's TCD-TIMIT seen PESQ 1.61 > 1.490 all match. Vougioukas 2019 used subjects 1, 2, 4 and 29, which is correct.
- Labels: Mira (arXiv 2021-04-27) is prior. Ma 2022 (2022-02) and SVTS (2022-05) are [concurrent]. Kefalas (2023-06) is [later]. All are right.
- All 17 DOIs resolve to the stated titles with matching venues, years and pages, and all arXiv ids match.

## Findings

1. **Major. The best-today anchor is wrong, and "remain the highest reported" is false for ESTOI.**
   Text at fault:
   - Verdict: "the strongest later system on that split reports 1.43 and 0.335"
   - M03 State of the art: "the strongest later system … reports PESQ 1.43 and ESTOI 0.335 (2023) [[4]] [later]; LipSound2's self-scored 1.72 and 0.363 remain the highest reported"
   - Table cell and slots.json M03 `sota`: "GRID unseen: PESQ 1.43, ESTOI 0.335, 2023"
   - verdict.json `standing.today`, and `<slug>.json` `component_review.topics.M03.state_of_the_art`

   Evidence: two later systems in the wiki do better on the same 33-speaker unseen split.
   - Kefalas, Panagakis, Pantic, "Audio-visual video-to-speech synthesis with synthesized input audio" (arXiv 2307.16584, 2023), Table VI. Video-only input at test:
     - AV2A-MelSpec-S + modality dropout (GT audio): PESQ 1.45, ESTOI 0.342.
     - AV2A-MelSpec-S: 1.43 / 0.340.
     - AV2A-WaveGAN + modality dropout: 1.45 / 0.332.
   - Sheng, Ai, Ling, "Zero-Shot Personalized Lip-to-Speech Synthesis with Face Image Based Voice Control" (ICASSP 2023, arXiv 2305.14359), Table 2. It uses "the unseen setting … 15, 8 and 10 subjects" and reports ESTOI 0.373 and PESQ 1.437 for "Proposed Speech*". That beats LipSound2's 0.363, though only with a reference utterance of the test speaker as voice input.

   LipSound2's PESQ 1.72 is still the highest reported. Its ESTOI is not.

   Fix: rewrite the today clause as: "later systems on the split reach PESQ 1.45 and ESTOI 0.342 from video alone [AV2A 2023] [later], and ESTOI 0.373 (PESQ 1.437) when a reference utterance of the test speaker supplies the voice [Sheng 2023] [later]; LipSound2's PESQ 1.72 remains the highest reported, and its ESTOI 0.363 the highest without reference audio." Update the M03 State-of-the-art line, the table cell, slots `sota`, verdict.json `standing.today` and the JSON state_of_the_art in the same way, and add both papers to the references and bib.

2. **Minor. The prior-best ESTOI understates the closest prior.**
   Text at fault: "ESTOI 0.227 from its best listed comparator [[3]]", and verdict.json `prior_best` "(STOI 0.523, no ESTOI)".
   Evidence: Mira 2021 gives no ESTOI, but Kefalas 2023, Table VII, re-scores Mira's system on the same split at ESTOI 0.289 (PESQ 1.37).
   Fix: add "(0.289 for [[2]] as re-scored in [[4]])". The lead over the strongest prior then reads 0.363 against 0.289<!--calc-->.

3. **Minor. "Ahead by result" rests on the less comparable metric, and the scorer argument is thin.**
   Text at fault: "PESQ rises from 1.47 [[2]] to 1.72; re-scoring that 1.47 system in a later table gives 1.37 [[4]], a scorer shift well below the 0.25 lead", and verdict.json `basis`.
   Evidence:
   - The PESQ variant (narrow- or wide-band) and the sample rate are unstated. The review's own question 5 and its verification_status say so.
   - LipSound2's 1.72 is at least 0.27 above every later system on the split, including systems with 3,500 h of audio pre-training (best 1.45, AV2A 2023)<!--calc-->. That fits a scoring difference better than a 0.10 single re-scoring bound does.
   - ESTOI, by contrast, reproduces exactly across papers (see the checks above).
   - The rules also ask which form of repetition supports `ahead`, and the text never names it. Here it is 10 unseen test speakers with one run each.

   Fix: base the by-result half on ESTOI: 0.363 against 0.289 (re-scored Mira) at publication, and against 0.342 for the best later system from video alone. Call the PESQ lead self-scored with an unstated variant. State "10 unseen test speakers, one run each".

4. **Minor. The novelty boundary for M03 is not stated.**
   Text at fault: "ahead of the 15 earlier video-to-speech systems, none of which pre-trained on external audio-visual data".
   Evidence: the claim holds within video-to-speech. However, the target itself cites earlier cross-modal self-supervision on unlabelled talking-face video (Sec. II-C, e.g. [68] Chung et al., ICASSP 2019, audio-visual synchronisation embeddings). The rules require a narrower setting boundary to be justified explicitly.
   Fix: add one clause in the M03 section: "first among video-to-speech synthesizers; audio-visual self-supervision on unlabelled face video was already used for synchronisation and recognition front ends (target's [68])".

5. **Minor. M06 "the one exception is LipSound" blurs the design.**
   Text at fault: "Of 290 visual and audio-visual recognizers first public before 2021-06, 289 train their text decoder on paired video or audio-visual data and text; the one exception is LipSound".
   Evidence:
   - Decoding generated speech with a pretrained recognizer was routine in video-to-speech evaluation before LipSound2: Lip2Wav uses the Google STT API (Tables 1-2), and Mira uses a GRID-pretrained ASR (Sec. VII).
   - What LipSound and LipSound2 add is fine-tuning that recognizer on generated speech.
   - The Appendix's "290 prior (52 date unresolved, 6 undated, 21 [concurrent])" does not say whether the 58 undated or unresolved studies sit inside the 290. If they do, "first public before 2021-06" is not established for them.

   Fix: write "the one recognizer fine-tuned on generated speech is LipSound; video-to-speech papers already scored their output with off-the-shelf recognizers [[16]], [[2]]". Then either give 232 dated prior studies or say in the Appendix that the 58 are included.

6. **Minor. The M06 state-of-the-art cell is not today's best and does not name the condition that decides it.**
   Text at fault: "CMLR: 9.1% CER, 2022 [[7]]" (table, slots, JSON), and "a [concurrent] 2022 lip reader trained on CMLR alone reaches 9.1% CER".
   Evidence: LipSound2 itself relies on 960 h and 1,000 h of external transcribed audio. With extra data, Ma et al. 2022 report 8.1% (LRW+LRS2+LRS3+AVSpeech+CMLR, Table S6). VALLR-Pin (arXiv 2512.20032, 2025), Table II, reports 7.89% by adding pinyin-guided refinement to Ma's model.
   Fix: make the cell "CMLR, CMLR-only training: 9.1% CER, 2022 [[7]]; with external data 8.1% [[7]]". Alternatively, cite 7.89% (2025) [later] and name its refinement step.

7. **Minor. There is a process note in the JSON.**
   Text at fault: `<slug>.json` and extra.json `verification_status.open[0]`: "…its own paper is not in the collection."
   Evidence: this says what our collection holds, not what the paper does. Process notes are banned in JSON fields.
   Fix: "The 2020 CTCH transformer (22.0% CER on CMLR) is taken from Ma et al. 2022, Table 3."

Count: 7 findings (1 major, 6 minor).
