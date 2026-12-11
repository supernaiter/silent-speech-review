# M07 Runtime aids

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## articulatory-signal-recognizer-vocabulary-and-language-model

- Table: [`articulatory-signal-recognizer-vocabulary-and-language-model.csv`](articulatory-signal-recognizer-vocabulary-and-language-model.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Recognizers that output phones, words or sentences as text from non-acoustic speech-production signals measured on the speaker (ultrasound tongue imaging with or without lip video, surface EMG, EMA, permanent-magnet sensing, EPG with a laryngograph, EEG, ECoG and intracortical recordings, as in the articulatory-signal recognizer population of the published Hueber et al. 2010 review) and report a recognition score; classified by scoring unit (phones, isolated words, sentences scored by words), decoding vocabulary size and the use-time language constraint named in the main text. Boundary: recognizers that take an acoustic signal at test (audio-visual recognition with audio, non-audible-murmur and other tissue-conducted microphones, ultrasonic Doppler added to audio, acoustic recognizers aided by articulatory training data; murmur dictation reached 93.9% word accuracy at 20k words, Heracleous and Hagita 2010 citing Heracleous et al. 2004), lip-video-only recognizers (visual-only large-vocabulary recognition of voiced video, 10,400 words, Potamianos et al. 2001, is outside), speech synthesis or synthesizer control without a recognizer, acquisition, phonetic and perception studies, neuroscience studies and reviews are excluded; versions and multiple reports of the same experiment merged; candidates merged from the topic tables on articulatory-signal and ultrasound recognizers, silent-speech language models and the Silent Speech Challenge, plus a whole-collection title and slot-text search for papers up to 2012 or undated and a modality search (EEG, ECoG, intracortical, MEG) over titles up to 2012; every work the target cites is decided, its 2009 thesis as a study with no source text; dated against the target first public 2011-08 (prior before 2011-02; [concurrent] 2011-02 to 2012-02; [later] after 2012-02).
- Used in: [Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model](../../reviews/recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface |  |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface |  |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface |  |  |
| Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition |  |  |
| Impact of Different Speaking Modes on EMG-based Speech Recognition |  |  |
| A Spectral Mapping Method for EMG-based Recognition of Silent Speech |  |  |
| Automatic Speech Recognition Experiments with Articulatory Data |  |  |
| Brain wave recognition of words |  |  |
| Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Architecture |  |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips |  |  |
| Continuous Speech Recognition Using Articulatory Data |  |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Disordered Speech Recognition Using Acoustic and sEMG Signals |  |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing |  |  |
| Hidden Markov Model Classification of Myoelectric Signals in Speech |  |  |
| Modeling Coarticulation in EMG-based Continuous Speech Recognition |  |  |
| Session-Independent EMG-Based Speech Recognition |  |  |
| Session Independent Non-Audible Speech Recognition Using Surface Electromyography |  |  |
| Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face |  |  |
| Speech Recognition Using EMG; Mime Speech Recognition |  |  |
| Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography |  |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongu |  |  |
| Towards Continuous Speech Recognition Using Surface Electromyography |  |  |
| Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography |  |  |
| Wavelet-based Front-End for Electromyographic Speech Recognition |  |  |
| Multi resolution discriminative models for subvocalic speech recognition |  |  |
| Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition |  |  |
| Reconstitution de la parole par imagerie ultrasonore et video de l appareil vocal (doctoral thesis, Hueber) |  |  |
| Decoding spoken words using local field potentials recorded from the cortical surface |  |  |

## avsr-llm-nbest-rescoring

- Table: [`avsr-llm-nbest-rescoring.csv`](avsr-llm-nbest-rescoring.csv) (119 slot-filled, 349 pattern match, usual design in 32, 3 read in full)
- Inclusion rule: AVSR systems (347 unique studies whose ledger names audio-visual speech recognition, both target folders excluded), classified by the use-time second pass their full text names: an external or n-gram language model, N-best or lattice rescoring, an LLM that corrects or rescores N-best hypotheses (generative error correction), and visual units (discrete visual tokens or viseme posteriors). Boundary: a study counts under every design its text names (related-work mentions included, upper bound); prior and [concurrent] LLM-correction matches count as designs only after their passage is read; acoustic-only LLM correction outside the population counts only when the study applies it to AVSR (UADF).
- Used in: [Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition](../../reviews/listening-and-seeing-again-generative-error-correction-for-audio-visual-speech-recognition/), [Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement](../../reviews/robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid/)

## avsr-rover-system-combination

- Table: [`avsr-rover-system-combination.csv`](avsr-rover-system-combination.csv) (119 slot-filled, 5 pattern match, 2 read in full)
- Inclusion rule: AVSR decoders of the shared lip-reading population (257 unique AVSR studies, target excluded), classified by whether the full text names ROVER (recogniser output voting) to combine the outputs of several recognisers at use time; prior and [concurrent] hits read and classified as used or mentioned. Boundary: single-system and combined scores are kept apart; system membership not stated is recorded as not stated; related-work mentions alone do not count as use.
- Used in: [MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition](../../reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition/)

## avsr-separate-recognizer-hypothesis-composition

- Table: [`avsr-separate-recognizer-hypothesis-composition.csv`](avsr-separate-recognizer-hypothesis-composition.csv) (119 slot-filled, 349 pattern match, usual design in 234, 7 read in full)
- Inclusion rule: AVSR and lip-reading decoders whose study record names audio-visual speech recognition (349 unique studies matched; target, 24 non-decoders and 3 duplicate records excluded; 321 included), each labelled by the use-time second pass it applies to recogniser output: none or an external language model; an LLM that corrects the N-best list of one recogniser (generative error correction), with or without audio or visual features; late or decision-level fusion of separately trained single-modality recognisers without an LLM; or an LLM that composes the N-best lists of separate audio and visual recognisers. Boundary: LLM decoders that take audio and visual features directly (end-to-end LLM AVSR) are not second passes; related-work mentions do not count; versions of one study count once; dated against 2025-10 (prior before 2025-04, [concurrent] 2025-04 to 2026-04).
- Used in: [Scalable Frameworks for Real-World Audio-Visual Speech Recognition](../../reviews/scalable-frameworks-for-real-world-audio-visual-speech-recognition/), [Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses](../../reviews/two-heads-are-better-than-one-audio-visual-speech-error-correction-with-dual-hypotheses/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| M3AV: A Multimodal, Multigenre, and Multipurpose Audio-Visual Academic Lecture Dataset | 2024 |  |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords | 2024 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
| MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization | 2025 |  |
| Robust Audio-Visual Speech Recognition in Noisy Clinical Environments | 2025 |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild | 2017 |  |
| arxiv-1611.06986 |  |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) |  |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| End-to-End Audiovisual Speech Recognition | 2018 |  |
| Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion |  |  |
| arxiv-1804.11127 |  |  |
| arxiv-1807.07860 |  |  |
| LRS3-TED: a large-scale dataset for visual speech recognition | 2018 |  |
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild | 2018 |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
| Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition |  |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition |  |  |
| arxiv-1912.08639 |  |  |
| Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset | 2020 |  |
| How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition |  |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech |  |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition |  |  |
| Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition |  |  |
| AV Taris: Online Audio-Visual Speech Recognition |  |  |
| End-to-End Audio-Visual Speech Recognition with Conformers | 2021 |  |
| Fusing information streams in end-to-end audio-visual speech recognition |  |  |
| Large-vocabulary Audio-visual Speech Recognition in Noisy Environments |  |  |
| Audio-Visual Speech Recognition is Worth 32x32x8 Voxels |  |  |
| Robust Self-Supervised Audio-Visual Speech Recognition |  |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition |  |  |
| Recent Progress in the CUHK Dysarthric Speech Recognition System |  |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition |  |  |
| Predict-and-Update Network: Audio-Visual Speech Recognition Inspired by Human Speech Perception |  |  |
| arxiv-2210.13326 |  |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization |  |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning |  |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning |  |  |
| ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement |  |  |
| OLKAVS: An Open Large-Scale Korean Audio-Visual Speech Dataset |  |  |
| A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset |  |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Conformers are All You Need for Visual Speech Recognition |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information |  |  |
| OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition |  |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition |  |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading |  |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder |  |  |
| AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| Do VSR Models Generalize Beyond LRS3? |  |  |
| Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition |  |  |
| On Robustness to Missing Video for Audiovisual Speech Recognition | 2022 |  |
| Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models |  |  |
| MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition |  |  |
| Multichannel AV-wav2vec2: A Framework for Learning Multichannel Multi-Modal Speech Representation |  |  |
| LCB-net: Long-Context Biasing for Audio-Visual Speech Recognition |  |  |
| SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition |  |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge |  |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization |  |  |
| arxiv-2407.01034 | 2024 |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts | 2024 |  |
| ALIGNVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition | 2024 |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs | 2024 |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization | 2024 |  |
| Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition |  |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models |  |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization |  |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition |  |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach |  |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2026 |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2025 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge |  |  |
| Cocktail-Party Audio-Visual Speech Recognition |  |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition |  |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Real-Time Audio-Visual Speech Enhancement Using Pre-trained Visual Representations |  |  |
| AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion |  |  |
| Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition |  |  |
| From Coarse to Fine: Recursive Audio-Visual Semantic Enhancement for Speech Separation |  |  |
| AISHELL6-Whisper: A Chinese Mandarin Audio-visual Whisper Speech Dataset with Speech Recognition Baselines |  |  |
| AISHELL6-whisper: A Chinese Mandarin Audio-visual WHISPER SPEECH Dataset with Speech Recognition Baselines | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition |  |  |
| arxiv-2510.10069 | 2026 |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs |  |  |
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition |  |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition | 2025 |  |
| Purification Before Fusion: Toward Mask-Free Speech Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| OCR-Enhanced Multimodal ASR Can Read While Listening |  |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition | 2026 |  |
| Cross-Modal Bottleneck Fusion For Noise Robust Audio-Visual Speech Recognition |  |  |
| SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis | 2026 |  |
| Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition |  |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning |  |  |
| Delayed Perceptual Commitment: Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition |  |  |
| Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition |  |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| Whisper-Aware LLM: Self-Supervised Uncertainty Learning for Robust Whispered Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition |  |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| AVSRBench: A Multi-Condition AVSR Benchmark | 2026 |  |
| arxiv-2609.10394 |  |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human–Robot Interaction on Edge Hardware |  |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKA VS | 2026 |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition | 2026 |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation | 2025 |  |
| Align Then Reason: A Multimodal Lip-Sync Judge for Dubbing | 2026 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition | 2023 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Discriminative Multi-Modality Speech Recognition | 2020 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| An audio-visual corpus for multimodal automatic speech recognition | 2017 |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Multi-TPC: A Multimodal Dataset for Three-Party Conversations with Speech, Motion, and Gaze | 2026 |  |
| Speech recognition using an english multimodal corpus with integrated image and depth information | 2024 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition | 2019 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners | 2025 |  |
| Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture | 2018 |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition | 2009 |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions | 2014 |  |
| Deep Audio-Visual Speech Recognition | 2019 |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition | 2009 |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing | 2011 |  |
| The Effect of Sound Localization on Auditory-Only and Audiovisual Speech Recognition in a Simulated Multitalker Environment | 2023 |  |
| Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits | 2024 |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT | 2023 |  |
| A Review of Recent Advances on Deep Learning Methods for Audio-Visual Speech Recognition | 2023 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| The self-advantage in visual speech processing enhances audiovisual speech recognition in noise | 2015 |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| AV@CAR: A Spanish Multichannel Multimodal Corpus for In-Vehicle Automatic Audio-Visual Speech Recognition | 2004 |  |
| Intermodal Timing Cues for Audio-Visual Speech Recognition | 2004 |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Intermodal timing cues for audio-visual speech recognition | 2004 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Extending LIP-RTVE: Towards A Large-Scale Audio-Visual Dataset for Continuous Spanish in the Wild | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Extending LIP-RTVE: Towards A Large-Scale Audio-Visual Dataset for Continuous Spanish in the Wild | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired | 2026 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Can Real-Time Lipreading Improve Speech Recognition? A Systematic Exploration Using Human-Robot Interaction Data | 2025 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition | 2013 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition |  |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models | 2014 |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition Using Multilayer Perceptrons |  |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-Robust Audio-Visual Speech Recognition |  |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| Tackling Missing Modalities in Audio-Visual Representation Learning Using Masked Autoencoders | 2024 |  |
| 3D lip-tracking for audio-visual speech recognition in real applications | 2004 |  |
| Development and testing of new combined visual speech parameterization | 2007 |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization | 2024 |  |
| isca-gabbay18_interspeech |  |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| An audio-visual speech recognition framework based on articulatory features | 2007 |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition | 2025 |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR | 2016 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Real-time Outer Lip Contour Tracking for HCI Applications | 2005 |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition | 2010 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| isca-huang09b_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Language-Guided Contrastive Audio-Visual Masked Autoencoder with Automatically Generated Audio | 2025 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition | 2022 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| Cross database training of audio-visual hidden Markov models for phone recognition | 2015 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment | 2014 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| isca-kolossa09_avsp |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Inventory-Based Audio-Visual Speech Enhancement | 2012 |  |
| Effects of Natural Variability in Cross-Modal Temporal Correlations on Audiovisual Speech Recognition Benefit |  |  |
| An Efﬁcient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition | 2023 |  |
| An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition |  |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition | 2025 |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition |  |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Exploiting Visual Features using Bayesian Gated Neural Networks for Disordered Speech Recognition | 2019 |  |
| isca-liu19j_interspeech |  |  |
| Exploiting Cross-Domain Visual Feature Generation for Disordered Speech Recognition | 2020 |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion | 2020 |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion |  |  |
| Visual Voice Mail to Text on the iPhone/iPad | 2011 |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| Problems associated with current area-based visual speech feature extraction techniques | 2005 |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR | 2007 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| Investigating the Lombard Effect Inﬂuence on End-to-End Audio-Visual Speech Recognition | 2019 |  |
| isca-ma19b_interspeech |  |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2023 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2023 |  |
| Does elderly speech recognition in noise benefit from spectral and visual cues? | 2014 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech | 2025 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video | 2025 |  |
| Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants | 2026 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach | 2016 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach |  |  |
| Cross-lingual Data Selection Using Clip-level Acoustic Similarity for Enhancing Low-resource Audiovisual | 2025 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| PRAV: A Phonetically Rich Audio Visual Corpus | 2017 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environment? | 2011 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition |  |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Lip segmentation using adaptive color space training | 2008 |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| End-to-end audio-visual speech recognition for overlapping speech | 2021 |  |
| End-to-end audio-visual speech recognition for overlapping speech |  |  |
| End-to-end multi-talker audio-visual ASR using an active speaker attention module | 2022 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person | 2022 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video | 2022 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Should we hard-code the recurrence concept or learn it instead ? Exploring the Transformer architecture for Audio-Visual Speech Recognition | 2020 |  |
| isca-sterpu20_interspeech |  |  |
| Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription | 2018 |  |
| isca-su18b_interspeech |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge | 2026 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss | 2016 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss |  |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection | 2010 |  |
| A French-Spanish Multimodal Speech Communication Corpus Incorporating Acoustic Data, Facial, Hands and Arms Gestures Information | 2018 |  |
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information | 2023 |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio- Visual Speech Recognition | 2007 |  |
| isca-wu07d_interspeech |  |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party | 2021 |  |
| Speech Pattern Discovery using Audio-Visual Fusion and Canonical Correlation Analysis | 2012 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model | 2023 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model |  |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Speech Recognition on TV Series with Video-Guided Post-ASR Correction | 2026 |  |
| AFL-Net: Integrating Audio, Facial, and Lip Modalities with a Two-step Cross-attention for Robust Speaker Recognition | 2024 |  |
| Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition | 2010 |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Audio-Visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| isca-zhou21_interspeech |  |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-visual speech and gesture recognition by sensors of mobile devices | 2023 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| M3AV: A Multimodal, Multigenre, and Multipurpose Audio-Visual Academic Lecture Dataset | 2024 |  |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords | 2024 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
| MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization | 2025 |  |
| Robust Audio-Visual Speech Recognition in Noisy Clinical Environments | 2025 |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition | 2014 |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition | 2015 |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) | 2016 |  |
| Lip Reading Sentences in the Wild | 2016 |  |
| arxiv-1611.06986 | 2016 |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) | 2017 |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) | 2017 |  |
| End-to-End Audiovisual Speech Recognition | 2018 |  |
| Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion | 2018 |  |
| arxiv-1804.11127 | 2018 |  |
| arxiv-1807.07860 | 2018 |  |
| LRS3-TED: a large-scale dataset for visual speech recognition | 2018 |  |
| Deep Audio-Visual Speech Recognition | 2018 |  |
| Deep Audio-Visual Speech Recognition | 2018 |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture | 2018 |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture | 2018 |  |
| arxiv-1810.03414 | 2018 |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild | 2018 |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition | 2018 |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition | 2018 |  |
| Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition | 2019 |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition | 2019 |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition | 2019 |  |
| arxiv-1912.08639 | 2019 |  |
| Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset | 2020 |  |
| How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition | 2020 |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition | 2020 |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition | 2020 |  |
| Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition | 2020 |  |
| AV Taris: Online Audio-Visual Speech Recognition | 2020 |  |
| End-to-End Audio-Visual Speech Recognition with Conformers | 2021 |  |
| Fusing information streams in end-to-end audio-visual speech recognition | 2021 |  |
| Large-vocabulary Audio-visual Speech Recognition in Noisy Environments | 2021 |  |
| Audio-Visual Speech Recognition is Worth 32x32x8 Voxels | 2021 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| Recent Progress in the CUHK Dysarthric Speech Recognition System | 2022 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video | 2022 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video | 2022 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video | 2022 |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition | 2022 |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition | 2022 |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition | 2022 |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands | 2022 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Predict-and-Update Network: Audio-Visual Speech Recognition Inspired by Human Speech Perception | 2022 |  |
| arxiv-2210.13326 | 2022 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2022 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2022 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2022 |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning | 2022 |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning | 2022 |  |
| ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement | 2022 |  |
| OLKAVS: An Open Large-Scale Korean Audio-Visual Speech Dataset | 2023 |  |
| A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset | 2023 |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations | 2023 |  |
| Conformers are All You Need for Visual Speech Recognition | 2023 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition | 2023 |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization | 2023 |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information | 2023 |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information | 2023 |  |
| OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment | 2023 |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition | 2023 |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading | 2023 |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder | 2023 |  |
| AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition | 2023 |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model | 2023 |  |
| Do VSR Models Generalize Beyond LRS3? | 2023 |  |
| Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition | 2023 |  |
| On Robustness to Missing Video for Audiovisual Speech Recognition | 2023 |  |
| Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models | 2023 |  |
| MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition | 2024 |  |
| Multichannel AV-wav2vec2: A Framework for Learning Multichannel Multi-Modal Speech Representation | 2024 |  |
| LCB-net: Long-Context Biasing for Audio-Visual Speech Recognition | 2024 |  |
| SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition | 2024 |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation | 2024 |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition | 2024 |  |
| It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception | 2024 |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer | 2024 |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization | 2024 |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization | 2024 |  |
| arxiv-2407.01034 | 2024 |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition | 2024 |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers | 2024 |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data | 2024 |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition | 2024 |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module | 2024 |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners | 2024 |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners | 2024 |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts | 2024 |  |
| ALIGNVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition | 2024 |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs | 2024 |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition | 2024 |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization | 2024 |  |
| Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition | 2025 |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition | 2025 |  |
| Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models | 2025 |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models | 2025 |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition | 2025 |  |
| NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing | 2025 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs | 2025 |  |
| VALLR: Visual ASR Language Model for Lip Reading | 2025 |  |
| Visual-Aware Speech Recognition for Noisy Scenarios | 2025 |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides | 2025 |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation | 2025 |  |
| CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization | 2025 |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition | 2025 |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2025 |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2025 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge | 2025 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Real-Time Audio-Visual Speech Enhancement Using Pre-trained Visual Representations | 2025 |  |
| AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition | 2025 |  |
| Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion | 2025 |  |
| Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio | 2025 |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| From Coarse to Fine: Recursive Audio-Visual Semantic Enhancement for Speech Separation | 2025 |  |
| AISHELL6-Whisper: A Chinese Mandarin Audio-visual Whisper Speech Dataset with Speech Recognition Baselines | 2025 |  |
| AISHELL6-Whisper: A Chinese Mandarin Audio-visual Whisper Speech Dataset with Speech Recognition Baselines | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| arxiv-2510.10069 | 2025 |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Purification Before Fusion: Toward Mask-Free Speech Enhancement for Robust Audio-Visual Speech Recognition | 2026 |  |
| OCR-Enhanced Multimodal ASR Can Read While Listening | 2026 |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition | 2026 |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition | 2026 |  |
| SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis | 2026 |  |
| Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Delayed Perceptual Commitment: Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| Whisper-Aware LLM: Self-Supervised Uncertainty Learning for Robust Whispered Speech Recognition | 2026 |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| AVSRBench: A Multi-Condition AVSR Benchmark | 2026 |  |
| arxiv-2609.10394 | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition | 2026 |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation | 2026 |  |
| Align Then Reason: A Multimodal Lip-Sync Judge for Dubbing | 2026 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition | 2023 |  |
| Discriminative Multi-Modality Speech Recognition | 2020 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| An audio-visual corpus for multimodal automatic speech recognition | 2017 |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Multi-TPC: A Multimodal Dataset for Three-Party Conversations with Speech, Motion, and Gaze | 2026 |  |
| Speech recognition using an english multimodal corpus with integrated image and depth information | 2024 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition | 2009 |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions | 2014 |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition | 2009 |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing | 2011 |  |
| The Effect of Sound Localization on Auditory-Only and Audiovisual Speech Recognition in a Simulated Multitalker Environment | 2023 |  |
| Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits | 2024 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition | 2000 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT | 2023 |  |
| A Review of Recent Advances on Deep Learning Methods for Audio-Visual Speech Recognition | 2023 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| The self-advantage in visual speech processing enhances audiovisual speech recognition in noise | 2015 |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| AV@CAR: A Spanish Multichannel Multimodal Corpus for In-Vehicle Automatic Audio-Visual Speech Recognition | 2004 |  |
| Intermodal Timing Cues for Audio-Visual Speech Recognition | 2004 |  |
| Intermodal Timing Cues for Audio-Visual Speech Recognition | 2004 |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Extending LIP-RTVE: Towards A Large-Scale Audio-Visual Dataset for Continuous Spanish in the Wild | 2024 |  |
| Extending LIP-RTVE: Towards A Large-Scale Audio-Visual Dataset for Continuous Spanish in the Wild | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired | 2026 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| Can Real-Time Lipreading Improve Speech Recognition? A Systematic Exploration Using Human-Robot Interaction Data | 2025 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition | 2013 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition | 2013 |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models | 2014 |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models | 2014 |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| Audio visual speech recognition and segmental master slave HMM | 1997 |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| Tackling Missing Modalities in Audio-Visual Representation Learning Using Masked Autoencoders | 2024 |  |
| 3D lip-tracking for audio-visual speech recognition in real applications | 2004 |  |
| Development and testing of new combined visual speech parameterization | 2007 |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition | 2001 |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| isca-gabbay18_interspeech | 2018 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR | 2016 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition | 2001 |  |
| Real-time Outer Lip Contour Tracking for HCI Applications | 2005 |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system | 2000 |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition | 2001 |  |
| DCT-based video features for audio-visual speech recognition | 2002 |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition | 2010 |  |
| isca-huang05e_interspeech | 2005 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| isca-huang09b_interspeech | 2009 |  |
| Language-Guided Contrastive Audio-Visual Masked Autoencoder with Automatically Generated Audio | 2025 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition | 2022 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition | 2022 |  |
| Cross database training of audio-visual hidden Markov models for phone recognition | 2015 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment | 2014 |  |
| isca-kolossa09_avsp | 2009 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Inventory-Based Audio-Visual Speech Enhancement | 2012 |  |
| Effects of Natural Variability in Cross-Modal Temporal Correlations on Audiovisual Speech Recognition Benefit | 2019 |  |
| An Efﬁcient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition | 2023 |  |
| An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition | 2023 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition | 2025 |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition | 2025 |  |
| Exploiting Visual Features using Bayesian Gated Neural Networks for Disordered Speech Recognition | 2019 |  |
| isca-liu19j_interspeech | 2019 |  |
| Exploiting Cross-Domain Visual Feature Generation for Disordered Speech Recognition | 2020 |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion | 2020 |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion | 2020 |  |
| Visual Voice Mail to Text on the iPhone/iPad | 2011 |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition | 2001 |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition | 2002 |  |
| Problems associated with current area-based visual speech feature extraction techniques | 2005 |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR | 2007 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| Investigating the Lombard Effect Inﬂuence on End-to-End Audio-Visual Speech Recognition | 2019 |  |
| isca-ma19b_interspeech | 2019 |  |
| Does elderly speech recognition in noise benefit from spectral and visual cues? | 2014 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech | 2025 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech | 2025 |  |
| Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants | 2026 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition | 1996 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach | 2016 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach | 2016 |  |
| Cross-lingual Data Selection Using Clip-level Acoustic Similarity for Enhancing Low-resource Audiovisual | 2025 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights | 2000 |  |
| PRAV: A Phonetically Rich Audio Visual Corpus | 2017 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Lip segmentation using adaptive color space training | 2008 |  |
| Stream confidence estimation for audio-visual speech recognition | 2000 |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans | 2001 |  |
| Audio-Visual Speech Recognition in Challenging Environments | 2003 |  |
| End-to-end audio-visual speech recognition for overlapping speech | 2021 |  |
| End-to-end audio-visual speech recognition for overlapping speech | 2021 |  |
| End-to-end multi-talker audio-visual ASR using an active speaker attention module | 2022 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| isca-sterpu20_interspeech | 2020 |  |
| Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription | 2018 |  |
| isca-su18b_interspeech | 2018 |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge | 2026 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss | 2016 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss | 2016 |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection | 2010 |  |
| A French-Spanish Multimodal Speech Communication Corpus Incorporating Acoustic Data, Facial, Hands and Arms Gestures Information | 2018 |  |
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Medium vocabulary continuous audio-visual speech recognition | 2002 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| isca-wu07d_interspeech | 2007 |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party | 2021 |  |
| Speech Pattern Discovery using Audio-Visual Fusion and Canonical Correlation Analysis | 2012 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model | 2023 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model | 2023 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Speech Recognition on TV Series with Video-Guided Post-ASR Correction | 2026 |  |
| AFL-Net: Integrating Audio, Facial, and Lip Modalities with a Two-step Cross-attention for Robust Speaker Recognition | 2024 |  |
| Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition | 2010 |  |
| isca-zhou21_interspeech | 2021 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses | 2025 |  |

## brain-to-text-benchmark-language-model

- Table: [`brain-to-text-benchmark-language-model.csv`](brain-to-text-benchmark-language-model.csv) (119 slot-filled, 14 pattern match, usual design in 4, 2 read in full)
- Inclusion rule: Sentence decoders from intracortical recordings scored on the Brain-to-Text '24 or '25 hidden-label holdouts, or the benchmark baseline scored there, first public before 2025-05 (prior to the target's ±6-month window); reviews, competition descriptions, non-invasive, synthesis-only and analysis papers are excluded; versions of one study count once. Boundary: cross-subject and cross-species foundation models for motor decoding (NDT, POYO, cited in Sec. 2 of the target) and the concurrent POSSM decode no sentences on this benchmark, so the topic compares designs on the same task and test set. Design compared: the use-time language model (n-gram, LLM rescoring of n-gram hypotheses, LLM merging of a seed ensemble, or none).
- Used in: [A cross-species neural foundation model for end-to-end speech decoding](../../reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |

## brain-to-text-benchmark-use-time-language-model

- Table: [`brain-to-text-benchmark-use-time-language-model.csv`](brain-to-text-benchmark-use-time-language-model.csv) (119 slot-filled, 19 pattern match, usual design in 15, 3 read in full)
- Inclusion rule: Text decoders (sentence output) from intracortical attempted-speech recordings of the Brain-to-Text benchmark participants: the '24 T12 data (Willett 2023) and the '25 T15 data (Card 2024), any decoder design, online or offline. Excluded: voice synthesis and cursor control from the same recordings, reviews, and studies matched only by full text that do not use the benchmark recordings. Versions of one study count once. Timing by first-public month against the target (2026-11): prior before 2026-05, [concurrent] 2026-05 to 2027-05. Design compared: language information applied at use time outside the neural decoder: an n-gram or WFST graph with a lexicon, external LLM rescoring or LLM merging of several hypotheses, or none (the decoder's own language model only). Boundary: a study counts under every design its full text names (upper bound).
- Used in: [LightBeam: An accurate and memory-efficient CTC decoder for speech neuroprostheses](../../reviews/lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses/), [MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding](../../reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding |  |  |
| A cross-species neural foundation model for end-to-end speech decoding |  |  |
| BrainWhisperer: Leveraging Large-Scale ASR Models for Neural Speech Decoding |  |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses |  |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis |  |  |
| iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding | 2026 |  |
| iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text |  |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| Jev Matches 7B Language Models for Speech-Neuroprosthesis Rescoring | 2026 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| Diffusion Latent Representations for Neural Decoding | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Long-term independent use of an intracortical brain–computer interface for speech and cursor control | 2026 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces | 2023 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces | 2023 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| On Creating A Brain-To-Text Decoder | 2025 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting decoders |  |  |
| Teaching Wav2Vec2 the language of the brain | 2025 |  |

## brain-to-text-n-best-rescoring-model

- Table: [`brain-to-text-n-best-rescoring-model.csv`](brain-to-text-n-best-rescoring-model.csv) (119 slot-filled, 19 pattern match, usual design in 5, 7 read in full)
- Inclusion rule: Text decoders (sentence output) from the intracortical attempted-speech recordings of the Brain-to-Text benchmark participants, T12 (Willett 2023, '24 data) and T15 (Card 2024, '25 data), any decoder design, online or offline. Excluded: voice synthesis, cursor control, handwriting decoders of other participants, EEG and fMRI decoders, reviews. Versions of one study count once (merged by title). Timing by first-public month against the target (2026-09): prior before 2026-03, concurrent 2026-03 to 2027-03. Design compared: the model applied after the n-gram first pass and how it reads the candidates (per-candidate likelihood by a local open model; one call over the whole list by a hosted or local model; LLM as end-to-end decoder; none). A study counts under every design its text names.
- Used in: [Jev matches 7B language models for speech-neuroprosthesis rescoring](../../reviews/jev-matches-7b-language-models-for-speech-neuroprosthesis-rescoring/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding |  |  |
| A cross-species neural foundation model for end-to-end speech decoding |  |  |
| BrainWhisperer: Leveraging Large-Scale ASR Models for Neural Speech Decoding |  |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses |  |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis |  |  |
| iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding | 2026 |  |
| iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text |  |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| Jev Matches 7B Language Models for Speech-Neuroprosthesis Rescoring | 2026 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| Diffusion Latent Representations for Neural Decoding | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Long-term independent use of an intracortical brain–computer interface for speech and cursor control | 2026 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| An accurate and rapidly calibrating speech neuroprosthesis | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Teaching Wav2Vec2 the Language of the Brain | 2025 |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting BCIs | 2026 |  |
| Cross-subject decoding of human neural data for speech brain-computer interfaces | 2026 |  |
| Cross-subject decoding of human neural data for speech brain-computer interfaces | 2026 |  |
| Decoding the decoder: contextual sequence-to-sequence modeling | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Jev Matches 7B Language Models for Speech-Neuroprosthesis Rescoring | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis | 2026 |  |
| doi-10.1038-s41591-026-04414-6 |  |  |
| Probabilistic Co-Control in Brain-Computer Interfaces: Uncertainty as a Control Signal in Brain-to-Text Decoding | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |

## discourse-context-input-lip-reading

- Table: [`discourse-context-input-lip-reading.csv`](discourse-context-input-lip-reading.csv) (119 slot-filled, 740 pattern match, usual design in 178, 4 read in full)
- Inclusion rule: Visual or audio-visual speech recognition studies with a WER, CER or accuracy result (739 unique, target excluded), dated against 2025-05 and classified by the use-time text they give the decoder beyond the current clip: a transcript of preceding or surrounding discourse, a topic, keyword or description prompt, or a language model over the current utterance only. Boundary: a keyword hit counts as a design only after its passage is read; context used only to build training data, acoustic-only ASR biasing cited in related work, and perception studies do not count; versions count once.
- Used in: [Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing](../../reviews/leveraging-large-language-models-in-visual-speech-recognition-model-scaling-context-aware-decoding-a/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition | 2026 |  |
| Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network | 2024 |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
| MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization | 2025 |  |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing | 2024 |  |
| Robust Audio-Visual Speech Recognition in Noisy Clinical Environments | 2025 |  |
| Lip Localization and Viseme Classification for Visual Speech Recognition (ALiFE) |  |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Visual Passwords Using Automatic Lip Reading (IJSBAR 2014) |  |  |
| Definition of Visual Speech Element and Research on a Method of Extracting Feature Vector for Korean Lip-Reading |  |  |
| Video-Based Action Recognition Using Rate-Invariant Analysis of Covariance Trajectories |  |  |
| Manifold-Kernels Comparison in MKPLS for Visual Speech Recognition |  |  |
| Lipreading with Long Short-Term Memory (ICASSP 2016) |  |  |
| A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms |  |  |
| LipNet: End-to-End Sentence-level Lipreading (2016) |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild | 2017 |  |
| arxiv-1611.06986 |  |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) |  |  |
| End-To-End Visual Speech Recognition With LSTMs (ICASSP 2017) |  |  |
| Combining Residual Networks with LSTMs for Lipreading (Interspeech 2017) |  |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database (FG 2017) |  |  |
| Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading (ICCV 2011 study) |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training (Wand & Schmidhuber) |  |  |
| End-to-End Multi-View Lipreading (Petridis & Pantic BMVC 2017) |  |  |
| Some observations on computer lip-reading: moving from the dream to the reality (Bear SPIE) |  |  |
| Understanding the visual speech signal |  |  |
| Combining Multiple Views for Visual Speech Recognition |  |  |
| Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language |  |  |
| Visual-Only Recognition of Normal, Whispered and Silent Speech |  |  |
| End-to-End Audiovisual Speech Recognition | 2018 |  |
| Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion |  |  |
| LCANet: End-to-End Lipreading with Cascaded Attention-CTC |  |  |
| arxiv-1804.11127 |  |  |
| Comparing phonemes and visemes with DNN-based lipreading |  |  |
| Phoneme-to-viseme mappings: the good, the bad, and the ugly | 2018 |  |
| Can DNNs Learn to Lipread Full Sentences? |  |  |
| Towards Lipreading Sentences with Active Appearance Models |  |  |
| Lip Reading Using Convolutional Auto Encoders as Feature Extractor |  |  |
| Deep Lip Reading: a comparison of models and an online application |  |  |
| Large-Scale Visual Speech Recognition |  |  |
| arxiv-1807.07860 |  |  |
| Deep Audio-Visual Speech Recognition |  |  |
| Real-Time Lightweight Chaotic Encryption for 5G IoT Enabled Lip-Reading Driven Secure Hearing-Aid |  |  |
| Perfect match: Improved cross-modal embeddings for audio-visual synchronisation |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
| 3D Feature Pyramid Attention Module for Robust Visual Speech Recognition |  |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild | 2018 |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
| On the Importance of Video Action Recognition for Visual Lipreading | 2019 |  |
| MobiVSR: A Visual Speech Recognition Solution for Mobile Devices |  |  |
| Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition |  |  |
| LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models |  |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  |  |
| A Study of Joint Effect on Denoising Techniques and Visual Cues to Improve Speech Intelligibility in Cochlear Implant Simulation |  |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition |  |  |
| Towards Pose-invariant Lip-Reading |  |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers |  |  |
| ASR is all you need: cross-modal distillation for lip reading |  |  |
| Continuous Speech Recognition using EEG and Video |  |  |
| arxiv-1912.08639 |  |  |
| Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset | 2020 |  |
| Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition |  |  |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  |  |
| Deformation Flow Based Two-Stream Network for Lip Reading |  |  |
| Mutual Information Maximization for Effective Lip Reading |  |  |
| How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech |  |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition |  |  |
| SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading |  |  |
| Towards Practical Lipreading with Distilled and Efficient Models | 2021 |  |
| Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition |  |  |
| FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire |  |  |
| DualLip: A System for Joint Lip Reading and Generation |  |  |
| Lip-reading with Densely Connected Temporal Convolutional Networks |  |  |
| Learn an Effective Lip Reading Model without Pains |  |  |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  |  |
| AuthNet: A Deep Learning based Authentication Mechanism using Temporal Facial Feature Movements |  |  |
| AV Taris: Online Audio-Visual Speech Recognition |  |  |
| Disentangling Homophemes in Lip Reading using Perplexity Analysis |  |  |
| Lips Dont Lie: A Generalisable and Robust Approach to Face Forgery Detection |  |  |
| Lip-reading with Hierarchical Pyramidal Convolution and Self-Attention |  |  |
| End-to-End Audio-Visual Speech Recognition with Conformers | 2021 |  |
| Lip reading using external viseme decoding |  |  |
| Contrastive Learning of Global-Local Video Representations |  |  |
| Fusing information streams in end-to-end audio-visual speech recognition |  |  |
| Towards a practical lip-to-speech conversion system using deep neural networks and mobile application frontend | 2021 |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision |  |  |
| Interactive decoding of words from visual speech recognition models |  |  |
| SimulLR: Simultaneous Lip Reading Transducer with Attention-Guided Adaptive Memory |  |  |
| Large-vocabulary Audio-visual Speech Recognition in Noisy Environments |  |  |
| LRWR: Large-Scale Benchmark for Lip Reading in Russian language |  |  |
| Audio-Visual Speech Recognition is Worth 32x32x8 Voxels |  |  |
| Sub-word Level Lip Reading With Visual Attention |  |  |
| Advances and Challenges in Deep Lip Reading |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Robust Self-Supervised Audio-Visual Speech Recognition |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition |  |  |
| Recent Progress in the CUHK Dysarthric Speech Recognition System |  |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning |  |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading |  |  |
| Lip to Speech Synthesis with Visual Context Attentional GAN | 2022 |  |
| Deep Learning for Visual Speech Analysis: A Survey |  |  |
| Deep Learning for Visual Speech Analysis: A Survey | 2024 |  |
| Is Lip Region-of-Interest Sufficient for Lipreading? |  |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition |  |  |
| arxiv-2207.11094 |  |  |
| Speaker-adaptive Lip Reading with User-dependent Padding |  |  |
| Predict-and-Update Network: Audio-Visual Speech Recognition Inspired by Human Speech Perception |  |  |
| Relaxed Attention for Transformer Models |  |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization |  |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning |  |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning |  |  |
| Jointly Learning Visual and Auditory Speech Representations from Raw Data |  |  |
| An Audio-Visual Speech Separation Model Inspired by Cortico-Thalamo-Cortical Circuits | 2022 |  |
| ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement |  |  |
| OLKAVS: An Open Large-Scale Korean Audio-Visual Speech Dataset |  |  |
| A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset |  |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers |  |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition |  |  |
| Lip-to-Speech Synthesis in the Wild with Multi-task Learning | 2023 |  |
| Conformers are All You Need for Visual Speech Recognition |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Real-Time Audio-Visual End-to-End Speech Enhancement | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| arxiv-2303.14307 |  |  |
| SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision |  |  |
| arxiv-2303.17480 |  |  |
| PixelRNN: In-pixel Recurrent Neural Networks for End-to-end-optimized Perception with Neural Sensors |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning |  |  |
| Audio-Visual Speech Separation in Noisy Environments with a Lightweight Iterative Model | 2023 |  |
| Audio-Visual Speech Enhancement with Score-Based Generative Models |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information |  |  |
| LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading |  |  |
| OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment |  |  |
| Automated Speaker Independent Visual Speech Recognition: A Comprehensive Survey |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition |  |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition |  |  |
| arxiv-2306.10799 |  |  |
| SparseVSR: Lightweight and Noise Robust Visual Speech Recognition |  |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading |  |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping |  |  |
| AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model |  |  |
| IIANet: An Intra- and Inter-Modality Attention Network for Audio-Visual Speech Separation | 2024 |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition | 2023 |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild |  |  |
| Analysis of Visual Features for Continuous Lipreading in Spanish |  |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish |  |  |
| Do VSR Models Generalize Beyond LRS3? |  |  |
| arxiv-2312.06613 | 2023 |  |
| The GUA-Speech System Description for CNVSRC Challenge 2023 |  |  |
| Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition |  |  |
| LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data |  |  |
| On Robustness to Missing Video for Audiovisual Speech Recognition | 2022 |  |
| Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models |  |  |
| MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition |  |  |
| Multichannel AV-wav2vec2: A Framework for Learning Multichannel Multi-Modal Speech Representation |  |  |
| LCB-net: Long-Context Biasing for Audio-Visual Speech Recognition |  |  |
| The NPU-ASLP-LiAuto System Description for Visual Speech Recognition in CNVSRC 2023 |  |  |
| SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition |  |  |
| Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Lipreading |  |  |
| Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition |  |  |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing |  |  |
| Towards Accurate Lip-to-Speech Synthesis in-the-Wild | 2023 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization |  |  |
| JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition |  |  |
| Enhancing Lip Reading with Multi-Scale Video and Multi-Encoder |  |  |
| Learn2Talk: 3D Talking Face Learns from 2D Talking Face |  |  |
| arxiv-2404.19277 | 2024 |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge |  |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization |  |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization |  |  |
| arxiv-2407.01034 | 2024 |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data |  |  |
| The NPU-ASLP System Description for Visual Speech Recognition in CNVSRC 2024 |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language |  |  |
| RAL: Redundancy-Aware Lipreading Model Based on Differential Learning with Symmetric Views | 2024 |  |
| Enhancing CTC-Based Visual Speech Recognition |  |  |
| Neuromorphic Facial Analysis with Cross-Modal Supervision |  |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts | 2024 |  |
| Robust Audio-Visual Speech Enhancement: Correcting Misassignments in Complex Environments with Advanced Post-Processing |  |  |
| Quantitative Analysis of Audio-Visual Tasks: An Information-Theoretic Perspective |  |  |
| ALIGNVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition | 2024 |  |
| AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition |  |  |
| Spatio-temporal Transformers for Action Unit Classification with Event Cameras |  |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs | 2024 |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset | 2025 |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization | 2024 |  |
| Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition |  |  |
| GLaM-Sign: Greek Language Multimodal Lip Reading with Integrated Sign Language Accessibility |  |  |
| Integrating Persian Lip Reading in Surena-V Humanoid Robot for Human-Robot Interaction |  |  |
| Evaluation of End-to-End Continuous Spanish Lipreading in Different Data Conditions |  |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models |  |  |
| Lightweight Operations for Visual Speech Recognition |  |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation |  |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Lend a Hand: Semi Training-Free Cued Speech Recognition via MLLM-Driven Hand Modeling for Barrier-free Communication |  |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides |  |  |
| Development and evaluation of a deep learning algorithm for German word recognition from lip movements |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization |  |  |
| SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer |  |  |
| Transfer Learning from Visual Speech Recognition to Mouthing Recognition in German Sign Language |  |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition |  |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach |  |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2026 |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2025 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge |  |  |
| Cocktail-Party Audio-Visual Speech Recognition |  |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition |  |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Learning Speaker-Invariant Visual Features for Lipreading |  |  |
| TD3Net: A temporal densely connected multi-dilated convolutional network for lipreading |  |  |
| Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction |  |  |
| Real-Time Audio-Visual Speech Enhancement Using Pre-trained Visual Representations |  |  |
| InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition |  |  |
| Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource | 2025 |  |
| Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource | 2025 |  |
| AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| Designing Practical Models for Isolated Word Visual Speech Recognition |  |  |
| Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion |  |  |
| Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition | 2025 |  |
| SignBind-LLM: Multi-Stage Modality Fusion for Sign Language Translation |  |  |
| From Hype to Insight: Rethinking Large Language Model Integration in Visual Speech Recognition |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition |  |  |
| GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition |  |  |
| From Coarse to Fine: Recursive Audio-Visual Semantic Enhancement for Speech Separation |  |  |
| AISHELL6-Whisper: A Chinese Mandarin Audio-visual Whisper Speech Dataset with Speech Recognition Baselines |  |  |
| AISHELL6-whisper: A Chinese Mandarin Audio-visual WHISPER SPEECH Dataset with Speech Recognition Baselines | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition |  |  |
| arxiv-2510.10069 | 2026 |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses |  |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs |  |  |
| LRW-Persian: Lip-reading in the Wild Dataset for Persian Language |  |  |
| LRW-Persian: Lip-reading in the Wild Dataset for Persian Language | 2025 |  |
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Audio-Visual Speech Enhancement in Complex Scenarios with Separation and Dereverberation Joint Modeling | 2025 |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Do You See What I Say? Generalizable Deepfake Detection based on Visual Speech Recognition |  |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance | 2025 |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition |  |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance |  |  |
| MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading | 2026 |  |
| Purification Before Fusion: Toward Mask-Free Speech Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| OCR-Enhanced Multimodal ASR Can Read While Listening |  |  |
| MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading |  |  |
| Multi-Dimensional Attention Networks for Robust Lipreading | 2026 |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition | 2026 |  |
| LipSody: Lip-to-Speech Synthesis with Enhanced Prosody Consistency | 2026 |  |
| LipSody: Lip-to-Speech Synthesis with Enhanced Prosody Consistency | 2026 |  |
| Cross-Modal Bottleneck Fusion For Noise Robust Audio-Visual Speech Recognition |  |  |
| SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis | 2026 |  |
| Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Robust LLM-based AVSR with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
| HumanOmni-Speaker: Identifying Who said What and When |  |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment |  |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| arxiv-2604.09111 | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition |  |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Diffusion Large Language Models for Visual Speech Recognition | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning |  |  |
| Delayed Perceptual Commitment: Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Diffusion Large Language Models for Visual Speech Recognition | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition |  |  |
| Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading |  |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness |  |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness | 2026 |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading | 2026 |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition |  |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| LoopVSR: A Loop Engineering Framework for Automated Repair of Visual Speech Recognition Inference Pipelines | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| Whisper-Aware LLM: Self-Supervised Uncertainty Learning for Robust Whispered Speech Recognition | 2026 |  |
| LoopVSR: A Loop Engineering Framework for Automated Repair of Visual Speech Recognition Inference Pipelines | 2026 |  |
| Transcranial magnetic stimulation of visual-motion area V5/MT modulates sensory thalamus responses during visual speech recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition |  |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| Personalized Korean Lipreading as VSR: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| AVSRBench: A Multi-Condition AVSR Benchmark | 2026 |  |
| arxiv-2609.10394 |  |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| SG-Mamba: Sparse Graph-Guided Mamba for Audio-Visual Speech Enhancement | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human–Robot Interaction on Edge Hardware |  |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKA VS | 2026 |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition | 2026 |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition | 2026 |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation | 2025 |  |
| arxiv-2610.00825 |  |  |
| Align Then Reason: A Multimodal Lip-Sync Judge for Dubbing | 2026 |  |
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| A TensorFlow-Powered Visual Speech Recognition Model for Improving Educational Accessibility | 2024 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Is it easier to lipread one's own speech gestures than those of somebody else? It seems not! | 2001 |  |
| Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition | 2026 |  |
| Auditory cortex encodes lipreading information through spatially distributed activity | 2022 |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading | 2023 |  |
| Neuromorphic Lip-reading with signed spiking gated recurrent units | 2024 |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition | 2026 |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation | 2025 |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation | 2025 |  |
| A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments | 2025 |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition | 2023 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video | 2021 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech | 2025 |  |
| Lip-reading with Densely Connected Temporal Convolutional Networks | 2021 |  |
| Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis | 2020 |  |
| Sub-word Level Lip Reading With Visual Attention | 2022 |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading | 2021 |  |
| Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading | 2022 |  |
| Discriminative Multi-modality Speech Recognition | 2020 |  |
| Discriminative Multi-Modality Speech Recognition | 2020 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information | 2025 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| Multi-Grained Spatio-Temporal Features Perceived Network for Event-Based Lip-Reading | 2022 |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition | 2023 |  |
| DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding | 2023 |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision | 2023 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading | 2021 |  |
| Sub-word Level Lip Reading With Visual Attention | 2022 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| Visual Lip Reading Dataset in Turkish | 2023 |  |
| Lipreading a naturalistic narrative in a female population: Neural characteristics shared with listening and reading | 2023 |  |
| Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy | 2025 |  |
| Development and evaluation of a deep learning algorithm for German word recognition from lip movements | 2022 |  |
| An audio-visual corpus for multimodal automatic speech recognition | 2017 |  |
| Design, Manufacture, and Acceptance Evaluation of APO: A Lip-syncing Social Robot Developed for Lip-reading Training Programs | 2022 |  |
| Neural correlates of audiovisual speech processing in a second language | 2013 |  |
| Electrophysiological differences and similarities in audiovisual speech processing in CI users with unilateral and bilateral hearing loss | 2022 |  |
| Auditory cortex encodes lipreading information through spatially distributed activity | 2024 |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation | 2025 |  |
| Exploring the acceptability of a lip-reading app in acute and critical care | 2026 |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading | 2016 |  |
| A representation of abstract linguistic categories in the visual system underlies successful lipreading | 2023 |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| Two-stage visual speech recognition for intensive care patients | 2023 |  |
| Speech recognition using an english multimodal corpus with integrated image and depth information | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| E-commerce video & content understanding via vision: a comprehensive study on lip reading and visual speech recognition for enhanced shopping experience | 2026 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Speechreading Development in Deaf and Hearing Children: Introducing a New Test of Child Speechreading | 2012 |  |
| Speech outcomes in cochlear implant users depend on visual cross-modal cortical activity measured before or after implantation | 2025 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci | 2025 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci | 2026 |  |
| Audiovisual Speech Recognition in Adult Cochlear Implant Candidates: Relations with Cognitive-Linguistic Abilities | 2026 |  |
| Typical lipreading and audiovisual speech perception without motor simulation | 2020 |  |
| Visual contributions to the perception of speech in noise | 2025 |  |
| Skilled lipreaders read and listen to lips | 2017 |  |
| Hearing through lip-reading: the brain synthesizes features of absent speech | 2018 |  |
| The principle of inverse effectiveness in audiovisual speech perception | 2019 |  |
| Development of Novel Lip-Reading Recognition Algorithm | 2017 |  |
| Silent Speech Interfaces for Speech Restoration: A Review |  |  |
| Lip Reading Sentences Using Deep Learning With Only Visual Cues | 2020 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| Deep Learning-Based Automated Lip-Reading: A Survey | 2021 |  |
| OXSeg: Multidimensional Attention UNet-Based Lip Segmentation Using Semi-Supervised Lip Contours | 2025 |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition | 2019 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Lipreading with Long Short-Term Memory | 2016 |  |
| Visual-Only Recognition of Normal, Whispered and Silent Speech | 2018 |  |
| Towards Pose-Invariant Lip-Reading | 2020 |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners | 2025 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| An Investigation Into Features For Multi-View Lipreading | 2010 |  |
| Resolution Limits on Visual Speech Recognition | 2014 |  |
| Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture | 2018 |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition | 2009 |  |
| doi-10.1109-taslp-2017-2716178 | 2017 |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers | 2023 |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions | 2014 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| Deep Audio-Visual Speech Recognition | 2019 |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition | 2009 |  |
| The Role of Auditory and Visual Speech in Word Learning at 18 Months and in Adulthood | 2017 |  |
| Response Errors in Females' and Males' Sentence Lipreading Necessitate Structurally Different Models for Predicting Lipreading Accuracy | 2018 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading | 2019 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| Cross-modal effects in speech perception | 2019 |  |
| doi-10.1155-s1110865702206046 |  |  |
| Seeing speech: Neural mechanisms of cued speech perception in prelingually deaf and hearing users | 2025 |  |
| The Impact of Singing on Visual and Multisensory Speech Perception in Children on the Autism Spectrum | 2022 |  |
| Importance of Visual Support Through Lipreading in the Identification of Words in Spanish Language | 2025 |  |
| Lip reading without awareness | 2014 |  |
| EEG Cortical Sources of Theta, Beta and Gamma Frequencies Orchestrate Audio–Visual Interactions | 2024 |  |
| The Effect of Sound Localization on Auditory-Only and Audiovisual Speech Recognition in a Simulated Multitalker Environment | 2023 |  |
| Assessing Visual Contributions to the Perception of Speech in Noise | 2026 |  |
| Lip-Reading Aids Word Recognition Most in Moderate Noise: A Bayesian Explanation Using High-Dimensional Feature Space | 2009 |  |
| Effective Cerebral Connectivity during Silent Speech Reading Revealed by Functional Magnetic Resonance Imaging | 2013 |  |
| Speech-specific audiovisual integration modulates induced theta-band oscillations | 2019 |  |
| Using network science to examine audio-visual speech perception with a multi-layer graph | 2024 |  |
| Audio-visual speech-in-noise tests for evaluating speech reception thresholds: A scoping review | 2026 |  |
| doi-10.14288-1.0094936 | 1980 |  |
| Text Extraction and Translation Through Lip Reading using Deep Learning | 2024 |  |
| Eye Movements in Silent Visual Speech Track Unheard Acoustic Signals and Relate to Hearing Experience | 2025 |  |
| MEG Activity in Visual and Auditory Cortices Represents Acoustic Speech-Related Information during Silent Lip Reading |  |  |
| Inhibitory TMS over Visual Area V5/MT Disrupts Visual Speech Recognition | 2023 |  |
| Phonological Representations of Auditory and Visual Speech in the Occipito-temporal Cortex and Beyond | 2025 |  |
| Lipreading in speech-language-hearing forensic analysis: perspectives and challenges | 2025 |  |
| Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese | 2019 |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers | 2020 |  |
| AuthNet: A Deep Learning Based Authentication Mechanism Using Temporal Facial Feature Movements (Student Abstract) | 2021 |  |
| Effectiveness of remote lipreading training in adults (Skuteczność zdalnego treningu odczytywania mowy z ust u dorosłych) | 2025 |  |
| Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits | 2024 |  |
| Accuracy increase for automatic visual Russian speech recognition: optimization of viseme classes | 2018 |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |
| Visual Speech Recognition using VGG16 Convolutional Neural Network | 2021 |  |
| Lip reading of Sentence with combined model of long short-term memory network and temporal convolutional network | 2023 |  |
| Lip2Text: Sentence-Level Lipreading on English Speakers Using the Deep Learning Approach | 2024 |  |
| Lip Reading with Deep Learning: A Comprehensive Analysis of Model Architectures | 2025 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Analysis of Visual Features for Continuous Lipreading in Spanish | 2021 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| The Role and Significance of Lip-Reading | 2023 |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks | 2025 |  |
| Automatic lipreading using convolutional neural networks and orthogonal moments | 2025 |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition | 2024 |  |
| Assessing Visual Speech Communication Abilities: Cross-situational Consistency in Lipreadability | 2024 |  |
| AUTOMATIC RECOGNITION OF GESTURE IDENTITY AND ONSET OF CUED-SPEECH | 2024 |  |
| Vocabulary depth, vocabulary breadth, and speechreading as predictors of reading comprehension and inference accuracy in deaf adolescents | 2026 |  |
| Influence of speech-in-noise perception, gender, and age on lipreading ability for monosyllabic words | 2025 |  |
| Lip Reading Using Convolutional Neural Networks | 2025 |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation | 2025 |  |
| Visual Cortical Entrainment to Motion and Categorical Speech Features during Silent Lipreading | 2016 |  |
| The Effect of Visual Articulatory Information on the Neural Correlates of Non-native Speech Sound Discrimination | 2020 |  |
| Visual speech discrimination and identification of natural and synthetic consonant stimuli | 2015 |  |
| The Neural Basis of Speech Perception through Lipreading and Manual Cues: Evidence from Deaf Native Users of Cued Speech | 2017 |  |
| Adaptions in eye-movement behavior during face-to-face communication in noise | 2025 |  |
| Isolated single sound lip-reading using a frame-based camera and event-based camera | 2022 |  |
| Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network | 2023 |  |
| Dual-Stream Former: A Dual-Branch Transformer Architecture for Visual Speech Recognition | 2025 |  |
| doi-10.3390-app13116521 | 2023 |  |
| Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory | 2019 |  |
| Modality-Specific Perceptual Learning of Vocoded Auditory versus Lipread Speech: Different Effects of Prior Information | 2023 |  |
| The Effect of Cued-Speech (CS) Perception on Auditory Processing in Typically Hearing (TH) Individuals Who Are Either Naïve or Experienced CS Producers | 2023 |  |
| Research on a Lip Reading Algorithm Based on Efficient-GhostNet | 2023 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT | 2023 |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions | 2021 |  |
| A Review of Recent Advances on Deep Learning Methods for Audio-Visual Speech Recognition | 2023 |  |
| An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading | 2021 |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition | 2021 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Architecture | 2022 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| Speech and non-speech measures of audiovisual integration are not correlated | 2023 |  |
| The Dual-Task Costs of Audiovisual Benefit: Effects of Noise and Native Speaker Status | 2025 |  |
| The self-advantage in visual speech processing enhances audiovisual speech recognition in noise | 2015 |  |
| The role of iconic gestures and mouth movements in face-to-face communication | 2021 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2025 |  |
| Lip Reading to Distinguish Phrases Using Squeezenet | 2025 |  |
| DeepLip: A Comprehensive Review on Deep Learning Based Lip Reading for Visual Speech Recognition | 2025 |  |
| Phoneme-to-Viseme Mapping for Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| doi-10.54105-ijdm.a1632.04010524 |  |  |
| Towards Augmentative Speech Communication | 2011 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars | 2022 |  |
| Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture | 2025 |  |
| The Modulatory Effects of Visual Speech on Auditory Speech Perception | 2022 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Korean Lip-Reading: Data Construction and Sentence-Level Lip-Reading | 2024 |  |
| Perceptual dominance during lipreading | 1982 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| Speaker-adaptive Lip Reading with User-dependent Padding | 2022 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling | 2025 |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling | 2025 |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition | 2024 |  |
| Continuous lipreading based on acoustic temporal alignments | 2024 |  |
| End-to-end Neuromorphic Lip Reading | 2023 |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish | 2022 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition | 2017 |  |
| Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines | 2015 |  |
| VALLR: Visual ASR Language Model for Lip Reading | 2025 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information | 2025 |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information | 2025 |  |
| Lip reading using deep learning in Turkish language | 2024 |  |
| A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms | 2026 |  |
| A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms | 2026 |  |
| AI for Silent Speech Recognition ( Lip Reading AI ) | 2025 |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired | 2026 |  |
| DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CTC Loss | 2026 |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading | 2016 |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| Missingness-resilient Video-enhanced Multimodal Disfluency Detection | 2024 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| Tackling Missing Modalities in Audio-Visual Representation Learning Using Masked Autoencoders | 2024 |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Automatic Visual Speech Recognition | 2011 |  |
| Another Point of View on Visual Speech Recognition | 2023 |  |
| ioa-23430-lipread-f0 | 1979 |  |
| LIP DECODER: Converting Lip Movements to Text Using NLP and Deep Learning | 2025 |  |
| LIP READING MODEL - CONVERT SILENT VIDEO TO TEXT | 2025 |  |
| LIP READING MODEL – CONVERT SILENT VIDEO TO TEXT | 2025 |  |
| AI-BASED LIP READING RECOGNITION MODEL USING DEEP LEARNING | 2025 |  |
| Silent2Sound: Visual-to-Sound Audio Speech Reconstruction Using Lip-Reading AI | 2026 |  |
| Can Real-Time Lipreading Improve Speech Recognition? A Systematic Exploration Using Human-Robot Interaction Data | 2025 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition |  |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| Deep Lip Reading: A Comparison of Models and an Online Application | 2018 |  |
| Deep Lip Reading: a comparison of models and an online application |  |  |
| My Lips Are Concealed: Audio-Visual Speech Enhancement Through Obstructions | 2019 |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization | 2024 |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Comparing cortical activity during the perception of two forms of biological motion for language communication | 2001 |  |
| Can you "read tongue movements"? | 2008 |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| Audiovisual speech perception in Williams syndrome | 2001 |  |
| Visual Speech for Obstructive Sleep Apnea Detection | 2021 |  |
| Design and Recording of Czech Sign Language Corpus for Automatic Sign Language Recognition | 2007 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| isca-chaloupka04-interspeech |  |  |
| Developmental factor in auditory-visual speech perception---The McGurk effect in Mandarin-Chinese and English speakers | 2007 |  |
| Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries |  |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| Development and Testing of New Combined Visual Speech Parameterization | 2007 |  |
| Visual lipreading of voicing for French stop consonants |  |  |
| Reconstructing intelligible audio speech from visual speech features | 2015 |  |
| isca-cox08_avsp |  |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Lip-reading based on a fully automatic statistical model |  |  |
| Off the top of the head: audio-visual speech perception from the nose up | 2004 |  |
| The effect of visual speech timing and form cues on the processing of speech and nonspeech | 2013 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition | 2007 |  |
| See me, hear me: integrating automatic speech recognition and lip-reading |  |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| Strategies and results for evaluation of the naturalness of the LIPPS facial animation system | 2009 |  |
| Creating and controlling video-realistic talking heads | 2001 |  |
| SparseVSR: Lightweight and Noise Robust Visual Speech Recognition | 2023 |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization | 2024 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| An audio-visual speech recognition framework based on articulatory features | 2007 |  |
| Towards robust lipreading |  |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition | 2025 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech | 2026 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Real-time Outer Lip Contour Tracking for HCI Applications | 2005 |  |
| Limitations of lip-reading advantage by desynchronizing visual and auditory information in speech |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition | 2010 |  |
| isca-hilder09_avsp |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| isca-howell13_avsp |  |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| isca-huang09b_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition   from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| Evaluating Audiovisual Source Separation in the Context of Video Conferencing | 2019 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Visual front-end wars: Viola-Jones vs Fourier Lucas-Kanade | 2013 |  |
| Speaker Adaptation for Lip-reading Using Visual Identity Vectors |  |  |
| isca-karpov10 |  |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning |  |  |
| Auditory-Visual Lexical Tone Perception in Thai Elderly Listeners with and without Hearing Impairment | 2016 |  |
| Speaker discriminability for visual speech modes | 2009 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Parallels in infants' attention to speech articulation and to physical changes in speech-unrelated objects | 2011 |  |
| isca-kolossa09_avsp |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Exploring ROI size in deep learning based lipreading | 2017 |  |
| MobiLipNet: Resource-Efficient Deep Learning Based Lipreading |  |  |
| Resource-adaptive Deep Learning for Visual Speech Recognition |  |  |
| Innovations in Czech Audio-Visual Speech Synthesis for Precise Articulation | 2007 |  |
| Evaluation of synthesized sign and visual speech by deaf | 2008 |  |
| isca-lan09_avsp |  |  |
| An Efficient Lipreading Method Using the Symmetry of Lip |  |  |
| An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition |  |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition |  |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach | 2018 |  |
| isca-liu19j_interspeech |  |  |
| Exploiting Cross-Domain Visual Feature Generation for Disordered Speech Recognition | 2020 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge | 2025 |  |
| Problems associated with current area-based visual speech feature extraction techniques | 2005 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| Patch-based analysis of visual speech from multiple views | 2008 |  |
| isca-lucey08_interspeech |  |  |
| Continuous pose-invariant lipreading | 2008 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| isca-ma19b_interspeech |  |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision | 2021 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2023 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video | 2025 |  |
| Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants | 2026 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| Speech recognition using motion based lipreading | 2004 |  |
| isca-matthews98_avsp |  |  |
| Automatic Viseme Clustering for Audiovisual Speech Synthesis | 2011 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach |  |  |
| Vocoder-Based Speech Synthesis from Silent Videos |  |  |
| isca-movellan99_avsp |  |  |
| HMM-based Automatic Visual Speech Segmentation Using Facial Data | 2010 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environment? | 2011 |  |
| isca-newman10_avsp |  |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition |  |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Arabic Pharyngeals in Visual Speech | 2007 |  |
| Aspects of Visual Speech in Arabic | 2007 |  |
| Arabic Pharyngeals in Visual Speech | 2007 |  |
| Lip segmentation using adaptive color space training | 2008 |  |
| Modelling an Italian talking head | 2001 |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| Another Point of View on Visual Speech Recognition |  |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading | 2019 |  |
| LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading |  |  |
| Inter speaker variability of labial coarticulation with the view of developing a formal coarticulation model for French | 2005 |  |
| End-to-end audio-visual speech recognition for overlapping speech |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| isca-saitoh10_avsp |  |  |
| Development of communication support system using lip reading | 2011 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding | 2023 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| Mutual information based visual feature selection for lipreading | 2004 |  |
| Is it easier to lipread one’s own speech gestures than those of somebody else? it seems not! | 2001 |  |
| Is it easier to lipread one’s own speech gestures than those of somebody else? It seems not! | 2001 |  |
| Audio-visual scene analysis: evidence for a “very-early” integration process in audio-visual speech perception | 2002 |  |
| A few factors which affect the degree of incorporating lip-read information into speech perception |  |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video | 2022 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| isca-shillingford19_interspeech |  |  |
| MobiVSR: Efficient and Light-weight Neural Network for Visual Speech Recognition on Mobile Devices |  |  |
| Lipreadability of a Synthetic Talking Face in Normal Hearing and Hearing-Impaired Listeners | 2003 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| isca-stafylakis17_interspeech |  |  |
| Combining Residual Networks with LSTMs for Lipreading | 2017 |  |
| Neural correlates of multisensory integration of ecologically valid audiovisual events | 2007 |  |
| Towards Lipreading Sentences with Active Appearance Models | 2017 |  |
| isca-sterpu20_interspeech |  |  |
| isca-su18b_interspeech |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge | 2026 |  |
| Direct, Modular and Hybrid Audio to Visual Speech Conversion methods - a Comparative Study | 2009 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss |  |  |
| CENSREC-1-AV: an audio-visual corpus for noisy bimodal speech recognition | 2010 |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection | 2010 |  |
| isca-tamura17_avsp |  |  |
| Effects of intermodal timing difference and speed difference on intelligibility of auditory-visual speech in younger and older adults | 2007 |  |
| Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech |  |  |
| A French-Spanish Multimodal Speech Communication Corpus Incorporating Acoustic Data, Facial, Hands and Arms Gestures Information | 2018 |  |
| Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques |  |  |
| Improving computer lipreading via DNN sequence discriminative training techniques | 2017 |  |
| Improving computer lipreading via DNN sequence discriminative training techniques | 2017 |  |
| Building Large-Vocabulary Speaker-Independent Lipreading Systems |  |  |
| Building Large-vocabulary Speaker-independent Lipreading Systems | 2018 |  |
| The McGurk effect at various auditory signal-to-noise ratios in American and Finnish listeners | 2010 |  |
| Weight Optimization for Bimodal Unit-Selection Talking Head Synthesis | 2011 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Lipread Aftereffects in Auditory Speech Perception: Measuring Aftereffects After a Twenty-Four Hours Delay | 2007 |  |
| Lipread aftereffects in auditory speech perception: measuring aftereffects after a twenty-four hours delay | 2007 |  |
| An agent-based framework for auditory-visual speech investigation | 2005 |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| isca-wand17_interspeech |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| Using Aerial and Geometric Features in Automatic Lip-reading |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio- Visual Speech Recognition | 2007 |  |
| isca-wu07d_interspeech |  |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party |  |  |
| Consonant confusion structure based on machine classification of visual features in continuous speech | 2005 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model |  |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Speech Recognition on TV Series with Video-Guided Post-ASR Correction | 2026 |  |
| Audio-Visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Analysis of technologies and resources for multimodal information kiosk for deaf users | 2008 |  |
| isca-zhou21_interspeech |  |  |
| Multimodal Speech Recognition with Ultrasonic Sensors |  |  |
| Improved Automatic Lip-Reading Based on the Evaluation of Intensity Level of Speaker’s Emotion | 2023 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning | 2022 |  |
| LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild | 2022 |  |
| Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars | 2022 |  |
| Long-term training, transfer, and retention in learning to lipread | 1993 |  |
| Comparing Speaker Adaptation Methods for Visual Speech Recognition for Continuous Spanish | 2023 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks | 2026 |  |
| Lip Reading to Distinguish Phrases Using Squeezenet | 2025 |  |
| Effectiveness of remote lipreading training in adults | 2025 |  |
| Lip Reading Using Convolutional Neural Networks | 2025 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| Multi-Level Audio-Visual Interactions in Speech and Language Perception | 2011 |  |
| Automatic Lipreading in the Dutch Language | 2003 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Relationship of Speechreading Performance and Facial Hair | 1975 |  |
| Towards a Greater Understanding of the Neurophysiology of Natural Audiovisual Speech Processing: a System Identification Approach to EEG | 2016 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Interactions of Area V5/MT and the Lateral Geniculate Nucleus in the Context of Visual Speech Recognition | 2025 |  |
| Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models | 1999 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| Assessing Visual Speech Communication Abilities: Cross-situational Consistency in Lipreadability | 2024 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| Real-Time Lip Reading and Speech Synthesis Using CTC-CNN-BiLSTM Networks with Flask Deployment | 2024 |  |
| Influence of speech-in-noise perception, gender, and age on lipreading ability for monosyllabic words | 2025 |  |
| Cross-modal functional connectivity supports speech understanding in cochlear implant users | 2023 |  |
| Improvements in naturalistic speech-in-noise comprehension in middle-aged and older adults after 3 weeks of computer-based speechreading training | 2023 |  |
| Speech Perception Training in Children; the Retention of Benefits and Booster Training | 2024 |  |
| Using network science to examine audio-visual speech perception with a multi-layer graph | 2024 |  |
| The impact of face masks on face-to-face neural tracking of speech: Auditory and visual obstacles | 2024 |  |
| The Contribution of Motion-Sensitive Brain Areas to Visual Speech Recognition | 2024 |  |
| Auditory cortex encodes lipreading information through spatially distributed activity | 2024 |  |
| Dynamical predictive coding with reservoir computing performs noise-robust multi-sensory speech recognition | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| Relationships Between Hearing Status, Cognitive Abilities, and Reliance on Visual and Contextual Cues | 2024 |  |
| Speech outcomes in cochlear implant users depend on visual cross-modal cortical activity measured before or after implantation | 2025 |  |
| Neural mechanisms of lipreading in the Polish-speaking population: effects of linguistic complexity and sex differences | 2025 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| Understanding Discourse in Face-to-Face Settings: The Impact of Multimodal Cues and Listening Conditions | 2024 |  |
| A Deep Neural Network Model of Audiovisual Speech Recognition Reports the McGurk Effect | 2025 |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling | 2025 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| Lipreading in speech-language-hearing forensic analysis: perspectives and challenges | 2025 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| An automated pipeline for efficiently generating standardized, child-friendly audiovisual language stimuli | 2026 |  |
| Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy | 2026 |  |
| Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy | 2026 |  |
| Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy | 2026 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2026 |  |
| The right eye for fixations: Eye asymmetries modulate gaze patterns towards speakers. | 2026 |  |
| Assessing Visual Contributions to the Perception of Speech in Noise | 2026 |  |
| Gaze dynamics of cued speech perception | 2026 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci | 2026 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci. | 2026 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci | 2026 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci | 2026 |  |
| My Voice Library: Protocol for Developing Audio and Visual Datasets to Enable Personalized Real-Time Communication for People With Dysarthria | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| blenderFaceUV: Toward Marker-Based Precision and Flexibility in Facial Tracking With "Invisible" Markers | 2026 |  |
| Differential cross-modal functional plasticity in deaf individuals: A meta-analysis of neuroimaging studies | 2026 |  |
| An fMRI study of audiovisual speech perception reveals multisensory interactions in auditory cortex | 2013 |  |
| Speech through ears and eyes: interfacing the senses with the supramodal brain | 2013 |  |
| Effective cerebral connectivity during silent speech reading revealed by functional magnetic resonance imaging | 2013 |  |
| Effective Cerebral Connectivity during Silent Speech Reading Revealed by Functional Magnetic Resonance Imaging | 2013 |  |
| Enhanced audiovisual integration with aging in speech perception: a heightened McGurk effect in older adults | 2014 |  |
| Visual speech discrimination and identification of natural and synthetic consonant stimuli | 2015 |  |
| Lip movements entrain the observers’ low-frequency brain oscillations to facilitate speech intelligibility | 2016 |  |
| Activation and Functional Connectivity of the Left Inferior Temporal Gyrus during Visual Speech Priming in Healthy Listeners and Listeners with Schizophrenia | 2017 |  |
| Auditory cross-modal reorganization in cochlear implant users indicates audio-visual integration | 2017 |  |
| A visual cortical network for deriving phonological information from intelligible lip movements | 2018 |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions | 2021 |  |
| An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading | 2021 |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition | 2022 |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks | 2022 |  |
| Collaborative Research on Mouth Shape and Lyrics in Singing Practice Based on Image Processing | 2022 |  |
| Relations Between the McGurk Effect, Social and Communication Skill, and Autistic Features in Children with and without Autism | 2022 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Recognition | 2022 |  |
| End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention | 2022 |  |
| Learning the Relative Dynamic Features for Word-Level Lipreading | 2022 |  |
| Differential Auditory and Visual Phase-Locking Are Observed during Audio-Visual Benefit and Silent Lip-Reading for Speech Perception | 2022 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Lip reading role in the hearing aid fitting process | 2007 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Predicting Early Literacy: Auditory and Visual Speech Decoding in Deaf and Hard-of-Hearing Children | 2022 |  |
| Lipreading: A Review of Its Continuing Importance for Speech Recognition With an Acquired Hearing Loss and Possibilities for Effective Training | 2021 |  |
| Evidence of visual crossmodal reorganization positively relates to speech outcomes in cochlear implant users | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Cortical tracking of formant modulations derived from silently presented lip movements and its decline with age | 2022 |  |
| Two-stage visual speech recognition for intensive care patients | 2022 |  |
| Two-stage visual speech recognition for intensive care patients | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enha | 2023 |  |
| Inhibitory TMS over Visual Area V5/MT Disrupts Visual Speech Recognition | 2023 |  |
| Auditory cortex encodes lipreading information through spatially distributed activity | 2024 |  |
| Some normative data on lip-reading skills | 2011 |  |
| Cross-modal Informational Masking of Lipreading by Babble | 2018 |  |
| Early evoked brain activity underlies auditory and audiovisual speech recognition deficits in schizophrenia | 2021 |  |
| The Natural Statistics of Audiovisual Speech | 2009 |  |
| Experience with a Talker Can Transfer Across Modalities to Facilitate Lipreading | 2014 |  |
| Cross-modal Informational Masking of Lipreading by Babble | 2016 |  |
| Visual Enhancement of Relevant Speech in a Cocktail Party | 2021 |  |
| Audiovisual Speech Recognition With a Cochlear Implant and Increased Perceptual and Cognitive Demands | 2020 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| E-commerce Video & Content Understanding via Vision: A Comprehensive Study on Lip Reading and Visual Speech Recognition for Enhanced Shopping Experience | 2026 |  |
| Cross-modal selective attention: on the difficulty of ignoring sounds at the locus of visual attention | 2000 |  |
| Analysis of Lip Reading of Assamese Digits using Deep Learning | 2025 |  |
| The Role and Significance of Lip-Reading | 2023 |  |
| Lip Reading in the Wild | 2016 |  |
| Enhanced Speech Recognition via A TensorFlow-Powered Lip Reading Model for Educational Applications | 2024 |  |
| Visual Speech Recognition with CNN and LSTM using Turkish daily words/expressions | 2024 |  |
| Neural Network Based on Convolutional, Recurrent Layers and Attention Mechanism for Visual Speech Recognition | 2026 |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information | 2025 |  |
| Speech Recognition and Transcription for Hearing Impairments | 2023 |  |
| LipSyncLite: An Efficient Lip-movement-based Visual Speech Recognition | 2026 |  |
| LipSyncLite - An Efficient Lip-movement-based Visual Speech Recognition | 2026 |  |
| Development and Evaluation of a 2D Convolutional Neural Network with Temporal Shift Module for Tagalog Visual Speech Recognition | 2026 |  |

## emg-recognition-grammar-and-language-model

- Table: [`emg-recognition-grammar-and-language-model.csv`](emg-recognition-grammar-and-language-model.csv) (119 slot-filled, 64 pattern match, usual design in 21, 2 read in full)
- Inclusion rule: Surface-EMG decoders scored with WER or CER (the 64-study population of the M12 unseen-sentence table), classified by the use-time linguistic constraint their full text names: hand-written or rule grammar, n-gram language model, neural or large language model, or no language model. Boundary: a study counts under every design its text names, related-work mentions included (upper bound); versions once; acoustic-only ASR excluded.
- Used in: [Development of sEMG sensors and algorithms for silent speech recognition](../../reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition/), [Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model](../../reviews/sentence-level-silent-speech-recognition-using-a-wearable-emg-eeg-sensor-system-with-ai-driven-sensor-fusion-and-language-model/), [Session-Independent EMG-Based Speech Recognition](../../reviews/session-independent-emg-based-speech-recognition/), [Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy](../../reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy/), [Towards a Practical Silent Speech Recognition System](../../reviews/towards-a-practical-silent-speech-recognition-system/), [Towards Continuous Speech Recognition Using Surface Electromyography](../../reviews/towards-continuous-speech-recognition-using-surface-electromyography/), [Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation](../../reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation/)

## fmri-language-decoder-use-time-language-model

- Table: [`fmri-language-decoder-use-time-language-model.csv`](fmri-language-decoder-use-time-language-model.csv) (119 slot-filled, 47 pattern match, usual design in 11, 4 read in full)
- Inclusion rule: fMRI decoders of language stimuli (heard, read or imagined words, sentences or stories) whose output is multi-word language: generated word sequences, language-model candidates selected by a brain model, or retrieval of sentences or captions, first public before 2026-01 (prior); 2026-01 to 2027-01 is [concurrent] (target first public 2026-07). Boundary: decoders of image- or video-evoked activity into captions are excluded (non-linguistic stimuli); EEG, MEG and intracranial decoders are excluded; encoding-only and neuroscience studies, commentaries, reviews, theses and datasets are excluded; versions and further reports of one study are merged; works the target cites are screened by the same rule.
- Used in: [The Capacity of Thought: Benchmarking Llama 3.2 in Semantic fMRI Neural Language Decoding and Improving the Huth Encoding-Model Baseline](../../reviews/the-capacity-of-thought-benchmarking-llama-3-2-in-semantic-fmri-neural-language-decoding-and-improvi/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Language Reconstruction with Brain Predictive Coding from fMRI Data | 2026 |  |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| BrainLLM: Generative Language Decoding from Brain Recordings | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| Modality-Agnostic fMRI Decoding of Vision and Language | 2024 |  |
| MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities |  |  |
| Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM | 2024 |  |
| How Many Bytes Can You Take Out Of Brain-To-Text Decoding? |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Optimizing fMRI Data Acquisition for Decoding Natural Speech with Limited Participants | 2025 |  |
| Semantic reconstruction of continuous language from non-invasive brain recordings | 2023 |  |
| Semantic language decoding across participants and stimulus modalities | 2025 |  |
| Decoding concept representations in aphasia after stroke | 2025 |  |
| Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses | 2014 |  |

## intracortical-communication-language-assistance

- Table: [`intracortical-communication-language-assistance.csv`](intracortical-communication-language-assistance.csv) (119 slot-filled, 33 pattern match, usual design in 6, 2 read in full)
- Inclusion rule: Same 33-study intracortical text-entry population as the M06 topic; the design compared is use-time language assistance: a language model, or word prediction / word completion / autocomplete. Boundary: full-text pattern counts with the reference list removed (upper bound; a paper that names a language model only to exclude it or in related work counts); the target is included because it names word completion and prediction while excluding them.
- Used in: [High performance communication by people with paralysis using an intracortical brain-computer interface](../../reviews/high-performance-communication-by-people-with-paralysis-using-an-intracortical-brain-computer-interf/)

## intracranial-decoder-use-time-language-model

- Table: [`intracranial-decoder-use-time-language-model.csv`](intracranial-decoder-use-time-language-model.csv) (119 slot-filled, 618 pattern match, usual design in 18, 5 read in full)
- Inclusion rule: Same population as M06 intracranial-continuous-speech-sequence-decoder (human intracranial decoders of speech content, any task); design of interest: language information applied at use time: none, a word-level n-gram with a dictionary, a phoneme-level n-gram, or LLM rescoring. Boundary: a study counts under every design its full text names (upper bound); closed-set classifiers count as no LM unless the text names one; usual approach judged on the 20 decoders first public before 2016-02.
- Used in: [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../../reviews/acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/), [Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity](../../reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human/)

## iterative-masked-lm-text-search-against-decoded-features

- Table: [`iterative-masked-lm-text-search-against-decoded-features.csv`](iterative-masked-lm-text-search-against-decoded-features.csv) (119 slot-filled, 688 pattern match, usual design in 18, 5 read in full)
- Inclusion rule: Brain-signal decoders whose output is multi-word language (sentence, phrase or word sequence; closed-set sentence identity counts), any recording modality and any task, first public before 2023-10; versions and further reports of one study merged; reviews, encoding-only studies, isolated-unit decoders and acoustic reconstruction excluded. Population: the 32 prior studies of the published brain-signal language-decoder population plus the three prior visual-caption decoders cited by the target (35). One design label per study for the text-production step. Boundary: a language model used only to compute training targets does not count as the search; candidates scored against embeddings decoded from the brain count as decoded-feature scoring even when proposals come from an autoregressive LM. prior = first public before 2023-10; [concurrent] 2023-10 to 2024-10 (target first public 2024-04, bioRxiv v1); [later] after 2024-10.
- Used in: [Mind captioning: Evolving descriptive text of mental content from human brain activity](../../reviews/mind-captioning-evolving-descriptive-text-of-mental-content-from-human-brain-activity/)

## large-vocabulary-lm-for-neural-speech

- Table: [`large-vocabulary-lm-for-neural-speech.csv`](large-vocabulary-lm-for-neural-speech.csv) (119 slot-filled, 1162 pattern match, usual design in 152, 4 read in full)
- Inclusion rule: Neural speech decoders that constrain output with a vocabulary of at least 1,000 words via an n-gram or neural language model at use time. Boundary: 50-word or command sets are counted as small vocabulary; LLM rescoring counts.
- Used in: [A cross-species neural foundation model for end-to-end speech decoding](../../reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/), [A high-performance neuroprosthesis for speech decoding and avatar control](../../reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/), [A high-performance speech neuroprosthesis](../../reviews/a-high-performance-speech-neuroprosthesis/), [Brain-to-text: decoding spoken phrases from phone representations in the brain](../../reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain/), [High-performance brain-to-text communication via handwriting](../../reviews/high-performance-brain-to-text-communication-via-handwriting/), [iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding](../../reviews/iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding/), [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../../reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/)

## lip-reader-text-guidance-for-video-to-speech

- Table: [`lip-reader-text-guidance-for-video-to-speech.csv`](lip-reader-text-guidance-for-video-to-speech.csv) (119 slot-filled, 165 pattern match, usual design in 150, 7 read in full)
- Inclusion rule: The 165-study video-to-speech population (pattern of components/M06/video-to-speech-one-to-many-decoder), classified from the full text (reference list removed) by whether text predicted from the video by a lip reader is used at inference to condition or guide speech synthesis, whether a classifier or ASR guides a diffusion sampler, and whether a lip-reader-to-TTS cascade is named. Boundary: a study counts under every design its text names (upper bound, related-work mentions included); text used only as a training loss or as an evaluation reference does not count as use-time text; versions once.
- Used in: [Beyond Intelligibility: Minute-Long Lip-to-Speech](../../reviews/beyond-intelligibility-minute-long-lip-to-speech/), [LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading](../../reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading/), [Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning](../../reviews/watch-your-speech-text-aware-video-to-speech-synthesis-with-textual-conditioning/)

## listened-speech-brain-text-generation-route

- Table: [`listened-speech-brain-text-generation-route.csv`](listened-speech-brain-text-generation-route.csv) (119 slot-filled, 232 pattern match, usual design in 7, 9 read in full)
- Inclusion rule: Decoders that generate a word, character or phone sequence (open output, not a choice among a fixed set of sentences or segments) from brain recordings of any kind (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG, intracortical) while participants listen to spoken language. Boundary: reading, typing, attempted, overt and imagined speech, visual or video stimuli, acoustic reconstruction, closed-set sentence or segment identification, encoding-only and mapping studies, datasets without a decoder, reviews and surveys are excluded; versions and further reports of one study are merged. Design compared: the route by which text is produced: neural features into a text generator or recognizer; language-model candidates scored against the recording; a speech-model latent then a recognizer; a generator steered toward a regressed text embedding; or a predicted sentence embedding inverted to text (frozen or fine-tuned inverter). Target first public 2025-05 (arXiv v1, 31 May 2025): prior = first public before 2024-11, [concurrent] 2024-11 to 2025-11, [later] after 2025-11. Non-invasive candidates carry their labels from the topic table noninvasive-listened-sentence-text-decoding-target, re-windowed; intracranial candidates were screened under the same rule.
- Used in: [Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG](../../reviews/neuro2semantic-a-transfer-learning-framework-for-semantic-reconstruction-of-continuous-language-from/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| On Neural Phone Recognition of Mixed-Source ECoG Signals | 2019 |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| BrainLLM: Generative Language Decoding from Brain Recordings | 2023 |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities |  |  |
| Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM | 2024 |  |
| How Many Bytes Can You Take Out Of Brain-To-Text Decoding? |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| BrainECHO: Semantic Brain Signal Decoding through Vector-Quantized Spectrogram Reconstruction for Whisper-Enhanced Text Generation |  |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Semantic reconstruction of continuous language from non-invasive brain recordings | 2023 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |

## llm-transcript-correction

- Table: [`llm-transcript-correction.csv`](llm-transcript-correction.csv) (119 slot-filled, 382 pattern match, usual design in 78, 4 read in full)
- Inclusion rule: Text-producing speech decoders from non-acoustic or neural signals (surface EMG, EEG, MEG, ECoG, intracortical, ultrasound, articulography, lip video, fMRI) whose ledger mentions a use-time language model, lexicon, beam search or rescoring. The design compared is the use-time language prior: an n-gram or lexicon-constrained beam search, neural language-model rescoring, or a large language model that rescores or rewrites the decoded transcript. Boundary: language models used only to build training targets or stimuli do not count; acoustic-only ASR is excluded; versions of one study count once.
- Used in: [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../../reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/), [EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG](../../reviews/eeg-to-voice-decoding-of-spoken-and-imagined-speech-using-non-invasive-eeg/), [From Silent Signals to Natural Language: A Dual-Stage Transformer-LLM Approach](../../reviews/from-silent-signals-to-natural-language-a-dual-stage-transformer-llm-approach/), [VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance](../../reviews/vallr-pin-uncertainty-factorized-visual-speech-recognition-for-mandarin-with-pinyin-guidance/)

## lrw-word-boundary-input

- Table: [`lrw-word-boundary-input.csv`](lrw-word-boundary-input.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: English LRW (500-word) word-recognition decoders, visual-only or audio-visual, merged by real title, plus every decoder the target cites; each is classified by how target-word boundaries enter the recognizer at test: a binary in/out indicator concatenated to the features, removal of out-of-boundary frames, or no boundary input. Boundary: other-language LRW variants, keyword spotting, synthesis, enhancement, separation, forgery detection and surveys are excluded; corpus boundaries used only to cut clips do not count.
- Used in: [Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs](../../reviews/pushing-the-boundaries-of-audiovisual-word-recognition-using-residual-networks-and-lstms/)

## multilingual-output-language-selection

- Table: [`multilingual-output-language-selection.csv`](multilingual-output-language-selection.csv) (119 slot-filled, 0 pattern match, usual design in 16, 4 read in full)
- Inclusion rule: Setting (one definition for both topics): decoders, recognizers or synthesizers of speech content, and classifiers of the language spoken, from non-acoustic or audio-visual input in the wiki whose own experiments decode two or more languages or transfer a decoder across languages; speech production only (attempted, mimed, silent, overt or read-aloud speech, lip video); decoders of listened speech are excluded as perception studies. Listened-speech decoders are excluded because the target claims articulatory representations in attempted speech; counted with them, the neural cross-language priors add Correia 2015 (in the ledger) and Correia 2014 (target ref. 68), with no verdict change. Acoustic-only systems are outside the ledger; acoustic language recognition already scores parallel language-dependent decoders with language models (PPRLM; Gauvain 2004, isca-gauvain04_interspeech). Boundary: acoustic-only input, perception or neuroscience studies without a decoder, reviews, datasets without a multilingual decoder, and mentions (term at most twice outside title and abstract) are excluded; versions counted once; target versions excluded; prior means first public before 2023-11-20, [concurrent] 2023-11-20 to 2024-11-20 (target first public 2024-05-20). Design compared: how the output language is set at use time: given by the test set or a language-specific model, a joint model over shared units with no explicit choice, explicit language identification from the signal, output language fixed by a translation task, or competition between language-specific decoders scored by language models. A study counts under every design it uses.
- Used in: [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../../reviews/a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/), [Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations](../../reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r/)

| Paper | Year | Evidence |
| --- | --- | --- |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing | 2024 |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech |  |  |
| Perception Point: Identifying Critical Learning Periods in Speech for Bilingual Networks |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning |  |  |
| Exploiting Cross-domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech Recognition |  |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition | 2023 |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition |  |  |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| A V2A V: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation | 2024 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography | 2021 |  |
| Early language dissociation in the bilingual mind: Sensor-level MEG evidence | 2023 |  |
| A Silent Password Recognition Framework Based on Lip Analysis | 2020 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Now you’re speaking my language: Visual language identiﬁcation | 2020 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| Exploiting Cross-Domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech | 2023 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Speech Recognition Models are Strong Lip-readers | 2024 |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Hush-Hush Speak: Speech Reconstruction Using Silent Videos | 2019 |  |
| Hush-Hush Speak: Speech Reconstruction Using Silent Videos |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning | 2022 |  |
| Comparing Speaker Adaptation Methods for Visual Speech Recognition for Continuous Spanish | 2023 |  |
| LRWR: Large-Scale Benchmark for Lip Reading in Russian language |  |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |

## neural-sentence-decoding-use-time-constraint

- Table: [`neural-sentence-decoding-use-time-constraint.csv`](neural-sentence-decoding-use-time-constraint.csv) (119 slot-filled, 929 pattern match, usual design in 2, 4 read in full)
- Inclusion rule: Brain-signal studies (ECoG, sEEG, intracortical, scalp EEG, MEG, fNIRS) whose ledger text names a sentence, phrase or utterance and decoding, classification or recognition. Included: a decoder whose output is a multi-word utterance (closed-set sentence or phrase identity, or a word or phone sequence decoded from continuous utterances), whether the speech was heard, read or produced. Excluded: isolated-unit decoders (phonemes, vowels, syllables, single words), acoustic reconstruction, attention or partner decoding, studies without a decoder, reviews, non-brain signals. Versions and further reports of one experiment merged. prior = first public before 2017-07; [concurrent] 2017-07 to 2018-07 (target accepted manuscript online 2018-01); later after 2018-07.
- Used in: [Real-time classification of auditory sentences using evoked cortical activity in humans](../../reviews/real-time-classification-of-auditory-sentences-using-evoked-cortical-activity/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.3389-fnins.2015.00217 |  |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |

## neural-spelling-sentence-language-correction

- Table: [`neural-spelling-sentence-language-correction.csv`](neural-spelling-sentence-language-correction.csv) (119 slot-filled, 159 pattern match, usual design in 6, 6 read in full)
- Inclusion rule: Neural decoders (intracortical, ECoG, sEEG, scalp EEG, MEG) that decode a sequence of letters, characters or syllables and turn it into sentences with a language model, first public before 2024-07 (target first public 2025-01: prior before 2024-07, [concurrent] 2024-07 to 2025-07, [later] after 2025-07). Boundary: selection interfaces with word completion only (cursor typing, switch scanning), word- or phoneme-level speech decoders, non-neural signals, reviews and data sets are excluded; versions and reports of one experiment count once. Design compared: how the language model meets the decoder (per-step probabilities into beam search, fusion or rescoring, versus a generative model fine-tuned on synthetic decoder errors that rewrites a discrete letter string).
- Used in: [Neural Spelling: A Spell-Based BCI System for Language Neural Decoding](../../reviews/neural-spelling-a-spell-based-bci-system-for-language-neural-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication |  |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| Acoustic inspired brain-to-sentence decoder for logosyllabic language | 2024 |  |
| Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome | 2014 |  |

## neural-word-decoder-vocabulary-selection

- Table: [`neural-word-decoder-vocabulary-selection.csv`](neural-word-decoder-vocabulary-selection.csv) (119 slot-filled, 127 pattern match, usual design in 21, 5 read in full)
- Inclusion rule: Decoders of words or sentences from brain recordings (EEG, MEG, ECoG, stereo-EEG, intracortical, fMRI, fNIRS) whose own experiment restricts output to a fixed word set at use time (classification, retrieval or lexicon-constrained decoding), labelled by how that set was built. Boundary: open-vocabulary text or acoustic output, phoneme or character output, word sets named only for earlier work, handwriting and typing decoders, listener-test vocabularies, reviews and theses without own decoding are excluded; versions count once; candidates are main-text keyword matches for N-word vocabularies, closed vocabularies and most-frequent-word sets, plus the decoders the target cites.
- Used in: [A Common Measure of Communication for Speech Brain-Computer Interfaces](../../reviews/a-common-measure-of-communication-for-speech-brain-computer-interfaces/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Brain2Word: Decoding Brain Activity for Language Generation | 2020 |  |
| EEG-Based Speech Decoding: A Novel Approach Using Multi-Kernel Ensemble Diffusion Models | 2024 |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics | 2025 |  |
| Magnetoencephalography (MEG) Based Non-Invasive Chinese Speech Decoding | 2025 |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| Elementary, My Dear Watson: Non-Invasive Neural Keyword Spotting in the LibriBrain Dataset |  |  |
| Decoding non-invasive brain activity with novel deep-learning approaches |  |  |
| A cross-species neural foundation model for end-to-end speech decoding |  |  |
| MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training |  |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Neural Decoding of Spontaneous Overt and Intended Speech | 2025 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| An accurate and rapidly calibrating speech neuroprosthesis | 2024 |  |
| Real-time classification of auditory sentences using evoked cortical activity in humans | 2018 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria and locked-in syndrome | 2025 |  |
| Towards decoding inner speech from EEG and MEG | 2025 |  |
| From pronounced to imagined: improving speech decoding with multi-condition EEG data | 2025 |  |
| Researching The Viability of Speech Imagery as a BCI Paradigm | 2026 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Machine translation of cortical activity to text with an encoder-decoder framework | 2020 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Reducing power requirements for high-accuracy decoding in iBCIs | 2024 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| How low can you go: evaluating electrode reduction methods for EEG-based speech imagery BCIs | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor | 2025 |  |
| Transfer learning via distributed brain recordings enables reliable speech decoding | 2025 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |

## non-lip-visual-context-speech-recognition

- Table: [`non-lip-visual-context-speech-recognition.csv`](non-lip-visual-context-speech-recognition.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Speech recognisers with text output that feed visual information other than the speaker's mouth or face into transcription: whole-frame or scene features, objects, slides, on-screen text (OCR) or a visual description, dated against 2026-03. Boundary: lip- or face-only AVSR and VSR, text-only context (previous sentences, topic words given as text), gaze or other non-camera cues, retrieval, captioning, dubbing and speech enhancement without transcription are excluded; datasets count only with a reported recogniser that uses the visual context; versions merged by real title; works the target cites that the collection lacks are counted as studies without source text and not classified.
- Used in: [Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning](../../reviews/seeing-the-context-rich-visual-context-aware-speech-recognition-via-multimodal-reasoning/)

| Paper | Year | Evidence |
| --- | --- | --- |
| M3AV: A Multimodal, Multigenre, and Multipurpose Audio-Visual Academic Lecture Dataset | 2024 |  |
| arxiv-2206.07684 |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
| LCB-net: Long-Context Biasing for Audio-Visual Speech Recognition |  |  |
| SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition |  |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts | 2024 |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization | 2024 |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides |  |  |
| OCR-Enhanced Multimodal ASR Can Read While Listening |  |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning |  |  |
| AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR | 2023 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach | 2016 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach |  |  |

## noninvasive-language-decoding-lm-prior

- Table: [`noninvasive-language-decoding-lm-prior.csv`](noninvasive-language-decoding-lm-prior.csv) (119 slot-filled, 335 pattern match, usual design in 112, 4 read in full)
- Inclusion rule: Language, text or semantic decoding studies whose ledger names a non-invasive recording (fMRI/BOLD, fNIRS, MEG or scalp EEG): decoding words, sentences, stories or meaning from perceived, read, imagined or produced language. Boundary: encoding-only or activation-mapping studies and reviews are matched by the ledger pattern but are not deciding priors; versions of one study count once. The design compared is the use-time language prior: pretrained neural language model (GPT, BART, Llama), n-gram model, beam search; a model used only to produce training features also matches the pattern (upper bound).
- Used in: [Confidence-Ordering Reversal under Contextual Priors in Neural Decoding](../../reviews/confidence-ordering-reversal-under-contextual-priors-in-neural-decoding/), [Semantic reconstruction of continuous language from non-invasive brain recordings](../../reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings/)

## noninvasive-perceived-speech-test-time-sentence-context

- Table: [`noninvasive-perceived-speech-test-time-sentence-context.csv`](noninvasive-perceived-speech-test-time-sentence-context.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Same population as the M12 topic noninvasive-perceived-word-evaluation (decoders of words, speech segments or sentences from scalp EEG or MEG during perception of language). Design compared: what a decoder uses at test beyond the current window: nothing (each window, word or trial on its own), the whole sentence or passage recording as one input (sentence boundaries taken from the stimulus), or per-word outputs combined across a sentence (trained context model or beam search with a language model). Boundary: language-model priors used only in training and averaging over repeated presentations of the same item do not count as sentence context. prior = first public before 2025-11; [concurrent] 2025-11 to 2026-11 (target first public 2026-05, arXiv:2605.24524v1, 23 May 2026); [later] after 2026-11; year-only 2026 dates are date unresolved
- Used in: [What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval](../../reviews/what-are-we-actually-decoding-source-attribution-for-non-invasive-brain-to-language-retrieval/)

| Paper | Year | Evidence |
| --- | --- | --- |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2006.01261-eegsep |  |  |
| arxiv-2009.02816 |  |  |
| arxiv-2105.14787 |  |  |
| arxiv-2112.02690 |  |  |
| arxiv-2208.12266-natmi |  |  |
| arxiv-2309.07701 |  |  |
| arxiv-2309.16457 |  |  |
| arxiv-2312.10987 |  |  |
| arxiv-2403.01748 |  |  |
| arxiv-2405.02165 |  |  |
| arxiv-2406.01512 |  |  |
| arxiv-2407.07595 |  |  |
| arxiv-2410.20916 |  |  |
| arxiv-2412.06695 |  |  |
| arxiv-2501.04359 |  |  |
| arxiv-2501.06326 |  |  |
| arxiv-2502.17465 |  |  |
| arxiv-2505.13446 |  |  |
| arxiv-2506.00854 |  |  |
| arxiv-2510.08059 |  |  |
| arxiv-2511.04691 |  |  |
| doi-10.1101-2023.06.22.546174-megcov |  |  |
| doi-10.7554-eLife.56972 |  |  |
| isca-monesi21_interspeech |  |  |
| isca-soman23_interspeech |  |  |
| osf-6ng2k |  |  |
| pmc-10913025-eegsem |  |  |
| pmc-12658044-word-meg |  |  |
| pmc-12770527-eegnoise |  |  |
| pmc-23179-invariance |  |  |
| pmc-25146-brainwave |  |  |
| pmc-4319403-bilingual |  |  |
| pmc-6865374-worddecode |  |  |
| cited-megformer |  |  |
| DeWave: Discrete encoding of EEG waves for EEG-to-text translation |  |  |
| UniCoRN: Unified cognitive signal reconstruction bridging cognitive signals and human language |  |  |
| Aligning semantic in brain and language: a curriculum contrastive method for EEG-to-text generation |  |  |
| BELT: bootstrapped EEG-to-language training by natural language supervision |  |  |
| Towards linguistic neural representation learning and sentence retrieval from electroencephalogram recordings |  |  |
| BrainECHO: semantic brain signal decoding through vector-quantized spectrogram reconstruction for Whisper-enhanced text generation |  |  |

## noninvasive-sentence-decoder-language-prior

- Table: [`noninvasive-sentence-decoder-language-prior.csv`](noninvasive-sentence-decoder-language-prior.csv) (119 slot-filled, 111 pattern match, usual design in 13, 4 read in full)
- Inclusion rule: Sentence or word-sequence text decoders from scalp EEG or MEG, first public before 2026-02, any task (perception, reading, speaking, imagined speech, typing). Boundary: closed-set word or character classifiers, speech or waveform synthesis scored only through an ASR, intracranial recordings, reviews, datasets without a decoder and non-neural signals are excluded; versions of one study count once; works dated within 2026 without a month are date unresolved and not counted as prior. Design compared: the use-time language prior, i.e. a pretrained neural language model generating text conditioned on brain-derived features, an n-gram or external language model in beam search or correction, LLM rescoring of word candidates, or none.
- Used in: [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../../reviews/accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Improving EEG based Continuous Speech Recognition | 2019 |  |
| Continuous Speech Recognition using EEG and Video |  |  |
| EEG based Continuous Speech Recognition using Transformers | 2020 |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| Improving EEG based continuous speech recognition using GAN | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems | 2020 |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Brain-to-Text Decoding: A Non-invasive Approach via Typing |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| DELTA: Language Diffusion-based EEG-to-Text Architecture | 2025 |  |
| Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding | 2026 |  |
| Towards Sentence Level Imagined Speech Generation from EEG signals |  |  |
| Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model | 2025 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |

## noninvasive-text-decoding-language-model

- Table: [`noninvasive-text-decoding-language-model.csv`](noninvasive-text-decoding-language-model.csv) (119 slot-filled, 1458 pattern match, usual design in 169, 1 read in full)
- Inclusion rule: Language or text decoding studies whose ledger names scalp EEG or MEG. The design compared is the use-time language prior: n-gram or character language model with beam search, neural or large language model rescoring or generation, or none. Boundary: a language model used only to build stimuli or embeddings for training targets does not count; closed candidate-set ranking counts as none.
- Used in: [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../../reviews/brain-to-text-decoding-a-non-invasive-approach-via-typing/), [Continuous Silent Speech Recognition using EEG](../../reviews/continuous-silent-speech-recognition-using-eeg/)

## open-vocabulary-silent-speech-use-time-language-model

- Table: [`open-vocabulary-silent-speech-use-time-language-model.csv`](open-vocabulary-silent-speech-use-time-language-model.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Text recognizers of silently articulated speech, or of speech sensed without a microphone at the articulators (surface EMG, ultrasound or MRI of the vocal tract, depth, throat strain, acoustic or radio sensing), scored by word error rate on sentence-level material. Boundary: recognizers of voiced or whispered audio or audio-visual input, lip reading of voiced video, speech-synthesis decoders without text output, brain-signal decoders, closed command sets, neuroscience studies and reviews are excluded; versions once. The design compared is the use-time language prior (none named; n-gram, grammar or lexicon; a large or neural language model that rescores or rewrites the output). prior = first public before 2026-04; [concurrent] 2026-04 to 2027-04 (target first public 2026-10-11, arXiv:2610.15671v1); [later] after 2027-04; a year without a month in 2026 is date unresolved.
- Used in: [Synthesizing Ultrasonic Echo Profiles from Text for Open-Vocabulary Silent Speech Recognition](../../reviews/synthesizing-ultrasonic-echo-profiles-from-text-for-open-vocabulary-silent-speech-recognition/)

## reference-speaker-conditioning-at-inference

- Table: [`reference-speaker-conditioning-at-inference.csv`](reference-speaker-conditioning-at-inference.csv) (119 slot-filled, 165 pattern match, usual design in 21, 3 read in full)
- Inclusion rule: Video-to-speech studies (the 165-study population of the M06 video-to-speech-synthesis table), classified by the speaker information supplied at use time: a speaker embedding from reference audio, a speaker embedding derived from the face or lip video, or none. Boundary: embeddings used only in training or only to score speaker similarity are not use-time conditioning; a study counts under every design its full text names (upper bound); versions count once.
- Used in: [Lip-to-Speech Synthesis in the Wild with Multi-task Learning](../../reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning/), [NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing](../../reviews/naturall2s-end-to-end-high-quality-multispeaker-lip-to-speech-synthesis-with-differential-digita/), [RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling](../../reviews/resound-speech-reconstruction-from-silent-videos-via-acoustic-semantic-decomposed-modeling/), [SVTS: Scalable Video-to-Speech Synthesis](../../reviews/svts-scalable-video-to-speech-synthesis/), [VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion](../../reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion/), [Zero-Shot Personalized Lip-to-Speech Synthesis with Face Image Based Voice Control](../../reviews/zero-shot-personalized-lip-to-speech-synthesis-with-face-image-based-voice-control/)

## second-pass-refinement-lip-reading

- Table: [`second-pass-refinement-lip-reading.csv`](second-pass-refinement-lip-reading.csv) (119 slot-filled, 740 pattern match, usual design in 392, 1 read in full)
- Inclusion rule: The same 739 visual or audio-visual speech recognition studies dated against 2025-05, classified by the use-time second pass over a first hypothesis: N-best, lattice or attention rescoring, LLM error correction, or the recognizer re-decoding with its own previous transcript as input. Boundary: a hit counts as a design only after its passage is read; autoregressive conditioning on previous tokens, iterative clustering in self-supervised pre-training and two-pass training schedules do not count; versions count once.
- Used in: [Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing](../../reviews/leveraging-large-language-models-in-visual-speech-recognition-model-scaling-context-aware-decoding-a/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition | 2026 |  |
| Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network | 2024 |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
| MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization | 2025 |  |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing | 2024 |  |
| Robust Audio-Visual Speech Recognition in Noisy Clinical Environments | 2025 |  |
| Lip Localization and Viseme Classification for Visual Speech Recognition (ALiFE) |  |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Visual Passwords Using Automatic Lip Reading (IJSBAR 2014) |  |  |
| Definition of Visual Speech Element and Research on a Method of Extracting Feature Vector for Korean Lip-Reading |  |  |
| Video-Based Action Recognition Using Rate-Invariant Analysis of Covariance Trajectories |  |  |
| Manifold-Kernels Comparison in MKPLS for Visual Speech Recognition |  |  |
| Lipreading with Long Short-Term Memory (ICASSP 2016) |  |  |
| A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms |  |  |
| LipNet: End-to-End Sentence-level Lipreading (2016) |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild | 2017 |  |
| arxiv-1611.06986 |  |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) |  |  |
| End-To-End Visual Speech Recognition With LSTMs (ICASSP 2017) |  |  |
| Combining Residual Networks with LSTMs for Lipreading (Interspeech 2017) |  |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database (FG 2017) |  |  |
| Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading (ICCV 2011 study) |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training (Wand & Schmidhuber) |  |  |
| End-to-End Multi-View Lipreading (Petridis & Pantic BMVC 2017) |  |  |
| Some observations on computer lip-reading: moving from the dream to the reality (Bear SPIE) |  |  |
| Understanding the visual speech signal |  |  |
| Combining Multiple Views for Visual Speech Recognition |  |  |
| Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language |  |  |
| Visual-Only Recognition of Normal, Whispered and Silent Speech |  |  |
| End-to-End Audiovisual Speech Recognition | 2018 |  |
| Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion |  |  |
| LCANet: End-to-End Lipreading with Cascaded Attention-CTC |  |  |
| arxiv-1804.11127 |  |  |
| Comparing phonemes and visemes with DNN-based lipreading |  |  |
| Phoneme-to-viseme mappings: the good, the bad, and the ugly | 2018 |  |
| Can DNNs Learn to Lipread Full Sentences? |  |  |
| Towards Lipreading Sentences with Active Appearance Models |  |  |
| Lip Reading Using Convolutional Auto Encoders as Feature Extractor |  |  |
| Deep Lip Reading: a comparison of models and an online application |  |  |
| Large-Scale Visual Speech Recognition |  |  |
| arxiv-1807.07860 |  |  |
| Deep Audio-Visual Speech Recognition |  |  |
| Real-Time Lightweight Chaotic Encryption for 5G IoT Enabled Lip-Reading Driven Secure Hearing-Aid |  |  |
| Perfect match: Improved cross-modal embeddings for audio-visual synchronisation |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
| 3D Feature Pyramid Attention Module for Robust Visual Speech Recognition |  |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild | 2018 |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
| On the Importance of Video Action Recognition for Visual Lipreading | 2019 |  |
| MobiVSR: A Visual Speech Recognition Solution for Mobile Devices |  |  |
| Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition |  |  |
| LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models |  |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  |  |
| A Study of Joint Effect on Denoising Techniques and Visual Cues to Improve Speech Intelligibility in Cochlear Implant Simulation |  |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition |  |  |
| Towards Pose-invariant Lip-Reading |  |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers |  |  |
| ASR is all you need: cross-modal distillation for lip reading |  |  |
| Continuous Speech Recognition using EEG and Video |  |  |
| arxiv-1912.08639 |  |  |
| Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset | 2020 |  |
| Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition |  |  |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  |  |
| Deformation Flow Based Two-Stream Network for Lip Reading |  |  |
| Mutual Information Maximization for Effective Lip Reading |  |  |
| How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech |  |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition |  |  |
| SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading |  |  |
| Towards Practical Lipreading with Distilled and Efficient Models | 2021 |  |
| Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition |  |  |
| FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire |  |  |
| DualLip: A System for Joint Lip Reading and Generation |  |  |
| Lip-reading with Densely Connected Temporal Convolutional Networks |  |  |
| Learn an Effective Lip Reading Model without Pains |  |  |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  |  |
| AuthNet: A Deep Learning based Authentication Mechanism using Temporal Facial Feature Movements |  |  |
| AV Taris: Online Audio-Visual Speech Recognition |  |  |
| Disentangling Homophemes in Lip Reading using Perplexity Analysis |  |  |
| Lips Dont Lie: A Generalisable and Robust Approach to Face Forgery Detection |  |  |
| Lip-reading with Hierarchical Pyramidal Convolution and Self-Attention |  |  |
| End-to-End Audio-Visual Speech Recognition with Conformers | 2021 |  |
| Lip reading using external viseme decoding |  |  |
| Contrastive Learning of Global-Local Video Representations |  |  |
| Fusing information streams in end-to-end audio-visual speech recognition |  |  |
| Towards a practical lip-to-speech conversion system using deep neural networks and mobile application frontend | 2021 |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision |  |  |
| Interactive decoding of words from visual speech recognition models |  |  |
| SimulLR: Simultaneous Lip Reading Transducer with Attention-Guided Adaptive Memory |  |  |
| Large-vocabulary Audio-visual Speech Recognition in Noisy Environments |  |  |
| LRWR: Large-Scale Benchmark for Lip Reading in Russian language |  |  |
| Audio-Visual Speech Recognition is Worth 32x32x8 Voxels |  |  |
| Sub-word Level Lip Reading With Visual Attention |  |  |
| Advances and Challenges in Deep Lip Reading |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Robust Self-Supervised Audio-Visual Speech Recognition |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition |  |  |
| Recent Progress in the CUHK Dysarthric Speech Recognition System |  |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning |  |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading |  |  |
| Lip to Speech Synthesis with Visual Context Attentional GAN | 2022 |  |
| Deep Learning for Visual Speech Analysis: A Survey |  |  |
| Deep Learning for Visual Speech Analysis: A Survey | 2024 |  |
| Is Lip Region-of-Interest Sufficient for Lipreading? |  |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition |  |  |
| arxiv-2207.11094 |  |  |
| Speaker-adaptive Lip Reading with User-dependent Padding |  |  |
| Predict-and-Update Network: Audio-Visual Speech Recognition Inspired by Human Speech Perception |  |  |
| Relaxed Attention for Transformer Models |  |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization |  |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning |  |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning |  |  |
| Jointly Learning Visual and Auditory Speech Representations from Raw Data |  |  |
| An Audio-Visual Speech Separation Model Inspired by Cortico-Thalamo-Cortical Circuits | 2022 |  |
| ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement |  |  |
| OLKAVS: An Open Large-Scale Korean Audio-Visual Speech Dataset |  |  |
| A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset |  |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers |  |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition |  |  |
| Lip-to-Speech Synthesis in the Wild with Multi-task Learning | 2023 |  |
| Conformers are All You Need for Visual Speech Recognition |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Real-Time Audio-Visual End-to-End Speech Enhancement | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| arxiv-2303.14307 |  |  |
| SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision |  |  |
| arxiv-2303.17480 |  |  |
| PixelRNN: In-pixel Recurrent Neural Networks for End-to-end-optimized Perception with Neural Sensors |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning |  |  |
| Audio-Visual Speech Separation in Noisy Environments with a Lightweight Iterative Model | 2023 |  |
| Audio-Visual Speech Enhancement with Score-Based Generative Models |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information |  |  |
| LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading |  |  |
| OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment |  |  |
| Automated Speaker Independent Visual Speech Recognition: A Comprehensive Survey |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition |  |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition |  |  |
| arxiv-2306.10799 |  |  |
| SparseVSR: Lightweight and Noise Robust Visual Speech Recognition |  |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading |  |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping |  |  |
| AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model |  |  |
| IIANet: An Intra- and Inter-Modality Attention Network for Audio-Visual Speech Separation | 2024 |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition | 2023 |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild |  |  |
| Analysis of Visual Features for Continuous Lipreading in Spanish |  |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish |  |  |
| Do VSR Models Generalize Beyond LRS3? |  |  |
| arxiv-2312.06613 | 2023 |  |
| The GUA-Speech System Description for CNVSRC Challenge 2023 |  |  |
| Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition |  |  |
| LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data |  |  |
| On Robustness to Missing Video for Audiovisual Speech Recognition | 2022 |  |
| Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models |  |  |
| MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition |  |  |
| Multichannel AV-wav2vec2: A Framework for Learning Multichannel Multi-Modal Speech Representation |  |  |
| LCB-net: Long-Context Biasing for Audio-Visual Speech Recognition |  |  |
| The NPU-ASLP-LiAuto System Description for Visual Speech Recognition in CNVSRC 2023 |  |  |
| SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition |  |  |
| Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Lipreading |  |  |
| Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition |  |  |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing |  |  |
| Towards Accurate Lip-to-Speech Synthesis in-the-Wild | 2023 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization |  |  |
| JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition |  |  |
| Enhancing Lip Reading with Multi-Scale Video and Multi-Encoder |  |  |
| Learn2Talk: 3D Talking Face Learns from 2D Talking Face |  |  |
| arxiv-2404.19277 | 2024 |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge |  |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization |  |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization |  |  |
| arxiv-2407.01034 | 2024 |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data |  |  |
| The NPU-ASLP System Description for Visual Speech Recognition in CNVSRC 2024 |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language |  |  |
| RAL: Redundancy-Aware Lipreading Model Based on Differential Learning with Symmetric Views | 2024 |  |
| Enhancing CTC-Based Visual Speech Recognition |  |  |
| Neuromorphic Facial Analysis with Cross-Modal Supervision |  |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts | 2024 |  |
| Robust Audio-Visual Speech Enhancement: Correcting Misassignments in Complex Environments with Advanced Post-Processing |  |  |
| Quantitative Analysis of Audio-Visual Tasks: An Information-Theoretic Perspective |  |  |
| ALIGNVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition | 2024 |  |
| AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition |  |  |
| Spatio-temporal Transformers for Action Unit Classification with Event Cameras |  |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs | 2024 |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset | 2025 |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization | 2024 |  |
| Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition |  |  |
| GLaM-Sign: Greek Language Multimodal Lip Reading with Integrated Sign Language Accessibility |  |  |
| Integrating Persian Lip Reading in Surena-V Humanoid Robot for Human-Robot Interaction |  |  |
| Evaluation of End-to-End Continuous Spanish Lipreading in Different Data Conditions |  |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models |  |  |
| Lightweight Operations for Visual Speech Recognition |  |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation |  |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Lend a Hand: Semi Training-Free Cued Speech Recognition via MLLM-Driven Hand Modeling for Barrier-free Communication |  |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides |  |  |
| Development and evaluation of a deep learning algorithm for German word recognition from lip movements |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization |  |  |
| SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer |  |  |
| Transfer Learning from Visual Speech Recognition to Mouthing Recognition in German Sign Language |  |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition |  |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach |  |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2026 |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2025 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge |  |  |
| Cocktail-Party Audio-Visual Speech Recognition |  |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition |  |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Learning Speaker-Invariant Visual Features for Lipreading |  |  |
| TD3Net: A temporal densely connected multi-dilated convolutional network for lipreading |  |  |
| Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction |  |  |
| Real-Time Audio-Visual Speech Enhancement Using Pre-trained Visual Representations |  |  |
| InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition |  |  |
| Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource | 2025 |  |
| Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource | 2025 |  |
| AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| Designing Practical Models for Isolated Word Visual Speech Recognition |  |  |
| Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion |  |  |
| Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition | 2025 |  |
| SignBind-LLM: Multi-Stage Modality Fusion for Sign Language Translation |  |  |
| From Hype to Insight: Rethinking Large Language Model Integration in Visual Speech Recognition |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition |  |  |
| GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition |  |  |
| From Coarse to Fine: Recursive Audio-Visual Semantic Enhancement for Speech Separation |  |  |
| AISHELL6-Whisper: A Chinese Mandarin Audio-visual Whisper Speech Dataset with Speech Recognition Baselines |  |  |
| AISHELL6-whisper: A Chinese Mandarin Audio-visual WHISPER SPEECH Dataset with Speech Recognition Baselines | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition |  |  |
| arxiv-2510.10069 | 2026 |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses |  |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs |  |  |
| LRW-Persian: Lip-reading in the Wild Dataset for Persian Language |  |  |
| LRW-Persian: Lip-reading in the Wild Dataset for Persian Language | 2025 |  |
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Audio-Visual Speech Enhancement in Complex Scenarios with Separation and Dereverberation Joint Modeling | 2025 |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Do You See What I Say? Generalizable Deepfake Detection based on Visual Speech Recognition |  |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance | 2025 |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition |  |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance |  |  |
| MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading | 2026 |  |
| Purification Before Fusion: Toward Mask-Free Speech Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| OCR-Enhanced Multimodal ASR Can Read While Listening |  |  |
| MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading |  |  |
| Multi-Dimensional Attention Networks for Robust Lipreading | 2026 |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition | 2026 |  |
| LipSody: Lip-to-Speech Synthesis with Enhanced Prosody Consistency | 2026 |  |
| LipSody: Lip-to-Speech Synthesis with Enhanced Prosody Consistency | 2026 |  |
| Cross-Modal Bottleneck Fusion For Noise Robust Audio-Visual Speech Recognition |  |  |
| SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis | 2026 |  |
| Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Robust LLM-based AVSR with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
| HumanOmni-Speaker: Identifying Who said What and When |  |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment |  |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| arxiv-2604.09111 | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition |  |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Diffusion Large Language Models for Visual Speech Recognition | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning |  |  |
| Delayed Perceptual Commitment: Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Diffusion Large Language Models for Visual Speech Recognition | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition |  |  |
| Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading |  |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness |  |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness | 2026 |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading | 2026 |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition |  |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| LoopVSR: A Loop Engineering Framework for Automated Repair of Visual Speech Recognition Inference Pipelines | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| Whisper-Aware LLM: Self-Supervised Uncertainty Learning for Robust Whispered Speech Recognition | 2026 |  |
| LoopVSR: A Loop Engineering Framework for Automated Repair of Visual Speech Recognition Inference Pipelines | 2026 |  |
| Transcranial magnetic stimulation of visual-motion area V5/MT modulates sensory thalamus responses during visual speech recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition |  |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| Personalized Korean Lipreading as VSR: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| AVSRBench: A Multi-Condition AVSR Benchmark | 2026 |  |
| arxiv-2609.10394 |  |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| SG-Mamba: Sparse Graph-Guided Mamba for Audio-Visual Speech Enhancement | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human–Robot Interaction on Edge Hardware |  |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKA VS | 2026 |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition | 2026 |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition | 2026 |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation | 2025 |  |
| arxiv-2610.00825 |  |  |
| Align Then Reason: A Multimodal Lip-Sync Judge for Dubbing | 2026 |  |
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| A TensorFlow-Powered Visual Speech Recognition Model for Improving Educational Accessibility | 2024 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Is it easier to lipread one's own speech gestures than those of somebody else? It seems not! | 2001 |  |
| Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition | 2026 |  |
| Auditory cortex encodes lipreading information through spatially distributed activity | 2022 |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading | 2023 |  |
| Neuromorphic Lip-reading with signed spiking gated recurrent units | 2024 |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition | 2026 |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation | 2025 |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation | 2025 |  |
| A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments | 2025 |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition | 2023 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video | 2021 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech | 2025 |  |
| Lip-reading with Densely Connected Temporal Convolutional Networks | 2021 |  |
| Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis | 2020 |  |
| Sub-word Level Lip Reading With Visual Attention | 2022 |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading | 2021 |  |
| Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading | 2022 |  |
| Discriminative Multi-modality Speech Recognition | 2020 |  |
| Discriminative Multi-Modality Speech Recognition | 2020 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information | 2025 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| Multi-Grained Spatio-Temporal Features Perceived Network for Event-Based Lip-Reading | 2022 |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition | 2023 |  |
| DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding | 2023 |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision | 2023 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading | 2021 |  |
| Sub-word Level Lip Reading With Visual Attention | 2022 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| Visual Lip Reading Dataset in Turkish | 2023 |  |
| Lipreading a naturalistic narrative in a female population: Neural characteristics shared with listening and reading | 2023 |  |
| Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy | 2025 |  |
| Development and evaluation of a deep learning algorithm for German word recognition from lip movements | 2022 |  |
| An audio-visual corpus for multimodal automatic speech recognition | 2017 |  |
| Design, Manufacture, and Acceptance Evaluation of APO: A Lip-syncing Social Robot Developed for Lip-reading Training Programs | 2022 |  |
| Neural correlates of audiovisual speech processing in a second language | 2013 |  |
| Electrophysiological differences and similarities in audiovisual speech processing in CI users with unilateral and bilateral hearing loss | 2022 |  |
| Auditory cortex encodes lipreading information through spatially distributed activity | 2024 |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation | 2025 |  |
| Exploring the acceptability of a lip-reading app in acute and critical care | 2026 |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading | 2016 |  |
| A representation of abstract linguistic categories in the visual system underlies successful lipreading | 2023 |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| Two-stage visual speech recognition for intensive care patients | 2023 |  |
| Speech recognition using an english multimodal corpus with integrated image and depth information | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| E-commerce video & content understanding via vision: a comprehensive study on lip reading and visual speech recognition for enhanced shopping experience | 2026 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Speechreading Development in Deaf and Hearing Children: Introducing a New Test of Child Speechreading | 2012 |  |
| Speech outcomes in cochlear implant users depend on visual cross-modal cortical activity measured before or after implantation | 2025 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci | 2025 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci | 2026 |  |
| Audiovisual Speech Recognition in Adult Cochlear Implant Candidates: Relations with Cognitive-Linguistic Abilities | 2026 |  |
| Typical lipreading and audiovisual speech perception without motor simulation | 2020 |  |
| Visual contributions to the perception of speech in noise | 2025 |  |
| Skilled lipreaders read and listen to lips | 2017 |  |
| Hearing through lip-reading: the brain synthesizes features of absent speech | 2018 |  |
| The principle of inverse effectiveness in audiovisual speech perception | 2019 |  |
| Development of Novel Lip-Reading Recognition Algorithm | 2017 |  |
| Silent Speech Interfaces for Speech Restoration: A Review |  |  |
| Lip Reading Sentences Using Deep Learning With Only Visual Cues | 2020 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| Deep Learning-Based Automated Lip-Reading: A Survey | 2021 |  |
| OXSeg: Multidimensional Attention UNet-Based Lip Segmentation Using Semi-Supervised Lip Contours | 2025 |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition | 2019 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Lipreading with Long Short-Term Memory | 2016 |  |
| Visual-Only Recognition of Normal, Whispered and Silent Speech | 2018 |  |
| Towards Pose-Invariant Lip-Reading | 2020 |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners | 2025 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| An Investigation Into Features For Multi-View Lipreading | 2010 |  |
| Resolution Limits on Visual Speech Recognition | 2014 |  |
| Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture | 2018 |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition | 2009 |  |
| doi-10.1109-taslp-2017-2716178 | 2017 |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers | 2023 |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions | 2014 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| Deep Audio-Visual Speech Recognition | 2019 |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition | 2009 |  |
| The Role of Auditory and Visual Speech in Word Learning at 18 Months and in Adulthood | 2017 |  |
| Response Errors in Females' and Males' Sentence Lipreading Necessitate Structurally Different Models for Predicting Lipreading Accuracy | 2018 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading | 2019 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| Cross-modal effects in speech perception | 2019 |  |
| doi-10.1155-s1110865702206046 |  |  |
| Seeing speech: Neural mechanisms of cued speech perception in prelingually deaf and hearing users | 2025 |  |
| The Impact of Singing on Visual and Multisensory Speech Perception in Children on the Autism Spectrum | 2022 |  |
| Importance of Visual Support Through Lipreading in the Identification of Words in Spanish Language | 2025 |  |
| Lip reading without awareness | 2014 |  |
| EEG Cortical Sources of Theta, Beta and Gamma Frequencies Orchestrate Audio–Visual Interactions | 2024 |  |
| The Effect of Sound Localization on Auditory-Only and Audiovisual Speech Recognition in a Simulated Multitalker Environment | 2023 |  |
| Assessing Visual Contributions to the Perception of Speech in Noise | 2026 |  |
| Lip-Reading Aids Word Recognition Most in Moderate Noise: A Bayesian Explanation Using High-Dimensional Feature Space | 2009 |  |
| Effective Cerebral Connectivity during Silent Speech Reading Revealed by Functional Magnetic Resonance Imaging | 2013 |  |
| Speech-specific audiovisual integration modulates induced theta-band oscillations | 2019 |  |
| Using network science to examine audio-visual speech perception with a multi-layer graph | 2024 |  |
| Audio-visual speech-in-noise tests for evaluating speech reception thresholds: A scoping review | 2026 |  |
| doi-10.14288-1.0094936 | 1980 |  |
| Text Extraction and Translation Through Lip Reading using Deep Learning | 2024 |  |
| Eye Movements in Silent Visual Speech Track Unheard Acoustic Signals and Relate to Hearing Experience | 2025 |  |
| MEG Activity in Visual and Auditory Cortices Represents Acoustic Speech-Related Information during Silent Lip Reading |  |  |
| Inhibitory TMS over Visual Area V5/MT Disrupts Visual Speech Recognition | 2023 |  |
| Phonological Representations of Auditory and Visual Speech in the Occipito-temporal Cortex and Beyond | 2025 |  |
| Lipreading in speech-language-hearing forensic analysis: perspectives and challenges | 2025 |  |
| Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese | 2019 |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers | 2020 |  |
| AuthNet: A Deep Learning Based Authentication Mechanism Using Temporal Facial Feature Movements (Student Abstract) | 2021 |  |
| Effectiveness of remote lipreading training in adults (Skuteczność zdalnego treningu odczytywania mowy z ust u dorosłych) | 2025 |  |
| Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits | 2024 |  |
| Accuracy increase for automatic visual Russian speech recognition: optimization of viseme classes | 2018 |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |
| Visual Speech Recognition using VGG16 Convolutional Neural Network | 2021 |  |
| Lip reading of Sentence with combined model of long short-term memory network and temporal convolutional network | 2023 |  |
| Lip2Text: Sentence-Level Lipreading on English Speakers Using the Deep Learning Approach | 2024 |  |
| Lip Reading with Deep Learning: A Comprehensive Analysis of Model Architectures | 2025 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Analysis of Visual Features for Continuous Lipreading in Spanish | 2021 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| The Role and Significance of Lip-Reading | 2023 |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks | 2025 |  |
| Automatic lipreading using convolutional neural networks and orthogonal moments | 2025 |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition | 2024 |  |
| Assessing Visual Speech Communication Abilities: Cross-situational Consistency in Lipreadability | 2024 |  |
| AUTOMATIC RECOGNITION OF GESTURE IDENTITY AND ONSET OF CUED-SPEECH | 2024 |  |
| Vocabulary depth, vocabulary breadth, and speechreading as predictors of reading comprehension and inference accuracy in deaf adolescents | 2026 |  |
| Influence of speech-in-noise perception, gender, and age on lipreading ability for monosyllabic words | 2025 |  |
| Lip Reading Using Convolutional Neural Networks | 2025 |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation | 2025 |  |
| Visual Cortical Entrainment to Motion and Categorical Speech Features during Silent Lipreading | 2016 |  |
| The Effect of Visual Articulatory Information on the Neural Correlates of Non-native Speech Sound Discrimination | 2020 |  |
| Visual speech discrimination and identification of natural and synthetic consonant stimuli | 2015 |  |
| The Neural Basis of Speech Perception through Lipreading and Manual Cues: Evidence from Deaf Native Users of Cued Speech | 2017 |  |
| Adaptions in eye-movement behavior during face-to-face communication in noise | 2025 |  |
| Isolated single sound lip-reading using a frame-based camera and event-based camera | 2022 |  |
| Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network | 2023 |  |
| Dual-Stream Former: A Dual-Branch Transformer Architecture for Visual Speech Recognition | 2025 |  |
| doi-10.3390-app13116521 | 2023 |  |
| Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory | 2019 |  |
| Modality-Specific Perceptual Learning of Vocoded Auditory versus Lipread Speech: Different Effects of Prior Information | 2023 |  |
| The Effect of Cued-Speech (CS) Perception on Auditory Processing in Typically Hearing (TH) Individuals Who Are Either Naïve or Experienced CS Producers | 2023 |  |
| Research on a Lip Reading Algorithm Based on Efficient-GhostNet | 2023 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT | 2023 |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions | 2021 |  |
| A Review of Recent Advances on Deep Learning Methods for Audio-Visual Speech Recognition | 2023 |  |
| An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading | 2021 |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition | 2021 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Architecture | 2022 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| Speech and non-speech measures of audiovisual integration are not correlated | 2023 |  |
| The Dual-Task Costs of Audiovisual Benefit: Effects of Noise and Native Speaker Status | 2025 |  |
| The self-advantage in visual speech processing enhances audiovisual speech recognition in noise | 2015 |  |
| The role of iconic gestures and mouth movements in face-to-face communication | 2021 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2025 |  |
| Lip Reading to Distinguish Phrases Using Squeezenet | 2025 |  |
| DeepLip: A Comprehensive Review on Deep Learning Based Lip Reading for Visual Speech Recognition | 2025 |  |
| Phoneme-to-Viseme Mapping for Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| doi-10.54105-ijdm.a1632.04010524 |  |  |
| Towards Augmentative Speech Communication | 2011 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars | 2022 |  |
| Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture | 2025 |  |
| The Modulatory Effects of Visual Speech on Auditory Speech Perception | 2022 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Korean Lip-Reading: Data Construction and Sentence-Level Lip-Reading | 2024 |  |
| Perceptual dominance during lipreading | 1982 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| Speaker-adaptive Lip Reading with User-dependent Padding | 2022 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling | 2025 |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling | 2025 |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition | 2024 |  |
| Continuous lipreading based on acoustic temporal alignments | 2024 |  |
| End-to-end Neuromorphic Lip Reading | 2023 |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish | 2022 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition | 2017 |  |
| Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines | 2015 |  |
| VALLR: Visual ASR Language Model for Lip Reading | 2025 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information | 2025 |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information | 2025 |  |
| Lip reading using deep learning in Turkish language | 2024 |  |
| A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms | 2026 |  |
| A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms | 2026 |  |
| AI for Silent Speech Recognition ( Lip Reading AI ) | 2025 |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired | 2026 |  |
| DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CTC Loss | 2026 |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading | 2016 |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| Missingness-resilient Video-enhanced Multimodal Disfluency Detection | 2024 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| Tackling Missing Modalities in Audio-Visual Representation Learning Using Masked Autoencoders | 2024 |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Automatic Visual Speech Recognition | 2011 |  |
| Another Point of View on Visual Speech Recognition | 2023 |  |
| ioa-23430-lipread-f0 | 1979 |  |
| LIP DECODER: Converting Lip Movements to Text Using NLP and Deep Learning | 2025 |  |
| LIP READING MODEL - CONVERT SILENT VIDEO TO TEXT | 2025 |  |
| LIP READING MODEL – CONVERT SILENT VIDEO TO TEXT | 2025 |  |
| AI-BASED LIP READING RECOGNITION MODEL USING DEEP LEARNING | 2025 |  |
| Silent2Sound: Visual-to-Sound Audio Speech Reconstruction Using Lip-Reading AI | 2026 |  |
| Can Real-Time Lipreading Improve Speech Recognition? A Systematic Exploration Using Human-Robot Interaction Data | 2025 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition |  |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| Deep Lip Reading: A Comparison of Models and an Online Application | 2018 |  |
| Deep Lip Reading: a comparison of models and an online application |  |  |
| My Lips Are Concealed: Audio-Visual Speech Enhancement Through Obstructions | 2019 |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization | 2024 |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Comparing cortical activity during the perception of two forms of biological motion for language communication | 2001 |  |
| Can you "read tongue movements"? | 2008 |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| Audiovisual speech perception in Williams syndrome | 2001 |  |
| Visual Speech for Obstructive Sleep Apnea Detection | 2021 |  |
| Design and Recording of Czech Sign Language Corpus for Automatic Sign Language Recognition | 2007 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| isca-chaloupka04-interspeech |  |  |
| Developmental factor in auditory-visual speech perception---The McGurk effect in Mandarin-Chinese and English speakers | 2007 |  |
| Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries |  |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| Development and Testing of New Combined Visual Speech Parameterization | 2007 |  |
| Visual lipreading of voicing for French stop consonants |  |  |
| Reconstructing intelligible audio speech from visual speech features | 2015 |  |
| isca-cox08_avsp |  |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Lip-reading based on a fully automatic statistical model |  |  |
| Off the top of the head: audio-visual speech perception from the nose up | 2004 |  |
| The effect of visual speech timing and form cues on the processing of speech and nonspeech | 2013 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition | 2007 |  |
| See me, hear me: integrating automatic speech recognition and lip-reading |  |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| Strategies and results for evaluation of the naturalness of the LIPPS facial animation system | 2009 |  |
| Creating and controlling video-realistic talking heads | 2001 |  |
| SparseVSR: Lightweight and Noise Robust Visual Speech Recognition | 2023 |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization | 2024 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| An audio-visual speech recognition framework based on articulatory features | 2007 |  |
| Towards robust lipreading |  |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition | 2025 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech | 2026 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Real-time Outer Lip Contour Tracking for HCI Applications | 2005 |  |
| Limitations of lip-reading advantage by desynchronizing visual and auditory information in speech |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition | 2010 |  |
| isca-hilder09_avsp |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| isca-howell13_avsp |  |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| isca-huang09b_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition   from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| Evaluating Audiovisual Source Separation in the Context of Video Conferencing | 2019 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Visual front-end wars: Viola-Jones vs Fourier Lucas-Kanade | 2013 |  |
| Speaker Adaptation for Lip-reading Using Visual Identity Vectors |  |  |
| isca-karpov10 |  |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning |  |  |
| Auditory-Visual Lexical Tone Perception in Thai Elderly Listeners with and without Hearing Impairment | 2016 |  |
| Speaker discriminability for visual speech modes | 2009 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Parallels in infants' attention to speech articulation and to physical changes in speech-unrelated objects | 2011 |  |
| isca-kolossa09_avsp |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Exploring ROI size in deep learning based lipreading | 2017 |  |
| MobiLipNet: Resource-Efficient Deep Learning Based Lipreading |  |  |
| Resource-adaptive Deep Learning for Visual Speech Recognition |  |  |
| Innovations in Czech Audio-Visual Speech Synthesis for Precise Articulation | 2007 |  |
| Evaluation of synthesized sign and visual speech by deaf | 2008 |  |
| isca-lan09_avsp |  |  |
| An Efficient Lipreading Method Using the Symmetry of Lip |  |  |
| An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition |  |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition |  |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach | 2018 |  |
| isca-liu19j_interspeech |  |  |
| Exploiting Cross-Domain Visual Feature Generation for Disordered Speech Recognition | 2020 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge | 2025 |  |
| Problems associated with current area-based visual speech feature extraction techniques | 2005 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| Patch-based analysis of visual speech from multiple views | 2008 |  |
| isca-lucey08_interspeech |  |  |
| Continuous pose-invariant lipreading | 2008 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| isca-ma19b_interspeech |  |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision | 2021 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2023 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video | 2025 |  |
| Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants | 2026 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| Speech recognition using motion based lipreading | 2004 |  |
| isca-matthews98_avsp |  |  |
| Automatic Viseme Clustering for Audiovisual Speech Synthesis | 2011 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach |  |  |
| Vocoder-Based Speech Synthesis from Silent Videos |  |  |
| isca-movellan99_avsp |  |  |
| HMM-based Automatic Visual Speech Segmentation Using Facial Data | 2010 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environment? | 2011 |  |
| isca-newman10_avsp |  |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition |  |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Arabic Pharyngeals in Visual Speech | 2007 |  |
| Aspects of Visual Speech in Arabic | 2007 |  |
| Arabic Pharyngeals in Visual Speech | 2007 |  |
| Lip segmentation using adaptive color space training | 2008 |  |
| Modelling an Italian talking head | 2001 |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| Another Point of View on Visual Speech Recognition |  |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading | 2019 |  |
| LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading |  |  |
| Inter speaker variability of labial coarticulation with the view of developing a formal coarticulation model for French | 2005 |  |
| End-to-end audio-visual speech recognition for overlapping speech |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| isca-saitoh10_avsp |  |  |
| Development of communication support system using lip reading | 2011 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding | 2023 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| Mutual information based visual feature selection for lipreading | 2004 |  |
| Is it easier to lipread one’s own speech gestures than those of somebody else? it seems not! | 2001 |  |
| Is it easier to lipread one’s own speech gestures than those of somebody else? It seems not! | 2001 |  |
| Audio-visual scene analysis: evidence for a “very-early” integration process in audio-visual speech perception | 2002 |  |
| A few factors which affect the degree of incorporating lip-read information into speech perception |  |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video | 2022 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| isca-shillingford19_interspeech |  |  |
| MobiVSR: Efficient and Light-weight Neural Network for Visual Speech Recognition on Mobile Devices |  |  |
| Lipreadability of a Synthetic Talking Face in Normal Hearing and Hearing-Impaired Listeners | 2003 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| isca-stafylakis17_interspeech |  |  |
| Combining Residual Networks with LSTMs for Lipreading | 2017 |  |
| Neural correlates of multisensory integration of ecologically valid audiovisual events | 2007 |  |
| Towards Lipreading Sentences with Active Appearance Models | 2017 |  |
| isca-sterpu20_interspeech |  |  |
| isca-su18b_interspeech |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge | 2026 |  |
| Direct, Modular and Hybrid Audio to Visual Speech Conversion methods - a Comparative Study | 2009 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss |  |  |
| CENSREC-1-AV: an audio-visual corpus for noisy bimodal speech recognition | 2010 |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection | 2010 |  |
| isca-tamura17_avsp |  |  |
| Effects of intermodal timing difference and speed difference on intelligibility of auditory-visual speech in younger and older adults | 2007 |  |
| Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech |  |  |
| A French-Spanish Multimodal Speech Communication Corpus Incorporating Acoustic Data, Facial, Hands and Arms Gestures Information | 2018 |  |
| Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques |  |  |
| Improving computer lipreading via DNN sequence discriminative training techniques | 2017 |  |
| Improving computer lipreading via DNN sequence discriminative training techniques | 2017 |  |
| Building Large-Vocabulary Speaker-Independent Lipreading Systems |  |  |
| Building Large-vocabulary Speaker-independent Lipreading Systems | 2018 |  |
| The McGurk effect at various auditory signal-to-noise ratios in American and Finnish listeners | 2010 |  |
| Weight Optimization for Bimodal Unit-Selection Talking Head Synthesis | 2011 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Lipread Aftereffects in Auditory Speech Perception: Measuring Aftereffects After a Twenty-Four Hours Delay | 2007 |  |
| Lipread aftereffects in auditory speech perception: measuring aftereffects after a twenty-four hours delay | 2007 |  |
| An agent-based framework for auditory-visual speech investigation | 2005 |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| isca-wand17_interspeech |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| Using Aerial and Geometric Features in Automatic Lip-reading |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio- Visual Speech Recognition | 2007 |  |
| isca-wu07d_interspeech |  |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party |  |  |
| Consonant confusion structure based on machine classification of visual features in continuous speech | 2005 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model |  |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Speech Recognition on TV Series with Video-Guided Post-ASR Correction | 2026 |  |
| Audio-Visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Analysis of technologies and resources for multimodal information kiosk for deaf users | 2008 |  |
| isca-zhou21_interspeech |  |  |
| Multimodal Speech Recognition with Ultrasonic Sensors |  |  |
| Improved Automatic Lip-Reading Based on the Evaluation of Intensity Level of Speaker’s Emotion | 2023 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning | 2022 |  |
| LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild | 2022 |  |
| Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars | 2022 |  |
| Long-term training, transfer, and retention in learning to lipread | 1993 |  |
| Comparing Speaker Adaptation Methods for Visual Speech Recognition for Continuous Spanish | 2023 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks | 2026 |  |
| Lip Reading to Distinguish Phrases Using Squeezenet | 2025 |  |
| Effectiveness of remote lipreading training in adults | 2025 |  |
| Lip Reading Using Convolutional Neural Networks | 2025 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| Multi-Level Audio-Visual Interactions in Speech and Language Perception | 2011 |  |
| Automatic Lipreading in the Dutch Language | 2003 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Relationship of Speechreading Performance and Facial Hair | 1975 |  |
| Towards a Greater Understanding of the Neurophysiology of Natural Audiovisual Speech Processing: a System Identification Approach to EEG | 2016 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Interactions of Area V5/MT and the Lateral Geniculate Nucleus in the Context of Visual Speech Recognition | 2025 |  |
| Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models | 1999 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| Assessing Visual Speech Communication Abilities: Cross-situational Consistency in Lipreadability | 2024 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| Real-Time Lip Reading and Speech Synthesis Using CTC-CNN-BiLSTM Networks with Flask Deployment | 2024 |  |
| Influence of speech-in-noise perception, gender, and age on lipreading ability for monosyllabic words | 2025 |  |
| Cross-modal functional connectivity supports speech understanding in cochlear implant users | 2023 |  |
| Improvements in naturalistic speech-in-noise comprehension in middle-aged and older adults after 3 weeks of computer-based speechreading training | 2023 |  |
| Speech Perception Training in Children; the Retention of Benefits and Booster Training | 2024 |  |
| Using network science to examine audio-visual speech perception with a multi-layer graph | 2024 |  |
| The impact of face masks on face-to-face neural tracking of speech: Auditory and visual obstacles | 2024 |  |
| The Contribution of Motion-Sensitive Brain Areas to Visual Speech Recognition | 2024 |  |
| Auditory cortex encodes lipreading information through spatially distributed activity | 2024 |  |
| Dynamical predictive coding with reservoir computing performs noise-robust multi-sensory speech recognition | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| Relationships Between Hearing Status, Cognitive Abilities, and Reliance on Visual and Contextual Cues | 2024 |  |
| Speech outcomes in cochlear implant users depend on visual cross-modal cortical activity measured before or after implantation | 2025 |  |
| Neural mechanisms of lipreading in the Polish-speaking population: effects of linguistic complexity and sex differences | 2025 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| Understanding Discourse in Face-to-Face Settings: The Impact of Multimodal Cues and Listening Conditions | 2024 |  |
| A Deep Neural Network Model of Audiovisual Speech Recognition Reports the McGurk Effect | 2025 |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling | 2025 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| Lipreading in speech-language-hearing forensic analysis: perspectives and challenges | 2025 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| An automated pipeline for efficiently generating standardized, child-friendly audiovisual language stimuli | 2026 |  |
| Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy | 2026 |  |
| Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy | 2026 |  |
| Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy | 2026 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2026 |  |
| The right eye for fixations: Eye asymmetries modulate gaze patterns towards speakers. | 2026 |  |
| Assessing Visual Contributions to the Perception of Speech in Noise | 2026 |  |
| Gaze dynamics of cued speech perception | 2026 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci | 2026 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci. | 2026 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci | 2026 |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci | 2026 |  |
| My Voice Library: Protocol for Developing Audio and Visual Datasets to Enable Personalized Real-Time Communication for People With Dysarthria | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| blenderFaceUV: Toward Marker-Based Precision and Flexibility in Facial Tracking With "Invisible" Markers | 2026 |  |
| Differential cross-modal functional plasticity in deaf individuals: A meta-analysis of neuroimaging studies | 2026 |  |
| An fMRI study of audiovisual speech perception reveals multisensory interactions in auditory cortex | 2013 |  |
| Speech through ears and eyes: interfacing the senses with the supramodal brain | 2013 |  |
| Effective cerebral connectivity during silent speech reading revealed by functional magnetic resonance imaging | 2013 |  |
| Effective Cerebral Connectivity during Silent Speech Reading Revealed by Functional Magnetic Resonance Imaging | 2013 |  |
| Enhanced audiovisual integration with aging in speech perception: a heightened McGurk effect in older adults | 2014 |  |
| Visual speech discrimination and identification of natural and synthetic consonant stimuli | 2015 |  |
| Lip movements entrain the observers’ low-frequency brain oscillations to facilitate speech intelligibility | 2016 |  |
| Activation and Functional Connectivity of the Left Inferior Temporal Gyrus during Visual Speech Priming in Healthy Listeners and Listeners with Schizophrenia | 2017 |  |
| Auditory cross-modal reorganization in cochlear implant users indicates audio-visual integration | 2017 |  |
| A visual cortical network for deriving phonological information from intelligible lip movements | 2018 |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions | 2021 |  |
| An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading | 2021 |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition | 2022 |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks | 2022 |  |
| Collaborative Research on Mouth Shape and Lyrics in Singing Practice Based on Image Processing | 2022 |  |
| Relations Between the McGurk Effect, Social and Communication Skill, and Autistic Features in Children with and without Autism | 2022 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Recognition | 2022 |  |
| End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention | 2022 |  |
| Learning the Relative Dynamic Features for Word-Level Lipreading | 2022 |  |
| Differential Auditory and Visual Phase-Locking Are Observed during Audio-Visual Benefit and Silent Lip-Reading for Speech Perception | 2022 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Lip reading role in the hearing aid fitting process | 2007 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Predicting Early Literacy: Auditory and Visual Speech Decoding in Deaf and Hard-of-Hearing Children | 2022 |  |
| Lipreading: A Review of Its Continuing Importance for Speech Recognition With an Acquired Hearing Loss and Possibilities for Effective Training | 2021 |  |
| Evidence of visual crossmodal reorganization positively relates to speech outcomes in cochlear implant users | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Cortical tracking of formant modulations derived from silently presented lip movements and its decline with age | 2022 |  |
| Two-stage visual speech recognition for intensive care patients | 2022 |  |
| Two-stage visual speech recognition for intensive care patients | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enha | 2023 |  |
| Inhibitory TMS over Visual Area V5/MT Disrupts Visual Speech Recognition | 2023 |  |
| Auditory cortex encodes lipreading information through spatially distributed activity | 2024 |  |
| Some normative data on lip-reading skills | 2011 |  |
| Cross-modal Informational Masking of Lipreading by Babble | 2018 |  |
| Early evoked brain activity underlies auditory and audiovisual speech recognition deficits in schizophrenia | 2021 |  |
| The Natural Statistics of Audiovisual Speech | 2009 |  |
| Experience with a Talker Can Transfer Across Modalities to Facilitate Lipreading | 2014 |  |
| Cross-modal Informational Masking of Lipreading by Babble | 2016 |  |
| Visual Enhancement of Relevant Speech in a Cocktail Party | 2021 |  |
| Audiovisual Speech Recognition With a Cochlear Implant and Increased Perceptual and Cognitive Demands | 2020 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla | 2026 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| E-commerce Video & Content Understanding via Vision: A Comprehensive Study on Lip Reading and Visual Speech Recognition for Enhanced Shopping Experience | 2026 |  |
| Cross-modal selective attention: on the difficulty of ignoring sounds at the locus of visual attention | 2000 |  |
| Analysis of Lip Reading of Assamese Digits using Deep Learning | 2025 |  |
| The Role and Significance of Lip-Reading | 2023 |  |
| Lip Reading in the Wild | 2016 |  |
| Enhanced Speech Recognition via A TensorFlow-Powered Lip Reading Model for Educational Applications | 2024 |  |
| Visual Speech Recognition with CNN and LSTM using Turkish daily words/expressions | 2024 |  |
| Neural Network Based on Convolutional, Recurrent Layers and Attention Mechanism for Visual Speech Recognition | 2026 |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information | 2025 |  |
| Speech Recognition and Transcription for Hearing Impairments | 2023 |  |
| LipSyncLite: An Efficient Lip-movement-based Visual Speech Recognition | 2026 |  |
| LipSyncLite - An Efficient Lip-movement-based Visual Speech Recognition | 2026 |  |
| Development and Evaluation of a 2D Convolutional Neural Network with Temporal Shift Module for Tagalog Visual Speech Recognition | 2026 |  |

## spelling-language-assistance

- Table: [`spelling-language-assistance.csv`](spelling-language-assistance.csv) (119 slot-filled, 0 pattern match, usual design in 4, 2 read in full)
- Inclusion rule: Setting (one definition for all four topics): text entry by spelling, in any signal type in the wiki (neural, EMG, EOG, EPG, video, ultrasound and others): studies whose full text, reference list removed, names a speller, letter-by-letter entry, or spelling out words, letters or sentences. Boundary: acoustic-only systems are out of scope; mentions in related work, reviews and unrelated uses of 'spelling' enter, so every count is an upper bound (pattern match); versions are counted once; the target's three versions are excluded; the usual approach is counted at the target's time (ledger year 2022 or earlier, target first public 2022-11). Design compared: use-time language assistance in the speller: a language model (n-gram, bigram, trigram, GPT), vocabulary or lexicon constraint, word prediction or completion, beam search, neural language-model rescoring. A study counts under every design its text names.
- Used in: [Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome](../../reviews/brain-computer-interface-with-language-model-electroencephalography-fusion-for-locked-in-syndrome/), [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../../reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/)

## task-context-prior-from-decoded-utterance

- Table: [`task-context-prior-from-decoded-utterance.csv`](task-context-prior-from-decoded-utterance.csv) (119 slot-filled, 1274 pattern match, usual design in 341, 5 read in full)
- Inclusion rule: Brain-signal (ECoG, sEEG, intracortical, EEG, MEG) speech or language decoders whose ledger text names a speech unit and decoding or classification; the design of interest is the use-time prior over outputs: language model, grammar or finite-state network, pronunciation lexicon, or a context prior derived from another decoded utterance (for example a decoded question constraining the answer). A study counts under every design its full text names (upper bound); priors used only in training do not count; versions once.
- Used in: [Real-time decoding of question-and-answer speech dialogue using human cortical activity](../../reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity/)

## use-time-language-model-visual-speech

- Table: [`use-time-language-model-visual-speech.csv`](use-time-language-model-visual-speech.csv) (119 slot-filled, 633 pattern match, usual design in 143, 4 read in full)
- Inclusion rule: The same sentence-level lip-reading / VSR population as M06/sentence-lipreading-sequence-objective, classified by the use-time language information its full text names: an n-gram language model (character or word level), a neural language model or LLM rescoring, or an explicit statement that no external language model is used; a grammar, lexicon or dictionary constraint is counted separately for the period before the target. M07 is slot-filled for about 1% of the wiki, so every count here is pattern match (an upper bound); a study counts under every design its text names; versions count once by key.
- Used in: [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../../reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/), [Comparing Phonemes and Visemes with DNN-based Lipreading](../../reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading/), [Deep Lip Reading: a comparison of models and an online application](../../reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application/), [End-to-End Audio-Visual Speech Recognition with Conformers](../../reviews/end-to-end-audio-visual-speech-recognition-with-conformers/), [Large-Scale Visual Speech Recognition](../../reviews/large-scale-visual-speech-recognition/), [Lip Reading Sentences Using Deep Learning With Only Visual Cues](../../reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues/), [LipNet: End-to-End Sentence-level Lipreading](../../reviews/lipnet-end-to-end-sentence-level-lipreading/), [Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction](../../reviews/phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction/), [Read My Lips: Context-aware Lip Reading Using Language and Audio-Visual Models](../../reviews/read-my-lips-context-aware-lip-reading-using-language-and-audio-visual-models/), [VALLR: Visual ASR Language Model for Lip Reading](../../reviews/vallr-visual-asr-language-model-for-lip-reading/)

## vsr-test-time-side-context

- Table: [`vsr-test-time-side-context.csv`](vsr-test-time-side-context.csv) (119 slot-filled, 633 pattern match, usual design in 430, 4 read in full)
- Inclusion rule: Sentence-level lip-reading, VSR and AVSR systems (the population of the use-time language table, 632 unique studies without the target), classified by whether text outside the utterance (video or talk title, description, topic, speaker information, slide text, a contextual biasing list) is given to the recognizer at test time; a keyword match counts as a design only after its passage is read; datasets that only collect such text are excluded from the design count.
- Used in: [Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information](../../reviews/not-only-vision-evolve-visual-speech-recognition-via-peripheral-information/)
