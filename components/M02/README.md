# M02 Teacher signal

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## adversarial-loss-non-acoustic-to-speech

- Table: [`adversarial-loss-non-acoustic-to-speech.csv`](adversarial-loss-non-acoustic-to-speech.csv) (31 slot-filled, 400 pattern match, usual design in 129, 3 read in full)
- Inclusion rule: Include studies that generate speech (waveform, spectrogram or vocoder features) from a non-acoustic speech signal (ultrasound, EMA, PMA, EMG, lip or face video, radar, intracranial recordings) and train the mapping network itself with an adversarial (discriminator or critic) loss, alone or added to a regression loss. Boundary: exclude a GAN vocoder (HiFi-GAN, MelGAN, Parallel WaveGAN) trained only on audio and used off the shelf, domain-adversarial or gradient-reversal training against speaker or session, acoustic-input conversion (whisper, NAM) and reviews; the pattern match is an upper bound; versions count once by key.
- Used in: [Improving Neural Silent Speech Interface Models by Adversarial Training](../../reviews/improving-neural-silent-speech-interface-models-by-adversarial-training/), [Lip to Speech Synthesis with Visual Context Attentional GAN](../../reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan/)

## articulatory-inversion-acoustic-training-signal

- Table: [`articulatory-inversion-acoustic-training-signal.csv`](articulatory-inversion-acoustic-training-signal.csv) (31 slot-filled, 83 pattern match, usual design in 65, 9 read in full)
- Inclusion rule: Studies whose system estimates articulatory parameters, trajectories or vocal-tract shapes from the acoustic speech signal (with or without video), by supervised regression, codebook or analysis-by-synthesis search, or training on synthesizer-generated pairs. Excluded: forward articulatory-to-acoustic synthesis only, non-acoustic inputs (EMA, ultrasound, MRI, video, EMG, EEG), speech-to-EMG, phoneme- or text-driven articulation, inversion used only as a front end for recognition, verification, conversion or analysis, corpora without an inversion system, reviews and neuroscience studies; versions merged by title.
- Used in: [Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis](../../reviews/evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop/)

| Paper | Year | Evidence |
| --- | --- | --- |
| DNN-based Acoustic-to-Articulatory Inversion using Ultrasound Tongue Imaging | 2019 |  |
| Articulatory-WaveNet: Autoregressive Model For Acoustic-to-Articulatory Inversion |  |  |
| Acoustic-to-articulatory Speech Inversion with Multi-task Learning |  |  |
| Speaker-Independent Acoustic-to-Articulatory Speech Inversion |  |  |
| Towards Streaming Speech-to-Avatar Synthesis |  |  |
| An Audio-textual Diffusion Model For Converting Speech Signals Into Ultrasound Tongue Imaging Data |  |  |
| Coding Speech through Vocal Tract Kinematics | 2024 |  |
| Speaker-Independent Acoustic-to-Articulatory Inversion through Multi-Channel Attention Discriminator |  |  |
| Tracking Articulatory Dynamics in Speech with a Fixed-Weight BiLSTM-CNN Architecture |  |  |
| Reconstruction of the Complete Vocal Tract Contour Through Acoustic to Articulatory Inversion Using Real-Time MRI Data |  |  |
| AURORA Model of Formant-to-Tongue Inversion for Didactic and Clinical Applications | 2026 |  |
| ArtBoost: Synthetic Articulatory Data Augmentation for Acoustic-to-Articulatory Inversion |  |  |
| Modelling the uncertainty in recovering articulation from acoustics | 2003 |  |
| Precisely Controllable Neural Speech Synthesis | 2025 |  |
| Unsupervised Acoustic-to-Articulatory Inversion Neural Network Learning Based on Deterministic Policy Gradient | 2021 |  |
| Speaker-Adaptive Acoustic-Articulatory Inversion using Cascaded Gaussian Mixture Regression | 2015 |  |
| Acoustic-Articulatory Mapping for Speaker Adaptation: The Joint Gaussian Mixture Regression (J-GMR) | 2017 |  |
| Articulatory Copy Synthesis Based on the Speech Synthesizer VocalTractLab and Convolutional Recurrent Neural Networks | 2024 |  |
| A generalized smoothness criterion for acoustic-to-articulatory inversion | 2010 |  |
| Acoustic-to-Articulatory Inversion based on Local Regression | 2010 |  |
| isca-badino17_interspeech |  |  |
| Unsupervised vocal-tract length estimation through model-based acoustic-to-articulatory inversion | 2013 |  |
| Recovering vocal tract shapes from MFCC parameters | 1998 |  |
| Introducing visual cues in acoustic-to-articulatory inversion | 2005 |  |
| isca-gao19e_interspeech |  |  |
| Estimation of articulatory gesture patterns from speech acoustics | 2009 |  |
| Analysis of inter-articulator correlation in acoustic-to-articulatory inversion using generalized smoothness criterion | 2011 |  |
| Information theoretic acoustic feature selection for acoustic-to-articulatory inversion | 2013 |  |
| Acoustic-to-articulatory inverse mapping using an HMM-based speech production model | 2002 |  |
| Teaching a vocal tract simulation to imitate stop consonants | 2005 |  |
| Learning to imitate adult speech with the KLAIR virtual infant | 2013 |  |
| Cross-speaker Acoustic-to-Articulatory Inversion using Phone-based Trajectory HMM for Pronunciation Training | 2012 |  |
| Speaker Adaptation of an Acoustic-Articulatory Inversion Model using Cascaded Gaussian Mixture Regressions | 2013 |  |
| isca-illa18_interspeech |  |  |
| isca-illa19_interspeech |  |  |
| Palate-referenced articulatory features for acoustic-to-articulator inversion | 2014 |  |
| Estimation of vocal-tract shape from speech spectrum and speech resynthesis based on a generative model | 2014 |  |
| Reconstructing Tongue Movements from Audio and Video | 2006 |  |
| Modeling sensory-to-motor mappings using neural nets and a 3D articulatory speech synthesizer | 2006 |  |
| LPC-based inversion of the DRM articulatory model | 1999 |  |
| Self-Supervised Solution to the Control Problem of Articulatory Synthesis | 2023 |  |
| Design of hypercube codebooks for the acoustic-to-articulatory inversion respecting the non-linearities of the articulatory-to-acoustic mapping | 1999 |  |
| Towards Acoustic-to-Articulatory Inversion for Pronunciation Training | 2023 |  |
| Vocal Tract Area Function Inversion by Linear Regression of Cepstrum | 2005 |  |
| Can we retrieve vocal tract dynamics that produced speech? Toward a speaker articulatory strategy model | 2005 |  |
| Formant Trajectories for Acoustic-to-Articulatory Inversion | 2009 |  |
| Independent and Automatic Evaluation of Speaker-Independent Acoustic-to-Articulatory Reconstruction | 2020 |  |
| Using phonetic constraints in acoustic-to-articulatory inversion | 2005 |  |
| A robust variational method for the acoustic-to-articulatory problem | 2009 |  |
| Training an articulatory synthesizer with continuous acoustic data | 2013 |  |
| A Comparison of Acoustic Features for Articulatory Inversion | 2007 |  |
| Articulatory inversion of American English /r/ by conditional density modes | 2010 |  |
| Estimation studies of vocal tract shape trajectory using a variable length and lossy Kelly-Lochbaum model | 2010 |  |
| Method for Speech Inversion with Large Scale Statistical Evaluation | 2011 |  |
| A trajectory mixture density network for the acoustic-articulatory inversion mapping | 2006 |  |
| A Multitask Learning Perspective on Acoustic-Articulatory Inversion | 2007 |  |
| Preliminary inversion mapping results with a new EMA corpus | 2009 |  |
| On the Evaluation of Inversion Mapping Performance in the Acoustic Domain | 2013 |  |
| Estimating velum height from acoustics during continuous speech | 1999 |  |
| Recovering gestures from speech signals: a preliminary study for nasal vowels | 1998 |  |
| isca-seneviratne18_interspeech |  |  |
| Multi-corpus Acoustic-to-articulatory Speech Inversion |  |  |
| Inference of Critical Articulator Position for Fricative Consonants | 2012 |  |
| isca-shahrebabaki19_interspeech |  |  |
| Articulatory analysis using a codebook for articulatory based low bit-rate speech coding | 1998 |  |
| On improving the decision algorithm for articulatory codebook search | 1999 |  |
| Vocal tract length normalization for speaker independent acoustic-to-articulatory speech inversion |  |  |
| Analysis of acoustic-to-articulatory speech inversion across different accents and languages | 2017 |  |
| Speech Inversion and Re-Synthesis | 2005 |  |
| Sparse smoothing of articulatory features from Gaussian mixture model based acoustic-to-articulatory inversion: benefit to speech recognition | 2014 |  |
| isca-sun22b_interspeech |  |  |
| Unsupervised Inference of Physiologically Meaningful Articulatory Trajectories with VocalTractLab | 2022 |  |
| Determination of articulatory positions from speech acoustics by applying dynamic articulatory constraints | 1998 |  |
| Acoustic-to-Articulatory Inversion Mapping based on Latent Trajectory Gaussian Mixture Model |  |  |
| Acoustic-to-articulatory inversion mapping with Gaussian mixture model | 2004 |  |
| A Support Vector Approach to the Acoustic-to-Articulatory Mapping | 2005 |  |
| Enhancing Acoustic-to-EPG Mapping with Lip Position Information | 2007 |  |
| Predicting Tongue Positions from Acoustics and Facial Features | 2011 |  |
| Statistical Acoustic-to-Articulatory Mapping Unified with Speaker Normalization Based on Voice Conversion | 2015 |  |
| Prediction of the articulatory movements of unseen phonemes of a speaker using the speech structure of another speaker |  |  |
| Acoustic-to-articulatory mapping based on mixture of probabilistic canonical correlation analysis | 2017 |  |
| isca-udupa21_interspeech |  |  |
| Deep Architectures for Articulatory Inversion | 2012 |  |
| Generalized Variable Parameter HMMs Based Acoustic-to-articulatory Inversion | 2015 |  |
| Deep Neural Network Based Acoustic-to-articulatory Inversion Using Phone Sequence Information |  |  |
| Combining language corpora in a Japanese electromagnetic articulography database for acoustic-to-articulatory inversion |  |  |
| Acoustic-to-articulatory inversion using speech recognition and trajectory formation based on phoneme hidden Markov models | 2009 |  |
| Acoustic-to-articulatory inversion in speech based on statistical models | 2010 |  |
| Toward a multi-speaker visual articulatory feedback system | 2011 |  |
| Articulatory Movement Prediction Using Deep Bidirectional Long Short-Term Memory Based Recurrent Neural Networks and Word/Phone Embeddings | 2015 |  |
| Toward a speaker-independent visual articulatory feedback system | 2011 |  |
| Adaptation of a Gaussian Mixture Regressor to a New Input Distribution: Extending the C-GMR Framework | 2017 |  |

## asr-transcribed-unlabelled-video-training

- Table: [`asr-transcribed-unlabelled-video-training.csv`](asr-transcribed-unlabelled-video-training.csv) (31 slot-filled, 1049 pattern match, usual design in 45, 4 read in full)
- Inclusion rule: Studies whose ledger text names lip reading, visual speech recognition (VSR), AVSR or audio-visual speech recognition, classified from the full text (reference list removed) by the training-label source for unlabelled video: transcripts produced by an audio ASR model or other automatic labeller (pseudo-labels), self-supervised pretraining, or cross-modal teacher distillation. Boundary: a study counts under every design its text names, mentions in related work included (upper bound); papers that only cite or reuse Auto-AVSR as a checkpoint or scorer stay in the population; video-to-speech synthesis is in the population only when its ledger names VSR or AVSR; versions counted once.
- Used in: [ASR is all you need: cross-modal distillation for lip reading](../../reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading/), [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../../reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels/), [Large-Scale Visual Speech Recognition](../../reviews/large-scale-visual-speech-recognition/), [Recurrent Neural Network Transducer for Audio-Visual Speech Recognition](../../reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition/), [Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs](../../reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs/)

## audio-derived-speech-activity-labels

- Table: [`audio-derived-speech-activity-labels.csv`](audio-derived-speech-activity-labels.csv) (31 slot-filled, 119 pattern match, usual design in 22, 2 read in full)
- Inclusion rule: Same population as M06/non-acoustic-speech-activity-detection; classify where the speech/non-speech training labels come from: an acoustic VAD or energy on the synchronized audio, forced alignment of the audio, or manual annotation. Boundary: papers that only use audio VAD for preprocessing match the pattern (upper bound).
- Used in: [Voice Activity Detection for Ultrasound-based Silent Speech Interfaces using Convolutional Neural Networks](../../reviews/voice-activity-detection-for-ultrasound-based-silent-speech-interfaces-using-convolutional-neural-networks/)

## audio-knowledge-transfer-to-video

- Table: [`audio-knowledge-transfer-to-video.csv`](audio-knowledge-transfer-to-video.csv) (31 slot-filled, 54 pattern match, usual design in 40, 8 read in full)
- Inclusion rule: Include lip-reading and video-to-speech studies that take only lip or face video at test and use paired audio or a speech model during training to enrich the visual model, by knowledge distillation, regression of audio features, or a learned memory of audio representations recalled from video. Boundary: exclude audio-visual models that need audio at test and talking-head generation; full-text design counts are pattern matches (upper bounds, mentions included); count versions of one study once.
- Used in: [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../../reviews/akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/), [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../../reviews/distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/), [Jointly Learning Visual and Auditory Speech Representations from Raw Data](../../reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data/), [Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge](../../reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua/), [LiRA: Learning Visual Speech Representations from Audio through Self-supervision](../../reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision/), [Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video](../../reviews/multi-modality-associative-bridging-through-memory-speech-sound-recollected-from-face-video/), [SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization](../../reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat/)

## audio-only-pretraining-for-visual-speech-generation

- Table: [`audio-only-pretraining-for-visual-speech-generation.csv`](audio-only-pretraining-for-visual-speech-generation.csv) (31 slot-filled, 165 pattern match, usual design in 9, 2 read in full)
- Inclusion rule: Include the video-to-speech population of components/M06/video-to-speech-one-to-many-decoder (speech synthesized from lip or face video, audio muted at test) and count, from full text with the reference list removed, studies that pretrain the speech generator on audio without video before training with paired video, and studies that denoise or enhance the training target audio. Boundary: a study counts under every design its text names (upper bound, mentions and vocoder-only pretraining included); audio-visual enhancement with noisy audio at test is counted only if it is in that population; versions counted once.
- Used in: [LipDiffuser: Lip-to-Speech Generation with Conditional Diffusion Models](../../reviews/lipdiffuser-lip-to-speech-generation-with-conditional-diffusion-models/)

## audio-visual-synchronization-loss-video-to-speech

- Table: [`audio-visual-synchronization-loss-video-to-speech.csv`](audio-visual-synchronization-loss-video-to-speech.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Video-to-speech synthesizers (population of components/M06/video-to-speech-synthesis, 165 unique studies, pattern match; redrawn at the target date to 14 prior and 6 [concurrent]), compared by whether training adds an audio-visual synchronization objective that uses the paired audio only in training: a contrastive or SyncNet-style loss between audio and video features, or a loss on the timing of the generated audio against the video. Boundary: synchronization used only as an evaluation metric (LSE, SyncNet offset) does not count; speech-to-lip generation (talking heads) is outside the population; versions once. Boundary reason: the authors take the contrastive synchronization idea from SyncNet (target Sec. 3.2), and synchronization objectives already existed outside speech synthesis (SyncNet offset detection, UltraSync for ultrasound, a sync-expert loss in speech-to-video generation), so novelty is claimed only for video-to-speech synthesizers; the whole-wiki full-text check through 2021 finds no speech synthesizer from any signal with such a loss.
- Used in: [Lip to Speech Synthesis with Visual Context Attentional GAN](../../reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan/)

## auxiliary-phoneme-loss-in-speech-synthesis

- Table: [`auxiliary-phoneme-loss-in-speech-synthesis.csv`](auxiliary-phoneme-loss-in-speech-synthesis.csv) (31 slot-filled, 34 pattern match, usual design in 10, 3 read in full)
- Inclusion rule: Speech synthesis from a non-acoustic signal (EMG, ultrasound, articulography, video, neural) whose training adds a phoneme, phone-state, CTC or text classification loss on a shared encoder that is discarded or used only as guidance at synthesis time. Boundary: recognition-only models, cascaded recognize-then-TTS systems, and regression-only auxiliary targets are excluded; versions counted once.
- Used in: [An Improved Model for Voicing Silent Speech](../../reviews/an-improved-model-for-voicing-silent-speech/), [emg2speech: Synthesizing speech from electromyography using self-supervised speech models](../../reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models/), [Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language](../../reviews/sequence-to-sequence-voice-reconstruction-for-silent-speech-in-a-tonal-language/), [Towards Voice Reconstruction from EEG during Imagined Speech](../../reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech/), [Vocoder-Based Speech Synthesis from Silent Videos](../../reviews/vocoder-based-speech-synthesis-from-silent-videos/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2021 | Sec. III-D |

## auxiliary-representation-prediction

- Table: [`auxiliary-representation-prediction.csv`](auxiliary-representation-prediction.csv) (31 slot-filled, 104 pattern match, usual design in 8, 6 read in full)
- Inclusion rule: Include visual or biosignal speech-recognition studies whose training adds a loss that predicts or regresses representations produced by a pretrained audio or visual encoder (cross-modal distillation, feature regression), whether as pretraining or as a joint auxiliary task. Boundary: exclude targets generated by the model itself (masked cluster prediction, EMA self-distillation); exclude output-posterior distillation with no representation target; count versions of one study once.
- Used in: [Decoding speech perception from non-invasive brain recordings](../../reviews/decoding-speech-perception-from-non-invasive-brain-recordings/), [Visual Speech Recognition for Multiple Languages in the Wild](../../reviews/visual-speech-recognition-for-multiple-languages-in-the-wild/)

## auxiliary-speech-feature-regression

- Table: [`auxiliary-speech-feature-regression.csv`](auxiliary-speech-feature-regression.csv) (31 slot-filled, 16 pattern match, usual design in 5, 3 read in full)
- Inclusion rule: Text or speech-unit decoders from a non-acoustic signal (neural, EMG, articulography, ultrasound, video) whose training adds a loss that regresses acoustic or articulatory features of the paired produced speech (MFCC, mel spectrogram, kinematic trajectories) from an intermediate layer, discarded at use time. Boundary: exclude decoders whose output is the acoustic feature (synthesis); exclude targets taken from a pretrained speech encoder (counted under auxiliary-representation-prediction); count versions once.
- Used in: [Brain2Char: a deep architecture for decoding text from brain recordings](../../reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/), [Machine translation of cortical activity to text with an encoder-decoder framework](../../reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework/), [Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network](../../reviews/speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro/)

## auxiliary-ssl-loss-in-neural-fine-tuning

- Table: [`auxiliary-ssl-loss-in-neural-fine-tuning.csv`](auxiliary-ssl-loss-in-neural-fine-tuning.csv) (31 slot-filled, 40 pattern match, usual design in 37, 0 read in full)
- Inclusion rule: Neural-signal decoders (EEG, MEG, intracranial) that start from a checkpoint pretrained on large neural corpora (the 40-study neural foundation-model population) and, during supervised fine-tuning, add a training-only self-supervised loss (signal-transformation prediction, reconstruction, contrastive or pretext targets) to the task loss. Boundary: pretraining objectives used only before fine-tuning are excluded; use-time updates are M03; versions of one study count once; full-text pattern hits are an upper bound.
- Used in: [NeuroTTT: Bridging Pretrain–Downstream Task Misalignment in EEG Foundation Models via Test-Time Training](../../reviews/neurottt-bridging-pretraining-downstream-task-misalignment-in-eeg-foundation-models-via-test-tim/)

## avsr-visual-stream-auxiliary-supervision

- Table: [`avsr-visual-stream-auxiliary-supervision.csv`](avsr-visual-stream-auxiliary-supervision.csv) (31 slot-filled, 349 pattern match, usual design in 84, 7 read in full)
- Inclusion rule: AVSR decoders of the shared population (256 unique studies: prior 86, [concurrent] 9, [later] 161), classified by full-text pattern (mention counts, reference lists removed) for training-only targets attached to the visual stream: facial action units, regression of landmarks or lip shape, any auxiliary or multi-task loss, word-level pre-training of the visual front end, and modality dropout or alternating training; prior and [concurrent] hits read for the design. Boundary: a hybrid CTC/attention objective on the output is not a visual-stream target; landmarks used only to crop the mouth do not count; the whole wiki and the 608-study lip-reading population are searched for action-unit targets as counterexamples; versions once; target excluded.
- Used in: [How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition](../../reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition/)

## contrastive-alignment-of-non-acoustic-and-audio-latents

- Table: [`contrastive-alignment-of-non-acoustic-and-audio-latents.csv`](contrastive-alignment-of-non-acoustic-and-audio-latents.csv) (31 slot-filled, 55 pattern match, usual design in 1259, 3 read in full)
- Inclusion rule: Text decoders of the setting population that, during training only, align the latent of the non-acoustic signal with a latent of simultaneously or parallel recorded speech audio (or of a speech model run on that audio) through a contrastive loss (InfoNCE, CLIP-style, triplet or supervised contrastive). Boundary: knowledge distillation or regression of audio features without a contrastive term, audio-visual fusion that needs audio at test, and related-work mentions are excluded; versions of one study count once.
- Used in: [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../../reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/)

## imagined-speech-eeg-reconstruction-auxiliary-loss

- Table: [`imagined-speech-eeg-reconstruction-auxiliary-loss.csv`](imagined-speech-eeg-reconstruction-auxiliary-loss.csv) (31 slot-filled, 167 pattern match, usual design in 27, 4 read in full)
- Inclusion rule: Scalp-EEG decoders of imagined, covert or inner speech (ledger pattern), first public before 2023-01 for the at-target-time count; the design compared is a training-only reconstruction objective (autoencoder, VAE or reconstruction loss) beside the class-label loss, against a class-label loss alone. Boundary: full-text pattern counts are upper bounds (a term in related work counts); reviews, datasets without a decoder, intracranial recordings and neural analyses without a decoder are excluded; versions count once.
- Used in: [Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG](../../reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Simulation Experiment of BCI Based on Imagined Speech EEG Decoding |  |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder |  |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals | 2022 |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| Inner speech recognition through electroencephalographic signals |  |  |
| Towards Neural Decoding of Imagined Speech based on Spoken Speech |  |  |
| Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI | 2022 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data | 2018 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system | 2022 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques |  |  |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| Decoding Imagined Speech From EEG Using Transfer Learning |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM) | 2022 |  |
| Electroencephalogram (EEG) Based Imagined Speech Decoding and Recognition | 2019 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Making It Reproducible | 2022 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Preliminary study for intonation classification of imagined speech for brain-computer interface applications | 2022 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Linguistic representation of vowels in speech imagery EEG | 2022 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Evaluation of hyperparameter optimization in machine and deep learning methods for decoding imagined speech EEG | 2020 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2021 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |
| Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication | 2021 |  |
| Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions | 2021 |  |

## intermediate-ctc-supervision-avsr

- Table: [`intermediate-ctc-supervision-avsr.csv`](intermediate-ctc-supervision-avsr.csv) (31 slot-filled, 404 pattern match, usual design in 137, 5 read in full)
- Inclusion rule: The shared population of sentence-level lip-reading, VSR and AVSR decoders (404 unique studies; prior 137, [concurrent] 44, [later] 217, date unresolved 6) classified from the full text by whether training adds CTC losses at intermediate encoder layers (intermediate, Inter or self-conditioned CTC) and, separately, by any other loss attached to intermediate layers. Boundary: a loss on the final output only (CTC, attention, hybrid or transducer), an auxiliary CTC decoder on the final output, and CTC alignment paths do not count; every prior and [concurrent] hit is read; versions count once. The setting is lip reading and AVSR because the target claims the first use for visual speech recognition (Sec. 1); the audio-only ASR designs it adopts (Lee and Watanabe 2021; Nozaki and Komatsu 2021) are named as precedents.
- Used in: [Audio-Visual Efficient Conformer for Robust Speech Recognition](../../reviews/audio-visual-efficient-conformer-for-robust-speech-recognition/), [MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition](../../reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition/)

## intracranial-sentence-decoder-acoustic-training-target

- Table: [`intracranial-sentence-decoder-acoustic-training-target.csv`](intracranial-sentence-decoder-acoustic-training-target.csv) (31 slot-filled, 618 pattern match, usual design in 5, 5 read in full)
- Inclusion rule: Human intracranial (ECoG, sEEG, depth or intracortical) decoders that output a multi-word or multi-character sequence (sentence or phrase, open or closed set) from produced or attempted speech, first public before 2023-05 (target first public 2023-11; [concurrent] 2023-05 to 2024-05). Boundary: isolated-unit or single-word classifiers (including word reconstruction from phoneme classifiers), synthesis-only and perception-only decoders, reviews, datasets and non-speech BCIs (handwriting, typing, cursor) are excluded; versions and repeated reports of one experiment count once; target versions excluded. Design compared: what the decoder is trained against besides the output labels: audio-derived acoustic or articulatory feature targets used only in training (auxiliary loss or regularizer), versus output labels alone (labels may be timed from audio).
- Used in: [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../../reviews/acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| doi-10.3389-fnins.2015.00217 |  |  |
| Continuous Speech Recognition from ECoG |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Brain-to-text: decoding spoken phrases from phone representations in the brain | 2015 |  |
| Brain-to-text: decoding spoken phrases from phone representations in the brain | 2015 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2023 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Machine translation of cortical activity to text with an encoder-decoder framework | 2020 |  |
| Machine translation of cortical activity to text with an encoder-decoder framework | 2020 |  |

## knowledge-distillation-in-speech-decoding

- Table: [`knowledge-distillation-in-speech-decoding.csv`](knowledge-distillation-in-speech-decoding.csv) (31 slot-filled, 22 pattern match, usual design in 46, 1 read in full)
- Inclusion rule: Speech, word or language decoding studies from any non-acoustic or audio-visual signal (EMG, EEG, ECoG, intracortical, lip video, ultrasound, wearable strain or inertial sensors) that train a student model on teacher outputs or representations (knowledge distillation, teacher-student, self-distillation), found by ledger text or full text; design compared: where the teacher comes from (audio/ASR or cross-modal teacher, an ensemble of teachers, a larger same-modality model) and whether distillation is used for model compression. Boundary: full-text counts are pattern matches and include mentions in related work; acoustic-only ASR distillation is out of scope when read; versions count once.
- Used in: [ASR is all you need: cross-modal distillation for lip reading](../../reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading/), [Deformation Flow Based Two-Stream Network for Lip Reading](../../reviews/deformation-flow-based-two-stream-network-for-lip-reading/), [Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers](../../reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers/), [Knowledge Distilled Ensemble Model for sEMG-based Silent Speech Interface](../../reviews/knowledge-distilled-ensemble-model-for-semg-based-silent-speech-interface/), [Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading](../../reviews/learning-from-the-master-distilling-cross-modal-advanced-knowledge-for-lip-reading/), [Towards Practical Lipreading with Distilled and Efficient Models](../../reviews/towards-practical-lipreading-with-distilled-and-efficient-models/)

## noninvasive-perceived-word-training-target

- Table: [`noninvasive-perceived-word-training-target.csv`](noninvasive-perceived-word-training-target.csv) (31 slot-filled, 503 pattern match, usual design in 11, 4 read in full)
- Inclusion rule: Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening to or reading words, sentences or stories), any decoder type. Boundary: a study that also decodes imagined or spoken items counts when it decodes a perception condition; excluded are production-only tasks (imagined, covert, mimed, spoken, typed), reviews, datasets without a decoder, neurophysiology or clinical studies without a language decoder, acoustic or envelope reconstruction, attention decoding, sub-word units only (phonemes, vowels, letters), selection spellers and other signals (fMRI, fNIRS, intracranial). Versions and further reports of one study are merged. Novelty checks use a whole-wiki full-text scan across all signals. prior = first public before 2024-06; [concurrent] 2024-06 to 2025-06 (target first public 2024-12, arXiv:2412.17829); [later] after 2025-06.
- Used in: [Towards decoding individual words from non-invasive brain recordings](../../reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |

## paired-channel-training-data-for-unvoiced-or-body-conducted-recognition

- Table: [`paired-channel-training-data-for-unvoiced-or-body-conducted-recognition.csv`](paired-channel-training-data-for-unvoiced-or-body-conducted-recognition.csv) (31 slot-filled, 155 pattern match, usual design in 3, 5 read in full)
- Inclusion rule: Recognizers of whispered, murmured or body-conducted speech that train or adapt an acoustic model (the population of the M03 table normal-speech-model-transfer-to-unvoiced-or-body-conducted-input), plus conducted-sensor recognizers that feed a recognizer through a feature mapping learned from paired channels; design compared is the training-only supervision: transcribed target-mode utterances only, or simultaneously recorded air and conducted channels used to learn a channel mapping or to simulate target-channel training data. Boundary: a test-time mapping that needs both microphones counts as paired-channel data but not as simulated training data; conversion without a recognizer and reviews are excluded; versions of one study count once.
- Used in: [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../../reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone/)

## silent-articulation-text-label-supervision

- Table: [`silent-articulation-text-label-supervision.csv`](silent-articulation-text-label-supervision.csv) (31 slot-filled, 195 pattern match, usual design in 46, 3 read in full)
- Inclusion rule: Decoders that map silently articulated (mouthed, subvocal) non-acoustic signals to phoneme, word or sentence sequences, classified by the training-only target: text or phoneme labels of the silent utterance alone (HMM or CTC), or targets transferred from a parallel vocalized recording by time alignment (DTW). Any signal qualifies. Boundary: isolated-word closed-set classifiers, train-on-vocalized/test-on-silent studies without silent training data, imagined speech, and synthesis-only studies are outside the design comparison; pattern-match counts are upper bounds; versions count once.
- Used in: [Non-invasive electromyographic speech neuroprosthesis: a geometric perspective](../../reviews/non-invasive-electromyographic-speech-neuroprosthesis-a-geometric-perspective/)

## silent-target-transfer

- Table: [`silent-target-transfer.csv`](silent-target-transfer.csv) (31 slot-filled, 52 pattern match, usual design in 15, 4 read in full)
- Inclusion rule: Include studies that train a decoder or synthesizer on silently articulated (mimed, mouthed) non-acoustic signals using acoustic or label targets transferred from a separate vocalized recording of the same utterance by time alignment (DTW, forced alignment or a learned alignment). Any signal qualifies. Boundary: exclude studies that train only on vocalized data and test on silent data (M04 overt-to-silent transfer), alignment used only to score outputs, whisper or NAM acoustic conversion, and imagined speech; count versions once.
- Used in: [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../../reviews/comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/), [Digital Voicing of Silent Speech](../../reviews/digital-voicing-of-silent-speech/), [Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication](../../reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun/), [Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training](../../reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Digital Voicing of Silent Speech |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion |  |  |
| From Silent Signals to Natural Language: A Dual-Stage Transformer-LLM Approach |  |  |
| From Silent Signals to Natural Language: A Dual-Stage Transformer-LLM Approach | 2025 |  |
| Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only | 2025 |  |
| EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals | 2017 |  |
| Digital Voicing of Silent Speech |  |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| TAP-ETS: Time Aligned Phoneme Guiding for EMG-to-Speech Synthesis | 2026 |  |
| GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition | 2026 |  |
| Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment | 2026 |  |
| Emergence of Phonetic Representations in EMG-based Silent Speech Interfaces | 2026 |  |
| isca-wand09_interspeech | 2009 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 |  |
| An Improved Model for Voicing Silent Speech | 2021 |  |
| isca-wand09_interspeech |  |  |
| Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication | 2025 | Sec. III-A; Sec. III-B |

## speech-latent-target

- Table: [`speech-latent-target.csv`](speech-latent-target.csv) (31 slot-filled, 40 pattern match, usual design in 10, 4 read in full)
- Inclusion rule: Include studies that synthesize speech from a non-acoustic signal (articulography, ultrasound, video, EMG, neural recordings) and supervise the signal encoder during training with paired speech, either by direct spectral regression or by matching the latent of a speech encoder or autoencoder that is not used at test time. Boundary: exclude acoustic-input conversion, recognition-only studies and self-generated targets; count versions of one study once; the design of interest is the speech-latent (autoencoder bottleneck or deep feature) target.
- Used in: [A neural speech decoding framework leveraging deep learning and speech synthesis](../../reviews/a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/), [EMA2S: An End-to-End Multimodal Articulatory-to-Speech System](../../reviews/ema2s-an-end-to-end-multimodal-articulatory-to-speech-system/), [Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild](../../reviews/lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild/), [Lip2AudSpec: Speech Reconstruction from Silent Lip Movements Video](../../reviews/lip2audspec-speech-reconstruction-from-silent-lip-movements-video/), [Video-Driven Speech Reconstruction using Generative Adversarial Networks](../../reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild | 2022 | Sec. 3.2.2-3.2.5 |

## ssl-speech-unit-target

- Table: [`ssl-speech-unit-target.csv`](ssl-speech-unit-target.csv) (31 slot-filled, 54 pattern match, usual design in 11, 2 read in full)
- Inclusion rule: Include studies that synthesize speech from a non-acoustic speech signal and train the signal encoder to predict self-supervised speech representations (HuBERT units, soft units, ContentVec, wav2vec features) derived from paired or aligned audio, instead of or besides spectral targets. Boundary: exclude recognition-only studies, targets the model generates itself, and acoustic-input conversion; count versions once.
- Used in: [Intelligible Lip-to-Speech Synthesis with Speech Units](../../reviews/intelligible-lip-to-speech-synthesis-with-speech-units/), [Let There Be Sound: Reconstructing High Quality Speech from Silent Videos](../../reviews/let-there-be-sound-reconstructing-high-quality-speech-from-silent-videos/), [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../../reviews/lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/), [RobustL2S: Speaker-Specific Lip-to-Speech Synthesis exploiting Self-Supervised Representations](../../reviews/robustl2s-speaker-specific-lip-to-speech-synthesis-exploiting-self-supervised-representations/), [Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only](../../reviews/speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only/), [VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion](../../reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion/)

## synthetic-speech-target

- Table: [`synthetic-speech-target.csv`](synthetic-speech-target.csv) (31 slot-filled, 56 pattern match, usual design in 8, 2 read in full)
- Inclusion rule: Studies that train a decoder of speech acoustics (or speech units) from a non-acoustic signal using target speech that the user did not produce: text-to-speech output, a reference speaker's recording, or a voice-converted or pre-injury voice, because the user cannot produce intelligible audio. Boundary: exclude targets recorded from the same user during the same or a paired vocalized trial (paired audio, DTW target transfer); exclude text-only targets; count versions of one study once.
- Used in: [An instantaneous voice-synthesis neuroprosthesis](../../reviews/an-instantaneous-voice-synthesis-neuroprosthesis/), [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../../reviews/brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/), [emg2speech: Synthesizing speech from electromyography using self-supervised speech models](../../reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 | Sec. 3 |

## text-supervision-in-video-to-speech-training

- Table: [`text-supervision-in-video-to-speech-training.csv`](text-supervision-in-video-to-speech-training.csv) (31 slot-filled, 165 pattern match, usual design in 31, 4 read in full)
- Inclusion rule: The same 165-study video-to-speech population, classified by training-only text supervision: a CTC or ASR/text loss on the speech generator or its features, and a recognizer trained on noised or diffusion-time-conditioned spectrograms to act as a guidance classifier. Boundary: text used at inference is M07; a pretrained evaluation ASR is not supervision; full-text pattern counts, upper bound; versions once.
- Used in: [Lip-to-Speech Synthesis in the Wild with Multi-task Learning](../../reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning/), [LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading](../../reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading/)

## unaligned-neural-sentence-label-timing

- Table: [`unaligned-neural-sentence-label-timing.csv`](unaligned-neural-sentence-label-timing.csv) (31 slot-filled, 154 pattern match, usual design in 64, 4 read in full)
- Inclusion rule: The same 154-study neural text-entry population, classified by how the decoder obtains per-time-step targets for sentence data when the intended output has no observable timing: alignment-free CTC loss, HMM or forced alignment, labels aligned to simultaneously recorded audio or speech onset, time warping, synthetic neural data augmentation, attention sequence-to-sequence. Boundary: a study counts under every design its full text names (upper bound); M03 supervision_kind gives the slot-filled values because M02 is sparse.
- Used in: [High-performance brain-to-text communication via handwriting](../../reviews/high-performance-brain-to-text-communication-via-handwriting/)

## visual-network-frame-training-targets

- Table: [`visual-network-frame-training-targets.csv`](visual-network-frame-training-targets.csv) (31 slot-filled, 975 pattern match, usual design in 8, 4 read in full)
- Inclusion rule: The same filtered lip-reading decoder population, classified by the frame-level training target its full text names for a neural network on visual input: phoneme labels from forced alignment, HMM-state targets, viseme class labels, or clustering pseudo-targets (k-means or other clustering of frames used as labels). Boundary: k-means used only for HMM initialisation, lip segmentation or codebooks is not a training target; a study counts under every design its text names, related-work mentions included (upper bound); versions count once; dated against 2016-03.
- Used in: [Deep Complementary Bottleneck Features for Visual Speech Recognition](../../reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition/)

## whisper-to-normal-training-pairing

- Table: [`whisper-to-normal-training-pairing.csv`](whisper-to-normal-training-pairing.csv) (31 slot-filled, 60 pattern match, usual design in 39, 5 read in full)
- Inclusion rule: Include studies that convert whispered, non-audible-murmur or other unvoiced or alaryngeal speech captured acoustically or by body conduction into voiced, normal-sounding speech audio, and classify how the converter is supervised: time-aligned whisper-normal pairs (parallel, DTW), unpaired or non-parallel data, or synthetic whisper made from normal speech. Boundary: exclude whispered-speech recognition without audio output, normal-to-whisper synthesis, speaker verification, and conversion from non-acoustic signals (EMG, video, neural); count versions of one study once.
- Used in: [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../../reviews/advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/), [WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions](../../reviews/wesper-zero-shot-and-realtime-whisper-to-normal-voice-conversion-for-whisper-based-speech-interactions/)

## word-lipreading-mutual-information-training-objectives

- Table: [`word-lipreading-mutual-information-training-objectives.csv`](word-lipreading-mutual-information-training-objectives.csv) (31 slot-filled, 156 pattern match, usual design in 17, 4 read in full)
- Inclusion rule: Lip-reading, VSR and AVSR decoders of the shared population (610 unique, dated against 2020-03) and its LRW / LRW-1000 subset (99 unique), classified by whether the full text names mutual information, and on reading of the prior and [concurrent] hits by whether MI with the class or word labels is used in training or feature selection, MI is used otherwise (between modalities, between frames, as a feature), or MI is only mentioned. Boundary: MMI sequence-discriminative training counts as a label-MI training criterion; MI used only as an analysis measure does not; reference lists cut; versions merged; target excluded. Full-text step over the whole wiki (all signal types): an MI-objective pattern over 7,388 unique studies, every prior or date-unresolved hit read and classified.
- Used in: [Mutual Information Maximization for Effective Lip Reading](../../reviews/mutual-information-maximization-for-effective-lip-reading/)
