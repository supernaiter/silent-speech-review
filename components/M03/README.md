# M03 Train / calibrate

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## adversarial-speaker-removal-from-signal-encoder

- Table: [`adversarial-speaker-removal-from-signal-encoder.csv`](adversarial-speaker-removal-from-signal-encoder.csv) (1526 slot-filled, 18 pattern match, usual design in 6, 3 read in full)
- Inclusion rule: Studies that decode speech or text from a non-acoustic speech signal (lip or face video, articulatory imaging, EMG, EEG/ECoG/intracortical) and train the signal encoder against a speaker, subject or session classifier (gradient reversal, entropy-maximising or confusion loss, mutual-information penalty, or a VAE split of identity and content) to remove identity from the content representation. Boundary: GAN discriminators on the generated audio, plain multi-speaker training, and speaker classifiers used only for evaluation are excluded; versions count once; the pattern match is an upper bound.
- Used in: [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../../reviews/cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/), [Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models](../../reviews/decoding-listened-speech-from-raw-eeg-signals-using-subject-independent-embeddings-and-pre-trained-models/), [Domain-Adversarial Training for Session Independent EMG-based Speech Recognition](../../reviews/domain-adversarial-training-for-session-independent-emg-based-speech-recognition/), [Improving Speaker-Independent Lipreading with Domain-Adversarial Training](../../reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training/), [Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization](../../reviews/landmark-guided-cross-speaker-lip-reading-with-mutual-information-regularization/), [Learning Speaker-Invariant Visual Features for Lipreading](../../reviews/learning-speaker-invariant-visual-features-for-lipreading/), [Speaker disentanglement in video-to-speech conversion](../../reviews/speaker-disentanglement-in-video-to-speech-conversion/), [Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG](../../reviews/subject-disentanglement-neural-network-for-speech-envelope-reconstruction-from-eeg/), [Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding](../../reviews/subject-invariant-dynamic-graph-modeling-for-cross-subject-eeg-imagined-speech-decoding/), [Zero-Shot Personalized Lip-to-Speech Synthesis with Face Image Based Voice Control](../../reviews/zero-shot-personalized-lip-to-speech-synthesis-with-face-image-based-voice-control/)

## articulatory-recognizer-speaker-adaptation

- Table: [`articulatory-recognizer-speaker-adaptation.csv`](articulatory-recognizer-speaker-adaptation.csv) (1526 slot-filled, 48 pattern match, usual design in 27, 4 read in full)
- Inclusion rule: Recognizers that decode text from non-acoustic speech signals (articulatory imaging, EMA, EMG, lip video, neural recordings) and apply speaker, session or speaking-mode adaptation of features or model (fMLLR/SAT, Procrustes normalization, unsupervised or test-time adaptation) and report an unadapted comparison. Boundary: acoustic-only ASR, synthesis without recognition, articulatory phonetics without a recognizer, reviews, and supervised retraining on the full target data are excluded; versions counted once.
- Used in: [Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition](../../reviews/across-speaker-articulatory-normalization-for-speaker-independent-silent-speech-recognition/), [Silent versus modal multi-speaker speech recognition from ultrasound and video](../../reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video/), [Speaker-independent Classification of Phonetic Segments from Raw Ultrasound in Child Speech](../../reviews/speaker-independent-classification-of-phonetic-segments-from-raw-ultrasound-in-child-speech/), [Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network](../../reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm/)

## articulatory-signal-training-augmentation

- Table: [`articulatory-signal-training-augmentation.csv`](articulatory-signal-training-augmentation.csv) (1526 slot-filled, 197 pattern match, usual design in 3, 7 read in full)
- Inclusion rule: Speech decoders (recognition, classification or synthesis) whose input is an articulatory or muscle signal (EMA, permanent-magnet articulography, surface or intramuscular EMG, ultrasound tongue imaging, radar, active acoustic sensing, strain, vibration or contact sensors) and that perturb their real training recordings to enlarge or regularize the training set (time masking, dimension or channel masking, additive noise, amplitude or duration scaling, time shift or warp). Boundary: lip-video-only and neural recordings belong to their own topic tables; augmenting only the audio or text target, an intermediate acoustic representation, or test inputs is excluded; synthetic signals from speech or text, augmentation named only as future work, non-decoders and reviews are excluded; records without source text are listed and excluded from the count; versions of one study count once. Timing by first-public month against the target (2022-09): prior before 2022-03, [concurrent] 2022-03 to 2023-03, [later] after.
- Used in: [Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees](../../reviews/data-augmentation-for-end-to-end-silent-speech-recognition-for-laryngectomees/)

| Paper | Year | Evidence |
| --- | --- | --- |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  |  |
| Manipulation of oral cancer speech using neural articulatory synthesis | 2022 |  |
| Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency |  |  |
| Robust Dual-Modal Speech Keyword Spotting for XR Headsets | 2024 |  |
| Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones |  |  |
| SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading |  |  |
| Soft Active EMG Interface for Machine Learning-Enabled Silent Speech Recognition |  |  |
| doi-10.1038-s41528-024-00315-1 |  |  |
| doi-10.1109-tim.2025.3583386 |  |  |
| M2SILENT: Enabling Multi-user Silent Speech Interactions via Multi-directional Speakers in Shared Spaces |  |  |
| doi-10.18653-v1-2025.acl-short.56 |  |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model | 2025 |  |
| doi-10.3390-vibration5040041 | 2022 |  |
| Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise | 2026 |  |
| SSR7000: A Synchronized Corpus of Ultrasound Tongue Imaging for End-to-End Silent Speech Recognition |  |  |
| Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees | 2022 |  |
| Data Augmentation for End-to-End Silent Speech Recognition for Laryngectomees |  |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Corpus | 2017 |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary | 2017 |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary | 2017 |  |
| End-to-End Deep Learning Speech Recognition Model for Silent Speech Challenge | 2020 |  |
| End-to-End Deep Learning Speech Recognition Model for Silent Speech Challenge |  |  |
| Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models | 2024 |  |
| NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models | 2025 |  |
| NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models |  |  |
| Towards Robust Ultrasound-based Silent Speech Recognition: Learning Physics-Aware and Context-Rich Representations | 2026 |  |
| SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces | 2026 |  |
| SSR7000: A Synchronized Corpus of Ultrasound Tongue Imaging for End-to-End Silent Speech Recognition | 2022 |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model | 2025 |  |
| Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise | 2026 |  |
| Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noisy Environments | 2026 |  |
| Prediction of Voice Fundamental Frequency and Intensity from Surface Electromyographic Signals of the Face and Neck | 2022 |  |

## articulatory-speech-model-speaker-session-adaptation

- Table: [`articulatory-speech-model-speaker-session-adaptation.csv`](articulatory-speech-model-speaker-session-adaptation.csv) (1526 slot-filled, 93 pattern match, usual design in 17, 5 read in full)
- Inclusion rule: Models that map a non-acoustic speech signal (ultrasound, EMA or PMA, EMG, lip video, other wearable sensors) to speech, text or articulatory output and adapt a trained model to a new speaker or recording session with target data, reporting an unadapted or full-retraining comparison; classified by what is adapted (whole network, a layer subset, an input-space transform, or an input prompt/padding/embedding). Boundary: acoustic-only systems, speaker-independent training without an adaptation step, neural-recording calibration, tongue-contour tracking and reviews are excluded; versions counted once.
- Used in: [Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks](../../reviews/adaptation-of-tongue-ultrasound-based-silent-speech-interfaces-using-spatial-transformer-networks/), [Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography](../../reviews/direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography/), [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../../reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/)

## audio-only-decoder-pretraining

- Table: [`audio-only-decoder-pretraining.csv`](audio-only-decoder-pretraining.csv) (1526 slot-filled, 30 pattern match, usual design in 9, 3 read in full)
- Inclusion rule: Studies that synthesize speech from a non-acoustic signal (video, ultrasound, EMG, articulography, neural recordings) and pre-train the speech-generating part of the model (decoder, generator or speech autoencoder) on speech data without the non-acoustic signal, then transfer it into the signal-to-speech model. Boundary: an off-the-shelf pretrained vocoder used alone is counted separately (pretrained_vocoder_only), encoder-side self-supervised pre-training on the non-acoustic signal belongs to M03 self-supervised-pretraining, audio-visual paired pre-training (VoxCeleb2) is counted separately, knowledge distillation into a visual encoder belongs to M02 audio-knowledge-transfer-to-video; full-text design counts are pattern matches (upper bounds, mentions included); versions counted once.
- Used in: [Large-scale unsupervised audio pre-training for video-to-speech synthesis](../../reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis/), [TaLNet: Voice Reconstruction from Tongue and Lip Articulation with Transfer Learning from Text-to-Speech Synthesis](../../reviews/talnet-voice-reconstruction-from-tongue-and-lip-articulation-with-transfer-learning-from-text-to-spe/), [VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion](../../reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion/)

## audio-only-speech-corpus-in-non-acoustic-recognizer-training

- Table: [`audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv`](audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv) (1526 slot-filled, 23 pattern match, usual design in 1254, 2 read in full)
- Inclusion rule: Text decoders of the setting population whose training set includes transcribed speech audio that has no recording of the non-acoustic signal (for example LibriSpeech, TED-LIUM, Common Voice), entering through a shared encoder or decoder, joint training, or pre-training of the recognizer. Boundary: corpora used only to train an external language model, an off-the-shelf ASR used only to pseudo-label recorded signal data, and generation of synthetic signal data from audio (counted separately) are excluded; versions of one study count once.
- Used in: [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../../reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/), [A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer](../../reviews/a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer/), [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../../reviews/av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/), [OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment](../../reviews/opensr-open-modality-speech-recognition-via-maintaining-multi-modality-alignment/), [VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning](../../reviews/vatlm-visual-audio-text-pre-training-with-unified-masked-prediction-for-speech-representation-learni/)

## audio-visual-self-supervised-pretraining-for-lip-reading

- Table: [`audio-visual-self-supervised-pretraining-for-lip-reading.csv`](audio-visual-self-supervised-pretraining-for-lip-reading.csv) (1526 slot-filled, 123 pattern match, usual design in 15, 5 read in full)
- Inclusion rule: Lip-reading systems whose visual encoder is pre-trained with a self-supervised objective on unlabelled video or audio-visual data (no transcripts or word labels) and then evaluated on visual-only speech recognition, classified by pretraining objective: masked prediction of audio-derived discrete units, regression to teacher or audio features, audio-visual or visual contrastive learning, pixel-level masked reconstruction. Boundary: AVSR-only evaluation, label-supervised contrastive training, auxiliary losses during supervised training, reuse of a released checkpoint without a new objective, and tongue-ultrasound input are excluded; versions merge by title.
- Used in: [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../../reviews/audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/), [Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition](../../reviews/learning-contextually-fused-audio-visual-representations-for-audio-visual-speech-recognition/), [SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations](../../reviews/synclipmae-contrastive-masked-pretraining-for-audio-visual-talking-face-representation/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Perfect match: Improved cross-modal embeddings for audio-visual synchronisation |  |  |
| Contrastive Learning of Global-Local Video Representations |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer (u-HuBERT) | 2022 |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning |  |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data |  |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs | 2024 |  |
| arxiv-2510.10069 | 2026 |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| LiRA: Learning Visual Speech Representations from Audio Through Self-Supervision | 2021 |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision | 2021 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Jointly Learning Visual and Auditory Speech Representations from Raw Data |  |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| Is Lip Region-of-Interest Sufficient for Lipreading? |  |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping |  |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping | 2023 |  |

## avsr-corrupted-input-pretraining

- Table: [`avsr-corrupted-input-pretraining.csv`](avsr-corrupted-input-pretraining.csv) (152 slot-filled, 349 pattern match, usual design in 242, 3 read in full)
- Inclusion rule: AVSR and lip-reading decoders whose study record names audio-visual speech recognition (349 unique studies matched by pattern on the study record; the target, non-decoders and duplicate records excluded; 321 included: 245 prior, 48 [concurrent], 23 [later], 5 date unresolved); each labelled by whether the study pretrains its audio-visual representation on corrupted input (noise added to audio, occlusion or noise added to video) and whether clean targets are predicted from the corrupted input. Corruption used only at fine-tuning, enhancement front ends and borrowed checkpoints do not count.
- Used in: [Scalable Frameworks for Real-World Audio-Visual Speech Recognition](../../reviews/scalable-frameworks-for-real-world-audio-visual-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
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

## avsr-corrupted-input-self-supervised-pretraining

- Table: [`avsr-corrupted-input-self-supervised-pretraining.csv`](avsr-corrupted-input-self-supervised-pretraining.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: AVSR decoders named in the title or study record (systems that output a transcript from audio and video; surveys, datasets without a decoder, perception, voice-activity, visual-only, separation-only and synthesis studies removed; versions merged by title), every audio-visual recogniser the target cites added (AV-HuBERT, u-HuBERT, RAVEn, AVFormer added on that basis), target excluded; dated by first public month against 2024-10 (OpenReview submission of the ICLR 2025 paper; arXiv:2504.18539 followed in 2025-04): prior before 2024-04, [concurrent] 2024-04 to 2025-04. Each study labelled for (a) corruption of the video input in training (occlusion patches, blur, pixel or Gaussian noise, pixelation), separately for supervised training and self-supervised pre-training; (b) self-supervised pre-training whose student sees a corrupted input while its targets come from the clean input; (c) unimodal targets of the other modality (cross-modal targets) in self-supervised pre-training. Boundary: frame masking (zeroing, learned mask embeddings, noise or substituted segments in place of masked frames), crop, flip, modality dropout and corruption at test only do not count; related-work mentions do not count.
- Used in: [Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation](../../reviews/multi-task-corrupted-prediction-for-learning-robust-audio-visual-speech-representation/)

## avsr-discriminative-hmm-training

- Table: [`avsr-discriminative-hmm-training.csv`](avsr-discriminative-hmm-training.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: The same dated population as the stream-weight topic for this review (24 audio-visual recognizers first public before 2000-04; [concurrent] 2000-04 to 2001-04), each labelled for how the audio and visual classifiers are trained: HMMs with a discriminative criterion (MCE/GPD, MMI, corrective training), HMMs with no discriminative criterion described (maximum-likelihood or Viterbi re-estimation), or neural-network classifiers (trained by back-propagation); unclassified when no description is available. Boundary: discriminative training of the stream weights alone does not count as discriminative HMM training; neural classifiers are counted separately, not as discriminatively trained HMMs. Visual-only lip-readers (for example the group's 1998 Tulips1 system, isca-vanegas98_icslp, maximum-likelihood HMMs) are outside the boundary.
- Used in: [Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights](../../reviews/audio-visual-speech-recognition-using-mce-based-hmms-and-model-dependent-stream-weights/)

| Paper | Year | Evidence |
| --- | --- | --- |
| On the Integration of Auditory and Visual Parameters in an HMM-based ASR | 1996 |  |
| Audio visual speech recognition and segmental master slave HMM | 1997 |  |
| isca-berthommier01-srs | 2001 |  |
| isca-cox97_avsp | 1997 |  |
| See me, hear me: integrating automatic speech recognition and lip-reading | 1994 |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition | 2001 |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system | 2000 |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition | 2001 |  |
| isca-jourlin97_avsp | 1997 |  |
| isca-krone97_avsp | 1997 |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition | 2001 |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition | 1996 |  |
| isca-matthews98_avsp | 1998 |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| isca-patterson01_avsp | 2001 |  |
| Stream confidence estimation for audio-visual speech recognition | 2000 |  |
| AUTOMATIC SPEECHREADING OF IMPAIRED SPEECH | 2001 |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans | 2001 |  |
| isca-potamianos97_avsp | 1997 |  |
| isca-rogozan97_avsp | 1997 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Channel Separability in the Audio-Visual Integration of Speech: A Bayesian Approach | 1996 |  |
| Robust Sensor Fusion: Analysis and Application to Audio Visual Speech Recognition | 1998 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| A neural network lipreading system for improved speech recognition | 1992 |  |
| Bimodal sensor integration on the example of speech-reading | 1993 |  |
| Adaptive bimodal sensor fusion for automatic speechreading | 1996 |  |
| Computer lipreading for improved accuracy in automatic speech recognition | 1996 |  |
| Adaptive fusion of acoustic and visual sources for automatic speech recognition | 1998 |  |
| Comparing models for audiovisual fusion in a noisy-vowel recognition task | 1999 |  |
| Audio-visual speech modeling for continuous speech recognition | 2000 |  |
| Optimal weighting of posteriors for audio-visual speech recognition | 2001 |  |
| Improved bimodal speech recognition using tied-mixture HMMs and 5000 word audio-visual synchronous database (Nakamura, Nagai, Shikano, Eurospeech 1997, doi:10.21437/Eurospeech.1997-464) | 1997 |  |
| Discriminative training of HMM stream exponents for audio-visual speech recognition (Potamianos, Graf, ICASSP 1998, doi:10.1109/ICASSP.1998.679695) | 1998 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition | 2000 |  |

## avsr-pretrained-audio-recognizer-extension

- Table: [`avsr-pretrained-audio-recognizer-extension.csv`](avsr-pretrained-audio-recognizer-extension.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: AVSR studies of one filtered population (349 unique studies naming audio-visual speech recognition in title or record text; the target and 34 surveys, corpora, datasets, benchmarks or perception studies excluded, leaving 314; 173 first public before 2024-08), labelled from every main-text passage that names a pretrained audio-only model (Whisper, wav2vec 2.0, HuBERT, BEST-RQ, OWSM, a pretrained or off-the-shelf ASR model): does the recogniser reuse a model pretrained on audio alone, and if so is that model trained further together with the visual stream or kept frozen while added modules are trained. Boundary: a pretrained model used only to transcribe or filter training data, named only in related work or the reference list, or an audio-visual self-supervised model trained from scratch is excluded from the count; every AVSR work the target cites is decided, AVFormer (outside the population, scene video rather than lips) included; versions count once.
- Used in: [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../../reviews/adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/), [AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation](../../reviews/av-transpeech-audio-visual-robust-speech-to-speech-translation/), [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../../reviews/avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/), [Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system](../../reviews/labeling-audio-visual-speech-corpora-and-training-an-ann-hmm-audio-visual-speech-recognition-system/), [Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications](../../reviews/noise-robust-multimodal-audio-visual-speech-recognition-system-for-speech-based-interaction-appl/), [Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models](../../reviews/self-supervised-adaptive-av-fusion-module-for-pre-trained-asr-models/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords | 2024 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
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
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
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
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Conformers are All You Need for Visual Speech Recognition |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
| OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition |  |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition |  |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading |  |  |
| A Unified Framework for Modality-Agnostic Deepfakes Detection |  |  |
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
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition |  |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Learn2Talk: 3D Talking Face Learns from 2D Talking Face |  |  |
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
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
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
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition |  |  |
| arxiv-2510.10069 | 2026 |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses |  |  |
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
| Robust LLM-based AVSR with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
| HumanOmni-Speaker: Identifying Who said What and When |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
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
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| arxiv-2609.10394 |  |  |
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
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan: Implications for Audiovisual Integration | 2016 |  |
| Bluetooth Coupling in Hearing Aids: Effect on Audiovisual Speech Recognition and Quality Rating of Compressed Speech in Older Individuals with Sloping Hearing Loss | 2022 |  |
| A Deep Neural Network Model of Audiovisual Speech Recognition Reports the McGurk Effect | 2025 |  |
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
| Multisensory Integration-Attention Trade-Off in Cochlear-Implanted Deaf Individuals | 2021 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT | 2023 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Future Speech Interfaces with Sensors and Machine Intelligence | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| The self-advantage in visual speech processing enhances audiovisual speech recognition in noise | 2015 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2025 |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| Intermodal Timing Cues for Audio-Visual Speech Recognition | 2004 |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Intermodal timing cues for audio-visual speech recognition | 2004 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired | 2026 |  |
| Missingness-resilient Video-enhanced Multimodal Disfluency Detection | 2024 |  |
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
| Audio visual speech recognition and segmental master slave HMM |  |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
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
| Optimizing Latency for Online Video Captioning Using Audio-Visual Transformers | 2021 |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| isca-huang09b_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Language-Guided Contrastive Audio-Visual Masked Autoencoder with Automatically Generated Audio | 2025 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition | 2022 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| Incorporating visual information for spoken term detection | 2015 |  |
| isca-karpov10 |  |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment | 2014 |  |
| Speech Estimation in Non-Stationary Noise Environments Using Timing Structures between Mouth Movements and Sound Signals | 2010 |  |
| AVCap: Leveraging Audio-Visual Features as Text Tokens for Captioning | 2024 |  |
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
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| An agent-based framework for auditory-visual speech investigation | 2005 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition |  |  |
| The role of audio-visual integration in the time course of phonetic encoding in self-supervised | 2025 |  |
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
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models | 1999 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| Dynamical predictive coding with reservoir computing performs noise-robust multi-sensory speech recognition | 2024 |  |
| Relationships Between Hearing Status, Cognitive Abilities, and Reliance on Visual and Contextual Cues | 2024 |  |
| A Deep Neural Network Model of Audiovisual Speech Recognition Reports the McGurk Effect | 2025 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2026 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2026 |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan | 2017 |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan: Implications for Audiovisual Integration | 2016 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devic | 2023 |  |
| Audio-visual speech and gesture recognition by sensors of mobile devices | 2023 |  |
| Early evoked brain activity underlies auditory and audiovisual speech recognition deficits in schizophrenia | 2021 |  |
| The Natural Statistics of Audiovisual Speech | 2009 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |

## avsr-self-supervised-and-noise-augmented-training

- Table: [`avsr-self-supervised-and-noise-augmented-training.csv`](avsr-self-supervised-and-noise-augmented-training.csv) (1526 slot-filled, 349 pattern match, usual design in 141, 4 read in full)
- Inclusion rule: Studies whose ledger names audio-visual speech recognition (AVSR) (the 349-study population of M06/avsr-audio-stream-input-representation), classified by the training regime their full text names: self-supervised pre-training (masked prediction, HuBERT/wav2vec-type, contrastive, unlabelled audio-visual data), noise added during training, and noise added during pre-training. Boundary: a study counts under every regime its text names (upper bound, related-work mentions included); for the state at the target's time only studies dated before 2022-01 count (year from the ledger, month from the arXiv id; ISCA ids give the year); visual-only lip reading without an audio stream is out; versions count once by key.
- Used in: [Cocktail-Party Audio-Visual Speech Recognition](../../reviews/cocktail-party-audio-visual-speech-recognition/), [Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition](../../reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition/), [Recurrent Neural Network Transducer for Audio-Visual Speech Recognition](../../reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition/), [Robust Self-Supervised Audio-Visual Speech Recognition](../../reviews/robust-self-supervised-audio-visual-speech-recognition/), [Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring](../../reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling/)

## avsr-speaker-embedding-conditioning

- Table: [`avsr-speaker-embedding-conditioning.csv`](avsr-speaker-embedding-conditioning.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: AVSR decoders whose record names audio-visual speech recognition, merged by title and version, target excluded, dated against 2026-09 (Interspeech 2026): prior before 2026-03, [concurrent] 2026-03 to 2027-03; 270 unique studies (235 prior, 32 [concurrent], 3 date unresolved; Interspeech 2026 papers counted as [concurrent]), including the recogniser the target cites in its related work (isca-li24v-multichannelav). Each study labelled from every main-text passage matching x-vector, i-vector, d-vector, ECAPA, speaker embedding, speaker code or speaker adaptation: is the recogniser conditioned at use time on a speaker embedding computed from the signal (i-vector, x-vector, ECAPA or a learned identity vector). Boundary: speaker adaptation by transforms or speaker-dependent parameters (MLLR, MAP, fMLLR, LHUC, SAT) is labelled separately; embeddings used only for diarization or speaker verification, related-work mentions and reference entries are excluded.
- Used in: [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../../reviews/adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/), [Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments](../../reviews/speaker-targeted-audio-visual-models-for-speech-recognition-in-cocktail-party-environments/)

## avsr-stream-weight-setting

- Table: [`avsr-stream-weight-setting.csv`](avsr-stream-weight-setting.csv) (7345 slot-filled, 1011 pattern match, usual design in 15, 7 read in full)
- Inclusion rule: Same population as the M06 topic, each labelled for how the audio and video stream weights are set: automatically or by training (reliability measure, SNR mapping, discriminative training), manually or by grid per condition, or none (feature concatenation or fixed weights); not stated when the text does not say.
- Used in: [A hybrid ANN/HMM audio-visual speech recognition system](../../reviews/a-hybrid-ann-hmm-audio-visual-speech-recognition-system/), [Adaptive Decision Fusion for Audio-Visual Speech Recognition](../../reviews/adaptive-decision-fusion-for-audio-visual-speech-recognition/), [Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights](../../reviews/audio-visual-speech-recognition-using-mce-based-hmms-and-model-dependent-stream-weights/), [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../../reviews/audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/), [Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition](../../reviews/comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec/), [Medium vocabulary continuous audio-visual speech recognition](../../reviews/medium-vocabulary-continuous-audio-visual-speech-recognition/), [Stream weight optimization of speech and lip image sequence for audio-visual speech recognition](../../reviews/stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition/), [Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition](../../reviews/viseme-dependent-weight-optimization-for-chmm-based-audio-visual-speech-recognition/), [Word-dependent acoustic-labial weights in HMM-based speech recognition](../../reviews/word-dependent-acoustic-labial-weights-in-hmm-based-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| On the Integration of Auditory and Visual Parameters in an HMM-based ASR | 1996 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition | 2000 |  |
| Audio visual speech recognition and segmental master slave HMM | 1997 |  |
| isca-berthommier01-srs | 2001 |  |
| isca-cox97_avsp | 1997 |  |
| Lip-reading based on a fully automatic statistical model | 2002 |  |
| See me, hear me: integrating automatic speech recognition and lip-reading | 1994 |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| isca-goecke05_avsp | 2005 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition | 2001 |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system | 2000 |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition | 2001 |  |
| DCT-based video features for audio-visual speech recognition | 2002 |  |
| isca-heckmann03_avsp | 2003 |  |
| isca-hong04_koreanvowel | 2004 |  |
| isca-huang03_avsp | 2003 |  |
| isca-huang05d_interspeech | 2005 |  |
| isca-huang05e_interspeech |  |  |
| isca-jourlin97_avsp | 1997 |  |
| isca-krone97_avsp | 1997 |  |
| isca-liu02_icslp | 2002 |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition | 2001 |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition | 2002 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| Speech recognition using motion based lipreading | 2004 |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition | 1996 |  |
| isca-matthews98_avsp | 1998 |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights | 2000 |  |
| isca-patterson01_avsp | 2001 |  |
| Stream confidence estimation for audio-visual speech recognition | 2000 |  |
| AUTOMATIC SPEECHREADING OF IMPAIRED SPEECH | 2001 |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans | 2001 |  |
| Audio-Visual Speech Recognition in Challenging Environments | 2003 |  |
| isca-potamianos97_avsp | 1997 |  |
| isca-rogozan97_avsp | 1997 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| isca-shdaifat05_interspeech | 2005 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Medium vocabulary continuous audio-visual speech recognition | 2002 |  |
| isca-yoshinaga03_avsp | 2003 |  |
| Channel Separability in the Audio-Visual Integration of Speech: A Bayesian Approach | 1996 |  |
| Robust Sensor Fusion: Analysis and Application to Audio Visual Speech Recognition | 1998 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |

## brain-encoder-self-supervised-pretraining-for-text-decoding

- Table: [`brain-encoder-self-supervised-pretraining-for-text-decoding.csv`](brain-encoder-self-supervised-pretraining-for-text-decoding.csv) (1526 slot-filled, 688 pattern match, usual design in 32, 3 read in full)
- Inclusion rule: The brain-signal language-decoder population of the published brain-text tables (any recording modality; multi-word language output; versions merged). Design compared: whether the brain encoder is pre-trained with a self-supervised objective (masked signal or token reconstruction, contrastive or other label-free objective), on the task data or on other brain recordings, before supervised text decoding. Boundary: a pretrained speech, image or language model used only on the stimulus or output side does not count; supervised transfer from another participant's labelled data does not count; a reconstruction loss trained jointly with the task loss (Krishna et al. 2020 constrained VAE) is not pre-training. Novelty boundary: language decoders, because EEG self-supervised pre-training (BENDR 2021, MAEEG 2022) was public earlier outside them. prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11 (target first public 2024-05, arXiv v1); [later] after 2024-11.
- Used in: [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../../reviews/brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/), [EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer](../../reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer/)

## brain-to-text-benchmark-encoder-pretraining

- Table: [`brain-to-text-benchmark-encoder-pretraining.csv`](brain-to-text-benchmark-encoder-pretraining.csv) (1526 slot-filled, 14 pattern match, usual design in 5, 7 read in full)
- Inclusion rule: Sentence decoders from intracortical recordings scored on the Brain-to-Text '24 or '25 hidden-label holdouts, or the benchmark baseline scored there, first public before 2025-05 (prior to the target's ±6-month window); reviews, competition descriptions, non-invasive, synthesis-only and analysis papers are excluded; versions of one study count once. Boundary: cross-subject and cross-species foundation models for motor decoding (NDT, POYO, cited in Sec. 2 of the target) and the concurrent POSSM decode no sentences on this benchmark, so the topic compares designs on the same task and test set. Design compared: encoder trained only on the benchmark participant's recordings, or first pretrained on recordings from other participants, tasks or species (language-model pretraining does not count).
- Used in: [A cross-species neural foundation model for end-to-end speech decoding](../../reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |

## brain-to-text-benchmark-time-masking

- Table: [`brain-to-text-benchmark-time-masking.csv`](brain-to-text-benchmark-time-masking.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Sentence decoders from intracortical recordings scored on the Brain-to-Text '24 or '25 hidden-label holdouts, or the benchmark baseline scored there, first public before 2025-01; reviews, non-invasive, synthesis-only and analysis papers are excluded, and competition descriptions except for decoders they train and score themselves (the organisers' 8.00% model); versions of one study count once. Timing by first-public month against the target (arXiv v1, 2025-07): prior before 2025-01, [concurrent] 2025-01 to 2026-01, [later] after 2026-01. Design compared: input masking in encoder training: contiguous time masks covering a large share of each trial, random element masking (speckled masking or coordinated dropout), or none (the baseline white-noise and baseline-shift augmentation only); and whether the encoder is causal. Boundary: ECoG speech decoders that apply one temporal mask per trial (Metzger et al., cited in Sec. 2 of the target) decode no benchmark sentences and are named, not counted.
- Used in: [Time-masked transformers with lightweight test-time adaptation for neural speech decoding](../../reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |

## chronic-intracranial-speech-decoder-across-months

- Table: [`chronic-intracranial-speech-decoder-across-months.csv`](chronic-intracranial-speech-decoder-across-months.csv) (1526 slot-filled, 476 pattern match, usual design in 11, 6 read in full)
- Inclusion rule: Speech decoders (discrete classification, sequence decoding or synthesis) built from chronically implanted intracranial electrodes (ECoG, intracortical, sEEG) in people with paralysis or a speech impairment, offline or online, first public before 2025-09 (target first public 2026-03; [concurrent] 2025-09 to 2026-09); versions and multiple reports of one experiment merged by title. Excluded: acute or epilepsy-monitoring recordings, non-speech BCIs (cursor, click, handwriting, typing), neuroscience-only analyses, hardware, reviews, non-invasive and wearable signals. Classified by how the decoder meets later days: refit, retrained or adapted on the test day or evaluated within days; retrained on data accumulated over preceding sessions; one fixed decoder tested at least one month after its training data; and whether training windows taken at different times since implantation are compared on the same later test days. Boundary: offline replays count; non-speech long-term ECoG studies cited by the target (Pels 2019, Vansteensel 2024, Benabid 2019, Moly 2022) are excluded from the count.
- Used in: [Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study](../../reviews/stable-speech-bci-performance-during-slow-progression-of-als-a-longitudinal-ecog-study/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding |  |  |
| BrainWhisperer: Leveraging Large-Scale ASR Models for Neural Speech Decoding |  |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis |  |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text |  |  |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 |  |
| Jev Matches 7B Language Models for Speech-Neuroprosthesis Rescoring | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| doi-10.1038-s41591-026-04414-6 |  |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| An accurate and rapidly calibrating speech neuroprosthesis | 2024 |  |
| Stability of ECoG high gamma signals during speech and implications for a speech BCI system in an individual with ALS: a year-long longitudinal study | 2024 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria and locked-in syndrome | 2025 |  |
| Don't put words in my mouth: speech perception can falsely activate a brain-computer interface | 2025 |  |
| Slow Firing Single Units Are Essential for Optimal Decoding of Silent Speech | 2022 |  |
| Restoring brain-to-text communication in a person with dysarthria from pontine stroke using an intracortical brain-computer interface | 2026 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| Stability of ECoG high gamma signals during speech and implications for a speech BCI system | 2024 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2023 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: A pilot study with an ALS participant | 2024 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations | 2024 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Don2019t put words in my mouth: speech perception can falsely activate a brain-computer interface | 2025 |  |
| Dont put words in my mouth: speech perception can falsely activate | 2025 |  |
| An instantaneous voice-synthesis neuroprosthesis | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain–computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Stability of ECoG high gamma signals during speech and implications for a speech BCI system in an individual with ALS: a year-long longitudinal study | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages | 2024 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus | 2021 |  |

## code-switched-lip-reading-training-data

- Table: [`code-switched-lip-reading-training-data.csv`](code-switched-lip-reading-training-data.csv) (1526 slot-filled, 152 pattern match, usual design in 33, 2 read in full)
- Inclusion rule: Text decoders (recognition or translation) of lip video or audio-visual speech whose own experiments decode utterances in two or more languages, first public before 2026-03 (prior to the target, first public 2026-09); versions and duplicate reports of one study merged by title; every keyword candidate and every decoder the target cites gets a decision. Each included study is labelled by how its mixed-language material is obtained: one language per utterance (languages pooled, transferred or trained separately), recorded mixed-language utterances, or mixed-language utterances composed from monolingual clips. Boundary: lip-to-speech and audio-only systems are excluded; code-switching named only as a limitation or future work does not count as recorded mixed-language data unless the evaluated data contain it. Outside this collection: CSLR (Zhang et al. 2024, target ref. 15, recorded) and MultiVSR (Prajwal et al. 2025, target ref. 19, one language per utterance) are described in the text, not counted.
- Used in: [Cross-Lingual Compositional Learning for Code-Switched Lip Reading](../../reviews/cross-lingual-compositional-learning-for-code-switched-lip-reading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing | 2024 |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition | 2023 |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| ALIGNVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition | 2024 |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses |  |  |
| Multi-Dimensional Attention Networks for Robust Lipreading | 2026 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation | 2025 |  |
| E-commerce video & content understanding via vision: a comprehensive study on lip reading and visual speech recognition for enhanced shopping experience | 2026 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| doi-10.3390-app13116521 | 2023 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| LIP DECODER: Converting Lip Movements to Text Using NLP and Deep Learning | 2025 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| Bilingual corpus for AVASR using multiple sensors and depth information | 2011 |  |
| Cross-lingual Data Selection Using Clip-level Acoustic Similarity for Enhancing Low-resource Audiovisual | 2025 |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| E-commerce Video & Content Understanding via Vision: A Comprehensive Study on Lip Reading and Visual Speech Recognition for Enhanced Shopping Experience | 2026 |  |
| Learn an effective lip reading model without pains | 2020 |  |

## continuous-spanish-lipreading-training-regime

- Table: [`continuous-spanish-lipreading-training-regime.csv`](continuous-spanish-lipreading-training-regime.csv) (1526 slot-filled, 17 pattern match, usual design in 6, 6 read in full)
- Inclusion rule: Continuous (sentence-level) visual speech recognition systems that report a video-only word error or word recognition rate on any Spanish corpus (VLRF, LIP-RTVE, AV@CAR, CMU-MOSEAS Spanish, Multilingual TEDx or MuAViC Spanish), any year; design label = how the Spanish visual model is trained: on Spanish data only, by fine-tuning a pre-trained visual speech model, by self-supervised or automatically labelled multilingual pretraining, or with synthetic video. Boundary: audio-only or audio-visual Spanish rows without a video-only row, word-level classification, synthesis and translation, corpora without a decoder, surveys, human lipreading, Spanish mentioned only in related work; versions of one study count once; the target's cited Spanish end-to-end system without a record (Fernandez-Lopez and Sukno 2022, VLRF, about 72% WER) is counted as a prior trained on Spanish data only.
- Used in: [Evaluation of End-to-End Continuous Spanish Lipreading in Different Data Conditions](../../reviews/evaluation-of-end-to-end-continuous-spanish-lipreading-in-different-data-conditions/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database (FG 2017) |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild |  |  |
| Analysis of Visual Features for Continuous Lipreading in Spanish |  |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| Evaluation of End-to-End Continuous Spanish Lipreading in Different Data Conditions |  |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation | 2026 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| doi-10.1186-s13636-024-00345-7 | 2024 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Analysis of Visual Features for Continuous Lipreading in Spanish | 2021 |  |
| doi-10.3390-app13116521 | 2023 |  |
| Continuous lipreading based on acoustic temporal alignments | 2024 |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish | 2022 |  |
| LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild | 2022 |  |
| Comparing Speaker Adaptation Methods for Visual Speech Recognition for Continuous Spanish | 2023 |  |
| Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading | 2017 |  |

## cross-language-decoder-training

- Table: [`cross-language-decoder-training.csv`](cross-language-decoder-training.csv) (1526 slot-filled, 0 pattern match, usual design in 12, 4 read in full)
- Inclusion rule: Setting (one definition for both topics): decoders, recognizers or synthesizers of speech content, and classifiers of the language spoken, from non-acoustic or audio-visual input in the wiki whose own experiments decode two or more languages or transfer a decoder across languages; speech production only (attempted, mimed, silent, overt or read-aloud speech, lip video); decoders of listened speech are excluded as perception studies. Listened-speech decoders are excluded because the target claims articulatory representations in attempted speech; counted with them, the neural cross-language priors add Correia 2015 (in the ledger) and Correia 2014 (target ref. 68), with no verdict change. Acoustic-only systems are outside the ledger; acoustic language recognition already scores parallel language-dependent decoders with language models (PPRLM; Gauvain 2004, isca-gauvain04_interspeech). Boundary: acoustic-only input, perception or neuroscience studies without a decoder, reviews, datasets without a multilingual decoder, and mentions (term at most twice outside title and abstract) are excluded; versions counted once; target versions excluded; prior means first public before 2023-11-20, [concurrent] 2023-11-20 to 2024-11-20. Design compared: how training uses the other language: pretraining in one language then fine-tuning or adapting in another, joint multilingual training, zero-shot test in a language absent from training, or per-language training only. A study counts under every design it uses.
- Used in: [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../../reviews/a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/), [EEG decoding of spoken words in bilingual listeners: from words to language invariant semantic-conceptual representations](../../reviews/eeg-decoding-of-spoken-words-in-bilingual-listeners/), [Exploring Language Dependency in Ultrasound-to-Speech Synthesis](../../reviews/exploring-language-dependency-in-ultrasound-to-speech-synthesis/), [Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model](../../reviews/intuitive-multilingual-audio-visual-speech-recognition-with-a-single-trained-model/), [Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge](../../reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua/)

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

## cross-lingual-encoder-transfer-to-video-speech

- Table: [`cross-lingual-encoder-transfer-to-video-speech.csv`](cross-lingual-encoder-transfer-to-video-speech.csv) (1526 slot-filled, 468 pattern match, usual design in 43, 1 read in full)
- Inclusion rule: Include lip-reading, visual speech recognition and video-to-speech studies whose ledger names a non-English target language (Mandarin, Chinese, German, Korean, Spanish and others) or a multilingual or cross-lingual setting, and classify from the full text (reference list removed) whether the visual encoder is pretrained on English or other external data and then transferred, is an AV-HuBERT-family encoder, or is trained from scratch. Boundary: a study counts under every design its text names (upper bound; related-work mentions included); audio-only encoders excluded; versions counted once.
- Used in: [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../../reviews/a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/), [Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention](../../reviews/developing-a-kazakh-audio-visual-multimodal-speech-recognition-model-based-on-hierarchical-and-cross/), [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../../reviews/lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/)

## cross-subject-pooled-training

- Table: [`cross-subject-pooled-training.csv`](cross-subject-pooled-training.csv) (1526 slot-filled, 370 pattern match, usual design in 90, 4 read in full)
- Inclusion rule: Speech or language decoders from neural or other biosignals that train one model on data pooled across participants, with or without participant-specific layers or embeddings. Boundary: a per-participant model that only reports results averaged over participants is excluded; transfer by fine-tuning from another participant counts; versions of one study count once.
- Used in: [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../../reviews/a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/), [A cross-species neural foundation model for end-to-end speech decoding](../../reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/), [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../../reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/), [Brain2Word: Decoding Brain Activity for Language Generation](../../reviews/brain2word-decoding-brain-activity-for-language-generation/), [Decoding speech perception from non-invasive brain recordings](../../reviews/decoding-speech-perception-from-non-invasive-brain-recordings/), [Few-Shot Cross-Subject Intracortical Speech Decoding Using the Shared Response Model](../../reviews/few-shot-cross-subject-intracortical-speech-decoding-using-the-shared-response-model/), [Machine translation of cortical activity to text with an encoder-decoder framework](../../reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework/), [Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding](../../reviews/multi-subject-pretraining-enables-short-calibration-personalization-for-closed-corpus-surface-emg-speech-decoding/), [MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding](../../reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding/), [Neural Decoding of Overt Speech from ECoG Using Vision Transformers and Contrastive Representation Learning](../../reviews/neural-decoding-of-overt-speech-from-ecog-using-vision-transformers-and-contrastive-representation-l/), [Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration](../../reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration/), [Towards Unified Neural Decoding with Brain Functional Network Modeling](../../reviews/towards-unified-neural-decoding-with-brain-functional-network-modeling/), [Transformer-based neural speech decoding from surface and depth electrode signals](../../reviews/transformer-based-neural-speech-decoding-from-surface-and-depth-electrode-signals/), [Zero-Shot Imagined Speech Decoding via Imagined-to-Listened MEG Mapping](../../reviews/zero-shot-imagined-speech-decoding-via-imagined-to-listened-meg-mapping/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding | 2026 | Sec. 3.2 |

## cued-speech-auxiliary-alignment-losses

- Table: [`cued-speech-auxiliary-alignment-losses.csv`](cued-speech-auxiliary-alignment-losses.csv) (1526 slot-filled, 44 pattern match, usual design in 13, 5 read in full)
- Inclusion rule: Systems classified by the training objective: HMM training; one sequence loss on the final layer; final-layer CTC plus distillation from an audio teacher; extra CTC or distillation terms on non-output representations; segment-level classifiers; CTC on short-term temporal-convolution posteriors with a KL term to the long-term posteriors. Population: automatic cued speech recognition systems (hand cues, lips or both, from video to phonemes, syllables or words) first public before 2025-02; cue synthesis, perception and neuroimaging studies, temporal segmentation without recognition and system definitions are excluded; versions count once; first public within six months of 2025-08 is concurrent.
- Used in: [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../../reviews/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/), [Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition](../../reviews/cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Re-synchronization using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition |  |  |
| Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition | 2021 |  |
| An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech |  |  |
| Multistream neural architectures for cued-speech recognition using a pre-trained visual feature extractor and constrained CTC decoding |  |  |
| Cross-Modal Mutual Learning for Cued Speech Recognition | 2022 |  |
| A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus |  |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding |  |  |
| Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| Automatic Recognition of Gesture Identity and Onset of Cued-Speech | 2023 |  |
| AUTOMATIC RECOGNITION OF GESTURE IDENTITY AND ONSET OF CUED-SPEECH | 2024 |  |
| isca-aboutabit06_interspeech |  |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus | 2023 |  |
| Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects | 2009 |  |
| isca-heracleous09_interspeech |  |  |
| Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach | 2018 |  |
| Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach | 2018 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and transformers | 2023 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding | 2023 |  |

## cued-speech-federated-training

- Table: [`cued-speech-federated-training.csv`](cued-speech-federated-training.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Recognisers classified by where training happens: one model trained on data pooled at one site; or federated training, one client per data owner with only model parameters or gradients exchanged. Population: automatic cued speech recognition systems (hand cues, lips or both, from video to phonemes, syllables, characters or words) first public before 2023-02; cue synthesis, perception and neuroimaging studies, temporal segmentation without recognition and system definitions are excluded; versions count once; first public within six months of 2023-08 is concurrent, later ones are later. Across the whole collection, every work whose main text matches federated or decentralised is also decided: included only if it trains a speech, lip or neural decoder across clients without pooling the data.
- Used in: [Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation](../../reviews/cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Re-synchronization using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition |  |  |
| Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition | 2021 |  |
| An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech |  |  |
| Multistream neural architectures for cued-speech recognition using a pre-trained visual feature extractor and constrained CTC decoding |  |  |
| Cross-Modal Mutual Learning for Cued Speech Recognition | 2022 |  |
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context | 2008 |  |
| Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects | 2009 |  |
| Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach | 2018 |  |

## curriculum-ordering-in-lip-reading

- Table: [`curriculum-ordering-in-lip-reading.csv`](curriculum-ordering-in-lip-reading.csv) (1526 slot-filled, 31 pattern match, usual design in 9, 5 read in full)
- Inclusion rule: Lip-reading / VSR / AVSR decoders of the shared population that order or stage training samples by a curriculum; design compared: order by utterance length (words or short sentences first) against order by sample difficulty or a model's confidence. Boundary: noise or SNR curricula of enhancement systems, mentions of curricula not used, and the word 'curriculum' in other senses are excluded on reading; versions once.
- Used in: [Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading](../../reviews/learning-from-the-master-distilling-cross-modal-advanced-knowledge-for-lip-reading/)

## eeg-imagined-speech-inter-network-distillation

- Table: [`eeg-imagined-speech-inter-network-distillation.csv`](eeg-imagined-speech-inter-network-distillation.csv) (7345 slot-filled, 179 pattern match, usual design in 62, 2 read in full)
- Inclusion rule: Population: same as the M06 topic of this review (scalp-EEG decoders of imagined, inner, covert or silent speech (any output: class labels, text or audio; EEG alone or fused with EMG or fMRI), merged by title into studies). Design compared: training in which one network (a teacher, a global branch or other ensemble members) supervises another through a distillation loss on its outputs, against training on the class labels only. Boundary: pretraining or transfer from other data without a distillation loss does not count; distillation mentioned only in related work does not count; versions count once. prior = first public before 2025-07-29; [concurrent] 2025-07-29 to 2026-07-29; [later] after 2026-07-29 (target first public 2026-01-29, arXiv v1).
- Used in: [BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding](../../reviews/brainstack-neuro-moe-with-functionally-guided-expert-routing-for-eeg-based-language-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The Performance of a Lip-Sync Imagery Model... (Naebi & Feng) | 2023 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI | 2024 |  |
| Simulation Experiment of BCI Based on Imagined Speech EEG Decoding |  |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets | 2020 |  |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| Toward asynchronous EEG-based BCI: Detecting imagined words segments in continuous EEG signals |  |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder |  |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals | 2022 |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| Inner speech recognition through electroencephalographic signals |  |  |
| Towards Neural Decoding of Imagined Speech based on Spoken Speech |  |  |
| NeuroTalk: Towards Voice Reconstruction from EEG during Imagined Speech | 2023 |  |
| Towards Voice Reconstruction from EEG during Imagined Speech |  |  |
| Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models |  |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG | 2023 |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG |  |  |
| Neural Speech Embeddings for Speech Synthesis Based on Deep Generative Networks |  |  |
| Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals | 2024 |  |
| Towards unified neural decoding of perceived, spoken and imagined speech from EEG signals | 2024 |  |
| Neuro-structure based electroencephalography decoding and understanding of speech and emotion | 2024 |  |
| Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals | 2024 |  |
| Imagined Speech and Visual Imagery as Intuitive Paradigms for Brain-Computer Interfaces | 2024 |  |
| Towards Personalized Brain-Computer Interface Application Based on Endogenous EEG Paradigms | 2024 |  |
| EEG-based Mental Imagery Task Adaptation via Ensemble of Weight-Decomposed Low-Rank Adapters | 2024 |  |
| Towards Dynamic Neural Communication and Speech Neuroprosthesis Based on Viseme Decoding |  |  |
| Transfer learning for covert speech classification using EEG Hilbert envelope and temporal fine structure | 2025 |  |
| Transfer Learning for Covert Speech Classification Using EEG Hilbert Envelope and Temporal Fine Structure |  |  |
| Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer |  |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| Decoding non-invasive brain activity with novel deep-learning approaches |  |  |
| Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication | 2025 |  |
| Toward practical BCI: a real-time wireless imagined speech EEG decoding system | 2025 |  |
| Toward Practical BCI: A Real-time Wireless Imagined Speech EEG Decoding System | 2025 |  |
| Toward Practical BCI: A Real-time Wireless Imagined Speech EEG Decoding System |  |  |
| CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding | 2025 |  |
| CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding | 2025 |  |
| MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding |  |  |
| MultiDiffNet: A Unified Diffusion Framework for Generalizable Brain Decoding | 2025 |  |
| EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG | 2025 |  |
| EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG | 2025 |  |
| NeuroSketch: A Practical Design Recipe for Neural Decoding | 2025 |  |
| EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG |  |  |
| EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG | 2025 |  |
| BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding | 2026 |  |
| EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Does EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture | 2026 |  |
| Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding | 2026 |  |
| EEG-PRIME: Prototype-Aligned Representation Learning with Multi-Level Conditioning for EEG Decoding |  |  |
| Decoding silent reading from non-invasive EEG | 2026 |  |
| A Transparent Baseline for Subject-Independent Imagined Speech EEG Decoding | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG |  |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG | 2026 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI | 2022 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system | 2022 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques |  |  |
| ArEEG: an Open-Access Arabic Inner Speech EEG Dataset | 2025 |  |
| An EEG-based Imagined Speech Database for comparing Paradigm Designs | 2025 |  |
| A Dataset with Bilingual TV Commands for Silent Speech Interfaces Using Electroencephalographic Signals | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| Exploring inter-trial coherence for inner speech classification in EEG-based brain-computer interface |  |  |
| Large-scale training data enhances silent speech decoding with around-ear EEG |  |  |
| Classification of Visual Imagery and Imagined Speech EEG based Brain Computer Interfaces using 1D Convolutional Neural Network | 2024 |  |
| Imagined Speech Reconstruction with 3D Neural Metabolism and Large Language Model Integration | 2025 |  |
| Towards decoding inner speech from EEG and MEG | 2025 |  |
| Decoding Imagined Speech From EEG Using Transfer Learning |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| EEG-based Neural Representation and Decoding of Imagined Phonemes | 2025 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2025 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| Towards Voice Reconstruction from EEG during Imagined Speech | 2023 |  |
| Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM) | 2022 |  |
| Inner Speech Classification Using Deep Learning Techniques for EEG-Based Brain-Computer Interfaces | 2026 |  |
| Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework | 2026 |  |
| A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS | 2026 |  |
| A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS | 2026 |  |
| Electroencephalogram (EEG) Based Imagined Speech Decoding and Recognition | 2019 |  |
| Decoding Brain Signals for Inner Speech: EEG Signal Sub-Band Decomposition and Machine Learning Approach | 2026 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data | 2025 |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| Synthesizing intelligible utterances from EEG of imagined speech |  |  |
| How low can you go: evaluating electrode reduction methods for EEG-based speech imagery BCIs | 2025 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI |  |  |
| Imagined Speech Classification Using EEG and Deep Learning |  |  |
| Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables | 2024 |  |
| Feature Generation with Genetic Algorithms for Imagined Speech EEG Signal Classification | 2025 |  |
| Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features |  |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Making It Reproducible | 2022 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods |  |  |
| Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model | 2025 |  |
| STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition | 2025 |  |
| Comparative Analysis of Tri-Polar Concentric Ring and Conventional Electrodes for Overt and Covert Speech | 2026 |  |
| A hybrid neural network based on the small-world network for inner speech recognition | 2024 |  |
| A Lightweight Real-Time EEG-Based Brain-Computer Interface for Imagined Speech-Controlled Robotics via Machine Learning | 2026 |  |
| Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery | 2026 |  |
| Deep learning for inner speech recognition: EEGNet vs spectro-temporal Transformer on bimodal EEG-fMRI | 2025 |  |
| Preliminary study for intonation classification of imagined speech for brain-computer interface applications | 2022 |  |
| Inner-speech marker detection with EEG and possible extension to auditory-verbal hallucinations | 2025 |  |
| EEG-based imagined speech analysis using functional connectivity | 2026 |  |
| Using articulated speech EEG signals for imagined speech decoding | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| Functional Connectivity and Hilbert-Based Features for Covert Speech EEG Variability Analysis | 2025 |  |
| Functional Connectivity and Hilbert-Based Features for Covert Speech EEG Variability Analysis and Classification |  |  |
| Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding | 2026 |  |
| EEG-based Voice Conversion: Hearing the Voice of Your Brain |  |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG | 2023 |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG |  |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography | 2023 |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography |  |  |
| Towards Sentence Level Imagined Speech Generation from EEG signals | 2025 |  |
| Towards Sentence Level Imagined Speech Generation from EEG signals |  |  |
| Inner Speech Recognition Using EEG Signals with Reservoir Computing | 2025 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Inner Speech Recognition Using EEG Signals with Reservoir Computing |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model |  |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model (v3; 2 approved with reservations) | 2026 |  |
| EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model | 2026 |  |
| Linguistic representation of vowels in speech imagery EEG | 2022 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted | 2023 |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| Chisco: An EEG-based BCI dataset for decoding of imagined speech | 2024 |  |
| Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning | 2024 |  |
| Decoding imagined speech from EEG data: a hybrid deep learning approach to capturing spatial and temporal features | 2024 |  |
| Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features | 2024 |  |
| Stochasticity as a solution for overfitting: non-invasive EEG imagined speech | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| Synthesizing intelligible utterances from EEG of imagined speech | 2025 |  |
| Study on speech imagery electroencephalography decoding of Chinese words (CAM-Net) | 2025 |  |
| How low can you go: evaluating electrode reduction methods for EEG | 2025 |  |
| How low can you go: evaluating electrode reduction methods for EEG-based speech imagery BCIs | 2025 |  |
| ArEEG: an Open-Access Arabic Inner Speech EEG Dataset | 2025 |  |
| Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model | 2025 |  |
| Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model | 2025 |  |
| An EEG-based Imagined Speech Database for comparing Paradigm Designs | 2025 |  |
| An EEG-based Imagined Speech Database for comparing Paradigm Designs | 2025 |  |
| Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data | 2025 |  |
| An open dataset of multidimensional signals based on different speech patterns in pragmatic Mandarin | 2025 |  |
| 3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt, Mouthed, and Imagined Speech | 2025 |  |
| 3M-CPSEED, An EEG-based Dataset for Chinese Pinyin Production in Overt, Mouthed, and Imagined Speech | 2025 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2026 |  |
| EEG imagined speech neuro-signal preprocessing and deep learning classification | 2025 |  |
| Comparative Analysis of Tri-Polar Concentric Ring and Conventional Electrodes for Overt and Covert Speech | 2026 |  |
| EEG-based brain-computer interface (BCI) dataset for directional word recognition | 2026 |  |
| EEG-based brain-computer interface (BCI) dataset for directional word recognition | 2026 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2017 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Evaluation of hyperparameter optimization in machine and deep learning methods for decoding imagined speech EEG | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods | 2021 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2021 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Study on speech imagery electroencephalography decoding of Chinese words based on the CAM-Net model | 2025 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |
| Decoding imagined speech: role of electrode localization and subject-specific classification | 2026 |  |
| A Dataset with Bilingual TV Commands for Silent Speech Interfaces Using Electroencephalographic Signals | 2026 |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |
| Comparison of Lightweight EEG Pipelines for Silent Speech Interfaces | 2026 |  |
| EEG-based Neural Representation and Decoding of Imagined Phonemes |  |  |
| Does spoken speech teach imagined speech? Leakage-controlled linear baselines on three public datasets (sEMG + EEG) |  |  |
| Graph-Riemannian Multi-View Fusion for Subject-Specific EEG Imagined Speech Decoding: A Held-Out Evaluation on the BCIC2020-IV Official Test Set |  |  |
| Does spoken speech teach imagined speech? Leakage-controlled linear baselines on three public datasets (sEMG + EEG) | 2026 |  |
| MDRG: Graph-Riemannian Multi-View Fusion for EEG Imagined Speech Decoding (companion: Int. J. Intelligent Engineering and Systems 2026) | 2026 |  |

## eeg-meg-heard-speech-identification-listener-transfer

- Table: [`eeg-meg-heard-speech-identification-listener-transfer.csv`](eeg-meg-heard-speech-identification-listener-transfer.csv) (1526 slot-filled, 104 pattern match, usual design in 9, 7 read in full)
- Inclusion rule: Decoders that identify which heard speech stimulus (word, syllable, sentence, passage or story segment) a listener heard, by choosing among two or more candidate stimuli, from scalp EEG or MEG; match-mismatch of a heard speech segment counts. Design compared: whether the test listener contributes training data (own listener; other listeners only, test listener held out; pooled across listeners with the test listener seen). Boundary: attended-talker decoding, envelope or spectrogram reconstruction scored only by correlation, text generation, imagined, read, typed or produced speech, non-speech sounds, encoding or ERP analyses without a decoder, datasets, and reviews are excluded. Versions of one study count once.
- Used in: [Speech prediction of a listener via EEG-based classification through subject-independent phase dissimilarity model](../../reviews/speech-prediction-of-a-listener-via-eeg-based-classification-through-subject-independent-phase-dissi/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval | 2026 |  |
| Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval | 2026 |  |
| Cross-Subject Generalization in Decoding Perceived Speech from Non-Invasive Brain Recordings | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| The 2026 PNPL Competition: Word Classification and Efficient Cross-Subject Generalisation in LibriBrain100 | 2026 |  |
| Subject-Invariant Cross-Modal Decoding of Perceived Speech from Brain Recordings | 2026 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Leakage-Audited Benchmarking Reveals Limited Evidence for Cross-Subject Auditory-Evoked EEG Vowel Perception Decoding | 2026 |  |
| Discrimination of speech stimuli based on neuronal response phase patterns depends on acoustics but not comprehension | 2010 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Relating the Fundamental Frequency of Speech with EEG Using a Dilated Convolutional Network |  |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Phase patterns of neuronal responses reliably discriminate speech in human auditory cortex | 2007 |  |
| Auditory cortex tracks both auditory and visual stimulus dynamics using low-frequency neuronal phase modulation | 2010 |  |
| EEG phase patterns reflect the selectivity of neural firing | 2013 |  |
| Speech prediction of a listener via EEG-based classification through subject-independent phase dissimilarity model | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| Decoding Speech Perception by Native and Non-Native Speakers Using Single-Trial Electrophysiological Data | 2013 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| Vowel decoding from single-trial speech-evoked electrophysiological responses | 2017 |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks | 2021 |  |
| Enhanced Time-Locked Decoding for Spoken Words but Not Environmental Sounds in Natural-Like Auditory Conditions | 2026 |  |
| Contrastive representation learning with transformers for robust auditory EEG decoding | 2025 |  |
| Subject-independent classification of Japanese spoken sentences by multiple frequency bands phase pattern of EEG response during speech perception | 2017 |  |
| EEG-based classification of natural sounds reveals specialized responses to speech and music | 2020 |  |

## eeg-speech-envelope-decoder-subject-training

- Table: [`eeg-speech-envelope-decoder-subject-training.csv`](eeg-speech-envelope-decoder-subject-training.csv) (1526 slot-filled, 165 pattern match, usual design in 28, 8 read in full)
- Inclusion rule: Decoders that reconstruct the speech envelope (or relate continuous speech features to EEG) from scalp or ear EEG recorded while participants listen to speech: linear backward (stimulus-reconstruction) decoders and CCA, nonlinear neural-network reconstruction, and neural-network match/mismatch models; attention decoding counts when it works through envelope reconstruction. Boundary: neural networks that classify attention from EEG alone, without a speech input, are excluded; MEG is excluded; also excluded are forward-only (encoding/TRF) neurophysiology without a backward decoder, phase or coherence analyses, reviews, editorials, toolboxes, intracranial or stereotactic recordings, production tasks and isolated-phoneme classification. Versions and further reports of one study are merged. prior = first public before 2022-03; [concurrent] 2022-03 to 2023-03 (target first public 2022-09, bioRxiv 10.1101/2022.09.28.509945); [later] after 2023-03.
- Used in: [Decoding of the speech envelope from EEG using the VLAAI deep neural network](../../reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network/), [Relating the fundamental frequency of speech with EEG using a dilated convolutional network](../../reviews/relating-the-fundamental-frequency-of-speech-with-eeg-using-a-dilated-convolutional-network/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods | 2019 |  |
| Neurophysiological Indices of Audiovisual Speech Processing Reveal a Hierarchy of Multisensory Integration Effects | 2021 |  |
| Eye Can Hear Clearly Now: Inverse Effectiveness in Natural Audiovisual Speech Processing Relies on Long-Term Crossmodal Temporal Integration | 2016 |  |
| Decoding Speech Comprehension from Continuous EEG recordings | 2019 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2022 |  |
| Robust EEG-Based Decoding of Auditory Attention With High-RMS-Level Speech Segments in Noisy Conditions | 2020 |  |
| A Comparison of Regularization Methods in Forward and Backward Models for Auditory Attention Decoding | 2018 |  |
| Decoding the Attended Speaker From EEG Using Adaptive Evaluation Intervals Captures Fluctuations in Attentional Listening | 2020 |  |
| A Speech-Level–Based Segmented Model to Decode the Dynamic Auditory Attention States in the Competing Speaker Scenes | 2021 |  |
| Ear-EEG Measures of Auditory Attention to Continuous Speech | 2022 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Relating the Fundamental Frequency of Speech with EEG Using a Dilated Convolutional Network |  |  |
| EEG-based Short-time Auditory Attention Detection using Multi-task Deep Learning | 2020 |  |
| Neural Entrainment to Natural Speech Envelope Based on Subject Aligned EEG Signals |  |  |
| Towards a Greater Understanding of the Neurophysiology of Natural Audiovisual Speech Processing: a System Identification Approach to EEG | 2016 |  |
| Target speaker detection with concealed EEG around the ear | 2016 |  |
| Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope | 2018 |  |
| Effect of number and placement of EEG electrodes on measurement of neural tracking | 2020 |  |
| pmc-6756133-taskatt |  |  |
| pmc-8480853-envelopespeechmusic |  |  |
| avsp-tan19b-corttrack4yo |  |  |
| pmc-12956257-avcocktail |  |  |
| pmc-5938416-bayesatt |  |  |
| pmc-6636082-thetadelta |  |  |
| pmc-6657402-selatt |  |  |
| pmc-7083526-snhl |  |  |
| pmc-7147120-hearingent |  |  |
| pmc-7200998-highgamma |  |  |
| pmc-7828508-onlineaad |  |  |
| pmc-8032942-hanoisereduction |  |  |
| pmc-8304083-spatialatt |  |  |
| pmc-9305413-alpha |  |  |
| pmc-8333999-cmaatt |  |  |
| pmc-8365753-dualspk |  |  |
| pmc-9039340-sungtrack |  |  |
| pmc-9396306-cientrain |  |  |
| pmc-9874229-bimodal |  |  |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods | 2019 |  |
| Neurophysiological Indices of Audiovisual Speech Processing Reveal a Hierarchy of Multisensory Integration Effects | 2021 |  |
| Eye Can Hear Clearly Now: Inverse Effectiveness in Natural Audiovisual Speech Processing Relies on Long-Term Crossmodal Temporal Integration | 2016 |  |
| Decoding Speech Comprehension from Continuous EEG recordings | 2019 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2022 |  |
| Robust EEG-Based Decoding of Auditory Attention With High-RMS-Level Speech Segments in Noisy Conditions | 2020 |  |
| A Comparison of Regularization Methods in Forward and Backward Models for Auditory Attention Decoding | 2018 |  |
| Decoding the Attended Speaker From EEG Using Adaptive Evaluation Intervals Captures Fluctuations in Attentional Listening | 2020 |  |
| A Speech-Level–Based Segmented Model to Decode the Dynamic Auditory Attention States in the Competing Speaker Scenes | 2021 |  |
| Ear-EEG Measures of Auditory Attention to Continuous Speech | 2022 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Relating the Fundamental Frequency of Speech with EEG Using a Dilated Convolutional Network |  |  |
| EEG-based Short-time Auditory Attention Detection using Multi-task Deep Learning | 2020 |  |
| Neural Entrainment to Natural Speech Envelope Based on Subject Aligned EEG Signals |  |  |
| Towards a Greater Understanding of the Neurophysiology of Natural Audiovisual Speech Processing: a System Identification Approach to EEG | 2016 |  |
| Target speaker detection with concealed EEG around the ear | 2016 |  |
| Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope | 2018 |  |
| Effect of number and placement of EEG electrodes on measurement of neural tracking | 2020 |  |
| pmc-6756133-taskatt |  |  |
| pmc-8480853-envelopespeechmusic |  |  |
| avsp-tan19b-corttrack4yo |  |  |
| pmc-12956257-avcocktail |  |  |
| pmc-5938416-bayesatt |  |  |
| pmc-6636082-thetadelta |  |  |
| pmc-6657402-selatt |  |  |
| pmc-7083526-snhl |  |  |
| pmc-7147120-hearingent |  |  |
| pmc-7200998-highgamma |  |  |
| pmc-7828508-onlineaad |  |  |
| pmc-8032942-hanoisereduction |  |  |
| pmc-8304083-spatialatt |  |  |
| pmc-9305413-alpha |  |  |
| pmc-8333999-cmaatt |  |  |
| pmc-8365753-dualspk |  |  |
| pmc-9039340-sungtrack |  |  |
| pmc-9396306-cientrain |  |  |
| pmc-9874229-bimodal |  |  |

## eeg-user-identification

- Table: [`eeg-user-identification.csv`](eeg-user-identification.csv) (1526 slot-filled, 6 pattern match, usual design in 6, 3 read in full)
- Inclusion rule: Studies in the wiki that identify the user (subject identification, biometric authentication) from scalp EEG; the design compared is identification from speech-imagery trials and how identification is tested (session-held-out vs trials permuted across sessions). Boundary: identification used only as a nuisance factor is excluded; versions count once; the target is counted in the pattern match.
- Used in: [Toward Practical BCI: A Real-time Wireless Imagined Speech EEG Decoding System](../../reviews/toward-practical-bci-a-real-time-wireless-imagined-speech-eeg-decoding-system/)

## emg-cross-session-recalibration

- Table: [`emg-cross-session-recalibration.csv`](emg-cross-session-recalibration.csv) (1526 slot-filled, 41 pattern match, usual design in 11, 3 read in full)
- Inclusion rule: Surface-EMG speech or silent-speech decoders tested on a recording session or day not used for training (electrodes re-attached), classified by how the session shift is handled: no recalibration, supervised fine-tuning or retraining on new-session data, or unsupervised/feature-level adaptation. Boundary: same-session random splits only, cross-speaker transfer without a session test, non-EMG sensors, and reviews are excluded when read; versions once.
- Used in: [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../../reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/), [Domain-Adversarial Training for Session Independent EMG-based Speech Recognition](../../reviews/domain-adversarial-training-for-session-independent-emg-based-speech-recognition/), [Session-Independent EMG-Based Speech Recognition](../../reviews/session-independent-emg-based-speech-recognition/), [Session Independent Non-Audible Speech Recognition Using Surface Electromyography](../../reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography/), [SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition](../../reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition/), [Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation](../../reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation/)

## emg-cross-speaker-training-and-calibration

- Table: [`emg-cross-speaker-training-and-calibration.csv`](emg-cross-speaker-training-and-calibration.csv) (1526 slot-filled, 64 pattern match, usual design in 40, 3 read in full)
- Inclusion rule: Surface-EMG speech decoders (recognition, classification or synthesis) that train on data from several speakers and test on a speaker held out of that training pool, with or without target-speaker calibration or adaptation. Boundary: per-speaker models averaged over speakers and pooled training with speaker-mixed random splits are excluded; session-only adaptation within one speaker is excluded; EEG-EMG fusion counts when EMG is a decoder input; reviews count as pattern matches only; versions of one study count once.
- Used in: [A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient](../../reviews/a-novel-silent-speech-recognition-approach-based-on-parallel-inception-convolutional-neural-network/), [Modeling Coarticulation in EMG-based Continuous Speech Recognition](../../reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition/), [Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding](../../reviews/multi-subject-pretraining-enables-short-calibration-personalization-for-closed-corpus-surface-emg-speech-decoding/), [Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography](../../reviews/towards-speaker-adaptive-speech-recognition-based-on-surface-electromyography/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding | 2026 | Sec. 3.2 |
| Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control | 2026 | Scheck et al. 2024, Sec. IV-B |
| A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient |  | Sec. 5 |
| Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography | 2008 | Sec. 3.4 |

## emg-speaking-mode-compensation

- Table: [`emg-speaking-mode-compensation.csv`](emg-speaking-mode-compensation.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Include EMG speech recognizers that record silent (mouthed, non-audible, subvocal) speech together with audible or whispered speech from the same speakers and report a recognition measure on the silent EMG; classify each by how the silent recognizer uses the other mode: (A) mode-specific training only, (B) models, alignments or pooled training data from audible or whispered EMG (cross-modal testing, cross-modal labeling, mixed training), (C) signal-level mapping of silent EMG toward the other mode. Boundary: silent-only corpora, audible-only recognizers, EMG-to-speech synthesis without a recognition measure, speaking-mode classification, reviews and neuroscience studies are excluded; versions merged by title; every work the target cites is decided.
- Used in: [A Spectral Mapping Method for EMG-based Recognition of Silent Speech](../../reviews/a-spectral-mapping-method-for-emg-based-recognition-of-silent-speech/), [Impact of Different Speaking Modes on EMG-based Speech Recognition](../../reviews/impact-of-different-speaking-modes-on-emg-based-speech-recognition/), [Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition](../../reviews/impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition/)

## emg-to-speech-cross-speaker-pooled-training

- Table: [`emg-to-speech-cross-speaker-pooled-training.csv`](emg-to-speech-cross-speaker-pooled-training.csv) (1526 slot-filled, 13 pattern match, usual design in 22, 2 read in full)
- Inclusion rule: Surface-EMG speech synthesis systems (EMG to audible speech, or to speech features or units for a synthesizer) classified by training pool: per-speaker or single-speaker models versus one model trained on pooled real EMG of several speakers, with or without later adaptation. Boundary: recognition-only, classification, speech-to-EMG, other signals and reviews excluded; synthetic EMG of extra speakers added to one real speaker counts as single-speaker; versions of one study count once; cited studies outside the collection are added by DOI.
- Used in: [Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control](../../reviews/personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Towards EMG-to-Speech with a Necklace Form Factor | 2024 |  |
| Deep Speech Synthesis from Multimodal Articulatory Representations | 2024 |  |
| Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling | 2025 |  |
| Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only | 2025 |  |
| EMG-to-Speech with Fewer Channels |  |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading | 2026 |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control | 2026 |  |
| Towards EMG-to-Speech with a Necklace Form Factor | 2024 |  |
| DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets |  |  |
| Towards EMG-to-Speech with a Necklace Form Factor |  |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2025 |  |
| Lam et al. 2005 | 2005 |  |
| Toth et al. 2009 | 2009 |  |
| Zahner et al. 2014 | 2014 |  |
| Diener et al. 2015 | 2015 |  |
| Diener et al. 2016 | 2016 |  |
| Janke and Diener 2017 | 2017 |  |
| Diener and Schultz 2018 | 2018 |  |
| Diener et al. 2020 | 2020 |  |
| Gaddy and Klein 2020 | 2020 |  |
| Gaddy and Klein 2021 | 2021 |  |
| Li et al. 2021 (tonal language) | 2021 |  |
| Li et al. 2023 | 2023 |  |
| Scheck and Schultz 2023 (SU-E2S) | 2023 |  |
| Scheck et al. 2023 (Stream-ETS) | 2023 |  |
| Ren et al. 2023 | 2023 |  |
| Ren et al. 2024 (Diff-ETS) | 2024 |  |
| Scheck et al. 2024 (EMG-Vox, 4 speakers) | 2024 |  |
| Hou et al. 2024 (emg2vec) | 2024 |  |
| Ullah and Kim 2024 (8 speakers) | 2024 |  |
| Del Blanco et al. 2024 (3 speakers) | 2024 |  |
| Sualiheen and Kim 2025 (EMGVox-GAN) | 2024 |  |
| Littlejohn et al. 2025 (EMG transfer of a streaming model) | 2025 |  |
| Lee et al. 2025 (articulatory features) | 2025 |  |
| Zeng et al. 2025 (11 speakers) | 2025 |  |

## few-shot-user-vocabulary-enrollment

- Table: [`few-shot-user-vocabulary-enrollment.csv`](few-shot-user-vocabulary-enrollment.csv) (1526 slot-filled, 30 pattern match, usual design in 7, 3 read in full)
- Inclusion rule: Silent-speech, lip-reading and other non-acoustic speech or command decoders (any signal) whose ledger names few-shot, one-shot or N-shot learning, user-defined or customized vocabularies, vocabulary registration or personalized lip models; the design compared is how a user's new examples enter the model: a frozen pretrained encoder with a linear or logistic classifier, metric or prototype matching (Siamese, prototypical, triplet, nearest neighbour), fine-tuning network weights on the user, or user-dependent training from scratch. Boundary: a study counts under every design its full text (reference list removed) names, so counts are upper bounds; zero-shot speaker conditioning for synthesis, pruning 'one-shot' and BCI competitions are pattern hits that do not register a vocabulary; versions count once.
- Used in: [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../../reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/), [Deep Word Embeddings for Visual Speech Recognition](../../reviews/deep-word-embeddings-for-visual-speech-recognition/), [LipLearner: Customizable Silent Speech Interactions on Mobile Devices](../../reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices/), [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../../reviews/metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/), [Personalized One-Shot Lipreading for an ALS Patient](../../reviews/personalized-one-shot-lipreading-for-an-als-patient/)

## frozen-encoder-parameter-efficient-training-vsr

- Table: [`frozen-encoder-parameter-efficient-training-vsr.csv`](frozen-encoder-parameter-efficient-training-vsr.csv) (1526 slot-filled, 740 pattern match, usual design in 193, 3 read in full)
- Inclusion rule: The 739-study VSR/AVSR population of M06/generative-text-decoder-vsr (lip video or audio-visual input, text output with WER, CER or accuracy; target excluded), classified by the training regime its full text names: LoRA or QLoRA, adapters or prompt tuning or other parameter-efficient tuning, a frozen pre-trained encoder or backbone, and end-to-end or full fine-tuning. Boundary: a study counts under every regime its text names (upper bound, related-work mentions included); a frozen LLM used only for post-hoc error correction of an audio-only hypothesis is not a VSR/AVSR training regime; versions count once by key.
- Used in: [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../../reviews/adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/), [CIF-Query Bridging for Audio-Native ASR Transfer to Visual Speech Recognition](../../reviews/cif-query-bridging-for-audio-native-asr-transfer-to-visual-speech-recognition/), [From Hype to Insight: Rethinking Large Language Model Integration in Visual Speech Recognition](../../reviews/from-hype-to-insight-rethinking-large-language-model-integration-in-visual-speech-recognition/), [Large Language Models are Strong Audio-Visual Speech Recognition Learners](../../reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners/), [OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment](../../reviews/opensr-open-modality-speech-recognition-via-maintaining-multi-modality-alignment/), [Speech Recognition Models are Strong Lip-readers](../../reviews/speech-recognition-models-are-strong-lip-readers/), [Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation](../../reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr/)

## healthy-to-patient-imagined-speech-transfer

- Table: [`healthy-to-patient-imagined-speech-transfer.csv`](healthy-to-patient-imagined-speech-transfer.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Non-invasive (scalp EEG, MEG or fNIRS) decoders of imagined, inner or covert speech content that report decoding results from at least one participant with a neurological or speech-motor condition; the design compared is where the patient's model is trained: on that patient's own data, on healthy participants only (zero-shot transfer), or both. Boundary: patients named only as motivation or in cited work, reviews, datasets, decoders of answer intention without speech imagery, detection of the disease itself, neuroscience without a decoder and intracranial recordings are excluded; versions count once; prior = first public before 2025-11, [concurrent] 2025-11 to 2026-11.
- Used in: [Imagined Speech detection with EEG and Deep Learning Models](../../reviews/imagined-speech-detection-with-eeg-and-deep-learning-models/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Neural Speech Decoding for Amyotrophic Lateral Sclerosis |  |  |
| Lightweight Diffusion-based Framework for Online Imagined Speech Decoding in Aph |  |  |

## image-pretrained-network-in-emg-speech-classifier

- Table: [`image-pretrained-network-in-emg-speech-classifier.csv`](image-pretrained-network-in-emg-speech-classifier.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Surface-EMG closed-set classifiers of isolated words, phrases, syllables, vowels or commands (silent or voiced), first public before 2020-01; the design compared is the training source of the decoder's features: a network pretrained on natural images (ImageNet or a named vision backbone) versus learning only from the study's own EMG. Boundary: same population as the M06 topic emg-command-classifier-family of this review; image-pretrained decoders of non-speech sEMG and of MEG or EEG are outside the population and named in the text.
- Used in: [Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities](../../reviews/silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities/)

## imagenet-pretrained-vision-backbone-neural-speech

- Table: [`imagenet-pretrained-vision-backbone-neural-speech.csv`](imagenet-pretrained-vision-backbone-neural-speech.csv) (1526 slot-filled, 8 pattern match, usual design in 5, 3 read in full)
- Inclusion rule: Speech or language decoders from EEG, MEG or intracranial recordings that initialize a vision backbone pretrained on natural images (ImageNet CNN or ViT) and fine-tune it, or train a head on it, using time-frequency or other image-like neural inputs. Boundary: decoding of images viewed during EEG (ImageNet as stimulus set) is excluded; non-speech imagery (e.g. visual arrows) and reviews remain as pattern matches (upper bound); versions of one study count once.
- Used in: [Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals](../../reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals/), [Decoding Imagined Speech From EEG Using Transfer Learning](../../reviews/decoding-imagined-speech-from-eeg-using-transfer-learning/), [Transfer Learning from ImageNet for MEG-Based Decoding of Imagined Speech](../../reviews/transfer-learning-from-imagenet-for-meg-based-decoding-of-imagined-speech/)

## imagined-speech-closed-loop-decoder-adaptation

- Table: [`imagined-speech-closed-loop-decoder-adaptation.csv`](imagined-speech-closed-loop-decoder-adaptation.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Human closed-loop BCIs (online, real-time or closed-loop with feedback to the user) whose control action is imagined, covert, inner or internal speech, any signal type; same population as the closed-loop imagined-speech BCI table of the M09 topic, screened again for this target's window: prior = first public before 2023-06 (target bioRxiv v1, 2023-12); [concurrent] 2023-06 to 2024-06; [later] after. Excluded: offline decoders, reviews, perception or evoked-potential paradigms, attempted or overt speech control, limb motor imagery driving a speech synthesizer. Versions and repeated reports of one experiment counted once. Designs compared: (1) decoder fixed during closed-loop use; (2) decoder retrained or updated with labelled online trials between blocks, runs or sessions; (3) decoder parameters updated recursively within the online session after every new trial; and whether an adaptive and a fixed decoder were compared online in the same users.
- Used in: [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../../reviews/adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Online classification of imagined speech using functional near-infrared spectroscopy signals |  |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| Online decoding of covert speech based on the passive perception of speech | 2022 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Training a Covert Speech Brain-Computer Interface Through the Passive Perception of Speech | 2022 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| Using the Electrocorticographic Speech Network to Control a Brain-Computer Interface | 2014 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Brain-Computer Interface-Based Communication in the Completely Locked-In State | 2017 |  |

## imagined-speech-decoder-neuroimaging-prior-calibration

- Table: [`imagined-speech-decoder-neuroimaging-prior-calibration.csv`](imagined-speech-decoder-neuroimaging-prior-calibration.csv) (1526 slot-filled, 309 pattern match, usual design in 7, 4 read in full)
- Inclusion rule: Decoders that classify imagined, covert, inner or internal speech from human electrophysiological recordings (scalp EEG, MEG, ECoG, depth or intracortical); the same ledger population as the published M12 imagined-speech-neural-test-partition-and-artifact-controls table. Design compared: how the decoder is calibrated for a user: from that user's labelled trials alone, or with a neuroimaging prior (an fMRI activation prior for source estimation, or a group or other-participant prior). Boundary: MRI or CT used only to localise implanted electrodes is not a decoder prior; reviews, datasets without a decoder and perception-only decoding are excluded; versions count once. target first public 2016-05 (Frontiers in Neuroscience, online 2016-05-03); prior before 2015-11; [concurrent] 2015-11 to 2016-11; [later] after 2016-11.
- Used in: [Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents](../../reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| doi-10.1088-1741-2560-8-4-046028 |  |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| doi-10.3389-fnhum.2014.00125 |  |  |
| doi-10.5220-0003769603700373 | 2012 |  |
| Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic | 2013 |  |
| Neural decoding of single vowels during covert articulation using | 2014 |  |
| Neural decoding of single vowels during covert articulation using elec | 2014 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |

## imagined-speech-eeg-cross-subject-calibration

- Table: [`imagined-speech-eeg-cross-subject-calibration.csv`](imagined-speech-eeg-cross-subject-calibration.csv) (1526 slot-filled, 141 pattern match, usual design in 61, 3 read in full)
- Inclusion rule: EEG imagined, inner or covert speech decoders or detectors whose ledger records cross-subject training, held-out-subject testing, transfer learning, fine-tuning or calibration; classified by full-text pattern into fine-tuning or calibration on the target subject, zero-shot held-out-subject testing, per-subject-only training, domain adaptation and subject-cyclic training schedules. Boundary: reviews and datasets without a decoder are counted by the ledger pattern but carry no design; every named design counts (upper bound); versions of one study count once.
- Used in: [Decoding imagined speech with delay differential analysis](../../reviews/decoding-imagined-speech-with-delay-differential-analysis/), [Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication](../../reviews/rapid-calibration-for-cross-subject-imagined-speech-decoding-toward-restoring-communication/), [Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network with 85% Accuracy of 9 Words Classification](../../reviews/silent-eeg-speech-recognition-using-convolutional-and-recurrent-neural-network/), [Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration](../../reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration/)

## implanted-bci-cross-day-recalibration

- Table: [`implanted-bci-cross-day-recalibration.csv`](implanted-bci-cross-day-recalibration.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Population: primary reports of an implanted BCI (intracortical, ECoG, endovascular or sEEG) used online by people with paralysis or severe speech impairment for communication or computer control (speech decoding or synthesis, spelling, handwriting, typing, cursor or click). Excluded: offline-only decoding, neuroscience analyses, hardware, motor or effector control, non-human subjects, reviews, participants without paralysis (epilepsy monitoring); versions and multiple reports of one experiment merged. Studies known only by citation are kept as prior without text and not classified. Design compared (M03): how decoders are kept calibrated across days: recalibration from data of ordinary use without a calibration task (self-calibration, pseudo-labels, user-confirmed outputs); one fixed decoder for weeks or months; neither term (per-session or daily supervised calibration, or not stated). A second count covers pointer and click decoders only. Boundary: offline stability analyses do not count; an effector-control ECoG study that updates its decoder during free use is a boundary case outside the population.
- Used in: [Long-term independent use of an intracortical brain–computer interface for speech and cursor control](../../reviews/long-term-independent-use-of-an-intracortical-brain-computer-interface-for-speech-and-cursor-control/), [Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication](../../reviews/plug-and-play-stability-for-intracortical-brain-computer-interfaces-a-one-year-demonstration-of-seam/), [Time-masked transformers with lightweight test-time adaptation for neural speech decoding](../../reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication |  |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| doi-10.1038-s41586-025-09127-3 |  |  |
| doi-10.1038-s41591-026-04414-6 |  |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| An accurate and rapidly calibrating speech neuroprosthesis | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| Representation of verbal thought in motor cortex and implications for speech neuroprostheses | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2024 |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria and locked-in syndrome | 2025 |  |
| doi-10.1109-tbme.2021.3069119 |  |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Restoring brain-to-text communication in a person with dysarthria from pontine stroke using an intracortical brain-computer interface | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| A brain-computer typing interface using finger movements | 2023 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A click-based electrocorticographic brain-computer interface enables | 2023 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| A flexible intracortical brain-computer interface for typing using finger movements | 2024 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A | 2024 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| Longevity of a Brain-Computer Interface for Amyotrophic Lateral Sclerosis | 2024 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2024 |  |
| A click-based electrocorticographic brain-computer interface enables l | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria and locked-in syndrome | 2025 |  |
| An instantaneous voice-synthesis neuroprosthesis | 2025 |  |
| An instantaneous voice synthesis neuroprosthesis | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2025 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain–computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after p | 2025 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Feedback control policies employed by people using intracortical brain-computer interfaces. | 2017 |  |
| High performance communication by people with paralysis using an intra | 2015 |  |
| Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS. | 2016 |  |
| Signal-independent noise in intracortical brain-computer interfaces causes movement time properties inconsistent with Fitts law. | 2017 |  |
| Retrospectively supervised click decoder calibration for self-calibrating point-and-click brain-computer interfaces. | 2016 |  |
| Rapid calibration of an intracortical brain-computer interface for people with tetraplegia. | 2018 |  |
| Remapping cortical modulation for electrocorticographic brain-computer interfaces: a somatotopy-based approach in individuals with upper-limb paralysis. | 2018 |  |
| A Comparison of Intention Estimation Methods for Decoder Calibration in Intracortical Brain-Computer Interfaces. | 2018 |  |
| Brain-machine interface cursor position only weakly affects monkey and human motor cortical activity in the absence of arm movements. | 2018 |  |
| Cortical control of a tablet computer by people with paralysis | 2018 |  |
| Principled BCI Decoder Design and Parameter Selection Using a Feedback Control Model. | 2019 |  |
| Motor neuroprosthesis implanted with neurointerventional surgery improves capacity for activities of daily living tasks in severe paralysis: first in-human experience | 2021 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| Home Use of a Percutaneous Wireless Intracortical Brain-Computer Interface by Individuals With Tetraplegia | 2021 |  |
| The Discriminative Kalman Filter for Bayesian Filtering with Nonlinear and Nongaussian Observation Models | 2020 |  |
| Speech-related dorsal motor cortex activity does not interfere with iB | 2021 |  |
| Speech-related dorsal motor cortex activity does not interfere with iBCI cursor control | 2021 |  |
| Generalizable cursor click decoding using grasp-related neural transients | 2021 |  |
| Effects of Peripheral Haptic Feedback on Intracortical Brain-Computer Interface Control and Associated Sensory Responses in Motor Cortex | 2021 |  |
| Spelling interface using intracortical signals in a completely locked-in patient enabled via auditory neurofeedback training | 2022 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Long-term unsupervised recalibration of cursor BCIs | 2023 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication | 2023 |  |

## inner-speech-silence-label-training

- Table: [`inner-speech-silence-label-training.csv`](inner-speech-silence-label-training.csv) (1526 slot-filled, 321 pattern match, 4 read in full)
- Inclusion rule: Speech decoders of any signal whose ledger names both an imagined/inner/covert speech condition and an overt/attempted/vocalized condition; the design compared is how the non-target condition enters training: separate detectors or classifiers per mode, a speech-mode classifier, pooled training of both modes as targets, or the non-target speech condition labelled as silence/rest so the decoder learns to emit nothing. Boundary: generic silence or blank tokens in CTC and rest classes without a second speech behaviour do not count as the target design; full-text pattern counts (reference list removed) are upper bounds; versions once.
- Used in: [Inner speech in motor cortex and implications for speech neuroprostheses](../../reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses/)

## intracortical-attempted-speech-encoder-training

- Table: [`intracortical-attempted-speech-encoder-training.csv`](intracortical-attempted-speech-encoder-training.csv) (1526 slot-filled, 29 pattern match, usual design in 4, 4 read in full)
- Inclusion rule: Phoneme or sentence decoders trained and scored on the T12 attempted-speech recordings (Willett et al. 2023; Brain-to-Text '24 data), any metric, online or offline. Excluded: other participants, inner-speech-only and error-signal analyses, voice synthesis, non-invasive, lip-reading and EEG work, reviews. Versions of one study count once (merged by title). Timing by first-public month against the target (arXiv v1, 2025-06): prior before 2024-12; [concurrent] 2024-12 to 2025-12; [later] after 2025-12. Design compared: how the encoder is trained before or besides the CTC phoneme objective: supervised on the participant's labelled sentences only, a self-supervised reconstruction phase on the same recordings, or pretraining on other participants or species; and whether noise augmentation is required.
- Used in: [Generalizable, real-time neural decoding with hybrid state-space models](../../reviews/generalizable-real-time-neural-decoding-with-hybrid-state-space-models/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding |  |  |
| A cross-species neural foundation model for end-to-end speech decoding |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A high-performance speech neuroprosthesis | 2023 |  |

## intracortical-speech-cross-session-adaptation

- Table: [`intracortical-speech-cross-session-adaptation.csv`](intracortical-speech-cross-session-adaptation.csv) (1526 slot-filled, 37 pattern match, usual design in 3, 7 read in full)
- Inclusion rule: Population: intracortical decoders of speech or handwriting to phoneme or character sequences (sentence text) in people with paralysis that state how the decoder copes with change across recording days, first public before 2025-09 (target first public 2026-03; [concurrent] 2025-09 to 2026-09). Excluded: reviews and perspectives, ECoG, EEG and MEG studies, cursor or click decoders, voice synthesis, within-session or benchmark-split-only decoders, neuroscience or stability analyses without a text decoder, and non-human studies; versions of one study merged. Design compared (M03): how new recording days are handled: labelled data from the new day or from use (supervised recalibration, day-specific input layers); retraining or adaptation on language-model pseudo-labels from unlabelled new-day data; or a session-invariant encoder trained with an adversarial session classifier on unlabelled new-day data. Boundary: adversarial cross-day alignment for continuous motor outputs in monkeys (Ma et al. 2023) is outside the population and named as the closest prior design.
- Used in: [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../../reviews/align-adversarial-learning-for-generalizable-speech-neuroprosthesis/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication |  |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding |  |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| An accurate and rapidly calibrating speech neuroprosthesis | 2024 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication | 2023 |  |

## intracortical-speech-day-specific-input-transform

- Table: [`intracortical-speech-day-specific-input-transform.csv`](intracortical-speech-day-specific-input-transform.csv) (1526 slot-filled, 151 pattern match, usual design in 6, 9 read in full)
- Inclusion rule: Population: decoders that map the intracortical attempted-speech recordings of participant T12 (Willett et al. 2023 data, released as the Brain-to-Text '24 benchmark) to phoneme, character or word sequences, any architecture, online or offline. Timing by first-public month against the target (arXiv v1, 2026-03): prior before 2025-09, [concurrent] 2025-09 to 2026-09, [later] after 2026-09. Excluded: reviews, perspectives and benchmark-metric papers, voice synthesis, handwriting, typing and cursor decoders, neuroscience or interpretability analyses without a new sentence decoder, isolated phoneme or word classification, ECoG, sEEG, EEG and MEG studies, and intracortical decoders of other participants (T15, T16, T17 and others); versions of one study merged. Design compared (M03): how the decoder handles day-to-day change in the recorded features: a learned per-day input layer (linear or affine, optionally followed by a fixed nonlinearity), learned session embeddings, no day-specific parameters, or a day-conditioned feature-wise modulation combined with an affine map. Boundary: z-scoring within recording blocks is preprocessing and is not counted; a study that reuses the model of Willett et al. 2023 counts under its per-day input layer.
- Used in: [Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding](../../reviews/decoding-the-decoder-contextual-sequence-to-sequence-modeling-for-intracortical-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| arxiv-2501.09459 |  |  |
| Generalizable, real-time neural decoding with hybrid state-space models | 2025 |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding |  |  |
| A cross-species neural foundation model for end-to-end speech decoding |  |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses |  |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis |  |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| Cross-subject decoding of human neural data for speech Brain Computer Interfaces | 2026 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting BCIs | 2026 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |

## intracranial-closed-loop-decoder-recalibration

- Table: [`intracranial-closed-loop-decoder-recalibration.csv`](intracranial-closed-loop-decoder-recalibration.csv) (1526 slot-filled, 223 pattern match, usual design in 5, 2 read in full)
- Inclusion rule: Setting above (closed-loop intracranial speech decoders); classified by calibration regime across days: decoder trained or refit in the session or on the day of use; trained on data accumulated over weeks or months and refit; or one frozen decoder (and frozen normalization) used online for a month or more. Boundary: offline stability analyses are noted but do not count as online use; non-speech BCIs (cursor, click) are named from the target's own citations, not counted.
- Used in: [Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months](../../reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als/)

## intracranial-semantic-decoder-training-unit

- Table: [`intracranial-semantic-decoder-training-unit.csv`](intracranial-semantic-decoder-training-unit.csv) (3268 slot-filled, 17 pattern match, usual design in 4, 4 read in full)
- Inclusion rule: Same population and include/exclude decisions as the M08 topic intracranial-semantic-category-decoding. Design compared: whether the decoder is trained and tested within each participant with trials (words) as the cross-validation unit, or pools samples across participants.
- Used in: [Spatiotemporal Dynamics in Prespeech Semantic Category Decoding: An Intracranial EEG Study](../../reviews/spatiotemporal-dynamics-in-prespeech-semantic-category-decoding-an-intracranial-eeg-study/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| All spectral frequencies of neural activity reveal semantic representation in the human anterior ventral temporal cortex | 2025 |  |
| Decoding semantics from natural speech using human intracranial EEG | 2025 |  |
| Representational similarity learning reveals a graded multidimensional semantic space in the human brain | 2024 |  |
| All spectral frequencies of neural activity reveal semantic representation in the human anterior temporal lobe | 2026 |  |
| Evidence for a deep, distributed and dynamic code for animacy in human ventral anterior temporal cortex | 2021 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract concepts | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| First-Pass Selectivity for Semantic Categories in Human Anteroventral Temporal Lobe | 2011 |  |
| Decoding semantic information from human electrocorticographic (ECoG) signals | 2011 |  |
| Semantic attributes are encoded in human electrocorticographic signals during visual object recognition | 2017 |  |

## intracranial-speech-decoder-self-supervised-pretraining

- Table: [`intracranial-speech-decoder-self-supervised-pretraining.csv`](intracranial-speech-decoder-self-supervised-pretraining.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Human decoders of speech or language (words, phonemes, syllables, sentences, speech acoustics or speech activity; produced, attempted, imagined or perceived) from intracranial recordings (ECoG, sEEG, depth or intracortical electrodes), first public before 2023-11; journal papers dated 2023 without a month are counted as prior. Design compared: whether the neural encoder is first trained with a self-supervised or other label-free objective on unlabelled neural recordings, or only on labelled trials. Boundary: pretrained speech, audio or language models used on the stimulus or output side do not count; pseudo-labels from a supervised decoder do not count; reviews, non-decoding analyses and non-speech tasks are excluded; versions merged by title.
- Used in: [Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals](../../reviews/du-in-discrete-units-guided-mask-modeling-for-decoding-speech-from-intracranial-neural-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| On Neural Phone Recognition of Mixed-Source ECoG Signals | 2019 |  |
| Improving EEG based continuous speech recognition using GAN | 2020 |  |
| Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework | 2022 |  |
| Decoding Chinese phonemes from intracortical brain signals with hyperbolic-space neural representations | 2023 |  |
| arxiv-2310.04644 |  |  |
| Auditory cortex encodes lipreading information through spatially distributed activity | 2022 |  |
| Differential Representation of Articulatory Gestures and Phonemes in Precentral and Inferior Frontal Gyri | 2018 |  |
| Toward a Speech Neuroprosthesis | 2019 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| Repeated Vowel Production Affects Features of Neural Activity in Sensorimotor Cortex | 2019 |  |
| The Potential for a Speech Brain-Computer Interface Using Chronic Electrocorticography | 2019 |  |
| Brain-Computer Interface: Applications to Speech Decoding and Synthesis to Augment Communication | 2022 |  |
| doi-10.1016-j.bandl.2015.03.003 |  |  |
| Key considerations in designing a speech brain-computer interface | 2017 |  |
| doi-10.1016-j.neuroimage.2009.12.084 |  |  |
| doi-10.1016-j.neuroimage.2017.10.011 |  |  |
| doi-10.1016-j.neuroimage.2017.12.051 |  |  |
| Brain-informed speech separation (BISS) for enhancement of target speaker in multitalker speech perception | 2020 |  |
| Mapping cortical activations underlying covert and overt language production using high-density diffuse optical tomography | 2023 |  |
| Silent speech interfaces | 2010 |  |
| doi-10.1016-j.specom.2010.01.001 |  |  |
| Inner speech as language process and cognitive tool |  |  |
| doi-10.1038-nature11897 |  |  |
| Structured neuronal encoding and decoding of human speech features | 2012 |  |
| doi-10.1038-nn.2641 |  |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Language prediction mechanisms in human auditory cortex | 2020 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| High-resolution neural recordings improve the accuracy of speech decoding | 2023 |  |
| doi-10.1038-s41586-019-1119-1 |  |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Dataset of Speech Production in intracranial Electroencephalography | 2022 |  |
| Real-life speech production and perception have a shared premotor-cortical substrate | 2018 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Human motor cortex relies on sparse and action-specific activation during laughing, smiling and speech production | 2019 |  |
| Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates | 2019 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| doi-10.1073-pnas.1414491112 |  |  |
| doi-10.1073-pnas.2101777118 |  |  |
| doi-10.1073-pnas.2108959118 |  |  |
| Real-time classification of auditory sentences using evoked cortical activity in humans | 2018 |  |
| Brain-to-speech decoding will require linguistic and pragmatic data | 2018 |  |
| doi-10.1088-1741-2552-ab0c59 |  |  |
| Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus | 2021 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models | 2023 |  |
| doi-10.1088-1741-2560-11-3-035015 |  |  |
| doi-10.1088-1741-2560-13-5-056004 |  |  |
| doi-10.1088-1741-2560-7-5-056007 |  |  |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| doi-10.1088-1741-2560-8-4-046028 |  |  |
| doi-10.1093-brain-awn147 |  |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| Speaker Responsibility for Synthetic Speech Derived from Neural Activity | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency features in perceptual space | 2021 |  |
| Speech Production in Intracranial Electroencephalography: iBIDS Dataset | 2022 |  |
| Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network | 2022 |  |
| The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings | 2022 |  |
| A Neural Speech Decoding Framework Leveraging Deep Learning and Speech Synthesis |  |  |
| Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks |  |  |
| Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach | 2021 |  |
| Towards naturalistic speech decoding from intracranial brain data | 2022 |  |
| Towards Closed-Loop Speech Synthesis From Stereotactic EEG: A Unit Selection Approach | 2022 |  |
| Semantic Representations of Speech Production in Intracranial EEG | 2023 |  |
| Electrocorticography reveals continuous auditory and visual speech tracking in temporal and occipital cortex | 2020 |  |
| Visual speech differentially modulates beta, theta, and high gamma bands in auditory cortex | 2021 |  |
| Speaker-independent auditory attention decoding without access to clean speech sources | 2019 |  |
| The phase of cortical oscillations determines the perceptual fate of visual cues in naturalistic audiovisual speech | 2020 |  |
| Decoding and synthesizing tonal language speech from brain activity | 2023 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| doi-10.1371-journal.pbio.1001251 |  |  |
| Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex | 2019 |  |
| Spatio-Temporal Progression of Cortical Activity Related to Continuous Overt and Covert Speech Production in a Reading Task | 2016 |  |
| Dynamic Brain Interactions during Picture Naming | 2019 |  |
| doi-10.1523-jneurosci.0655-18.2019 |  |  |
| Visual Activation and Audiovisual Interactions in the Auditory Cortex during Speech Perception: Intracranial Recordings in Humans | 2008 |  |
| doi-10.1523-jneurosci.3305-14.2016 |  |  |
| Development of speech prostheses: current status and recent advances | 2010 |  |
| Characterization and Decoding of Speech Representations From the Electrocorticogram | 2015 |  |
| Characterization of Language Cortex Activity During Speech Production and Perception | 2018 |  |
| Electroencephalogram (EEG) Based Imagined Speech Decoding and Recognition | 2019 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| doi-10.3389-fnhum.2014.00125 |  |  |
| From speech to thought: the neuronal basis of cognitive units in non-experimental, real-life communication investigated using ECoG | 2014 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Converging Evidence From Electrocorticography and BOLD fMRI for a Sharp Functional Boundary in Superior Temporal Gyrus Related to Multisensory Speech Processing | 2018 |  |
| A Study of Word Complexity Under Conditions of Non-experimental, Natural Overt Speech Production Using ECoG | 2021 |  |
| Slow Firing Single Units Are Essential for Optimal Decoding of Silent Speech | 2022 |  |
| Overt speech decoding from cortical activity: a comparison of different linear methods | 2023 |  |
| Recommendations for promoting user agency in the design of speech neuroprostheses | 2023 |  |
| doi-10.3389-fnins.2011.00065 |  |  |
| doi-10.3389-fnins.2015.00217 |  |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents | 2016 |  |
| Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex |  |  |
| Keyword Spotting Using Human Electrocorticographic Recordings | 2019 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| The Modulatory Effects of Visual Speech on Auditory Speech Perception | 2022 |  |
| [Key technology of brain-computer interaction based on speech imagery] 基于言语想象的脑机交互关键技术 | 2022 |  |
| Frontal cortex selects representations of the talker's mouth to aid in speech perception | 2018 |  |
| The visual speech head start improves perception and reduces superior temporal cortex responses to auditory speech | 2019 |  |
| Uncovering the functional anatomy of the human insula during speech | 2019 |  |
| doi-10.7554-elife.46015 |  |  |
| The visual speech head start improves perception and reduces superior temporal cortex responses to auditory speech | 2019 |  |
| Probabilistic Modeling of Neural Data for Analysis and Synthesis of Speech | 2012 |  |
| Speech Spectrogram Estimation from Intracranial Brain Activity using a Quantization Approach |  |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| Continuous Speech Recognition from ECoG |  |  |
| Perception and production of Italian vowels: an ERP study | 2013 |  |
| Evidence of Onset and Sustained Neural Responses to Isolated Phonemes from Intracranial Recordings in a Voice-based Cursor Control Task |  |  |
| Identifying input features for development of real-time translation of neural signals to text |  |  |
| Speech Reconstruction from Human Auditory Cortex with Deep Neural Networks | 2015 |  |
| Observation and assessment of acoustic contamination of electrophysiological brain signals during speech production and sound perception | 2020 |  |
| Visual activation and audiovisual interactions in the auditory cortex during speech perception | 2008 |  |
| Decoding and synthesizing tonal language speech from brain activity | 2023 |  |
| Overt speech decoding from cortical activity: a comparison of different linear methods | 2023 |  |
| Vowel and formant representation in human auditory speech cortex | 2023 |  |
| A brain-computer typing interface using finger movements | 2023 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models | 2023 |  |
| Toward a Speech Neuroprosthesis | 2020 |  |
| Real-time classification of auditory sentences using evoked cortical activity | 2023 |  |
| Lateralization and time-course of cortical phonological representations during syllable production | 2023 |  |
| A click-based electrocorticographic brain-computer interface enables | 2023 |  |
| High-resolution neural recordings improve the accuracy of speech decoding | 2023 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Intracranial electrophysiology of spectrally degraded speech in the human cortex | 2023 |  |
| Key technology of brain-computer interaction based on speech imagery | 2022 |  |
| Using Automatic Speech Recognition to Measure the Intelligibility of Speech Synthesized from Brain Signals | 2023 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex | 2011 |  |
| Classification of intended phoneme production from chronic intracortic | 2011 |  |
| Linking speech perception and neurophysiology: speech decoding guided by cascaded oscillators locked to the input rhythm | 2011 |  |
| Reconstructing Speech from Human Auditory Cortex | 2012 |  |
| Reconstructing speech from human auditory cortex | 2012 |  |
| Evaluating Reverse Speech as a Control Task with Language-Related Gamm | 2010 |  |
| Temporal evolution of gamma activity in human cortex during an overt a | 2010 |  |
| Temporal evolution of gamma activity in human cortex during an overt and covert word repetition task | 2012 |  |
| Doctor or darling? Decoding the communication partner from ECoG of | 2012 |  |
| Brain-Machine Interfaces for Real-time Speech Synthesis | 2011 |  |
| Using the Electrocorticographic Speech Network to Control a Brain-Computer Interface | 2014 |  |
| Speech through ears and eyes: interfacing the senses with the supramodal brain | 2013 |  |
| Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic | 2013 |  |
| Neural decoding of single vowels during covert articulation using | 2014 |  |
| Neural decoding of single vowels during covert articulation using elec | 2014 |  |
| Sensory-motor transformations for speech occur bilaterally | 2014 |  |
| Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals | 2014 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| From speech to thought: the neuronal basis of cognitive units in non-experimental, real-life communication investigated using ECoG | 2014 |  |
| Direct classification of all American English phonemes using signals from functional speech motor cortex | 2014 |  |
| Control of Spoken Vowel Acoustics and the Influence of Phonetic Context in Human Speech Sensorimotor Cortex | 2014 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Brain-to-text: decoding spoken phrases from phone representations in the brain | 2015 |  |
| Brain-to-text: decoding spoken phrases from phone representations in the brain | 2015 |  |
| The auditory representation of speech sounds in human motor cortex | 2016 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations | 2016 |  |
| Spatial resolution dependence on spectral frequency in human speech cortex electrocorticography. | 2016 |  |
| Spatio-Temporal Progression of Cortical Activity Related to Continuous Overt and Covert Speech Production in a Reading Task | 2016 |  |
| Spatio-Temporal Progression of Cortical Activity Related to Continuous Overt and Covert Speech Production in a Reading Task | 2016 |  |
| Perceptual restoration of masked speech in human cortex | 2016 |  |
| The use of intracranial recordings to decode human language: Challenges and opportunities | 2019 |  |
| The use of intracranial recordings to decode human language: Challenges and opportunities | 2019 |  |
| Feedback control policies employed by people using intracortical brain-computer interfaces. | 2017 |  |
| High performance communication by people with paralysis using an intracortical brain-computer interface | 2017 |  |
| Decoding hand gestures from primary somatosensory cortex using high-density ECoG. | 2017 |  |
| Signal-independent noise in intracortical brain-computer interfaces causes movement time properties inconsistent with Fitts law. | 2017 |  |
| Three- and four-dimensional mapping of speech and language in patients with epilepsy | 2017 |  |
| A Double Dissociation between Anterior and Posterior Superior Temporal Gyrus for Processing Audiovisual Speech Demonstrated by Electrocorticography | 2017 |  |
| Characterizing Neural Entrainment to Hierarchical Linguistic Units using Electroencephalography (EEG) | 2017 |  |
| Semi-automated Anatomical Labeling and Inter-subject Warping of High-Density Intracranial Recording Electrodes in Electrocorticography. | 2017 |  |
| Neurofeedback Control in Parkinsonian Patients Using Electrocorticography Signals Accessed Wirelessly With a Chronic, Fully Implanted Device. | 2017 |  |
| Prediction of movement intention using connectivity within motor-related network: An electrocorticography study. | 2018 |  |
| Thin-film, high-density micro-electrocorticographic decoding of a human cortical gyrus | 2016 |  |
| Thin-film, high-density micro-electrocorticographic decoding of a human cortical gyrus. | 2016 |  |
| Focal versus distributed temporal cortex activity for speech sound category assignment | 2018 |  |
| A simulation study on the effects of neuronal ensemble properties on decoding algorithms for intracortical brain-machine interfaces. | 2018 |  |
| Human Sensorimotor Cortex Control of Directly Measured Vocal Tract Movements during Vowel Production | 2018 |  |
| Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex | 2018 |  |
| Proprioceptive and cutaneous sensations in humans elicited by intracortical microstimulation. | 2018 |  |
| Converging Evidence From Electrocorticography and BOLD fMRI for a Sharp Functional Boundary in Superior Temporal Gyrus Related to Multisensory Speech Processing | 2018 |  |
| Converging Evidence From Electrocorticography and BOLD fMRI for a Sharp Functional Boundary in Superior Temporal Gyrus Related to Multisensory Speech Processing | 2018 |  |
| Neurolinguistics Research Advancing Development of a Direct-Speech Brain-Computer Interface | 2018 |  |
| Neurolinguistics Research Advancing Development of a Direct-Speech Brain-Computer Interface | 2018 |  |
| Neural dynamics of verbal working memory in auditory description namin | 2019 |  |
| The influence of prior pronunciations on sensorimotor cortex activity patterns during vowel production | 2018 |  |
| Cortical control of a tablet computer by people with paralysis | 2018 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages | 2018 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Towards reconstructing intelligible speech from the human auditory cortex | 2019 |  |
| Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG | 2018 |  |
| Neuronal Correlates of Informational and Energetic Masking in the Huma | 2019 |  |
| The Encoding of Speech Sounds in the Superior Temporal Gyrus | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Neural tracking of speech mental imagery during rhythmic inner counting | 2019 |  |
| Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks | 2019 |  |
| Articulating: The Neural Mechanisms of Speech Production | 2019 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices | 2019 |  |
| Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis | 2019 |  |
| Using Neural Circuit Interrogation in Rodents to Unravel Human Speech Decoding | 2020 |  |
| Transformation of a temporal speech cue to a spatial neural code in human auditory cortex | 2020 |  |
| Continuous speech processing | 2020 |  |
| Human cortical encoding of pitch in tonal and non-tonal languages | 2021 |  |
| Decoding spoken English from intracortical electrode arrays in dorsal motor cortex | 2021 |  |
| Parallel and distributed encoding of speech across human auditory cortex | 2021 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Visual speech differentially modulates beta, theta, and high gamma bands in auditory cortex | 2021 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG | 2022 |  |
| Brain-Computer Interface: Applications to Speech Decoding and Synthesis to Augment Communication | 2022 |  |
| Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human | 2022 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2023 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Speech synthesis from neural decoding of spoken sentences | 2019 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics | 2022 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |

## length-curriculum

- Table: [`length-curriculum.csv`](length-curriculum.csv) (18 confirmed, 71 candidates read, 5 unread)
- Inclusion rule: Include studies that train a sequence-output decoder with a procedure that starts from examples of short units (words, short segments) and grows the input sequence length as training proceeds (moving to sentences, long segments). Boundary: exclude curricula that only progressively change noise level, difficulty or data amount. A two-stage procedure that pretrains on words and then retrains on sentences is included if it is described as an explicit procedure moving from short to long units. Include studies that actually use the procedure, not only those that say they took over a predecessor's procedure. Count different versions of the same study as one item.
- Used in: [Lip Reading Sentences in the Wild](../../reviews/lip-reading-sentences-in-the-wild/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip Reading Sentences in the Wild | 2017 | §3.1 |
| Deep Lip Reading: a comparison of models and an online application |  | §3 |
| Deep Audio-Visual Speech Recognition |  | §5.2 |
| Learning from Videos with Deep Convolutional LSTM Networks |  | §4 |
| LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models |  | §3 |
| Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading |  | §4 |
| Predict-and-Update Network: Audio-Visual Speech Recognition Inspired by Human Speech Perception |  | §4 |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  | Ledger M03 |
| AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition |  | Ledger M03 |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment |  | §4 |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading | 2019 | §4 |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 | §4 |
| An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading | 2021 | §4 |
| Korean Lip-Reading: Data Construction and Sentence-Level Lip-Reading | 2024 | §3 |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision | 2021 | §4 |
| An Improved End-to-End Audio-Visual Speech Recognition Model |  | §3.1 |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 | Ledger M03 |
| E-commerce Video & Content Understanding via Vision: A Comprehensive Study on Lip Reading and Visual Speech Recognition for Enhanced Shopping Experience | 2026 | Ledger M06 |

## lip-video-view-synthesis-training

- Table: [`lip-video-view-synthesis-training.csv`](lip-video-view-synthesis-training.csv) (1526 slot-filled, 1049 pattern match, usual design in 509, 2 read in full)
- Inclusion rule: Lip-reading and AVSR recognisers among studies whose record names lip reading, visual speech recognition or AVSR, merged by title, dated against 2026-06 (prior before 2025-12), classified by how training handles head pose: training on views synthesised from frontal video (3D face models, rendering), frontalisation of non-frontal input, real multi-camera training data, and an explicit consistency or contrastive loss between real and synthesised views. Boundary: studies with no error-rate or accuracy result and reviews are excluded; talking-head synthesis without a recogniser does not count; multi-view input is a mention count; the other designs are counted after reading each keyword match at its passage.
- Used in: [M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition](../../reviews/m2s-avsr-modality-aware-multi-view-self-supervised-representation-for-robust-audio-visual-speech-rec/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition | 2026 |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| M3AV: A Multimodal, Multigenre, and Multipurpose Audio-Visual Academic Lecture Dataset | 2024 |  |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords | 2024 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
| MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization | 2025 |  |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing | 2024 |  |
| Robust Audio-Visual Speech Recognition in Noisy Clinical Environments | 2025 |  |
| Lip Localization and Viseme Classification for Visual Speech Recognition (ALiFE) |  |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Visual Passwords Using Automatic Lip Reading (IJSBAR 2014) |  |  |
| Visual Speech Recognition (InTech book chapter) |  |  |
| Visual Words for Automatic Lip-Reading (PhD thesis, 204pp) |  |  |
| Definition of Visual Speech Element and Research on a Method of Extracting Feature Vector for Korean Lip-Reading |  |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition |  |  |
| Video-Based Action Recognition Using Rate-Invariant Analysis of Covariance Trajectories |  |  |
| Manifold-Kernels Comparison in MKPLS for Visual Speech Recognition |  |  |
| Lipreading with Long Short-Term Memory (ICASSP 2016) |  |  |
| A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms |  |  |
| LipNet: End-to-End Sentence-level Lipreading (2016) |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild | 2017 |  |
| arxiv-1611.06986 |  |  |
| Combining Residual Networks with LSTMs for Lipreading (Interspeech 2017) |  |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database (FG 2017) |  |  |
| Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading (ICCV 2011 study) |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training (Wand & Schmidhuber) |  |  |
| Resolution limits on visual speech recognition (Bear ISVC 2015) |  |  |
| Some observations on computer lip-reading: moving from the dream to the reality (Bear SPIE) |  |  |
| Decoding visemes: improving machine lipreading (PhD thesis, Bear 2017) |  |  |
| Understanding the visual speech signal |  |  |
| Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System |  |  |
| Combining Multiple Views for Visual Speech Recognition |  |  |
| Deep word embeddings for visual speech recognition |  |  |
| Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion |  |  |
| LCANet: End-to-End Lipreading with Cascaded Attention-CTC |  |  |
| arxiv-1804.11127 |  |  |
| Comparing phonemes and visemes with DNN-based lipreading |  |  |
| Phoneme-to-viseme mappings: the good, the bad, and the ugly | 2018 |  |
| Task-dependent modulation of the visual sensory thalamus assists visual-speech recognition |  |  |
| Towards Lipreading Sentences with Active Appearance Models |  |  |
| Deep Lip Reading: a comparison of models and an online application |  |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| Large-Scale Visual Speech Recognition |  |  |
| arxiv-1807.07860 |  |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild |  |  |
| Deep Audio-Visual Speech Recognition |  |  |
| Perfect match: Improved cross-modal embeddings for audio-visual synchronisation |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
| 3D Feature Pyramid Attention Module for Robust Visual Speech Recognition |  |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild | 2018 |  |
| Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs |  |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition |  |  |
| Learning from Videos with Deep Convolutional LSTM Networks |  |  |
| Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading |  |  |
| Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition |  |  |
| LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models |  |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  |  |
| Multi-Grained Spatio-temporal Modeling for Lip-reading |  |  |
| A Study of Joint Effect on Denoising Techniques and Visual Cues to Improve Speech Intelligibility in Cochlear Implant Simulation |  |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition |  |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers |  |  |
| ASR is all you need: cross-modal distillation for lip reading |  |  |
| Continuous Speech Recognition using EEG and Video |  |  |
| arxiv-1912.08639 |  |  |
| Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset | 2020 |  |
| Lipreading using Temporal Convolutional Networks |  |  |
| Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition |  |  |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  |  |
| Deformation Flow Based Two-Stream Network for Lip Reading |  |  |
| How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition |  |  |
| Seeing voices and hearing voices: learning discriminative embeddings using cross-modal self-supervision |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech |  |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition |  |  |
| "Notic My Speech" -- Blending Speech Patterns With Multimedia |  |  |
| Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition |  |  |
| FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire |  |  |
| DualLip: A System for Joint Lip Reading and Generation |  |  |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  |  |
| AuthNet: A Deep Learning based Authentication Mechanism using Temporal Facial Feature Movements |  |  |
| AV Taris: Online Audio-Visual Speech Recognition |  |  |
| Disentangling Homophemes in Lip Reading using Perplexity Analysis |  |  |
| End-to-End Audio-Visual Speech Recognition with Conformers | 2021 |  |
| Lip reading using external viseme decoding |  |  |
| Contrastive Learning of Global-Local Video Representations |  |  |
| Fusing information streams in end-to-end audio-visual speech recognition |  |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision |  |  |
| Interactive decoding of words from visual speech recognition models |  |  |
| Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading |  |  |
| SimulLR: Simultaneous Lip Reading Transducer with Attention-Guided Adaptive Memory |  |  |
| Large-vocabulary Audio-visual Speech Recognition in Noisy Environments |  |  |
| Audio-Visual Speech Recognition is Worth 32x32x8 Voxels |  |  |
| Sub-word Level Lip Reading With Visual Attention |  |  |
| Advances and Challenges in Deep Lip Reading |  |  |
| Visual Keyword Spotting with Attention |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Robust Self-Supervised Audio-Visual Speech Recognition |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition |  |  |
| Recent Progress in the CUHK Dysarthric Speech Recognition System |  |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning |  |  |
| arxiv-2203.02655 |  |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video |  |  |
| Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading |  |  |
| Lip to Speech Synthesis with Visual Context Attentional GAN | 2022 |  |
| Is Lip Region-of-Interest Sufficient for Lipreading? |  |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition |  |  |
| arxiv-2207.11094 |  |  |
| Speaker-adaptive Lip Reading with User-dependent Padding |  |  |
| Training Strategies for Improved Lip-reading |  |  |
| Predict-and-Update Network: Audio-Visual Speech Recognition Inspired by Human Speech Perception |  |  |
| Relaxed Attention for Transformer Models |  |  |
| arxiv-2210.13326 |  |  |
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
| Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition |  |  |
| Lip-to-Speech Synthesis in the Wild with Multi-task Learning | 2023 |  |
| Conformers are All You Need for Visual Speech Recognition |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Real-Time Audio-Visual End-to-End Speech Enhancement | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  |  |
| Deep Visual Forced Alignment: Learning to Align Transcription with Talking Face Video |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| arxiv-2303.14307 |  |  |
| SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision |  |  |
| arxiv-2303.17480 |  |  |
| Deep Learning-based Spatio Temporal Facial Feature Visual Speech Recognition |  |  |
| Multi-Temporal Lip-Audio Memory for Visual Speech Recognition |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning |  |  |
| Audio-Visual Speech Enhancement with Score-Based Generative Models |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information |  |  |
| LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading |  |  |
| OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition |  |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition |  |  |
| arxiv-2306.10799 |  |  |
| SparseVSR: Lightweight and Noise Robust Visual Speech Recognition |  |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading |  |  |
| A Unified Framework for Modality-Agnostic Deepfakes Detection |  |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping |  |  |
| AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model |  |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition | 2023 |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition |  |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| arxiv-2311.04766 | 2023 |  |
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
| Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition |  |  |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing |  |  |
| Towards Accurate Lip-to-Speech Synthesis in-the-Wild | 2023 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization |  |  |
| JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition |  |  |
| Enhancing Lip Reading with Multi-Scale Video and Multi-Encoder |  |  |
| MTGA: Multi-View Temporal Granularity Aligned Aggregation for Event-Based Lip-Reading |  |  |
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
| Enhancing CTC-Based Visual Speech Recognition |  |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts | 2024 |  |
| Quantitative Analysis of Audio-Visual Tasks: An Information-Theoretic Perspective |  |  |
| ALIGNVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition | 2024 |  |
| AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition |  |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs | 2024 |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset | 2025 |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization | 2024 |  |
| Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition |  |  |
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
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition |  |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach |  |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2026 |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2025 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge |  |  |
| Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing |  |  |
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
| arxiv-2508.09913 | 2025 |  |
| Designing Practical Models for Isolated Word Visual Speech Recognition |  |  |
| Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion |  |  |
| Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition | 2025 |  |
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
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Do You See What I Say? Generalizable Deepfake Detection based on Visual Speech Recognition |  |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance | 2025 |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition |  |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition | 2025 |  |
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
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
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
| Diffusion Large Language Models for Visual Speech Recognition | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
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
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition | 2026 |  |
| AVSRBench: A Multi-Condition AVSR Benchmark | 2026 |  |
| arxiv-2609.10394 |  |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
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
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning | 2026 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition | 2026 |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading | 2023 |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition | 2026 |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation | 2025 |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation | 2025 |  |
| A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments | 2025 |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition | 2023 |  |
| Lip Reading Sentences in the Wild | 2017 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video | 2021 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech | 2025 |  |
| Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis | 2020 |  |
| Sub-word Level Lip Reading With Visual Attention | 2022 |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading | 2021 |  |
| Discriminative Multi-modality Speech Recognition | 2020 |  |
| Discriminative Multi-Modality Speech Recognition | 2020 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information | 2025 |  |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading | 2019 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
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
| Development and evaluation of a deep learning algorithm for German word recognition from lip movements | 2022 |  |
| An audio-visual corpus for multimodal automatic speech recognition | 2017 |  |
| Neural correlates of audiovisual speech processing in a second language | 2013 |  |
| Prediction and constraint in audiovisual speech perception | 2015 |  |
| LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures | 2025 |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation | 2025 |  |
| Multisensory assessment for hearing phenotypes | 2025 |  |
| Exploring the acceptability of a lip-reading app in acute and critical care | 2026 |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading | 2016 |  |
| doi-10.1016-j.jvoice.2024.10.024 | 2024 |  |
| Recognizing visual speech: Reduced responses in visual-movement regions, but not other speech regions in autism | 2018 |  |
| There Goes the Neighborhood: Lipreading and the Structure of the Mental Lexicon | 2011 |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan: Implications for Audiovisual Integration | 2016 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| Two-stage visual speech recognition for intensive care patients | 2023 |  |
| Speech recognition using an english multimodal corpus with integrated image and depth information | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| Neural mechanisms of lipreading in the Polish-speaking population: effects of linguistic complexity and sex differences | 2025 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| E-commerce video & content understanding via vision: a comprehensive study on lip reading and visual speech recognition for enhanced shopping experience | 2026 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| During Lipreading Training With Sentence Stimuli, Feedback Controls Learning and Generalization to Audiovisual Speech in Noise | 2022 |  |
| Audiovisual Speech Recognition in Adult Cochlear Implant Candidates: Relations with Cognitive-Linguistic Abilities | 2026 |  |
| A Deep Neural Network Model of Audiovisual Speech Recognition Reports the McGurk Effect | 2025 |  |
| Skilled lipreaders read and listen to lips | 2017 |  |
| The principle of inverse effectiveness in audiovisual speech perception | 2019 |  |
| Development of Novel Lip-Reading Recognition Algorithm | 2017 |  |
| Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Blocks | 2019 |  |
| Lip Reading Sentences Using Deep Learning With Only Visual Cues | 2020 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition | 2019 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Visual Speech-Aware Perceptual 3D Facial Expression Reconstruction from Videos (SPECTRE) | 2022 |  |
| Lipreading with Long Short-Term Memory | 2016 |  |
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
| Recognition of asynchronous auditory-visual speech by younger and older listeners: A preliminary study | 2017 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading | 2019 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing | 2011 |  |
| doi-10.1155-s1110865702206046 |  |  |
| Importance of Visual Support Through Lipreading in the Identification of Words in Spanish Language | 2025 |  |
| EEG Cortical Sources of Theta, Beta and Gamma Frequencies Orchestrate Audio–Visual Interactions | 2024 |  |
| The Effect of Sound Localization on Auditory-Only and Audiovisual Speech Recognition in a Simulated Multitalker Environment | 2023 |  |
| What accounts for individual differences in susceptibility to the McGurk effect? | 2018 |  |
| Visual inputs decrease brain activity in frontal areas during silent lipreading | 2019 |  |
| Influence of linguistic properties and hearing impairment on visual speech perception skills in the German language | 2022 |  |
| Impact of visual mouth image presentation on speech perception in noise in normal hearing subjects and cochlear implant users | 2025 |  |
| doi-10.14288-1.0094936 | 1980 |  |
| Inhibitory TMS over Visual Area V5/MT Disrupts Visual Speech Recognition | 2023 |  |
| Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese | 2019 |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers | 2020 |  |
| AuthNet: A Deep Learning Based Authentication Mechanism Using Temporal Facial Feature Movements (Student Abstract) | 2021 |  |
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
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Analysis of Visual Features for Continuous Lipreading in Spanish | 2021 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks | 2025 |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition | 2024 |  |
| Influence of linguistic properties and hearing impairment on visual speech perception skills in the German language | 2021 |  |
| Influence of speech-in-noise perception, gender, and age on lipreading ability for monosyllabic words | 2025 |  |
| Lip Reading Using Convolutional Neural Networks | 2025 |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation | 2025 |  |
| The Principle of Inverse Effectiveness in Audiovisual Speech Perception | 2019 |  |
| The Effect of Visual Articulatory Information on the Neural Correlates of Non-native Speech Sound Discrimination | 2020 |  |
| Multisensory Integration-Attention Trade-Off in Cochlear-Implanted Deaf Individuals | 2021 |  |
| Face Masks Impact Auditory and Audiovisual Consonant Recognition in Children With and Without Hearing Loss | 2022 |  |
| Isolated single sound lip-reading using a frame-based camera and event-based camera | 2022 |  |
| Dual-Stream Former: A Dual-Branch Transformer Architecture for Visual Speech Recognition | 2025 |  |
| doi-10.3390-app13116521 | 2023 |  |
| Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory | 2019 |  |
| Visual Speech Recognition with Lightweight Psychologically Motivated Gabor Features | 2020 |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling | 2025 |  |
| Research on a Lip Reading Algorithm Based on Efficient-GhostNet | 2023 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT | 2023 |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions | 2021 |  |
| An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading | 2021 |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition | 2021 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Architecture | 2022 |  |
| End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC | 2022 |  |
| Learning the Relative Dynamic Features for Word-Level Lipreading | 2022 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Future Speech Interfaces with Sensors and Machine Intelligence | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2025 |  |
| Lip Reading to Distinguish Phrases Using Squeezenet | 2025 |  |
| A Novel Task-Oriented Approach Toward Automated Lip-Reading System Implementation | 2021 |  |
| Phoneme-to-Viseme Mapping for Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| doi-10.54105-ijdm.a1632.04010524 |  |  |
| Towards Augmentative Speech Communication | 2011 |  |
| Automatic Visual Speech Recognition | 2012 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| AV@CAR: A Spanish Multichannel Multimodal Corpus for In-Vehicle Automatic Audio-Visual Speech Recognition | 2004 |  |
| Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars | 2022 |  |
| Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture | 2025 |  |
| The Modulatory Effects of Visual Speech on Auditory Speech Perception | 2022 |  |
| Korean Lip-Reading: Data Construction and Sentence-Level Lip-Reading | 2024 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| Speaker-adaptive Lip Reading with User-dependent Padding | 2022 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling | 2025 |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling | 2025 |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition | 2024 |  |
| Continuous lipreading based on acoustic temporal alignments | 2024 |  |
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
| Lip Reading Sentences Using Deep Learning With Only Visual Cues | 2020 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| Using Lip Reading Recognition to Predict Daily Mandarin Conversation | 2022 |  |
| A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms | 2026 |  |
| A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms | 2026 |  |
| AI for Silent Speech Recognition ( Lip Reading AI ) | 2025 |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired | 2026 |  |
| DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CTC Loss | 2026 |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading | 2016 |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Automatic Visual Speech Recognition | 2011 |  |
| ioa-23430-lipread-f0 | 1979 |  |
| LIP DECODER: Converting Lip Movements to Text Using NLP and Deep Learning | 2025 |  |
| LIP READING MODEL - CONVERT SILENT VIDEO TO TEXT | 2025 |  |
| LIP READING MODEL – CONVERT SILENT VIDEO TO TEXT | 2025 |  |
| AI-BASED LIP READING RECOGNITION MODEL USING DEEP LEARNING | 2025 |  |
| Silent2Sound: Visual-to-Sound Audio Speech Reconstruction Using Lip-Reading AI | 2026 |  |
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
| A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case | 2007 |  |
| Deep Lip Reading: a comparison of models and an online application | 2018 |  |
| Deep Lip Reading: A Comparison of Models and an Online Application | 2018 |  |
| Deep Lip Reading: a comparison of models and an online application |  |  |
| My Lips Are Concealed: Audio-Visual Speech Enhancement Through Obstructions | 2019 |  |
| Now you’re speaking my language: Visual language identiﬁcation | 2020 |  |
| Synthetic faces as a lipreading support | 1998 |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization | 2024 |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization | 2024 |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Lipreading supplemented by voice fundamental frequency: to what extent does the addition of voicing increase lexical uniqueness for the lipreader? |  |  |
| Viseme Comparison Based on Phonetic Cues for Varying Speech Accents |  |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| isca-chaloupka04-interspeech |  |  |
| A multiple deformable template approach for visual speech recognition |  |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
| Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequence | 2021 |  |
| Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries |  |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| 3D lip-tracking for audio-visual speech recognition in real applications | 2004 |  |
| Development and Testing of New Combined Visual Speech Parameterization | 2007 |  |
| Development and testing of new combined visual speech parameterization | 2007 |  |
| Development and Testing of New Combined Visual Speech Parameterization | 2007 |  |
| Reconstructing intelligible audio speech from visual speech features | 2015 |  |
| isca-cox08_avsp |  |  |
| Lip-reading based on a fully automatic statistical model |  |  |
| The effect of visual speech timing and form cues on the processing of speech and nonspeech | 2013 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition | 2007 |  |
| See me, hear me: integrating automatic speech recognition and lip-reading |  |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| Strategies and results for evaluation of the naturalness of the LIPPS facial animation system | 2009 |  |
| Enhancing Speech-Driven 3D Facial Animation with Audio-Visual Guidance from Lip Reading Expert | 2024 |  |
| SparseVSR: Lightweight and Noise Robust Visual Speech Recognition | 2023 |  |
| SparseVSR: Lightweight and Noise Robust Visual Speech Recognition | 2023 |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization | 2024 |  |
| isca-gabbay18_interspeech |  |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| An audio-visual speech recognition framework based on articulatory features | 2007 |  |
| Towards robust lipreading |  |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition | 2025 |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR | 2016 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech | 2026 |  |
| Low Resource Lip Finding and Tracking Algorithm for Embedded Devices | 2003 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition | 2010 |  |
| isca-hilder09_avsp |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Optimizing Latency for Online Video Captioning Using Audio-Visual Transformers | 2021 |  |
| isca-howell13_avsp |  |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| isca-huang09b_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition   from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| isca-hueber08_interspeech |  |  |
| isca-hueber08b_interspeech |  |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition | 2022 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Visual front-end wars: Viola-Jones vs Fourier Lucas-Kanade | 2013 |  |
| Cross database training of audio-visual hidden Markov models for phone recognition | 2015 |  |
| Incorporating visual information for spoken term detection | 2015 |  |
| Speaker Adaptation for Lip-reading Using Visual Identity Vectors | 2019 |  |
| Speaker Adaptation for Lip-reading Using Visual Identity Vectors |  |  |
| isca-karpov10 |  |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment | 2014 |  |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning | 2023 |  |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning |  |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| isca-kolossa09_avsp |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Exploring ROI size in deep learning based lipreading | 2017 |  |
| MobiLipNet: Resource-efﬁcient deep learning based lipreading | 2019 |  |
| MobiLipNet: Resource-Efficient Deep Learning Based Lipreading |  |  |
| Resource-adaptive Deep Learning for Visual Speech Recognition | 2020 |  |
| Resource-adaptive Deep Learning for Visual Speech Recognition |  |  |
| Effects of Natural Variability in Cross-Modal Temporal Correlations on Audiovisual Speech Recognition Benefit |  |  |
| isca-lan09_avsp |  |  |
| An Efficient Lipreading Method Using the Symmetry of Lip |  |  |
| An Efﬁcient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition | 2023 |  |
| An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition |  |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition | 2025 |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition |  |  |
| LightL2S: Ultra-Low Complexity Lip-to-Speech Synthesis for Multi-Speaker Scenarios | 2025 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Exploiting Visual Features using Bayesian Gated Neural Networks for Disordered Speech Recognition | 2019 |  |
| isca-liu19j_interspeech |  |  |
| Exploiting Cross-Domain Visual Feature Generation for Disordered Speech Recognition | 2020 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge | 2025 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge | 2025 |  |
| Visual Voice Mail to Text on the iPhone/iPad | 2011 |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| Problems associated with current area-based visual speech feature extraction techniques | 2005 |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR | 2007 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| An Extended Pose-Invariant Lipreading System | 2007 |  |
| Continuous Pose-Invariant Lipreading | 2008 |  |
| Patch-based analysis of visual speech from multiple views | 2008 |  |
| isca-lucey08_interspeech |  |  |
| Continuous pose-invariant lipreading | 2008 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| Investigating the Lombard Effect Inﬂuence on End-to-End Audio-Visual Speech Recognition | 2019 |  |
| isca-ma19b_interspeech |  |  |
| LiRA: Learning Visual Speech Representations from Audio Through Self-Supervision | 2021 |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision | 2021 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2023 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2023 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech | 2025 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video | 2025 |  |
| Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants | 2026 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| Speech recognition using motion based lipreading | 2004 |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| isca-matthews98_avsp |  |  |
| Automatic Viseme Clustering for Audiovisual Speech Synthesis | 2011 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach | 2016 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach |  |  |
| Vocoder-Based Speech Synthesis from Silent Videos |  |  |
| Cross-lingual Data Selection Using Clip-level Acoustic Similarity for Enhancing Low-resource Audiovisual | 2025 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| isca-movellan99_avsp |  |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environment? | 2011 |  |
| isca-newman10_avsp |  |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition |  |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Lipreading using Convolutional Neural Network | 2014 |  |
| Lipreading using Convolutional Neural Network | 2014 |  |
| isca-ouni07_interspeech |  |  |
| Multimodal Continuous Fingerspelling Recognition via Visual Alignment Learning | 2024 |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2025 |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| Speech Recognition Models are Strong Lip-readers | 2024 |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading | 2019 |  |
| LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading |  |  |
| End-to-end audio-visual speech recognition for overlapping speech | 2021 |  |
| End-to-end audio-visual speech recognition for overlapping speech |  |  |
| End-to-end multi-talker audio-visual ASR using an active speaker attention module | 2022 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| isca-saitoh10_avsp |  |  |
| Development of communication support system using lip reading | 2011 |  |
| Effect of speed difference between time-expanded speech and talker's moving image on word or sentence intelligibility | 2007 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and transformers | 2023 |  |
| Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding | 2023 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| Mutual information based visual feature selection for lipreading | 2004 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person | 2022 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video | 2022 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| Large-Scale Visual Speech Recognition | 2019 |  |
| isca-shillingford19_interspeech |  |  |
| MobiVSR: Efﬁcient and Light-weight Neural Network for Visual Speech Recognition on Mobile Devices | 2019 |  |
| MobiVSR: Efficient and Light-weight Neural Network for Visual Speech Recognition on Mobile Devices |  |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Combining Residual Networks with LSTMs for Lipreading | 2017 |  |
| isca-stafylakis17_interspeech |  |  |
| Combining Residual Networks with LSTMs for Lipreading | 2017 |  |
| Neural correlates of multisensory integration of ecologically valid audiovisual events | 2007 |  |
| Towards Lipreading Sentences with Active Appearance Models | 2017 |  |
| Should we hard-code the recurrence concept or learn it instead ? Exploring the Transformer architecture for Audio-Visual Speech Recognition | 2020 |  |
| isca-sterpu20_interspeech |  |  |
| Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription | 2018 |  |
| isca-su18b_interspeech |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge | 2026 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss | 2016 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss |  |  |
| CENSREC-1-AV: an audio-visual corpus for noisy bimodal speech recognition | 2010 |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection | 2010 |  |
| isca-tamura17_avsp |  |  |
| Improving computer lipreading via DNN sequence discriminative training techniques | 2017 |  |
| Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques |  |  |
| Improving computer lipreading via DNN sequence discriminative training techniques | 2017 |  |
| Improving computer lipreading via DNN sequence discriminative training techniques | 2017 |  |
| Building large-vocabulary speaker-independent lipreading systems | 2018 |  |
| Building Large-Vocabulary Speaker-Independent Lipreading Systems |  |  |
| Building Large-vocabulary Speaker-independent Lipreading Systems | 2018 |  |
| The McGurk effect at various auditory signal-to-noise ratios in American and Finnish listeners | 2010 |  |
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| isca-wand17_interspeech |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training | 2017 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information | 2023 |  |
| Lip-reading of Japanese Vowels Using Neural Networks |  |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| Can visualization of internal articulators support speech perception? | 2008 |  |
| Using Aerial and Geometric Features in Automatic Lip-reading |  |  |
| isca-wu06d_interspeech |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio- Visual Speech Recognition | 2007 |  |
| isca-wu07d_interspeech |  |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party | 2021 |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party |  |  |
| Consonant confusion structure based on machine classification of visual features in continuous speech | 2005 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model | 2023 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model |  |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Speech Recognition on TV Series with Video-Guided Post-ASR Correction | 2026 |  |
| AFL-Net: Integrating Audio, Facial, and Lip Modalities with a Two-step Cross-attention for Robust Speaker Recognition | 2024 |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Audio-Visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Analysis of technologies and resources for multimodal information kiosk for deaf users | 2008 |  |
| isca-zhou21_interspeech |  |  |
| Multimodal Speech Recognition with Ultrasonic Sensors |  |  |
| Combining Multiple Views for Visual Speech Recognition | 2017 |  |
| Improved Automatic Lip-Reading Based on the Evaluation of Intensity Level of Speaker’s Emotion | 2023 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning | 2022 |  |
| LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild | 2022 |  |
| Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars | 2022 |  |
| Comparing Speaker Adaptation Methods for Visual Speech Recognition for Continuous Spanish | 2023 |  |
| Improving the Performance of Automatic Lip-Reading Using Image Conversion Techniques | 2024 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks | 2026 |  |
| Lip Reading to Distinguish Phrases Using Squeezenet | 2025 |  |
| Lip Reading Using Convolutional Neural Networks | 2025 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| Automatic Lipreading in the Dutch Language | 2003 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Neurocognitive mechanisms of audiovisual speech perception | 2005 |  |
| Towards a Greater Understanding of the Neurophysiology of Natural Audiovisual Speech Processing: a System Identification Approach to EEG | 2016 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Visual Speech Recognition using Histogram of Oriented Displacements | 2015 |  |
| Interactions of Area V5/MT and the Lateral Geniculate Nucleus in the Context of Visual Speech Recognition | 2025 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| Real-Time Lip Reading and Speech Synthesis Using CTC-CNN-BiLSTM Networks with Flask Deployment | 2024 |  |
| Influence of speech-in-noise perception, gender, and age on lipreading ability for monosyllabic words | 2025 |  |
| Cortical responses correlate with speech performance in pre-lingually deaf cochlear implant children | 2023 |  |
| Improvements in naturalistic speech-in-noise comprehension in middle-aged and older adults after 3 weeks of computer-based speechreading training | 2023 |  |
| Dynamical predictive coding with reservoir computing performs noise-robust multi-sensory speech recognition | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures | 2024 |  |
| Neural mechanisms of lipreading in the Polish-speaking population: effects of linguistic complexity and sex differences | 2025 |  |
| Neural mechanisms of lipreading in the Polish-speaking population: effects of linguistic complexity and sex differences | 2025 |  |
| Neural mechanisms of lipreading in the Polish-speaking population | 2025 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model | 2025 |  |
| A Deep Neural Network Model of Audiovisual Speech Recognition Reports the McGurk Effect | 2025 |  |
| Imperfect Captions Paired to Audiovisual Stimuli Improve Speech Recognition but Do Not Reduce Listening-Related Fatigue. | 2025 |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling | 2025 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding. | 2025 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding | 2025 |  |
| An automated pipeline for efficiently generating standardized, child-friendly audiovisual language stimuli | 2026 |  |
| Multisensory assessment for hearing phenotypes | 2025 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2026 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2026 |  |
| Associations between symptom severity in autism and functional neuroimaging measures of audiovisual speech perception. | 2026 |  |
| Audiovisual Speech Recognition in Adult Cochlear Implant Candidates: Relations with Cognitive-Linguistic Abilities | 2026 |  |
| Audiovisual Speech Recognition in Adult Cochlear Implant Candidates: Relations with Cognitive-Linguistic Abilities | 2026 |  |
| The state of modelling face processing in humans with deep learning. | 2026 |  |
| Reading skills modulate the audiovisual congruency effect in orthographic processing in children: an ERP study. | 2026 |  |
| Nonword Repetition Assessing Auditory and Cognitive Abilities in Adult Cochlear Implant Users. | 2026 |  |
| My Voice Library: Protocol for Developing Audio and Visual Datasets to Enable Personalized Real-Time Communication for People With Dysarthria | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| Impact of visual mouth image presentation on speech perception in noise in normal hearing subjects and cochlear implant users | 2026 |  |
| Impact of visual mouth image presentation on speech perception in noise in normal hearing subjects and cochlear implant users | 2026 |  |
| Impact of visual mouth image presentation on speech perception in noise in normal hearing subjects and cochlear implant users | 2026 |  |
| Perception drives production across sensory modalities: A network for sensorimotor integration of visual speech | 2016 |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan | 2017 |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan: Implications for Audiovisual Integration | 2016 |  |
| Recognizing visual speech: Reduced responses in visual-movement regions, but not other speech regions in autism | 2018 |  |
| Response Errors in Females' and Males' Sentence Lipreading Necessitate Structural Equation Modeling | 2018 |  |
| Visual inputs decrease brain activity in frontal areas during silent lipreading | 2019 |  |
| Visual Speech Recognition with Lightweight Psychologically Motivated Gabor Features | 2020 |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions | 2021 |  |
| An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading | 2021 |  |
| An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading | 2021 |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition | 2022 |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks | 2022 |  |
| Collaborative Research on Mouth Shape and Lyrics in Singing Practice Based on Image Processing | 2022 |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Recognition | 2022 |  |
| End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention | 2022 |  |
| Learning the Relative Dynamic Features for Word-Level Lipreading | 2022 |  |
| Learning the Relative Dynamic Features for Word-Level Lipreading | 2022 |  |
| Development and evaluation of a deep learning algorithm for German word recognition from lip movements | 2022 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Influence of linguistic properties and hearing impairment on visual speech perception skills in the German language | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Cortical tracking of formant modulations derived from silently presented lip movements and its decline with age | 2022 |  |
| Two-stage visual speech recognition for intensive care patients | 2022 |  |
| Two-stage visual speech recognition for intensive care patients | 2023 |  |
| Isolated single sound lip-reading using a frame-based camera and event | 2023 |  |
| Lipreading a naturalistic narrative in a female population: Neural characteristics shared with listening and reading | 2023 |  |
| Lipreading a naturalistic narrative in a female population: Neural characteristics shared with listening and reading | 2022 |  |
| Lipreading a naturalistic narrative in a female population: Neural | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enha | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devic | 2023 |  |
| Audio-visual speech and gesture recognition by sensors of mobile devices | 2023 |  |
| Inhibitory TMS over Visual Area V5/MT Disrupts Visual Speech Recognition | 2023 |  |
| Some normative data on lip-reading skills | 2011 |  |
| Audiovisual Speech Recognition With a Cochlear Implant and Increased Perceptual and Cognitive Demands | 2020 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla | 2026 |  |
| Multistream Articulatory Feature-Based Models for Visual Speech Recognition | 2009 |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading | 2026 |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| E-commerce Video & Content Understanding via Vision: A Comprehensive Study on Lip Reading and Visual Speech Recognition for Enhanced Shopping Experience | 2026 |  |
| Analysis of Lip Reading of Assamese Digits using Deep Learning | 2025 |  |
| Lip Location Normalized Training for Visual Speech Recognition | 2000 |  |
| Lip-Reading via Deep Neural Networks Using Hybrid Visual Features | 2018 |  |
| Automatic Lip-Reading of Hearing Impaired People | 2019 |  |
| Lip Reading with Hahn Convolutional Neural Networks | 2019 |  |
| Constructed model for micro-content recognition in lip reading based deep learning | 2021 |  |
| Influence of linguistic properties and hearing impairment on visual speech perception skills in the German language | 2022 |  |
| Neural network-based method for visual recognition of driver's voice commands using attention mechanism | 2023 |  |
| Neural Network Based on Convolutional, Recurrent Layers and Attention Mechanism for Visual Speech Recognition | 2026 |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information | 2025 |  |
| Lip reading systems for Urdu alphabets in diverse environments | 2026 |  |
| Speech Recognition and Transcription for Hearing Impairments | 2023 |  |
| LipSyncLite: An Efficient Lip-movement-based Visual Speech Recognition | 2026 |  |
| LipSyncLite - An Efficient Lip-movement-based Visual Speech Recognition | 2026 |  |
| Development and Evaluation of a 2D Convolutional Neural Network with Temporal Shift Module for Tagalog Visual Speech Recognition | 2026 |  |

## lipreading-sequence-level-metric-training

- Table: [`lipreading-sequence-level-metric-training.csv`](lipreading-sequence-level-metric-training.csv) (1526 slot-filled, 1178 pattern match, usual design in 29, 9 read in full)
- Inclusion rule: Lip-reading, VSR and AVSR decoders of the shared population (610 unique, dated against 2020-03), classified by whether training goes beyond token-level cross-entropy with teacher forcing or CTC through (a) a policy-gradient or other reinforcement-learning objective with a task-metric reward, (b) sequence-level expected-error training (MWER, minimum Bayes risk, sMBR, MPE), or (c) sampling from the decoder's own outputs during training (scheduled sampling, professor forcing). Boundary: MMI is sequence-discriminative but not error-based and is counted separately as a mention; reinforcement learning used only for fusion weights or attention boundaries counts as (a) only when its reward is a recognition metric; mentions in background or reference lists are not uses; versions merged; target excluded. A term step over the texts of the whole collection (all signal types) checks the same three designs.
- Used in: [Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning](../../reviews/leveraging-modality-specific-representations-for-audio-visual-speech-recognition-via-reinforcement-l/), [Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading](../../reviews/pseudo-convolutional-policy-gradient-for-sequence-to-sequence-lip-reading/)

## lipreading-visual-text-contrastive-objective

- Table: [`lipreading-visual-text-contrastive-objective.csv`](lipreading-visual-text-contrastive-objective.csv) (1526 slot-filled, 38 pattern match, usual design in 22, 5 read in full)
- Inclusion rule: Visual speech decoders (lip or face video in, text out: lip reading, audio-visual speech recognition, cued speech) whose main text matches the keyword set for contrastive or alignment objectives with text, word or linguistic embeddings; each included study labelled by whether its training objective contrasts visual features with text or word embeddings (InfoNCE, CLIP-style matching, frame-level video-text similarity). Boundary: audio-visual contrastive or self-supervised pretraining without text, supervised contrastive among visual clips of the same word, contrastive decoding at inference, synthesis, separation, forgery detection, perception studies, surveys and non-video signals (EEG, MEG, fMRI, EMG) are excluded or labelled no; versions merged by title; dated against 2025-06 (prior before 2024-12, [concurrent] 2024-12 to 2025-12, [later] after 2025-12).
- Used in: [Learning Speaker-Invariant Visual Features for Lipreading](../../reviews/learning-speaker-invariant-visual-features-for-lipreading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition | 2026 |  |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords |  |  |
| MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization | 2025 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  |  |
| Seeing wake words: Audio-visual Keyword Spotting | 2020 |  |
| An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| arxiv-2206.07684 |  |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning |  |  |
| Cross-Modal Mutual Learning for Cued Speech Recognition |  |  |
| A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset |  |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Deep Visual Forced Alignment: Learning to Align Transcription with Talking Face Video |  |  |
| SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network |  |  |
| AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts |  |  |
| AVE Speech: A Comprehensive Multi-Modal Dataset for Speech Recognition Integrating Audio, Visual, and Electromyographic Signals |  |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization |  |  |
| UniCUE: Unified Recognition and Generation Framework for Chinese Cued Speech Video-to-Speech Generation |  |  |
| Cued-Agent: A Collaborative Multi-Agent System for Automatic Cued Speech Recognition |  |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition |  |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment | 2026 |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment |  |  |
| Diffusion Large Language Models for Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition |  |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition |  |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition | 2026 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information |  |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading | 2016 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| VALLR: Visual ASR Language Model for Lip Reading | 2025 |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading | 2016 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation |  |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading |  |  |

## llm-avsr-sparse-expert-adaptation

- Table: [`llm-avsr-sparse-expert-adaptation.csv`](llm-avsr-sparse-expert-adaptation.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: VSR and AVSR systems with a WER, CER or accuracy result (739 unique studies without the target), classified by how the main text says the recogniser is adapted: end-to-end training or full fine-tuning, adapters, LoRA, a frozen LLM, sparse mixture-of-experts layers (routed or shared experts), and a router shared across token rates. Boundary: a study counts under every regime its text names (related-work mentions included, upper bounds); a mixture-of-experts hit counts as a design only after its passage is read; mixture-of-experts work outside speech recognition and grant names are excluded; versions count once.
- Used in: [MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition](../../reviews/mome-mixture-of-matryoshka-experts-for-audio-visual-speech-recognition/), [Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information](../../reviews/not-only-vision-evolve-visual-speech-recognition-via-peripheral-information/)

## llm-decoder-hidden-state-regularisation-avsr

- Table: [`llm-decoder-hidden-state-regularisation-avsr.csv`](llm-decoder-hidden-state-regularisation-avsr.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: VSR/AVSR systems with a WER, CER or accuracy result; the studies whose main text names an LLM (LLaMA, Vicuna, Qwen, large language model) are labelled one by one as LLM-decoder recogniser, LLM post-hoc correction, prompting without training, or no LLM decoder; each recogniser is labelled by the losses applied during training and whether any acts on the LLM hidden states or attention. Boundary: post-hoc LLM correction of an ASR hypothesis and training-free prompting are excluded; losses on encoders, predictors or separate modules do not count as LLM hidden-state losses; versions count once.
- Used in: [Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs](../../reviews/mitigating-attention-sinks-and-massive-activations-in-audio-visual-speech-recognition-with-llms/)

## lombard-condition-training-for-murmur-recognition

- Table: [`lombard-condition-training-for-murmur-recognition.csv`](lombard-condition-training-for-murmur-recognition.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Speech recognizers with text output whose test input is a skin-, bone- or tissue-conducted acoustic sensor (NAM, throat, earplug or bone-conduction microphone) in any speaking mode, or an acoustic recording of unvoiced speech (whisper, murmur); merged by real title, plus every recognizer the target cites. Candidates: records whose title or component text names murmur, NAM, whisper, throat, bone-, body- or tissue-conducted speech, and the target reference list. Boundary: enhancement, conversion, speaker recognition, mode classification without a recognizer, one-page abstracts, theses that compile counted papers, and non-acoustic silent-speech recognizers (EMG, ultrasound, video) are excluded; works with no record in the collection are decided on the citing paper's description. Classified by the speaking condition of the acoustic-model training or adaptation data: clean (quiet) speech only, noise added digitally to clean recordings, or speech produced while the talker hears noise (Lombard speech). Boundary: testing on Lombard speech without training on it does not count.
- Used in: [Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor](../../reviews/unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Acoustic analysis and recognition of whispered speech (Itoh, Takeda, Itakura, ASRU 2001) |  |  |
| Experiments on recognition of lavalier microphone speech and whispered speech in real world environments |  |  |
| Combining standard and throat microphones for robust speech recognition (IEEE SPL 2003) |  |  |
| Non-audible murmur recognition input interface using stethoscopic microphone attached to the skin / Non-audible murmur recognition |  |  |
| Accurate hidden Markov models for non-audible murmur (NAM) recognition based on iterative supervised adaptation |  |  |
| On the feasibility of ASR in extreme noise using the PARAT earplug communication terminal (ASRU 2003) |  |  |
| Non-audible murmur recognition (IEICE D-II 2004; English version 2006) |  |  |
| Audible (normal) speech and inaudible murmur recognition using NAM microphone |  |  |
| Non-audible murmur (NAM) speech recognition using a stethoscopic NAM microphone |  |  |
| Adaptation for soft whisper recognition using a throat microphone |  |  |
| Combination of standard and throat microphones for robust speech recognition in highly noisy environments |  |  |
| Non-audible murmur (NAM) recognition in noisy environments (master thesis) |  |  |
| Whispery speech recognition using adapted articulatory features |  |  |
| Remodeling of the sensor for non-audible murmur (NAM) |  |  |
| Investigating the role of the Lombard reflex in non-audible murmur (NAM) recognition |  |  |
| Applications of NAM microphones in speech recognition for privacy in human-machine communication (Interspeech 2005); same experiments reported in sOc-EUSAI 2005 (A tissue-conductive acoustic sensor applied in speech recognition for privacy) and SPECOM 2005 (Tissue-conductive unvoiced speech recognition in clean and noisy environments) |  |  |
| Development of soft silicone conduction type NAM microphones (IEICE D J89-D(8)) |  |  |
| Development of an optimized feature extraction algorithm for throat signal analysis |  |  |
| Exploiting visual information for NAM recognition |  |  |
| Accuracy improvement of acoustic models for non-audible murmur recognition (master thesis) |  |  |
| Non-audible murmur recognition based on fusion of audio and visual streams |  |  |
| An analytic modeling approach to enhancing throat microphone speech commands for keyword spotting |  |  |
| Acoustic model training for non-audible murmur recognition using transformed normal speech data |  |  |
| Enhancing the efficiency of voice controlled wheelchairs using NAM for recognizing partial speech in Tamil |  |  |
| Knowledge distillation for throat microphone speech recognition |  |  |
| Effects of microphone mounting location and gender on accuracy in speech recognition using a throat microphone |  |  |
| WhisperMask: a noise suppressive mask-type microphone for whisper speech |  |  |
| Whisphone: whispering input earbuds |  |  |
| NasoVoce: a nose-mounted low-audibility speech interface |  |  |

## modality-dropout-training

- Table: [`modality-dropout-training.csv`](modality-dropout-training.csv) (1526 slot-filled, 21 pattern match, usual design in 38, 2 read in full)
- Inclusion rule: Include studies that train a multimodal speech model (audio-visual or other paired modalities) while randomly withholding one input modality for whole training examples or sequences (modality dropout), so the model also works from either modality alone. Boundary: frame-level masking inside one modality, ordinary feature dropout, and papers that only cite modality dropout without using it are excluded; counts are pattern match over ledger text and full text (reference lists removed), grouped into unique studies by title.
- Used in: [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../../reviews/a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/), [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../../reviews/adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/), [Audio-visual video-to-speech synthesis with synthesized input audio](../../reviews/audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/), [Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading](../../reviews/cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading/), [MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning](../../reviews/multiavsr-robust-speech-recognition-via-supervised-multi-task-audio-visual-learning/), [Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models](../../reviews/omni-avsr-towards-unified-multimodal-speech-recognition-with-large-language-models/), [On Robustness to Missing Video for Audiovisual Speech Recognition](../../reviews/on-robustness-to-missing-video-for-audiovisual-speech-recognition/), [Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio](../../reviews/towards-inclusive-communication-a-unified-framework-for-generating-spoken-language-from-sign-lip-and-audio/), [Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs](../../reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs/)

## multi-encoder-decorrelation-and-text-contrastive-objective

- Table: [`multi-encoder-decorrelation-and-text-contrastive-objective.csv`](multi-encoder-decorrelation-and-text-contrastive-objective.csv) (1526 slot-filled, 22 pattern match, usual design in 8, 4 read in full)
- Inclusion rule: Same T12 decoder population as the area-44 topic; design compared: the training objective of the neural encoder(s): phoneme CTC, sequence cross-entropy through a language-model decoder, an added neural-text contrastive term, an added decorrelation term between encoders. Absence check for the decorrelation term over the whole collection (main text): decorrelation loss/objective, Barlow Twins, redundancy reduction, cross-correlation loss or matrix, orthogonality loss/constraint, HSIC; a match counts only if it is a training term between neural encoders of a decoder.
- Used in: [MoDAl: Self-supervised neural modality discovery via decorrelation for speech neuroprosthesis](../../reviews/modal-self-supervised-neural-modality-discovery-via-decorrelation-for-speech-neuroprosthesis/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A high-performance speech neuroprosthesis | 2023 |  |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models | 2024 |  |
| Brain-to-Text Benchmark '24: Lessons Learned | 2024 |  |
| Teaching Wav2Vec2 the language of the brain | 2025 |  |
| On Creating A Brain-To-Text Decoder | 2025 |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding | 2025 |  |
| A cross-species neural foundation model for end-to-end speech decoding | 2025 |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting BCIs | 2026 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis | 2026 |  |
| Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| Diffusion Latent Representations for Neural Decoding | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Jev Matches 7B Language Models for Speech-Neuroprosthesis Rescoring | 2026 |  |
| MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding | 2026 |  |

## multi-participant-training-on-brain-to-text-benchmark

- Table: [`multi-participant-training-on-brain-to-text-benchmark.csv`](multi-participant-training-on-brain-to-text-benchmark.csv) (1526 slot-filled, 19 pattern match, usual design in 9, 4 read in full)
- Inclusion rule: The same population. Design compared: one model trained on labelled data pooled across participants (with participant-, session- or day-specific input layers) versus one model per participant (per-day input layers within one participant); cross-participant self-supervised pretraining is a third label. Boundary: fine-tuning a model from another participant counts as pooled; versions of one study count once.
- Used in: [A generalizable speech neuroprosthesis](../../reviews/a-generalizable-speech-neuroprosthesis/), [BrainWhisperer: Leveraging large-scale ASR models for neural speech decoding](../../reviews/brainwhisperer-leveraging-large-scale-asr-models-for-neural-speech-decoding/), [Cross-subject decoding of human neural data for speech brain computer interfaces](../../reviews/cross-subject-decoding-of-human-neural-data-for-speech-brain-computer-interfaces/)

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
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| fiedler2025 |  |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting BCIs |  |  |
| Cross-subject decoding of human neural data for speech Brain Computer Interfaces |  |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces |  |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis |  |  |
| Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding |  |  |
| A generalizable speech neuroprosthesis |  |  |
| A generalizable speech neuroprosthesis |  |  |
| A generalizable speech neuroprosthesis |  |  |
| zhang2026masbit |  |  |

## multi-sensor-articulatory-pretraining-for-speech-synthesis

- Table: [`multi-sensor-articulatory-pretraining-for-speech-synthesis.csv`](multi-sensor-articulatory-pretraining-for-speech-synthesis.csv) (1526 slot-filled, 187 pattern match, usual design in 58, 5 read in full)
- Inclusion rule: Systems that synthesize speech audio or acoustic synthesis parameters from measured articulatory signals (EMA, PMA, tongue ultrasound with or without lip video, surface EMG, vocal-tract MRI), classified by the articulatory sensor data their model is trained on: one sensor type per model; several sensors recorded simultaneously from the same speakers and fused; or sensor datasets recorded separately (different speakers or sessions, no paired samples) pooled to train one model. Boundary: recognizers and classifiers, acoustic-to-articulatory inversion, text-to-speech, animation, speech modification with acoustic input, neural and video-only decoders, corpora and reviews are excluded; versions merged by title; every decoder the target cites is decided. Prior = first public before 2024-06 (target first public 2024-12); [concurrent] 2024-06 to 2025-06; [later] after 2025-06.
- Used in: [Deep Speech Synthesis from Multimodal Articulatory Representations](../../reviews/deep-speech-synthesis-from-multimodal-articulatory-representations/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Speaker dependent articulatory-to-acoustic mapping using real-time MRI of the vocal tract |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis |  |  |
| Digital Voicing of Silent Speech |  |  |
| Multi-view Temporal Alignment for Non-parallel Articulatory-to-Acoustic Speech Synthesis | 2020 |  |
| EMA2S: An End-to-End Multimodal Articulatory-to-Speech System |  |  |
| 3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces |  |  |
| Reconstructing Speech from Real-Time Articulatory MRI Using Neural Vocoders |  |  |
| An Improved Model for Voicing Silent Speech |  |  |
| Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input |  |  |
| Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging |  |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language |  |  |
| Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks |  |  |
| Deep Speech Synthesis from Articulatory Representations |  |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| Deep Speech Synthesis from MRI-Based Articulatory Representations |  |  |
| Style Modeling for Multi-Speaker Articulation-to-Speech |  |  |
| Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion |  |  |
| Towards EMG-to-Speech with a Necklace Form Factor | 2024 |  |
| Fast, High-Quality and Parameter-Efficient Articulatory Synthesis using Differentiable DSP |  |  |
| Deep Speech Synthesis from Multimodal Articulatory Representations | 2024 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling | 2025 |  |
| emg2speech: synthesizing speech from electromyography using self-supervised speech models | 2026 |  |
| Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only | 2025 |  |
| EMG-to-Speech with Fewer Channels |  |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading |  |  |
| MYOCODEC: A Streaming Neural Codec for Electromyography | 2026 |  |
| F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces | 2018 |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 |  |
| Data driven articulatory synthesis with deep neural networks | 2016 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| A silent speech system based on permanent magnet articulography and direct synthesis |  |  |
| A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy | 2018 |  |
| EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals | 2017 |  |
| doi-10.1109-taslp-2017-2757263 | 2017 |  |
| End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning | 2025 |  |
| Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics | 2017 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Applying DNN Adaptation to Reduce the Session Dependency of Ultrasound-Based Silent Speech Interfaces | 2020 |  |
| Digital Voicing of Silent Speech |  |  |
| An Improved Model for Voicing Silent Speech |  |  |
| Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface |  |  |
| Silent Speech: Restoring the Power of Speech to People whose Larynx has been Removed | 2018 |  |
| Direct Speech Synthesis from Non-audible Speech Biosignals: A Comparative Study | 2024 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications | 2014 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| doi-10.21437-ssw-2023-36 | 2023 |  |
| Exploring Language Dependency in Ultrasound-to-Speech Synthesis | 2025 |  |
| Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control | 2026 |  |
| doi-10.3390-app12031167 | 2022 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language |  |  |
| doi-10.3390-s22166056 | 2022 |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| doi-10.3390-vibration5040041 | 2022 |  |
| Towards EMG-to-Speech with a Necklace Form Factor | 2024 |  |
| Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography | 2016 |  |
| Direct Speech Synthesis from Non-audible Speech Biosignals: A Comparative Study | 2024 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| Articulatory-based conversion of foreign accents with deep neural networks | 2015 |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| Robust articulatory speech synthesis using deep neural networks for BCI applications | 2014 |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study |  |  |
| isca-cao21_interspeech |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| isca-csapo20_interspeech |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis | 2020 |  |
| isca-csapo20b_interspeech |  |  |
| Codebook Clustering for Unit Selection based EMG-to-Speech Conversion |  |  |
| Investigating Objective Intelligibility in Real-Time EMG-to-Speech Conversion |  |  |
| Articulatory synthesis using corpus-based estimation of line spectrum pairs | 2005 |  |
| Relying on critical articulators to estimate vocal tract spectra in an articulatory-acoustic database | 2010 |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary |  |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary | 2017 |  |
| TAP-ETS: Time Aligned Phoneme Guiding for EMG-to-Speech Synthesis | 2026 |  |
| Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA | 2011 |  |
| Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA |  |  |
| isca-hueber08_interspeech |  |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips | 2008 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface |  |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| On the Role of the Tongue Region in Ultrasound-to-Acoustic Mapping | 2026 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database | 1998 |  |
| GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition | 2026 |  |
| Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment | 2026 |  |
| Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks |  |  |
| Speech Synthesis from Articulatory Movements Recorded by Real-time MRI | 2023 |  |
| Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data | 2026 |  |
| DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets |  |  |
| Neural Speaker Embeddings for Ultrasound-Based Silent Speech Interfaces |  |  |
| Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers | 2026 |  |
| Towards unsupervised articulatory resynthesis of German utterances using EMA data | 2009 |  |
| isca-taguchi18_interspeech |  |  |
| isca-toth09_interspeech |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Articulatory Synthesis of French Connected Speech from EMA Data | 2013 |  |
| Deep Speech Synthesis from MRI-Based Articulatory Representations | 2023 |  |
| Towards EMG-to-Speech with a Necklace Form Factor |  |  |
| Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach |  |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2026 |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study | 2025 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |

## multi-style-input-pooled-conversion-training

- Table: [`multi-style-input-pooled-conversion-training.csv`](multi-style-input-pooled-conversion-training.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Same filtered population as the output-voicing topic (converters of murmur, whispered or other body-conducted unvoiced speech into audible audio, merged by real title, plus every converter the target cites), classified by whether one conversion model is trained on pooled parallel data from more than one input speaking style and used for all of them, or one model per input style. Boundary: recognizers that pool speaking modes are outside the population and named as the closest design; adapting one model to a new recording device, or pooling speakers of one style, is not pooling of input styles.
- Used in: [Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion](../../reviews/improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Acoustic Compensation Method for Accepting Different Recording Devices in Body-Conducted Voice Conversion | 2010 |  |
| Whispered-to-voiced Alaryngeal Speech Conversion with Generative Adversarial Networks |  |  |
| End-to-End Whisper to Natural Speech Conversion using Modified Transformer Network |  |  |
| Attention-Guided Generative Adversarial Network for Whisper to Normal Speech Conversion (AGAN-W2SC) |  |  |
| Generative Models for Improved Naturalness, Intelligibility, and Voicing of Whispered Speech |  |  |
| WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions |  |  |
| Vocoder-Free Non-Parallel Conversion of Whispered Speech With Masked Cycle-Consistent Generative Adversarial Networks |  |  |
| Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models | 2024 |  |
| MaskCycleGAN-based Whisper to Normal Speech Conversion | 2024 |  |
| Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset | 2025 |  |
| WhisperVC: Decoupled Cross-Domain Alignment and Speech Generation for Low-Resource Whisper-to-Normal Conversion |  |  |
| FlowW2N: Whispered-to-Normal Speech Conversion via Flow-Matching | 2026 |  |
| WhispEar: A Bi-directional Framework for Scaling Whispered Speech Conversion via Pseudo-Parallel Whisper Generation | 2026 |  |
| Improvement to a NAM-captured whisper-to-speech system | 2009 |  |
| doi-10.1088-1742-6596-1237.2.022106 |  |  |
| Voice conversion for various types of body transmitted speech | 2009 |  |
| Voice conversion for enhancing various types of body-conducted speech detected with non-audible murmur microphone | 2010 |  |
| doi-10.1145-3544548.3580706 |  |  |
| Conversion of body conducted unvoiced speech (murmur) to normal speech using hidden Markov model (HMM) | 2018 |  |
| Integrating Gray Wolf Optimization with Deep Learning for Enhancing NAM-to-Speech Conversion | 2024 |  |
| Non-audible murmur enhancement based on statistical conversion using air- and body-conductive microphones in noisy environments | 2015 |  |
| Predicting F0 and voicing from NAM-captured whispered speech | 2008 |  |
| VocalHUM: real-time whisper-to-speech enhancement for patients with vocal frailty | 2023 |  |
| Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion | 2022 |  |
| Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion |  |  |
| Improvement Speaker Similarity for Zero-Shot Any-to-Any Voice Conversion of Whispered and Regular Speech |  |  |
| Whispered speech to neutral speech conversion using bidirectional LSTMs | 2018 |  |
| Whispered speech to neutral speech conversion using bidirectional LSTMs |  |  |
| A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement | 2013 |  |
| A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement based on Real-Time Statistical Voice Conversion |  |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion | 2018 |  |
| Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion |  |  |
| Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models | 2024 |  |
| NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models | 2025 |  |
| NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models |  |  |
| Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones | 2015 |  |
| Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones in Noisy Environments |  |  |
| Improvement to a NAM captured whisper-to-speech system | 2008 |  |
| 非可聴つぶやき強調音声の雑音環境下における明瞭性改善 | 2015 |  |
| Improving Intelligibility of Enhanced Non-Audible Murmur Speech in Noisy Environments | 2015 |  |
| Improving intelligibility of Nonaudible Murmur Enhancement in Noisy Environments / 非可聴つぶやき強調音声の雑音環境下における明瞭性改善 | 2015 |  |
| リアルタイム統計的声質変換のDSP上への実装 (Real-time statistical voice conversion implementation on DSP) | 2013 |  |
| Silent Communication: whispered speech-to-clear speech conversion | 2010 |  |
| Acoustic compensation method for accepting different recording devices in body-conducted voice conversion | 2010 |  |

## neural-foundation-model-speech-transfer

- Table: [`neural-foundation-model-speech-transfer.csv`](neural-foundation-model-speech-transfer.csv) (1526 slot-filled, 40 pattern match, usual design in 28, 2 read in full)
- Inclusion rule: Speech or language decoders from EEG, MEG or intracranial recordings that initialize from a checkpoint pretrained on large neural corpora (a neural foundation model) and fine-tune it for word, phrase, sentence or speech-feature decoding. Boundary: speech-audio or video foundation models are excluded; reviews and dataset papers that only mention foundation models still count as pattern matches (upper bound); versions of one study count once.
- Used in: [Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models](../../reviews/decoding-listened-speech-from-raw-eeg-signals-using-subject-independent-embeddings-and-pre-trained-models/), [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../../reviews/do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/), [EEG-PRIME: Prototype-Aligned Representation Learning with Multi-Level Conditioning for EEG Decoding](../../reviews/eeg-prime-prototype-aligned-representation-learning-with-multi-level-conditioning-for-eeg-decoding/), [LEAF: Language-EEG Aligned Foundation Model for Brain-Computer Interfaces](../../reviews/leaf-language-eeg-aligned-foundation-model-for-brain-computer-interfaces/), [Towards Unified Neural Decoding with Brain Functional Network Modeling](../../reviews/towards-unified-neural-decoding-with-brain-functional-network-modeling/)

## neural-signal-training-augmentation

- Table: [`neural-signal-training-augmentation.csv`](neural-signal-training-augmentation.csv) (1526 slot-filled, 45 pattern match, usual design in 12, 2 read in full)
- Inclusion rule: Speech or language decoders from EEG, MEG, ECoG, sEEG or intracortical recordings that perturb or remix real training recordings to enlarge or regularize the training set (additive noise, shifts and crops, masking or channel dropout, scaling, mixup, injection of artifact or reference-channel signals). Boundary: signals generated by a model from speech or text belong to M03/synthetic-biosignal-training-data and are excluded; augmenting only the audio or text target is excluded; artifact removal without re-injection is excluded; reviews remain as pattern matches (upper bound); versions of one study count once.
- Used in: [Decoding Imagined Speech From EEG Using Transfer Learning](../../reviews/decoding-imagined-speech-from-eeg-using-transfer-learning/), [MEGState: Phoneme Decoding from Magnetoencephalography Signals](../../reviews/megstate-phoneme-decoding-from-magnetoencephalography-signals/), [Physiological Noise Augmentation Improves Non-Invasive Brain-to-Speech](../../reviews/physiological-noise-augmentation-improves-non-invasive-brain-to-speech/), [Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data](../../reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data/)

## neural-speech-detector-transfer

- Table: [`neural-speech-detector-transfer.csv`](neural-speech-detector-transfer.csv) (1526 slot-filled, 22 pattern match, usual design in 15, 3 read in full)
- Inclusion rule: Same population as M06 neural-speech-event-detection. Design compared: how the detector is trained relative to its test data: within one participant and one speech mode only; transfer across speech modes (trained on one mode, tested on another); testing on participants not used for training (leave-one-subject-out or train-on-one, test-on-another); pooled multi-participant training. Boundary: one detector trained jointly on two modes (e.g. perception and production) is not transfer; studies without source text are unclassified.
- Used in: [Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects](../../reviews/imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and/), [MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data](../../reviews/meg-to-meg-transfer-learning-and-cross-task-speech-silence-detection-with-limited-data/), [The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings](../../reviews/the-nested-hierarchy-of-overt-mouthed-and-imagined-speech-activity-evident-in-intracranial-recording/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| Imagined Speech State Classification for Robust Brain-Computer Interface |  |  |
| SACM: SEEG-Audio Contrastive Matching for Chinese Speech Decoding |  |  |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration |  |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| Characterization of Speech Imagery in Scalp EEG and Comparison with Motor Imagery | 2026 |  |
| Characterization of Speech Imagery in Scalp EEG and Comparison with Motor Imagery | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| doi-10.1016-j.celrep.2024.114924 |  |  |
| Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses | 2024 |  |
| Key considerations in designing a speech brain-computer interface | 2017 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings | 2022 |  |
| doi-10.1101-2024.03.16.585337 |  |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| doi-10.1101-2025.04.24.25326368 |  |  |
| doi-10.1109-tnsre.2022.3207624 | 2022 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation | 2026 |  |
| doi-10.21437-interspeech.2024-1289 |  |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings | 2019 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| Probabilistic Modeling of Neural Data for Analysis and Synthesis of Speech | 2012 |  |
| Using articulated speech EEG signals for imagined speech decoding | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| The “Sound of Silence” in EEG — Cognitive voice activity detection |  |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| Consistent spectro-spatial features of human ECoG successfully decode naturalistic behavioral states | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2023 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: A pilot study with an ALS participant | 2024 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal language | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Minimally invasive implantation of scalable high-density cortical microelectrode arrays for multimodal neural decoding and stimulation | 2025 |  |
| Minimally invasive implantation of scalable high-density cortical microelectrode arrays for multimodal neural decoding and stimulation | 2025 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals | 2014 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Unsupervised Decoding of Long-Term, Naturalistic Human Neural Recordings | 2016 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings. | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages | 2024 |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |

## neural-speech-mode-classifier-participant-transfer

- Table: [`neural-speech-mode-classifier-participant-transfer.csv`](neural-speech-mode-classifier-participant-transfer.csv) (3268 slot-filled, 27 pattern match, usual design in 30, 4 read in full)
- Inclusion rule: Neural classifiers whose output is a speech state: speech present versus absent (frame, event or trial level) or a choice among speech modes (production, perception, imagery, mouthing, reading), from EEG, MEG, ECoG, sEEG, intracortical or fNIRS recordings, in any speech mode. Boundary: content decoders (words, phonemes, sentences) without a speech-state output, neuroscience or connectivity analyses without a classifier, fMRI, acoustic voice activity detection, reviews and papers that only cite a classifier are excluded; versions and multiple reports of one experiment merged by title; studies known only from reference lists or summaries counted as prior without source text; first-public dates from the earliest version. Same population as M08 neural-speech-mode-classification. Design compared: whether the classifier is tested on participants whose data were not used for training (leave-one-subject-out, train on one and test on another, subject-independent models) or trained and tested within each participant only; transfer between speech modes within a participant is not participant transfer.
- Used in: [Speech mode classification from electrocorticography: transfer between electrodes and participants](../../reviews/speech-mode-classification-from-electrocorticography-transfer-between-electrodes-and-participants/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| MindGPT: Advancing Human-AI Interaction with Non-Invasive fNIRS-Based Imagined Speech Decoding |  |  |
| Imagined Speech State Classification for Robust Brain-Computer Interface |  |  |
| SACM: SEEG-Audio Contrastive Matching for Chinese Speech Decoding |  |  |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration |  |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| Characterization of Speech Imagery in Scalp EEG and Comparison with Motor Imagery | 2026 |  |
| Characterization of Speech Imagery in Scalp EEG and Comparison with Motor Imagery | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| doi-10.1016-j.celrep.2024.114924 |  |  |
| Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses | 2024 |  |
| Key considerations in designing a speech brain-computer interface | 2017 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Mimed speech as an intermediary state between overt and imagined speech production in an electrocorticography study | 2025 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Decoding speech intent from non-frontal cortical areas | 2025 |  |
| doi-10.1088-1741-2552-adf2de |  |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Imagined speech can be decoded from low- and cross-frequency features in perceptual space | 2021 |  |
| The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings | 2022 |  |
| doi-10.1101-2024.03.16.585337 |  |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| doi-10.1101-2025.04.24.25326368 |  |  |
| doi-10.1109-tnsre.2022.3207624 | 2022 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Don't put words in my mouth: speech perception can falsely activate a brain-computer interface | 2025 |  |
| The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation | 2026 |  |
| doi-10.21437-interspeech.2024-1289 |  |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings | 2019 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface | 2018 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| Comparative Analysis of Tri-Polar Concentric Ring and Conventional Electrodes for Overt and Covert Speech | 2026 |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| Probabilistic Modeling of Neural Data for Analysis and Synthesis of Speech | 2012 |  |
| Using articulated speech EEG signals for imagined speech decoding | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| The “Sound of Silence” in EEG — Cognitive voice activity detection |  |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| Speech mode classification from electrocorticography: transfer between electrodes and participants | 2025 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Don't put words in my mouth: Speech perception can generate False Positive activations in speech motor cortex | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| Consistent spectro-spatial features of human ECoG successfully decode naturalistic behavioral states | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2023 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: A pilot study with an ALS participant | 2024 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations | 2024 |  |
| Decoding speech intent from non-frontal cortical areas | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal language | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Don’t put words in my mouth: speech perception can falsely activate a brain-computer interface | 2025 |  |
| Mimed speech as an intermediary state between overt and imagined speech | 2025 |  |
| Mimed speech as an intermediary state between overt and imagined speech production in an electrocorticography study | 2025 |  |
| Mimed speech as an intermediary state between overt and imagined speech production in an electroencephalography study | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Minimally invasive implantation of scalable high-density cortical microelectrode arrays for multimodal neural decoding and stimulation | 2025 |  |
| Minimally invasive implantation of scalable high-density cortical microelectrode arrays for multimodal neural decoding and stimulation | 2025 |  |
| Comparative Analysis of Tri-Polar Concentric Ring and Conventional Electrodes for Overt and Covert Speech | 2026 |  |
| Comparative Analysis of Tri-Polar Concentric Ring and Conventional Electrodes for Overt and Covert Speech | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals | 2014 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Unsupervised Decoding of Long-Term, Naturalistic Human Neural Recordings | 2016 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings. | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG | 2022 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages | 2024 |  |
| Speech mode classi | 2025 |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |

## noninvasive-cross-dataset-pooled-training

- Table: [`noninvasive-cross-dataset-pooled-training.csv`](noninvasive-cross-dataset-pooled-training.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening to or reading words, sentences or stories), any decoder type. Boundary: a study that also decodes imagined or spoken items counts when it decodes a perception condition; excluded are production-only tasks (imagined, covert, mimed, spoken, read aloud, typed), reviews, datasets without a decoder, neurophysiology or clinical studies without a language decoder, acoustic or envelope reconstruction, attention decoding, sub-word units or speech detection only, visual-image captioning, selection spellers and other signals (fMRI, fNIRS, intracranial). Versions and further reports of one study are merged. Works the target cites that are absent from the collection are added and decided by the same rule. prior = first public before 2024-11; [concurrent] 2024-11 to 2025-11 (target first public 2025-05, arXiv:2505.13446v1); [later] after 2025-11. Design compared here: M03 training pool. Other designs: M07 language model used at inference (none; pretrained language model as text generator; separate language model scoring brain evidence at inference); M03 training pool (one dataset; corpora pooled from one recording setup; recordings pooled across scanners; self-supervised cross-dataset pre-training only); M12 controls (no-brain input: noise, shuffled, synthetic or language-model-only).
- Used in: [Unlocking Non-Invasive Brain-to-Text](../../reviews/unlocking-non-invasive-brain-to-text/)

| Paper | Year | Evidence |
| --- | --- | --- |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Brain wave recognition of words | 1997 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| DeWave: Discrete encoding of EEG waves for EEG to text translation (Duan et al., NeurIPS 2023) | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| Resolving Domain Shift For Representations Of Speech In Non-Invasive Brain Recordings (Ridge and Parker Jones) | 2024 |  |

## noninvasive-language-decoder-training-data-scale

- Table: [`noninvasive-language-decoder-training-data-scale.csv`](noninvasive-language-decoder-training-data-scale.csv) (1526 slot-filled, 131 pattern match, usual design in 21, 7 read in full)
- Inclusion rule: Speech or language decoders (production, perception, reading or auditory attention to speech) from non-invasive brain recordings (scalp EEG, MEG, fMRI, fNIRS) whose text states the amount of training data, first public before 2024-01; design compared: whether decoding performance is analysed against training-data amount (within or across participants). Boundary: motor, visual, affective, P300 and clinical-state decoders, reviews, non-neural signals, animal recordings and studies without a decoder are excluded; versions of one study count once; concurrent (2024-01 to 2025-01) and later work is listed but not counted.
- Used in: [LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale](../../reviews/libribrain-over-50-hours-of-within-subject-meg-to-improve-speech-decoding-methods-at-scale/), [LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale](../../reviews/libribrain100-one-hundred-hours-of-broad-and-deep-meg-data-for-neural-speech-decoding-at-scale/), [Optimizing fMRI Data Acquisition for Decoding Natural Speech with Limited Participants](../../reviews/optimizing-fmri-data-acquisition-for-decoding-natural-speech-with-limited-participants/), [Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data](../../reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG | 2020-03 |  |
| Decoding Imagined Speech using Wavelet Features and Deep Neural Networks | 2020-03 |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification | 2021-12 |  |
| Decoding speech perception from non-invasive brain recordings | 2022-08 |  |
| A note on decoding elicited and self-generated inner speech | 2021 |  |
| Exploratory methods for high-performance EEG speech decoding | 2021 |  |
| Decoding Imagined Speech From EEG Using Transfer Learning | 2021 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning | 2019 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Semantic reconstruction of continuous language from non-invasive brain recordings | 2023 |  |
| Decoding Speech Perception by Native and Non-Native Speakers Using | 2013 |  |
| The Pathways for Intelligible Speech: Multivariate and Univariate Perspectives | 2014 |  |
| Vowel decoding from single-trial speech-evoked electrophysiological | 2017 |  |
| Neural decoding of attentional selection in multi-speaker environments | 2018 |  |
| Real-Time Tracking of Selective Auditory Attention From M/EEG | 2018 |  |
| Speaker-independent auditory attention decoding without access to clean speech sources. | 2019 |  |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods. | 2019 |  |
| Determining the Optimal Number of MEG Trials: A Machine Learning and | 2019 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning | 2020 |  |
| EEG-based detection of the locus of auditory attention with convolutional neural networks | 2021 |  |
| Extracting the Auditory Attention in a Dual-Speaker Scenario From EEG | 2021 |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2022 |  |

## noninvasive-sentence-decoder-training-recordings

- Table: [`noninvasive-sentence-decoder-training-recordings.csv`](noninvasive-sentence-decoder-training-recordings.csv) (1526 slot-filled, 111 pattern match, usual design in 15, 5 read in full)
- Inclusion rule: Sentence or word-sequence text decoders from scalp EEG or MEG, first public before 2026-02, any task (perception, reading, speaking, imagined speech, typing). Boundary: closed-set word or character classifiers, speech or waveform synthesis scored only through an ASR, intracranial recordings, reviews, datasets without a decoder and non-neural signals are excluded; versions of one study count once; works dated within 2026 without a month are date unresolved and not counted as prior. Design compared: where the training recordings come from (public listening or reading corpora versus recordings of the decoded production task made for the study) and how many hours each participant contributes.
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

## noninvasive-speech-production-cross-device-pooled-training

- Table: [`noninvasive-speech-production-cross-device-pooled-training.csv`](noninvasive-speech-production-cross-device-pooled-training.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Non-invasive EEG or surface-EMG decoders of produced speech (silent, attempted, imagined or overt) that train on data from more than one person or recording device and report a test on a person or device in the pool; classified by what is pooled (other participants on the same device; other devices or tasks; patient plus healthy data). Boundary: perception-only decoders, invasive recordings, reviews and datasets without a decoder are excluded; versions count once.
- Used in: [Large-scale training data enhances silent speech decoding with around-ear EEG](../../reviews/large-scale-training-data-enhances-silent-speech-decoding-with-around-ear-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |

## normal-speech-model-transfer-to-unvoiced-or-body-conducted-input

- Table: [`normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv`](normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv) (1526 slot-filled, 155 pattern match, usual design in 2, 6 read in full)
- Inclusion rule: Recognizers for whispered, murmured or body-conducted speech that obtain the acoustic model from normal (air-microphone, voiced) speech models by retraining, MAP or MLLR-family adaptation or speaker adaptive training, or that train on the target speaking mode from scratch; design compared is the transfer method and the amount of target-mode data. Boundary: conversion systems without a recognizer, enhancement front ends that leave the model unchanged, and reviews are excluded; multiple reports of one experiment count once.
- Used in: [Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation](../../reviews/accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a/), [Acoustic Model Training for Non-Audible Murmur Recognition Using Transformed Normal Speech Data](../../reviews/acoustic-model-training-for-non-audible-murmur-recognition-using-transformed-normal-speech-data/), [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../../reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone/), [Non-Audible Murmur (NAM) Recognition](../../reviews/non-audible-murmur-nam-recognition/), [Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone](../../reviews/non-audible-murmur-nam-speech-recognition-using-a-stethoscopic-nam-microphone/), [Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin](../../reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin/)

## overt-silent-joint-training

- Table: [`overt-silent-joint-training.csv`](overt-silent-joint-training.csv) (1526 slot-filled, 354 pattern match, usual design in 31, 5 read in full)
- Inclusion rule: Studies with any signal (video, ultrasound, EMG, neural, other) whose ledger mentions both overt (normal, vocalized, voiced, audible, modal) and silent (mouthed, silently articulated, unvoiced) speech production. The design compared is how overt recordings enter the training of a silent-speech decoder: pooled training without a cross-mode term, fine-tuning from an overt model, time-aligned target transfer (DTW / CCA from vocalized to silent), domain-adversarial invariance, or an explicit distance or divergence between paired overt and silent representations or outputs (metric learning, KL, contrastive, triplet). Boundary: overt-only training applied to silent test data belongs to M04 overt-to-silent-transfer; whisper-to-normal acoustic conversion and perception-versus-production comparisons are excluded; a study counts under every design its full text names (upper bound, related-work mentions included); reviews count as pattern matches only; versions of one study count once.
- Used in: [Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning](../../reviews/improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning/), [LipLearner: Customizable Silent Speech Interactions on Mobile Devices](../../reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices/), [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../../reviews/sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/), [Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training](../../reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training/)

## overt-to-imagined-neural-transfer

- Table: [`overt-to-imagined-neural-transfer.csv`](overt-to-imagined-neural-transfer.csv) (1526 slot-filled, 328 pattern match, usual design in 13, 4 read in full)
- Inclusion rule: Decoders (classification or reconstruction) of imagined, covert or inner speech from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) in studies that also record an overt condition. Design compared: how overt data enter the imagined decoder: none (imagined trials only, overt analysed separately), an overt-trained model applied to imagined trials, or overt data used in training (shared features, transfer, fine-tuning, domain adaptation). Boundary: reviews, perception studies, speaker identification and studies without an overt condition are excluded; versions once; prior = first public before 2022-07.
- Used in: [EEG-based Speech Decoding Based on Multi-mode Joint Modeling](../../reviews/eeg-based-speech-decoding-based-on-multi-mode-joint-modeling/), [Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech](../../reviews/feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech/), [From pronounced to imagined: improving speech decoding with multi-condition EEG data](../../reviews/from-pronounced-to-imagined-improving-speech-decoding-with-multi-condition-eeg-data/), [Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework](../../reviews/semantic-aware-decoding-of-covert-inner-speech-a-multimodal-eeg-emg-audio-framework/), [Towards Voice Reconstruction from EEG during Imagined Speech](../../reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech/), [Word classification across speech modes from low-density electrocorticography signals](../../reviews/word-classification-across-speech-modes-from-low-density-electrocorticography-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021 |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech |  |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data | 2018 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech |  |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| doi-10.1088-1741-2560-8-4-046028 |  |  |
| Imagined speech can be decoded from low- and cross-frequency features in perceptual space | 2021 |  |
| Speech imagery decoding as a window to speech planning and production | 2022 |  |
| doi-10.1109-tbme.2021.3132861 |  |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| doi-10.3389-fnhum.2014.00125 |  |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents | 2016 |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Magnetoencephalography Signals | 2020 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |
| Neural Speech Decoding for Amyotrophic Lateral Sclerosis |  |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |

## paired-modality-input-annealed-out-during-decoder-training

- Table: [`paired-modality-input-annealed-out-during-decoder-training.csv`](paired-modality-input-annealed-out-during-decoder-training.csv) (1526 slot-filled, 32 pattern match, usual design in 2, 4 read in full)
- Inclusion rule: Population: fMRI decoders that generate free text (captions or sentences) describing viewed natural images or videos; prior = first public before 2021-01, [concurrent] 2021-01 to 2022-01, [later] after 2022-01 (target first public 2021-07). Design compared: how a paired stimulus (image or audio) available only in training enters the training of the brain decoder: (a) brain map fitted separately to a fixed pretrained feature space, then a fixed caption generator, including a hard swap of the image encoder for the brain map; (b) random per-example mixing of modalities into one decoder; (c) the paired-stimulus features fed into the same decoder alongside the brain features with a weight annealed to zero during training. Boundary: decoders of heard, read or imagined language, retrieval or identification without generated text, imagery-only decoders, EEG, MEG and intracranial decoders, reviews, surveys and neuroscience analyses are excluded; versions of one study are merged; fMRI caption generators outside the collection found through the earliest caption work and its citing literature are added. Cross-signal check for design (c): two main-text keyword searches over every paper in the collection (any signal), each hit decided at the matching passage.
- Used in: [A dual-channel language decoding from brain activity with progressive transfer training](../../reviews/a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training/)

| Paper | Year | Evidence |
| --- | --- | --- |
| MIND FORMER : S EMANTIC ALIGNMENT OF MULTI - SUBJECT F MRI FOR BRAIN DECODING | 2024 |  |
| BrainChat: Decoding Semantic Information from fMRI using Vision-language Pretrained Models | 2024 |  |
| Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing | 2025 |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| EmoMind: Decoding Affective Captions from Human Brain fMRI | 2026 |  |
| BrainJanus: A Unified Model for Understanding and Generation across Brain, Vision, and Language | 2026 |  |
| A dual-channel language decoding from brain activity with progressive transfer training | 2021 |  |
| From Sight to Insight: A Multi-task Approach with the Visual Language Decoding Model | 2024 |  |
| Mind Captioning: Evolving descriptive text of mental content from human brain activity | 2025 |  |
| Generating Natural Language Descriptions for Semantic Representations of Human Brain Activity | 2016 |  |
| Generation of Viewed Image Captions From Human Brain Activity Via Unsupervised Text Latent Space | 2020 |  |
| A neural decoding algorithm that generates language from visual activity evoked by natural images | 2021 |  |

## per-talker-confusion-visemes

- Table: [`per-talker-confusion-visemes.csv`](per-talker-confusion-visemes.csv) (3268 slot-filled, 139 pattern match, usual design in 0, 6 read in full)
- Inclusion rule: The one filtered lip-reading decoder population (the record names optical-camera input and lip reading, VSR or AVSR, or the title names a lip-reading term; non-decoders removed by a checked list and a recognizer-term filter; versions merged by key, real title and a checked pair list; target excluded), dated against 2014-12 (ISVC 2014, 8-10 December 2014): 110 prior (before 2014-06), 13 [concurrent] (2014-06 to 2015-06), 740 [later], 1 date unresolved; two decoders the target cites that the collection lacks (Hazen et al. 2004, Finn and Montgomery 1988) are added as prior decoders with no source text, giving 112 prior. Each prior is classified by the recognition unit its main text names, by whether it compares two or more viseme sets as recognition or representation units, and by whether it derives viseme classes from a machine recogniser's confusions, per talker or pooled. Boundary: related-work mentions count in the keyword tier (upper bound); the checked design counts need the study's own experiment; perception-only viseme studies and talking-head synthesis without a recogniser are outside the population. A decoder counts for this topic when its own experiment derives viseme classes from a machine recogniser's confusions and recognises with them.
- Used in: [Speaker-independent machine lip-reading with speaker-dependent viseme classifiers](../../reviews/speaker-independent-machine-lip-reading-with-speaker-dependent-viseme-classifiers/), [Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?](../../reviews/which-phoneme-to-viseme-maps-best-improve-visual-only-computer-lip-reading/)

## perceived-speech-meg-input-normalization

- Table: [`perceived-speech-meg-input-normalization.csv`](perceived-speech-meg-input-normalization.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Classifiers of perceived speech units (phonemes, phone pairs, phonetic features, syllables) or of speech activity (speech versus silence) from non-invasive MEG recorded while people listen to speech. Boundary: word-level, sentence and semantic decoders, segment retrieval, sound-category decoding, production, imagery and covert tasks, EEG-only and intracranial recordings, datasets with word-level baselines only, reviews and neurophysiology studies without a classifier are excluded; versions of one study are merged by title; every work the target cites is screened by the same rule. One population for M03 and M06.
- Used in: [MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification](../../reviews/megconformer-conformer-based-meg-decoder-for-robust-speech-and-phoneme-classification/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding Phone Pairs from MEG Signals Across Speech Modalities | 2025 |  |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| MEGState: Phoneme Decoding from Magnetoencephalography Signals |  |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification | 2026 |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks |  |  |
| Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG | 2026 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning | 2024 |  |
| Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition | 2026 |  |
| Neural dynamics of phoneme sequences reveal position-invariant code for content and order | 2022 |  |
| Introducing MEG-MASC a high-quality magneto-encephalography dataset |  |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks | 2021 |  |

## perceived-speech-meg-phoneme-class-balancing

- Table: [`perceived-speech-meg-phoneme-class-balancing.csv`](perceived-speech-meg-phoneme-class-balancing.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Classifiers of perceived speech units (phonemes, phone pairs, phonetic features, syllables) or of speech activity (speech versus silence) from non-invasive MEG recorded while people listen to speech. Boundary: word-level, sentence and semantic decoders, segment retrieval, sound-category decoding, production, imagery and covert tasks, EEG-only and intracranial recordings, datasets with word-level baselines only, reviews and neurophysiology studies without a classifier are excluded; versions of one study are merged by title; every work the target cites is screened by the same rule. One population for M03 and M06.
- Used in: [MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification](../../reviews/mebm-phoneme-multi-scale-enhanced-brainmagic-for-end-to-end-meg-phoneme-classification/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding Phone Pairs from MEG Signals Across Speech Modalities | 2025 |  |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| MEGState: Phoneme Decoding from Magnetoencephalography Signals |  |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification | 2026 |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks |  |  |
| Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG | 2026 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning | 2024 |  |
| Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition | 2026 |  |
| Neural dynamics of phoneme sequences reveal position-invariant code for content and order | 2022 |  |
| Introducing MEG-MASC a high-quality magneto-encephalography dataset |  |  |
| Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks | 2021 |  |

## perceived-speech-noninvasive-cross-listener-training

- Table: [`perceived-speech-noninvasive-cross-listener-training.csv`](perceived-speech-noninvasive-cross-listener-training.csv) (1526 slot-filled, 581 pattern match, usual design in 8, 5 read in full)
- Inclusion rule: Decoders that classify or identify heard speech (spoken words, syllables, sentences, stories, speech categories, time segments of a heard narrative, or the attended talker or stream) from non-invasive recordings (scalp EEG, MEG, fMRI, fNIRS), scored on single trials, segments or trial averages. Boundary: production, imagery, reading and lip-reading tasks; activation, ERP, encoding or connectivity studies without a decoder; envelope tracking used only to predict intelligibility; non-speech sounds only; and reviews are excluded. Versions of one study count once. The same population is used for M03, M05, M08 and M12.
- Used in: [Speech Recognition via fNIRS Based Brain Signals](../../reviews/speech-recognition-via-fnirs-based-brain-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| What Was I Thinking? Using Multi-Voxel Pattern Analysis to Identify Shared Neural Representations Between External and Internal Speech | 2017 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| Decoding Speech Perception by Native and Non-Native Speakers Using | 2013 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| Robust decoding of selective auditory attention from MEG in a competin | 2015 |  |
| Target speaker detection with concealed EEG around the ear | 2016 |  |
| Functional and spatial segregation within the inferior frontal and superior temporal cortices during listening, articulation imagery, and production of vowels | 2017 |  |
| Decoding four different sound-categories in the auditory cortex using functional near-infrared spectroscopy | 2016 |  |
| Attentional selection in a cocktail party environment can be decoded from single-trial EEG | 2015 |  |
| Decoding spatial attention with EEG and virtual acoustic space | 2017 |  |
| A Graphical Model for Online Auditory Scene Modulation Using EEG Evidence for Attention. | 2017 |  |
| A Reduced-Dimension fMRI Shared Response Model | 2015 |  |
| Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach | 2017 |  |
| Sensorimotor Representation of Speech Perception. Cross-Decoding of Place | 2018 |  |

## perceived-word-decoder-brain-encoder-pretraining

- Table: [`perceived-word-decoder-brain-encoder-pretraining.csv`](perceived-word-decoder-brain-encoder-pretraining.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening or reading), any decoder type; production-only tasks, reviews, datasets without a decoder, neurophysiology without a language decoder, acoustic or envelope reconstruction, sub-word units only, spellers and other signals excluded; versions merged. Population: the 39 prior perception decoders of this topic table's screen at 2026-05 plus the works the target cites that decode words (LibriBrain baseline, DeWave and Ridge and Parker Jones 2024 from the 2025-05 screen), re-dated to the target window. Design compared: whether the brain encoder is pre-trained with a self-supervised objective before supervised word or text decoding, on the task recordings or on other recordings; a pretrained speech or language model on the stimulus or output side does not count. prior = first public before 2025-08-02; [concurrent] 2025-08-02 to 2026-08-02 (target first public 2026-02-02, arXiv:2602.02494v1); [later] after 2026-08-02
- Used in: [MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training](../../reviews/meg-xl-data-efficient-brain-to-text-via-long-context-pre-training/)

## phone-class-loss-weighting

- Table: [`phone-class-loss-weighting.csv`](phone-class-loss-weighting.csv) (1526 slot-filled, 22 pattern match, usual design in 12, 5 read in full)
- Inclusion rule: Speech decoders or synthesizers whose input is a non-acoustic or articulatory signal (sEMG, lip or face video including audio-visual systems, ultrasound, articulography, EEG, MEG, ECoG or intracortical recordings) and whose training objective or matching cost is weighted per output class (phone, viseme, tone, word, speech or non-speech) or per example by frequency or difficulty. Boundary: weights that only balance separate loss terms (multi-task or uncertainty weighting), stream or modality fusion weights, image segmentation of ultrasound or MRI, acoustic-input systems, non-speech tasks (attention, seizure, comprehension state, active speaker detection), perceived-speech decoders (listening or viewing; the target is a production study), reviews and works that only cite or propose such weighting as future work are excluded; versions of one study count once; dated by first public version.
- Used in: [Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish](../../reviews/adaptive-phone-wise-weighted-loss-for-silent-speech-restoration-in-continuous-spanish/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Audio-Visual Wake Word Spotting System for MISP Challenge 2021 | 2022 |  |
| VE-KWS: Visual Modality Enhanced End-to-End Keyword Spotting | 2023 |  |
| CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding | 2025 |  |
| CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding | 2025 |  |
| Transfer Learning from ImageNet for MEG-Based Decoding of Imagined Speech |  |  |
| Transfer Learning from ImageNet for MEG-Based Decoding of Imagined Speech | 2026 |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading | 2021 |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading | 2021 |  |
| Progressive transfer learning Unifies Multi-Corpus EEG for robust and scalable Imagined-Speech decoding |  |  |
| doi-10.1016-j.celrep.2024.114924 |  |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| doi-10.1109-ojemb.2024.3374966 | 2024 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Relying on critical articulators to estimate vocal tract spectra in an articulatory-acoustic database | 2010 |  |
| isca-wand17_interspeech |  |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal language | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| A Kazakh language Dataset of Lip Movements for Command Recognition | 2025 |  |
| Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling | 2025 |  |
| Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment | 2026 |  |

## phoneme-error-augmentation-for-text-reconstruction

- Table: [`phoneme-error-augmentation-for-text-reconstruction.csv`](phoneme-error-augmentation-for-text-reconstruction.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Any decoder in the whole collection (7,274 unique studies) whose phoneme- or viseme-to-text (or -to-word) model is trained on synthetically corrupted unit strings (random insertion, deletion, substitution, swapping, masking) or on recognizer outputs. Boundary: image or audio augmentation, label noise in the recognizer's own targets, and perception studies of phoneme errors are excluded.
- Used in: [Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction](../../reviews/phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction/)

## pooled-neural-decoder-subject-parameters

- Table: [`pooled-neural-decoder-subject-parameters.csv`](pooled-neural-decoder-subject-parameters.csv) (1526 slot-filled, 21 pattern match, usual design in 5, 6 read in full)
- Inclusion rule: Speech or language decoders from neural recordings (EEG, MEG, fMRI, ECoG, sEEG, intracortical) that train one model on data pooled across participants and give each participant its own parameters (subject layer or matrix, subject embedding, subject-specific read-in, readout or adapter). Each study gets one design label at its method passage: full-rank per-subject matrix; subject embedding; shared weight plus low-rank per-subject correction; per-subject head. Boundary: per-participant models, whole-model fine-tuning without subject parameters, pooled models without subject parameters, non-language tasks (images, attention tracking) and reviews are excluded; versions of one study count once. prior = first public before 2025-04; [concurrent] 2025-04 to 2026-04 (target first public 2025-10, arXiv v1); [later] after 2026-04.
- Used in: [Mitigating Subject Dependency in EEG Decoding with Subject-Specific Low-Rank Adapters](../../reviews/mitigating-subject-dependency-in-eeg-decoding-with-subject-specific-low-rank-adapters/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Brain-to-Text Decoding: A Non-invasive Approach via Typing |  |  |
| Pretraining Large Brain Language Model for Active BCI: Silent Speech |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| Optimizing fMRI Data Acquisition for Decoding Natural Speech with Limited Participants | 2025 |  |
| Towards Unified Neural Decoding with Brain Functional Network Modeling |  |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| Mitigating Subject Dependency in EEG Decoding with Subject-Specific Low-Rank Adapters | 2025 |  |
| Decoding non-invasive brain activity with novel deep-learning approaches |  |  |
| A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals | 2025 |  |
| A cross-species neural foundation model for end-to-end speech decoding |  |  |
| What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval | 2026 |  |
| What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval | 2026 |  |
| Cross-Subject Semantic Decoding with Shared-Space Alignment for Generalized Neural Representation Learning | 2026 |  |
| Cross-Subject Semantic Decoding with Shared-Space Alignment for Generalized Neural Representation Learning | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval | 2026 |  |
| Cross-Subject Generalization in Decoding Perceived Speech from Non-Invasive Brain Recordings | 2026 |  |
| Subject-Invariant Cross-Modal Decoding of Perceived Speech from Brain Recordings | 2026 |  |
| The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding |  |  |
| Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding | 2026 |  |
| HDND: Hierarchical Dynamic Neural Decoding for Multilingual Word/Character Retrieval from Non-Invasive Brain Recordings | 2026 |  |
| HDND for Multilingual Word/Character Retrieval from Non-Invasive Brain Recordings | 2026 |  |
| Subject-Invariant Cross-Modal Decoding of Perceived Speech from Brain Recordings | 2026 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Noninvasive decoding of typed sentences from human brain activity | 2026 |  |
| Large-scale training data enhances silent speech decoding with around-ear EEG |  |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| Cross-subject decoding of human neural data for speech Brain Computer Interfaces | 2026 |  |
| HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction | 2026 |  |
| Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding | 2026 |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations | 2025 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Noninvasive decoding of typed sentences from human brain activity | 2026 |  |
| Noninvasive decoding of typed sentences from human brain activity | 2026 |  |

## pretrained-asr-initialisation-multilingual-avsr

- Table: [`pretrained-asr-initialisation-multilingual-avsr.csv`](pretrained-asr-initialisation-multilingual-avsr.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Multilingual VSR/AVSR decoders with text output that share or transfer a model across two or more languages, dated against 2025-02 (prior before 2024-08). Each prior study with source text is labelled from keyword matches read at the matching passage by how its recognizer is initialised: from a large ASR model trained on transcribed audio (Whisper); from a self-supervised audio model; Whisper used only to identify the language or label extra data; or none of these. A second label records whether training withholds a whole modality (modality dropout) and where the withheld stream enters: before fusion into one encoder, or at the decoder's cross-attention. Boundary: a model named only as a baseline or in related work does not count as initialisation; frame-level masking, ordinary feature dropout and an encoder pretrained elsewhere with modality dropout do not count as modality dropout; versions count once.
- Used in: [mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition](../../reviews/mwhisper-flamingo-for-multilingual-audio-visual-noise-robust-speech-recognition/)

## self-supervised-pretraining

- Table: [`self-supervised-pretraining.csv`](self-supervised-pretraining.csv) (1526 slot-filled, 123 pattern match, usual design in 31, 3 read in full)
- Inclusion rule: Include studies that pre-train an encoder on unlabelled non-audio-only input (video, audio-visual, biosignal or neural recordings) with a self-supervised or teacher-generated objective (masked prediction, contrastive, feature regression, cross-modal distillation) before supervised fine-tuning for speech or text decoding. Boundary: exclude audio-only self-supervised ASR; exclude studies that only reuse a released pre-trained checkpoint without training a new objective; count versions of one study once.
- Used in: [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../../reviews/av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/), [Jointly Learning Visual and Auditory Speech Representations from Raw Data](../../reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data/), [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../../reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/), [LiRA: Learning Visual Speech Representations from Audio through Self-supervision](../../reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision/), [Pretraining Large Brain Language Model for Active BCI: Silent Speech](../../reviews/pretraining-large-brain-language-model-for-active-bci-silent-speech/), [Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation](../../reviews/self-supervised-audio-visual-speech-representations-learning-by-multimodal-self-distillation/), [Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs](../../reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs/), [Visual Speech Recognition for Multiple Languages in the Wild](../../reviews/visual-speech-recognition-for-multiple-languages-in-the-wild/)

## single-shared-model-multilingual-lip-reading

- Table: [`single-shared-model-multilingual-lip-reading.csv`](single-shared-model-multilingual-lip-reading.csv) (1526 slot-filled, 79 pattern match, usual design in 9, 5 read in full)
- Inclusion rule: Lip-reading, VSR and AVSR decoders with text output whose own experiments train or test on two or more languages, merged by real title (the population of the published multilingual topic table romanized-and-automatic-label-supervision-multilingual-avsr plus MixSpeech), dated against 2024-01 (prior before 2023-07-18; [concurrent] 2023-07-18 to 2024-07-18). Each study is labelled by how its languages are served: one shared visual-only model (word, phrase or command level), one shared audio-visual model, a separate model per language, or English output only. Boundary: speech-to-speech translation, perception studies, surveys, datasets without a decoder and single-language decoders are excluded; related-work mentions do not count.
- Used in: [AudioVSR: Enhancing Video Speech Recognition with Audio Data](../../reviews/audiovsr-enhancing-video-speech-recognition-with-audio-data/), [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../../reviews/efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/), [Synchronous Bidirectional Learning for Multilingual Lip Reading](../../reviews/synchronous-bidirectional-learning-for-multilingual-lip-reading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| Harnessing GANs for Zero-shot Learning of New Classes in Visual Speech Recognition |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| LRWR: Large-Scale Benchmark for Lip Reading in Russian language |  |  |
| Perception Point: Identifying Critical Learning Periods in Speech for Bilingual Networks |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning |  |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition | 2023 |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| doi-10.3390-app13116521 | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish | 2022 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning | 2022 |  |

## spatial-occlusion-augmentation-lip-reading

- Table: [`spatial-occlusion-augmentation-lip-reading.csv`](spatial-occlusion-augmentation-lip-reading.csv) (1526 slot-filled, 1108 pattern match, usual design in 172, 5 read in full)
- Inclusion rule: The same filtered decoder population, classified by whether training masks or erases spatial patches of the input frames (Cutout, random erasing, random patch occlusion) as data augmentation. Boundary: dropout on feature maps (spatial dropout), time masking of whole frames, mixup and crop/flip do not count; citations of the target in comparison tables are not designs; reading of every prior and concurrent hit.
- Used in: [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../../reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/)

## speaker-embedding-conditioning

- Table: [`speaker-embedding-conditioning.csv`](speaker-embedding-conditioning.csv) (1526 slot-filled, 42 pattern match, usual design in 20, 4 read in full)
- Inclusion rule: Studies that decode speech or text from a non-acoustic speech signal (articulatory imaging, EMA/PMA, EMG, lip or face video, neural recordings) with one model shared across speakers that is conditioned on a per-speaker or per-utterance embedding (x-vector, i-vector, d-vector/GE2E, speaker-encoder output, learned subject embedding). Boundary: acoustic-only systems, audio-visual enhancement or separation with noisy audio at test, speaker embeddings used only as an output-similarity metric, and reviews are excluded (they inflate the pattern match, an upper bound); versions count once.
- Used in: [Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces](../../reviews/neural-speaker-embeddings-for-ultrasound-based-silent-speech-interfaces/), [Speaker disentanglement in video-to-speech conversion](../../reviews/speaker-disentanglement-in-video-to-speech-conversion/), [Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data](../../reviews/speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data/), [Style Modeling for Multi-Speaker Articulation-to-Speech](../../reviews/style-modeling-for-multi-speaker-articulation-to-speech/)

## speech-bci-calibration-data

- Table: [`speech-bci-calibration-data.csv`](speech-bci-calibration-data.csv) (1526 slot-filled, 51 pattern match, usual design in 4, 3 read in full)
- Inclusion rule: Neural speech-decoding studies (intracortical, ECoG, sEEG, EEG) that state how much same-participant calibration or training data the decoder needs, or how it is recalibrated across days. Included: daily supervised recalibration, cumulative multi-day training, unsupervised or no recalibration, cross-participant pretraining. Excluded: non-neural silent-speech sensors; perception-only recalibration studies; cursor or handwriting BCIs unless they decode speech.
- Used in: [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../../reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/)

## speech-signal-verification-enrollment

- Table: [`speech-signal-verification-enrollment.csv`](speech-signal-verification-enrollment.csv) (1526 slot-filled, 75 pattern match, usual design in 27, 3 read in full)
- Inclusion rule: Studies that verify or identify a user from speech-production signals (voice, whisper, non-audible murmur, lip or face motion, articulatory or active-acoustic sensing, imagined-speech EEG), found by authentication, speaker or user verification/identification, biometric or impostor wording in the ledger; the design compared is how a user is enrolled and how impostor data and the decision threshold are obtained (enrollment session, impostor or background-speaker data, few-shot enrollment, threshold calibration). Boundary: surveys, datasets and studies that only mention biometrics count as pattern matches; attended-speaker detection in EEG is not verification; a study counts under every design its full text names; versions count once.
- Used in: [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../../reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/)

## synthetic-biosignal-training-data

- Table: [`synthetic-biosignal-training-data.csv`](synthetic-biosignal-training-data.csv) (1526 slot-filled, 13 pattern match, usual design in 8, 3 read in full)
- Inclusion rule: Include speech or language decoders (recognition or synthesis) from a non-acoustic speech signal (EMG, EEG, ECoG, ultrasound, articulography, MRI, lip or face video) that are trained on input signals generated by a model from speech, text or another signal, alone or mixed with real recordings. Boundary: signal-level augmentation of real recordings (noise, warping, channel dropout, SpecAugment) is excluded; synthetic target speech is M02 and excluded; speech-to-articulation or talking-face generators that are not used to train a decoder count as pattern matches only; versions of one study count once.
- Used in: [AudioVSR: Enhancing Video Speech Recognition with Audio Data](../../reviews/audiovsr-enhancing-video-speech-recognition-with-audio-data/), [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../../reviews/confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/), [Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation](../../reviews/decoding-eeg-speech-perception-with-transformers-and-vae-based-data-augmentation/), [DualLip: A System for Joint Lip Reading and Generation](../../reviews/duallip-a-system-for-joint-lip-reading-and-generation/), [Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation](../../reviews/improving-audiovisual-speech-recognition-through-synthetic-visual-data-augmentation/), [LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition](../../reviews/lipgen-viseme-guided-lip-video-generation-for-enhancing-visual-speech-recognition/), [Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild](../../reviews/multimodal-sensor-input-architecture-with-deep-learning-for-audio-visual-speech-recognition-in-wild/), [Personalized One-Shot Lipreading for an ALS Patient](../../reviews/personalized-one-shot-lipreading-for-an-als-patient/), [Synthesizing Ultrasonic Echo Profiles from Text for Open-Vocabulary Silent Speech Recognition](../../reviews/synthesizing-ultrasonic-echo-profiles-from-text-for-open-vocabulary-silent-speech-recognition/), [SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision](../../reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision/)

## training-data-scale-video-to-speech

- Table: [`training-data-scale-video-to-speech.csv`](training-data-scale-video-to-speech.csv) (1526 slot-filled, 165 pattern match, usual design in 59, 2 read in full)
- Inclusion rule: The 165-study video-to-speech population of components/M06/video-to-speech-synthesis, classified from the full text (reference list removed) by the training corpora and scale it names: GRID, LRW, LRS3, VoxCeleb2 audio-visual data, a corpus size of 1,000 hours or more, and model-size scaling. Boundary: a study counts under every corpus its text names, including related-work and evaluation-only mentions (upper bound); audio-only pre-training corpora are not counted; versions once.
- Used in: [Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis](../../reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis/), [LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading](../../reviews/lipsound2-self-supervised-pre-training-for-lip-to-speech-reconstruction-and-lip-reading/), [SVTS: Scalable Video-to-Speech Synthesis](../../reviews/svts-scalable-video-to-speech-synthesis/)

## ultrasound-tongue-self-supervised-pretraining

- Table: [`ultrasound-tongue-self-supervised-pretraining.csv`](ultrasound-tongue-self-supervised-pretraining.csv) (1526 slot-filled, 9 pattern match, usual design in 1, 2 read in full)
- Inclusion rule: Include studies that pre-train an encoder on unlabelled ultrasound tongue images, with or without lip video, by a self-supervised objective (masked prediction or masked reconstruction, contrastive or clustering targets) before supervised fine-tuning for a speech or articulation task. Boundary: exclude synchronisation models whose pretext task is the end task, lip-to-ultrasound prediction trained on paired data, augmentation-only masking, encoders pre-trained only on non-ultrasound images, reviews and other signals; count versions once.
- Used in: [Silent speech recognition using visual cascading fusion of tongue-lip movements based on pre-trained and fine-tuned model](../../reviews/silent-speech-recognition-using-visual-cascading-fusion-of-tongue-lip-movements-based-on-pre-trained/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.1109-ojemb.2024.3374966 | 2024 |  |

## unlabeled-test-time-adaptation

- Table: [`unlabeled-test-time-adaptation.csv`](unlabeled-test-time-adaptation.csv) (1526 slot-filled, 26 pattern match, usual design in 11, 2 read in full)
- Inclusion rule: Decoders of speech-related or neural signals (any modality: EEG, intracranial, EMG, ultrasound, video) that update model weights or normalization state from unlabeled test data at use time (self-supervised test-time training, entropy minimization such as Tent, pseudo-label self-training, source-free adaptation). Boundary: training-only auxiliary losses are M02; supervised recalibration on labeled target data is excluded; flip or crop test-time augmentation without parameter updates is a pattern match only; citing-only mentions count as full-text hits; versions count once.
- Used in: [NeuroTTT: Bridging Pretrain–Downstream Task Misalignment in EEG Foundation Models via Test-Time Training](../../reviews/neurottt-bridging-pretraining-downstream-task-misalignment-in-eeg-foundation-models-via-test-tim/)

## viseme-initialised-phoneme-model-training

- Table: [`viseme-initialised-phoneme-model-training.csv`](viseme-initialised-phoneme-model-training.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: The one filtered lip-reading decoder population (the record names optical-camera input and lip reading, VSR or AVSR, or the title names a lip-reading term; non-decoders removed by a checked list and a recognizer-term filter; versions merged by key, real title and a checked pair list; target excluded), dated against 2019-09 (Applied Sciences and arXiv v1, 16 September 2019): 238 prior with source text (before 2019-03), 40 [concurrent] (2019-03 to 2020-03), 549 [later], 21 date unresolved; six decoders the target cites that the collection lacks (Shaikh et al. 2010, Potamianos et al. 1998, Lan et al. 2012, Hazen et al. 2004, Finn and Montgomery 1988, Matthews et al. 2002) are added as prior decoders with no source text, giving 244 prior, 242 after counting the thesis and 2017 summary that re-report the ICASSP 2016 experiment with it; none of them is described by the target or by the read priors as sweeping unit-set size or copying viseme models into phoneme models. A decoder has the design when its own experiment trains models of a coarse visual unit (visemes or other phoneme clusters) and copies them as the starting point of finer phoneme models that are then retrained. Boundary: cloning monophone models into context-dependent models (a coarse-to-fine copy along the context axis, standard in HMM toolkits) is recorded as a related design; label bootstrapping from audio, coarse-to-fine image search in trackers and mentions of the idea as future work do not count.
- Used in: [Alternative Visual Units for an Optimized Phoneme-Based Lipreading System](../../reviews/alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system/)

## visual-front-end-external-pretraining

- Table: [`visual-front-end-external-pretraining.csv`](visual-front-end-external-pretraining.csv) (1526 slot-filled, 1178 pattern match, usual design in 174, 7 read in full)
- Inclusion rule: Decoders of the shared population and its LRW subset classified by whether their full text names Kinetics pre-training or ImageNet initialisation of the visual front end; hits read and classified as used or mentioned; the whole wiki searched for the same patterns before 2019-06. Boundary: pre-training on the target corpus itself or on another lip-reading corpus does not count; audio pre-training does not count.
- Used in: [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../../reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/), [Lip Reading Using Convolutional Neural Networks with and without Pre-Trained Models](../../reviews/lip-reading-using-convolutional-neural-networks-with-and-without-data-augmentation/), [On the Importance of Video Action Recognition for Visual Lipreading](../../reviews/on-the-importance-of-video-action-recognition-for-visual-lipreading/)

## visual-speech-speaker-adaptation

- Table: [`visual-speech-speaker-adaptation.csv`](visual-speech-speaker-adaptation.csv) (1526 slot-filled, 76 pattern match, usual design in 19, 3 read in full)
- Inclusion rule: Lip-reading decoders in the filtered population, classified by how they adapt or normalise a visual recognizer to a speaker: model adaptation (MLLR, MAP), feature or speaker mean normalisation, fine-tuning on target-speaker data, speaker embeddings or adaptors (i-vectors, user-dependent padding, LHUC), adversarial speaker removal. Boundary: a study counts under every design its full text names, related-work mentions included (upper bound); acoustic-only adaptation without a visual stream is excluded; versions count once; dated against 2008-09.
- Used in: [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../../reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/), [Improving Speaker-Independent Lipreading with Domain-Adversarial Training](../../reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training/), [Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading](../../reviews/learning-separable-hidden-unit-contributions-for-speaker-adaptive-lip-reading/), [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../../reviews/lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/), [Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition](../../reviews/prompt-tuning-of-deep-neural-networks-for-speaker-adaptive-visual-speech-recognition/), [Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish](../../reviews/speaker-adapted-end-to-end-visual-speech-recognition-for-continuous-spanish/), [Speaker-adaptive Lip Reading with User-dependent Padding](../../reviews/speaker-adaptive-lip-reading-with-user-dependent-padding/), [The challenge of multispeaker lip-reading](../../reviews/the-challenge-of-multispeaker-lip-reading/)

## wearable-mechanical-speech-decoder-wear-and-user-adaptation

- Table: [`wearable-mechanical-speech-decoder-wear-and-user-adaptation.csv`](wearable-mechanical-speech-decoder-wear-and-user-adaptation.csv) (1526 slot-filled, 29 pattern match, usual design in 5, 5 read in full)
- Inclusion rule: Same population as the M05 transduction topic (worn skin-motion sensors on face, jaw or neck); the design compared is how the decoder handles wear (re-attachment, tightness, placement) and new users: none stated, a re-attachment test only, fine-tuning or transfer to new users or sessions, a geometric misalignment calibration at donning, or a measured wear state given to the classifier as a learned input. Labels come from the main text of each study (keyword search over re-attachment, tightness, calibration, misalignment, fine-tuning, transfer and cross-user terms, then the matching passage).
- Used in: [Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise](../../reviews/soft-multiaxial-strain-mapping-interface-with-ai-driven-decoding-for-silent-speech-in-noise/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency |  |  |
| Wearable intelligent throat enables natural speech in stroke patients with dysarthria |  |  |
| TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction | 2025 |  |
| A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors |  |  |
| Decoding lip language using triboelectric sensors with deep learning | 2022 |  |
| doi-10.1038-s41467-022-33457-9 |  |  |
| doi-10.1038-s41467-023-35893-7 |  |  |
| doi-10.1038-s41467-025-68228-9 |  |  |
| doi-10.1038-s41528-024-00315-1 |  |  |
| doi-10.1145-3519391.3519399 |  |  |
| Electrospun Surface-Modified Epidermal Strain Sensors Enable Silent Speech and Hand Gesture Recognition for Virtual Reality Interaction | 2026 |  |
| Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor |  |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise | 2026 |  |
| nano-16-00520-silentgesture | 2026 |  |
| Flexible Self-Powered Low-Decibel Voice Recognition Mask | 2024 |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction | 2026 |  |
| TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction | 2026 |  |
| Wearable intelligent throat enables natural speech in stroke patients with dysarthria | 2026 |  |
| Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise | 2026 |  |
| Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noisy Environments | 2026 |  |
| Electrospun Surface-Modified Epidermal Strain Sensors Enable Silent Speech and Hand Gesture Recognition for Virtual Reality Interaction | 2026 |  |
| An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech communication | 2026 |  |
| Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor | 2021 |  |
| Decoding lip language using triboelectric sensors with deep learning | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor | 2023 |  |
| NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction |  |  |
| doi-10.1109-access.2024.3356597 |  |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on wearable | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on weara | 2024 |  |
| Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Sensor | 2024 |  |
| Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces | 2026 |  |

## whispered-speech-recognizer-training-and-test-speakers

- Table: [`whispered-speech-recognizer-training-and-test-speakers.csv`](whispered-speech-recognizer-training-and-test-speakers.csv) (1526 slot-filled, 177 pattern match, usual design in 24, 4 read in full)
- Inclusion rule: Speech recognizers with text output whose test input is an acoustic recording of unvoiced or quiet speech: whisper at any loudness, soft or faint whisper, non-audible murmur, ingressive or subvocal speech, from an air, throat, in-ear or body-conducted microphone; versions and reports of one experiment merged by real title; every recognizer the target cites decided. Candidates: records whose title or component text names whisper, murmur, NAM, low volume, soft whisper or ingressive speech, plus the target reference list. Boundary: conversion, enhancement or synthesis without a recognizer, speaker recognition, mode detection, analysis and perception studies, corpora without a recognizer, reviews, neural recordings and non-acoustic silent-speech decoders (EMG, ultrasound, video, capacitive, active acoustic sensing) are excluded; works with no record in the collection are decided on the citing papers' description. Classified by how the recognizer is obtained (HMM trained or adapted, neural network trained on the corpus, large pretrained speech model fine-tuned, large pretrained recognizer used without adaptation).
- Used in: [SilentWhisper: Enabling User-Independent Ultra-Low Volume Whispered Speech Recognition](../../reviews/silentwhisper-enabling-user-independent-ultra-low-volume-whispered-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Analysis and recognition of whispered speech (Ito, Takeda, Itakura, Speech Communication 2005; ASRU 2001 version) |  |  |
| Experiments on recognition of lavalier microphone speech and whispered speech in real world environments |  |  |
| Non-audible murmur recognition input interface using stethoscopic microphone attached to the skin |  |  |
| Accurate hidden Markov models for non-audible murmur (NAM) recognition based on iterative supervised adaptation |  |  |
| Audible (normal) speech and inaudible murmur recognition using NAM microphone |  |  |
| Non-audible murmur recognition (IEICE 2004; English version 2006) |  |  |
| Non-audible murmur (NAM) speech recognition using a stethoscopic NAM microphone |  |  |
| Adaptation for soft whisper recognition using a throat microphone |  |  |
| Non-audible murmur (NAM) recognition in noisy environments (master thesis) |  |  |
| Whispery speech recognition using adapted articulatory features |  |  |
| Remodeling of the sensor for non-audible murmur (NAM) |  |  |
| Investigating the role of the Lombard reflex in non-audible murmur (NAM) recognition |  |  |
| Applications of NAM microphones in speech recognition for privacy in human-machine communication / A tissue-conductive acoustic sensor applied in speech recognition for privacy / Tissue-conductive unvoiced speech recognition in clean and noisy environments |  |  |
| Development of soft silicone conduction type NAM microphones |  |  |
| Unvoiced speech recognition using tissue-conductive acoustic sensor |  |  |
| Mandarin connected digits recognition for whispered speech |  |  |
| Exploiting visual information for NAM recognition |  |  |
| Accuracy improvement of acoustic models for non-audible murmur recognition (master thesis) |  |  |
| Techniques for supporting users to learn how to utter in non-audible murmur recognition (master thesis) |  |  |
| Non-audible murmur recognition based on fusion of audio and visual streams |  |  |
| Acoustic model training for non-audible murmur recognition using transformed normal speech data |  |  |
| Noise-robust whispered speech recognition using a non-audible-murmur microphone with VTS compensation |  |  |
| Model and feature based compensation for whispered speech recognition |  |  |
| A whispered Mandarin corpus for speech technology applications |  |  |
| Enhancing the efficiency of voice controlled wheelchairs using NAM for recognizing partial speech in Tamil |  |  |
| Transfer learning with bottleneck feature networks for whispered speech recognition |  |  |
| Recognizing whispered speech produced by an individual with surgically reconstructed larynx using articulatory movement data |  |  |
| Subvocal speech recognition via close-talk microphone and surface electromyogram using deep learning |  |  |
| Whispered speech recognition using deep denoising autoencoder and inverse filtering (IEEE/ACM TASLP 2017) |  |  |
| SilentVoice: unnoticeable voice input by ingressive speech (UIST 2018) |  |  |
| End-to-end whispered speech recognition with frequency-weighted approaches and pseudo whisper pre-training |  |  |
| Whisper augmented end-to-end/hybrid speech recognition system: CycleGAN approach |  |  |
| Whisper speech enhancement using joint variational autoencoder for improved speech recognition |  |  |
| DualVoice: speech interaction that discriminates between normal and whispered voice input |  |  |
| Improving whispered speech recognition performance using pseudo-whispered based data augmentation |  |  |
| WhisperMask: a noise suppressive mask-type microphone for whisper speech |  |  |
| Leveraging self-supervised models for automatic whispered speech recognition |  |  |
| Whisphone: whispering input earbuds |  |  |
| State-space models in efficient whispered and multi-dialect speech recognition |  |  |
| AISHELL6-Whisper: a Chinese Mandarin audio-visual whisper speech dataset with speech recognition baselines |  |  |
| NasoVoce: a nose-mounted low-audibility speech interface for always-available speech interaction |  |  |
| Whisper-Aware LLM: self-supervised uncertainty learning for robust whispered speech recognition |  |  |

## word-concatenation-sentence-training-data

- Table: [`word-concatenation-sentence-training-data.csv`](word-concatenation-sentence-training-data.csv) (1526 slot-filled, 54 pattern match, usual design in 17, 3 read in full)
- Inclusion rule: The same 54-study population as M06/wearable-silent-sentence-decoding, classified by how sentence-level training data are obtained or enlarged: synthetic sentences concatenated from recorded word samples, additive noise, time masking or warping; a study counts under every design its full text names (upper bound); a study that names concatenation only to reject it is counted and read.
- Used in: [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../../reviews/a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/), [Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm](../../reviews/silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith/)

## word-lipreading-temporal-augmentation

- Table: [`word-lipreading-temporal-augmentation.csv`](word-lipreading-temporal-augmentation.csv) (1526 slot-filled, 156 pattern match, usual design in 40, 3 read in full)
- Inclusion rule: The same word-level LRW / LRW-1000 population, classified by the training-time data handling their full text names: variable-length temporal cropping, time masking, random frame dropping or temporal jitter, mixup, word-boundary indicators, spatial crop and flip, and multi-stage training. Boundary: pattern counts include related-work mentions (upper bound); versions count once by key; dated as for the M06 topic.
- Used in: [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../../reviews/a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/), [Combining Residual Networks with LSTMs for Lipreading](../../reviews/combining-residual-networks-with-lstms-for-lipreading/), [Learn an Effective Lip Reading Model without Pains](../../reviews/learn-an-effective-lip-reading-model-without-pains/), [Lipreading using Temporal Convolutional Networks](../../reviews/lipreading-using-temporal-convolutional-networks/), [Training Strategies for Improved Lip-reading](../../reviews/training-strategies-for-improved-lip-reading/)
