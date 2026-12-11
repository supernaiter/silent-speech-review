# M03 Train / calibrate

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## adversarial-speaker-removal-from-signal-encoder

- Table: [`adversarial-speaker-removal-from-signal-encoder.csv`](adversarial-speaker-removal-from-signal-encoder.csv) (1526 slot-filled, 18 pattern match, usual design in 6, 3 read in full)
- Inclusion rule: Studies that decode speech or text from a non-acoustic speech signal (lip or face video, articulatory imaging, EMG, EEG/ECoG/intracortical) and train the signal encoder against a speaker, subject or session classifier (gradient reversal, entropy-maximising or confusion loss, mutual-information penalty, or a VAE split of identity and content) to remove identity from the content representation. Boundary: GAN discriminators on the generated audio, plain multi-speaker training, and speaker classifiers used only for evaluation are excluded; versions count once; the pattern match is an upper bound.
- Used in: [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../../reviews/cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/), [Improving Speaker-Independent Lipreading with Domain-Adversarial Training](../../reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training/), [Speaker disentanglement in video-to-speech conversion](../../reviews/speaker-disentanglement-in-video-to-speech-conversion/), [Zero-Shot Personalized Lip-to-Speech Synthesis with Face Image Based Voice Control](../../reviews/zero-shot-personalized-lip-to-speech-synthesis-with-face-image-based-voice-control/)

## articulatory-recognizer-speaker-adaptation

- Table: [`articulatory-recognizer-speaker-adaptation.csv`](articulatory-recognizer-speaker-adaptation.csv) (1526 slot-filled, 48 pattern match, usual design in 27, 4 read in full)
- Inclusion rule: Recognizers that decode text from non-acoustic speech signals (articulatory imaging, EMA, EMG, lip video, neural recordings) and apply speaker, session or speaking-mode adaptation of features or model (fMLLR/SAT, Procrustes normalization, unsupervised or test-time adaptation) and report an unadapted comparison. Boundary: acoustic-only ASR, synthesis without recognition, articulatory phonetics without a recognizer, reviews, and supervised retraining on the full target data are excluded; versions counted once.
- Used in: [Silent versus modal multi-speaker speech recognition from ultrasound and video](../../reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video/), [Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network](../../reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm/)

## articulatory-speech-model-speaker-session-adaptation

- Table: [`articulatory-speech-model-speaker-session-adaptation.csv`](articulatory-speech-model-speaker-session-adaptation.csv) (1526 slot-filled, 93 pattern match, usual design in 17, 5 read in full)
- Inclusion rule: Models that map a non-acoustic speech signal (ultrasound, EMA or PMA, EMG, lip video, other wearable sensors) to speech, text or articulatory output and adapt a trained model to a new speaker or recording session with target data, reporting an unadapted or full-retraining comparison; classified by what is adapted (whole network, a layer subset, an input-space transform, or an input prompt/padding/embedding). Boundary: acoustic-only systems, speaker-independent training without an adaptation step, neural-recording calibration, tongue-contour tracking and reviews are excluded; versions counted once.
- Used in: [Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks](../../reviews/adaptation-of-tongue-ultrasound-based-silent-speech-interfaces-using-spatial-transformer-networks/), [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../../reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/)

## audio-only-decoder-pretraining

- Table: [`audio-only-decoder-pretraining.csv`](audio-only-decoder-pretraining.csv) (1526 slot-filled, 30 pattern match, usual design in 9, 3 read in full)
- Inclusion rule: Studies that synthesize speech from a non-acoustic signal (video, ultrasound, EMG, articulography, neural recordings) and pre-train the speech-generating part of the model (decoder, generator or speech autoencoder) on speech data without the non-acoustic signal, then transfer it into the signal-to-speech model. Boundary: an off-the-shelf pretrained vocoder used alone is counted separately (pretrained_vocoder_only), encoder-side self-supervised pre-training on the non-acoustic signal belongs to M03 self-supervised-pretraining, audio-visual paired pre-training (VoxCeleb2) is counted separately, knowledge distillation into a visual encoder belongs to M02 audio-knowledge-transfer-to-video; full-text design counts are pattern matches (upper bounds, mentions included); versions counted once.
- Used in: [Large-scale unsupervised audio pre-training for video-to-speech synthesis](../../reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis/), [VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion](../../reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion/)

## audio-only-speech-corpus-in-non-acoustic-recognizer-training

- Table: [`audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv`](audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv) (1526 slot-filled, 23 pattern match, usual design in 1254, 2 read in full)
- Inclusion rule: Text decoders of the setting population whose training set includes transcribed speech audio that has no recording of the non-acoustic signal (for example LibriSpeech, TED-LIUM, Common Voice), entering through a shared encoder or decoder, joint training, or pre-training of the recognizer. Boundary: corpora used only to train an external language model, an off-the-shelf ASR used only to pseudo-label recorded signal data, and generation of synthetic signal data from audio (counted separately) are excluded; versions of one study count once.
- Used in: [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../../reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/), [VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning](../../reviews/vatlm-visual-audio-text-pre-training-with-unified-masked-prediction-for-speech-representation-learni/)

## avsr-self-supervised-and-noise-augmented-training

- Table: [`avsr-self-supervised-and-noise-augmented-training.csv`](avsr-self-supervised-and-noise-augmented-training.csv) (1526 slot-filled, 349 pattern match, usual design in 141, 4 read in full)
- Inclusion rule: Studies whose ledger names audio-visual speech recognition (AVSR) (the 349-study population of M06/avsr-audio-stream-input-representation), classified by the training regime their full text names: self-supervised pre-training (masked prediction, HuBERT/wav2vec-type, contrastive, unlabelled audio-visual data), noise added during training, and noise added during pre-training. Boundary: a study counts under every regime its text names (upper bound, related-work mentions included); for the state at the target's time only studies dated before 2022-01 count (year from the ledger, month from the arXiv id; ISCA ids give the year); visual-only lip reading without an audio stream is out; versions count once by key.
- Used in: [Cocktail-Party Audio-Visual Speech Recognition](../../reviews/cocktail-party-audio-visual-speech-recognition/), [Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition](../../reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition/), [Recurrent Neural Network Transducer for Audio-Visual Speech Recognition](../../reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition/), [Robust Self-Supervised Audio-Visual Speech Recognition](../../reviews/robust-self-supervised-audio-visual-speech-recognition/), [Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring](../../reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling/)

## brain-encoder-self-supervised-pretraining-for-text-decoding

- Table: [`brain-encoder-self-supervised-pretraining-for-text-decoding.csv`](brain-encoder-self-supervised-pretraining-for-text-decoding.csv) (1526 slot-filled, 688 pattern match, usual design in 32, 3 read in full)
- Inclusion rule: The brain-signal language-decoder population of the published brain-text tables (any recording modality; multi-word language output; versions merged). Design compared: whether the brain encoder is pre-trained with a self-supervised objective (masked signal or token reconstruction, contrastive or other label-free objective), on the task data or on other brain recordings, before supervised text decoding. Boundary: a pretrained speech, image or language model used only on the stimulus or output side does not count; supervised transfer from another participant's labelled data does not count; a reconstruction loss trained jointly with the task loss (Krishna et al. 2020 constrained VAE) is not pre-training. Novelty boundary: language decoders, because EEG self-supervised pre-training (BENDR 2021, MAEEG 2022) was public earlier outside them. prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11 (target first public 2024-05, arXiv v1); [later] after 2024-11.
- Used in: [EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer](../../reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer/)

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

## cross-language-decoder-training

- Table: [`cross-language-decoder-training.csv`](cross-language-decoder-training.csv) (1526 slot-filled, 0 pattern match, usual design in 12, 4 read in full)
- Inclusion rule: Setting (one definition for both topics): decoders, recognizers or synthesizers of speech content, and classifiers of the language spoken, from non-acoustic or audio-visual input in the wiki whose own experiments decode two or more languages or transfer a decoder across languages; speech production only (attempted, mimed, silent, overt or read-aloud speech, lip video); decoders of listened speech are excluded as perception studies. Listened-speech decoders are excluded because the target claims articulatory representations in attempted speech; counted with them, the neural cross-language priors add Correia 2015 (in the ledger) and Correia 2014 (target ref. 68), with no verdict change. Acoustic-only systems are outside the ledger; acoustic language recognition already scores parallel language-dependent decoders with language models (PPRLM; Gauvain 2004, isca-gauvain04_interspeech). Boundary: acoustic-only input, perception or neuroscience studies without a decoder, reviews, datasets without a multilingual decoder, and mentions (term at most twice outside title and abstract) are excluded; versions counted once; target versions excluded; prior means first public before 2023-11-20, [concurrent] 2023-11-20 to 2024-11-20. Design compared: how training uses the other language: pretraining in one language then fine-tuning or adapting in another, joint multilingual training, zero-shot test in a language absent from training, or per-language training only. A study counts under every design it uses.
- Used in: [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../../reviews/a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/), [Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge](../../reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua/)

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
- Used in: [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../../reviews/a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/), [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../../reviews/lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/)

## cross-subject-pooled-training

- Table: [`cross-subject-pooled-training.csv`](cross-subject-pooled-training.csv) (1526 slot-filled, 370 pattern match, usual design in 90, 4 read in full)
- Inclusion rule: Speech or language decoders from neural or other biosignals that train one model on data pooled across participants, with or without participant-specific layers or embeddings. Boundary: a per-participant model that only reports results averaged over participants is excluded; transfer by fine-tuning from another participant counts; versions of one study count once.
- Used in: [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../../reviews/a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/), [A cross-species neural foundation model for end-to-end speech decoding](../../reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/), [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../../reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/), [Decoding speech perception from non-invasive brain recordings](../../reviews/decoding-speech-perception-from-non-invasive-brain-recordings/), [Machine translation of cortical activity to text with an encoder-decoder framework](../../reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework/), [Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding](../../reviews/multi-subject-pretraining-enables-short-calibration-personalization-for-closed-corpus-surface-emg-speech-decoding/), [MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding](../../reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding/), [Neural Decoding of Overt Speech from ECoG Using Vision Transformers and Contrastive Representation Learning](../../reviews/neural-decoding-of-overt-speech-from-ecog-using-vision-transformers-and-contrastive-representation-l/), [Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration](../../reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration/), [Towards Unified Neural Decoding with Brain Functional Network Modeling](../../reviews/towards-unified-neural-decoding-with-brain-functional-network-modeling/), [Transformer-based neural speech decoding from surface and depth electrode signals](../../reviews/transformer-based-neural-speech-decoding-from-surface-and-depth-electrode-signals/), [Zero-Shot Imagined Speech Decoding via Imagined-to-Listened MEG Mapping](../../reviews/zero-shot-imagined-speech-decoding-via-imagined-to-listened-meg-mapping/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding | 2026 | Sec. 3.2 |

## curriculum-ordering-in-lip-reading

- Table: [`curriculum-ordering-in-lip-reading.csv`](curriculum-ordering-in-lip-reading.csv) (1526 slot-filled, 31 pattern match, usual design in 9, 5 read in full)
- Inclusion rule: Lip-reading / VSR / AVSR decoders of the shared population that order or stage training samples by a curriculum; design compared: order by utterance length (words or short sentences first) against order by sample difficulty or a model's confidence. Boundary: noise or SNR curricula of enhancement systems, mentions of curricula not used, and the word 'curriculum' in other senses are excluded on reading; versions once.
- Used in: [Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading](../../reviews/learning-from-the-master-distilling-cross-modal-advanced-knowledge-for-lip-reading/)

## eeg-speech-envelope-decoder-subject-training

- Table: [`eeg-speech-envelope-decoder-subject-training.csv`](eeg-speech-envelope-decoder-subject-training.csv) (1526 slot-filled, 165 pattern match, usual design in 28, 8 read in full)
- Inclusion rule: Decoders that reconstruct the speech envelope (or relate continuous speech features to EEG) from scalp or ear EEG recorded while participants listen to speech: linear backward (stimulus-reconstruction) decoders and CCA, nonlinear neural-network reconstruction, and neural-network match/mismatch models; attention decoding counts when it works through envelope reconstruction. Boundary: neural networks that classify attention from EEG alone, without a speech input, are excluded; MEG is excluded; also excluded are forward-only (encoding/TRF) neurophysiology without a backward decoder, phase or coherence analyses, reviews, editorials, toolboxes, intracranial or stereotactic recordings, production tasks and isolated-phoneme classification. Versions and further reports of one study are merged. prior = first public before 2022-03; [concurrent] 2022-03 to 2023-03 (target first public 2022-09, bioRxiv 10.1101/2022.09.28.509945); [later] after 2023-03.
- Used in: [Decoding of the speech envelope from EEG using the VLAAI deep neural network](../../reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network/)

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

## eeg-user-identification

- Table: [`eeg-user-identification.csv`](eeg-user-identification.csv) (1526 slot-filled, 6 pattern match, usual design in 6, 3 read in full)
- Inclusion rule: Studies in the wiki that identify the user (subject identification, biometric authentication) from scalp EEG; the design compared is identification from speech-imagery trials and how identification is tested (session-held-out vs trials permuted across sessions). Boundary: identification used only as a nuisance factor is excluded; versions count once; the target is counted in the pattern match.
- Used in: [Toward Practical BCI: A Real-time Wireless Imagined Speech EEG Decoding System](../../reviews/toward-practical-bci-a-real-time-wireless-imagined-speech-eeg-decoding-system/)

## emg-cross-session-recalibration

- Table: [`emg-cross-session-recalibration.csv`](emg-cross-session-recalibration.csv) (1526 slot-filled, 41 pattern match, usual design in 11, 3 read in full)
- Inclusion rule: Surface-EMG speech or silent-speech decoders tested on a recording session or day not used for training (electrodes re-attached), classified by how the session shift is handled: no recalibration, supervised fine-tuning or retraining on new-session data, or unsupervised/feature-level adaptation. Boundary: same-session random splits only, cross-speaker transfer without a session test, non-EMG sensors, and reviews are excluded when read; versions once.
- Used in: [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../../reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/), [Session-Independent EMG-Based Speech Recognition](../../reviews/session-independent-emg-based-speech-recognition/), [Session Independent Non-Audible Speech Recognition Using Surface Electromyography](../../reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography/), [SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition](../../reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition/), [Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation](../../reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation/)

## emg-cross-speaker-training-and-calibration

- Table: [`emg-cross-speaker-training-and-calibration.csv`](emg-cross-speaker-training-and-calibration.csv) (1526 slot-filled, 64 pattern match, usual design in 40, 3 read in full)
- Inclusion rule: Surface-EMG speech decoders (recognition, classification or synthesis) that train on data from several speakers and test on a speaker held out of that training pool, with or without target-speaker calibration or adaptation. Boundary: per-speaker models averaged over speakers and pooled training with speaker-mixed random splits are excluded; session-only adaptation within one speaker is excluded; EEG-EMG fusion counts when EMG is a decoder input; reviews count as pattern matches only; versions of one study count once.
- Used in: [Modeling Coarticulation in EMG-based Continuous Speech Recognition](../../reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition/), [Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding](../../reviews/multi-subject-pretraining-enables-short-calibration-personalization-for-closed-corpus-surface-emg-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding | 2026 | Sec. 3.2 |
| Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control | 2026 | Scheck et al. 2024, Sec. IV-B |
| A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient |  | Sec. 5 |
| Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography | 2008 | Sec. 3.4 |

## emg-speaking-mode-compensation

- Table: [`emg-speaking-mode-compensation.csv`](emg-speaking-mode-compensation.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Include EMG speech recognizers that record silent (mouthed, non-audible, subvocal) speech together with audible or whispered speech from the same speakers and report a recognition measure on the silent EMG; classify each by how the silent recognizer uses the other mode: (A) mode-specific training only, (B) models, alignments or pooled training data from audible or whispered EMG (cross-modal testing, cross-modal labeling, mixed training), (C) signal-level mapping of silent EMG toward the other mode. Boundary: silent-only corpora, audible-only recognizers, EMG-to-speech synthesis without a recognition measure, speaking-mode classification, reviews and neuroscience studies are excluded; versions merged by title; every work the target cites is decided.
- Used in: [Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition](../../reviews/impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition/)

## few-shot-user-vocabulary-enrollment

- Table: [`few-shot-user-vocabulary-enrollment.csv`](few-shot-user-vocabulary-enrollment.csv) (1526 slot-filled, 30 pattern match, usual design in 7, 3 read in full)
- Inclusion rule: Silent-speech, lip-reading and other non-acoustic speech or command decoders (any signal) whose ledger names few-shot, one-shot or N-shot learning, user-defined or customized vocabularies, vocabulary registration or personalized lip models; the design compared is how a user's new examples enter the model: a frozen pretrained encoder with a linear or logistic classifier, metric or prototype matching (Siamese, prototypical, triplet, nearest neighbour), fine-tuning network weights on the user, or user-dependent training from scratch. Boundary: a study counts under every design its full text (reference list removed) names, so counts are upper bounds; zero-shot speaker conditioning for synthesis, pruning 'one-shot' and BCI competitions are pattern hits that do not register a vocabulary; versions count once.
- Used in: [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../../reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/), [LipLearner: Customizable Silent Speech Interactions on Mobile Devices](../../reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices/)

## frozen-encoder-parameter-efficient-training-vsr

- Table: [`frozen-encoder-parameter-efficient-training-vsr.csv`](frozen-encoder-parameter-efficient-training-vsr.csv) (1526 slot-filled, 740 pattern match, usual design in 193, 3 read in full)
- Inclusion rule: The 739-study VSR/AVSR population of M06/generative-text-decoder-vsr (lip video or audio-visual input, text output with WER, CER or accuracy; target excluded), classified by the training regime its full text names: LoRA or QLoRA, adapters or prompt tuning or other parameter-efficient tuning, a frozen pre-trained encoder or backbone, and end-to-end or full fine-tuning. Boundary: a study counts under every regime its text names (upper bound, related-work mentions included); a frozen LLM used only for post-hoc error correction of an audio-only hypothesis is not a VSR/AVSR training regime; versions count once by key.
- Used in: [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../../reviews/adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/), [CIF-Query Bridging for Audio-Native ASR Transfer to Visual Speech Recognition](../../reviews/cif-query-bridging-for-audio-native-asr-transfer-to-visual-speech-recognition/), [Large Language Models are Strong Audio-Visual Speech Recognition Learners](../../reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners/), [Speech Recognition Models are Strong Lip-readers](../../reviews/speech-recognition-models-are-strong-lip-readers/), [Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation](../../reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr/)

## imagenet-pretrained-vision-backbone-neural-speech

- Table: [`imagenet-pretrained-vision-backbone-neural-speech.csv`](imagenet-pretrained-vision-backbone-neural-speech.csv) (1526 slot-filled, 8 pattern match, usual design in 5, 3 read in full)
- Inclusion rule: Speech or language decoders from EEG, MEG or intracranial recordings that initialize a vision backbone pretrained on natural images (ImageNet CNN or ViT) and fine-tune it, or train a head on it, using time-frequency or other image-like neural inputs. Boundary: decoding of images viewed during EEG (ImageNet as stimulus set) is excluded; non-speech imagery (e.g. visual arrows) and reviews remain as pattern matches (upper bound); versions of one study count once.
- Used in: [Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals](../../reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals/), [Decoding Imagined Speech From EEG Using Transfer Learning](../../reviews/decoding-imagined-speech-from-eeg-using-transfer-learning/), [Transfer Learning from ImageNet for MEG-Based Decoding of Imagined Speech](../../reviews/transfer-learning-from-imagenet-for-meg-based-decoding-of-imagined-speech/)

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
- Used in: [Decoding imagined speech with delay differential analysis](../../reviews/decoding-imagined-speech-with-delay-differential-analysis/), [Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network with 85% Accuracy of 9 Words Classification](../../reviews/silent-eeg-speech-recognition-using-convolutional-and-recurrent-neural-network/), [Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration](../../reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration/)

## implanted-bci-cross-day-recalibration

- Table: [`implanted-bci-cross-day-recalibration.csv`](implanted-bci-cross-day-recalibration.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Population: primary reports of an implanted BCI (intracortical, ECoG, endovascular or sEEG) used online by people with paralysis or severe speech impairment for communication or computer control (speech decoding or synthesis, spelling, handwriting, typing, cursor or click). Excluded: offline-only decoding, neuroscience analyses, hardware, motor or effector control, non-human subjects, reviews, participants without paralysis (epilepsy monitoring); versions and multiple reports of one experiment merged. Studies known only by citation are kept as prior without text and not classified. Design compared (M03): how decoders are kept calibrated across days: recalibration from data of ordinary use without a calibration task (self-calibration, pseudo-labels, user-confirmed outputs); one fixed decoder for weeks or months; neither term (per-session or daily supervised calibration, or not stated). A second count covers pointer and click decoders only. Boundary: offline stability analyses do not count; an effector-control ECoG study that updates its decoder during free use is a boundary case outside the population.
- Used in: [Long-term independent use of an intracortical brain–computer interface for speech and cursor control](../../reviews/long-term-independent-use-of-an-intracortical-brain-computer-interface-for-speech-and-cursor-control/), [Time-masked transformers with lightweight test-time adaptation for neural speech decoding](../../reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding/)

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

## lipreading-sequence-level-metric-training

- Table: [`lipreading-sequence-level-metric-training.csv`](lipreading-sequence-level-metric-training.csv) (1526 slot-filled, 1178 pattern match, usual design in 29, 9 read in full)
- Inclusion rule: Lip-reading, VSR and AVSR decoders of the shared population (610 unique, dated against 2020-03), classified by whether training goes beyond token-level cross-entropy with teacher forcing or CTC through (a) a policy-gradient or other reinforcement-learning objective with a task-metric reward, (b) sequence-level expected-error training (MWER, minimum Bayes risk, sMBR, MPE), or (c) sampling from the decoder's own outputs during training (scheduled sampling, professor forcing). Boundary: MMI is sequence-discriminative but not error-based and is counted separately as a mention; reinforcement learning used only for fusion weights or attention boundaries counts as (a) only when its reward is a recognition metric; mentions in background or reference lists are not uses; versions merged; target excluded. A term step over the texts of the whole collection (all signal types) checks the same three designs.
- Used in: [Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning](../../reviews/leveraging-modality-specific-representations-for-audio-visual-speech-recognition-via-reinforcement-l/), [Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading](../../reviews/pseudo-convolutional-policy-gradient-for-sequence-to-sequence-lip-reading/)

## llm-avsr-sparse-expert-adaptation

- Table: [`llm-avsr-sparse-expert-adaptation.csv`](llm-avsr-sparse-expert-adaptation.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: VSR and AVSR systems with a WER, CER or accuracy result (739 unique studies without the target), classified by how the main text says the recogniser is adapted: end-to-end training or full fine-tuning, adapters, LoRA, a frozen LLM, sparse mixture-of-experts layers (routed or shared experts), and a router shared across token rates. Boundary: a study counts under every regime its text names (related-work mentions included, upper bounds); a mixture-of-experts hit counts as a design only after its passage is read; mixture-of-experts work outside speech recognition and grant names are excluded; versions count once.
- Used in: [MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition](../../reviews/mome-mixture-of-matryoshka-experts-for-audio-visual-speech-recognition/)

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
- Used in: [Audio-visual video-to-speech synthesis with synthesized input audio](../../reviews/audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/), [Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading](../../reviews/cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading/), [Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models](../../reviews/omni-avsr-towards-unified-multimodal-speech-recognition-with-large-language-models/), [Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs](../../reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs/)

## neural-foundation-model-speech-transfer

- Table: [`neural-foundation-model-speech-transfer.csv`](neural-foundation-model-speech-transfer.csv) (1526 slot-filled, 40 pattern match, usual design in 28, 2 read in full)
- Inclusion rule: Speech or language decoders from EEG, MEG or intracranial recordings that initialize from a checkpoint pretrained on large neural corpora (a neural foundation model) and fine-tune it for word, phrase, sentence or speech-feature decoding. Boundary: speech-audio or video foundation models are excluded; reviews and dataset papers that only mention foundation models still count as pattern matches (upper bound); versions of one study count once.
- Used in: [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../../reviews/do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/), [Towards Unified Neural Decoding with Brain Functional Network Modeling](../../reviews/towards-unified-neural-decoding-with-brain-functional-network-modeling/)

## neural-signal-training-augmentation

- Table: [`neural-signal-training-augmentation.csv`](neural-signal-training-augmentation.csv) (1526 slot-filled, 45 pattern match, usual design in 12, 2 read in full)
- Inclusion rule: Speech or language decoders from EEG, MEG, ECoG, sEEG or intracortical recordings that perturb or remix real training recordings to enlarge or regularize the training set (additive noise, shifts and crops, masking or channel dropout, scaling, mixup, injection of artifact or reference-channel signals). Boundary: signals generated by a model from speech or text belong to M03/synthetic-biosignal-training-data and are excluded; augmenting only the audio or text target is excluded; artifact removal without re-injection is excluded; reviews remain as pattern matches (upper bound); versions of one study count once.
- Used in: [Decoding Imagined Speech From EEG Using Transfer Learning](../../reviews/decoding-imagined-speech-from-eeg-using-transfer-learning/), [Physiological Noise Augmentation Improves Non-Invasive Brain-to-Speech](../../reviews/physiological-noise-augmentation-improves-non-invasive-brain-to-speech/), [Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data](../../reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data/)

## neural-speech-detector-transfer

- Table: [`neural-speech-detector-transfer.csv`](neural-speech-detector-transfer.csv) (1526 slot-filled, 22 pattern match, usual design in 15, 3 read in full)
- Inclusion rule: Same population as M06 neural-speech-event-detection. Design compared: how the detector is trained relative to its test data: within one participant and one speech mode only; transfer across speech modes (trained on one mode, tested on another); testing on participants not used for training (leave-one-subject-out or train-on-one, test-on-another); pooled multi-participant training. Boundary: one detector trained jointly on two modes (e.g. perception and production) is not transfer; studies without source text are unclassified.
- Used in: [Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects](../../reviews/imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and/)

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
- Used in: [Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data](../../reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data/)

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

## normal-speech-model-transfer-to-unvoiced-or-body-conducted-input

- Table: [`normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv`](normal-speech-model-transfer-to-unvoiced-or-body-conducted-input.csv) (1526 slot-filled, 155 pattern match, usual design in 2, 6 read in full)
- Inclusion rule: Recognizers for whispered, murmured or body-conducted speech that obtain the acoustic model from normal (air-microphone, voiced) speech models by retraining, MAP or MLLR-family adaptation or speaker adaptive training, or that train on the target speaking mode from scratch; design compared is the transfer method and the amount of target-mode data. Boundary: conversion systems without a recognizer, enhancement front ends that leave the model unchanged, and reviews are excluded; multiple reports of one experiment count once.
- Used in: [Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation](../../reviews/accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a/), [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../../reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone/), [Non-Audible Murmur (NAM) Recognition](../../reviews/non-audible-murmur-nam-recognition/), [Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin](../../reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin/)

## overt-silent-joint-training

- Table: [`overt-silent-joint-training.csv`](overt-silent-joint-training.csv) (1526 slot-filled, 354 pattern match, usual design in 31, 5 read in full)
- Inclusion rule: Studies with any signal (video, ultrasound, EMG, neural, other) whose ledger mentions both overt (normal, vocalized, voiced, audible, modal) and silent (mouthed, silently articulated, unvoiced) speech production. The design compared is how overt recordings enter the training of a silent-speech decoder: pooled training without a cross-mode term, fine-tuning from an overt model, time-aligned target transfer (DTW / CCA from vocalized to silent), domain-adversarial invariance, or an explicit distance or divergence between paired overt and silent representations or outputs (metric learning, KL, contrastive, triplet). Boundary: overt-only training applied to silent test data belongs to M04 overt-to-silent-transfer; whisper-to-normal acoustic conversion and perception-versus-production comparisons are excluded; a study counts under every design its full text names (upper bound, related-work mentions included); reviews count as pattern matches only; versions of one study count once.
- Used in: [Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning](../../reviews/improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning/), [LipLearner: Customizable Silent Speech Interactions on Mobile Devices](../../reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices/), [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../../reviews/sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/), [Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training](../../reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training/)

## overt-to-imagined-neural-transfer

- Table: [`overt-to-imagined-neural-transfer.csv`](overt-to-imagined-neural-transfer.csv) (1526 slot-filled, 328 pattern match, usual design in 13, 4 read in full)
- Inclusion rule: Decoders (classification or reconstruction) of imagined, covert or inner speech from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) in studies that also record an overt condition. Design compared: how overt data enter the imagined decoder: none (imagined trials only, overt analysed separately), an overt-trained model applied to imagined trials, or overt data used in training (shared features, transfer, fine-tuning, domain adaptation). Boundary: reviews, perception studies, speaker identification and studies without an overt condition are excluded; versions once; prior = first public before 2022-07.
- Used in: [Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech](../../reviews/feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech/), [From pronounced to imagined: improving speech decoding with multi-condition EEG data](../../reviews/from-pronounced-to-imagined-improving-speech-decoding-with-multi-condition-eeg-data/), [Towards Voice Reconstruction from EEG during Imagined Speech](../../reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech/)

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

## perceived-speech-noninvasive-new-listener-adaptation

- Table: [`perceived-speech-noninvasive-new-listener-adaptation.csv`](perceived-speech-noninvasive-new-listener-adaptation.csv) (1526 slot-filled, 85 pattern match, usual design in 9, 8 read in full)
- Inclusion rule: Population: EEG or MEG decoders of heard natural speech (stories, audiobooks or sentences; segment identification, match-mismatch, or reconstruction of envelope, spectrogram, speech features or words) whose text matches cross-listener terms, plus every such decoder the target cites, first public before 2026-02-23 (target 2026-08-23). Design compared (M03): which listeners' labelled data train the decoder used on a test listener: own listener only; one model pooled over listeners with the test listener in training; a model applied to held-out listeners without their data; a model pretrained on other listeners and then adapted with the held-out listener's labelled data. Excluded: auditory attention decoding, isolated syllable, vowel or cue classification, imagery and reading tasks, fMRI and fNIRS, neuroscience analyses without a decoder, datasets and competitions without a new decoder, reviews; versions merged.
- Used in: [Cross-Subject Generalization in Decoding Perceived Speech from Non-Invasive Brain Recordings](../../reviews/cross-subject-generalization-in-decoding-perceived-speech-from-non-invasive-brain-recordings/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG | 2025 |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction |  |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2023 |  |
| Decoding Speech Comprehension from Continuous EEG recordings | 2019 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Relating the fundamental frequency of speech with EEG using a dilated convolutional network | 2022 |  |
| Relating the Fundamental Frequency of Speech with EEG Using a Dilated Convolutional Network |  |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Speech prediction of a listener via EEG-based classification through subject-independent phase dissimilarity model | 2025 |  |
| Contrastive representation learning with transformers for robust auditory | 2025 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2022 |  |
| Contrastive representation learning with transformers for robust auditory EEG decoding | 2025 |  |
| A novel multimodal method for decoding speech perception from brain activities | 2025 |  |
| ConvConcatNet: a deep convolutional neural network to reconstruct mel spectrogram from the EEG | 2024 |  |

## phoneme-error-augmentation-for-text-reconstruction

- Table: [`phoneme-error-augmentation-for-text-reconstruction.csv`](phoneme-error-augmentation-for-text-reconstruction.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Any decoder in the whole collection (7,274 unique studies) whose phoneme- or viseme-to-text (or -to-word) model is trained on synthetically corrupted unit strings (random insertion, deletion, substitution, swapping, masking) or on recognizer outputs. Boundary: image or audio augmentation, label noise in the recognizer's own targets, and perception studies of phoneme errors are excluded.
- Used in: [Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction](../../reviews/phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction/)

## self-supervised-pretraining

- Table: [`self-supervised-pretraining.csv`](self-supervised-pretraining.csv) (1526 slot-filled, 123 pattern match, usual design in 31, 3 read in full)
- Inclusion rule: Include studies that pre-train an encoder on unlabelled non-audio-only input (video, audio-visual, biosignal or neural recordings) with a self-supervised or teacher-generated objective (masked prediction, contrastive, feature regression, cross-modal distillation) before supervised fine-tuning for speech or text decoding. Boundary: exclude audio-only self-supervised ASR; exclude studies that only reuse a released pre-trained checkpoint without training a new objective; count versions of one study once.
- Used in: [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../../reviews/av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/), [Jointly Learning Visual and Auditory Speech Representations from Raw Data](../../reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data/), [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../../reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/), [LiRA: Learning Visual Speech Representations from Audio through Self-supervision](../../reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision/), [Pretraining Large Brain Language Model for Active BCI: Silent Speech](../../reviews/pretraining-large-brain-language-model-for-active-bci-silent-speech/), [Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs](../../reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs/), [Visual Speech Recognition for Multiple Languages in the Wild](../../reviews/visual-speech-recognition-for-multiple-languages-in-the-wild/)

## spatial-occlusion-augmentation-lip-reading

- Table: [`spatial-occlusion-augmentation-lip-reading.csv`](spatial-occlusion-augmentation-lip-reading.csv) (1526 slot-filled, 1108 pattern match, usual design in 172, 5 read in full)
- Inclusion rule: The same filtered decoder population, classified by whether training masks or erases spatial patches of the input frames (Cutout, random erasing, random patch occlusion) as data augmentation. Boundary: dropout on feature maps (spatial dropout), time masking of whole frames, mixup and crop/flip do not count; citations of the target in comparison tables are not designs; reading of every prior and concurrent hit.
- Used in: [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../../reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/)

## speaker-embedding-conditioning

- Table: [`speaker-embedding-conditioning.csv`](speaker-embedding-conditioning.csv) (1526 slot-filled, 42 pattern match, usual design in 20, 4 read in full)
- Inclusion rule: Studies that decode speech or text from a non-acoustic speech signal (articulatory imaging, EMA/PMA, EMG, lip or face video, neural recordings) with one model shared across speakers that is conditioned on a per-speaker or per-utterance embedding (x-vector, i-vector, d-vector/GE2E, speaker-encoder output, learned subject embedding). Boundary: acoustic-only systems, audio-visual enhancement or separation with noisy audio at test, speaker embeddings used only as an output-similarity metric, and reviews are excluded (they inflate the pattern match, an upper bound); versions count once.
- Used in: [Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces](../../reviews/neural-speaker-embeddings-for-ultrasound-based-silent-speech-interfaces/), [Speaker disentanglement in video-to-speech conversion](../../reviews/speaker-disentanglement-in-video-to-speech-conversion/)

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
- Used in: [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../../reviews/confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/), [LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition](../../reviews/lipgen-viseme-guided-lip-video-generation-for-enhancing-visual-speech-recognition/), [Synthesizing Ultrasonic Echo Profiles from Text for Open-Vocabulary Silent Speech Recognition](../../reviews/synthesizing-ultrasonic-echo-profiles-from-text-for-open-vocabulary-silent-speech-recognition/), [SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision](../../reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision/)

## training-data-scale-video-to-speech

- Table: [`training-data-scale-video-to-speech.csv`](training-data-scale-video-to-speech.csv) (1526 slot-filled, 165 pattern match, usual design in 59, 2 read in full)
- Inclusion rule: The 165-study video-to-speech population of components/M06/video-to-speech-synthesis, classified from the full text (reference list removed) by the training corpora and scale it names: GRID, LRW, LRS3, VoxCeleb2 audio-visual data, a corpus size of 1,000 hours or more, and model-size scaling. Boundary: a study counts under every corpus its text names, including related-work and evaluation-only mentions (upper bound); audio-only pre-training corpora are not counted; versions once.
- Used in: [Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis](../../reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis/), [SVTS: Scalable Video-to-Speech Synthesis](../../reviews/svts-scalable-video-to-speech-synthesis/)

## unlabeled-test-time-adaptation

- Table: [`unlabeled-test-time-adaptation.csv`](unlabeled-test-time-adaptation.csv) (1526 slot-filled, 26 pattern match, usual design in 11, 2 read in full)
- Inclusion rule: Decoders of speech-related or neural signals (any modality: EEG, intracranial, EMG, ultrasound, video) that update model weights or normalization state from unlabeled test data at use time (self-supervised test-time training, entropy minimization such as Tent, pseudo-label self-training, source-free adaptation). Boundary: training-only auxiliary losses are M02; supervised recalibration on labeled target data is excluded; flip or crop test-time augmentation without parameter updates is a pattern match only; citing-only mentions count as full-text hits; versions count once.
- Used in: [NeuroTTT: Bridging Pretrain–Downstream Task Misalignment in EEG Foundation Models via Test-Time Training](../../reviews/neurottt-bridging-pretraining-downstream-task-misalignment-in-eeg-foundation-models-via-test-tim/)

## visual-front-end-external-pretraining

- Table: [`visual-front-end-external-pretraining.csv`](visual-front-end-external-pretraining.csv) (1526 slot-filled, 1178 pattern match, usual design in 174, 7 read in full)
- Inclusion rule: Decoders of the shared population and its LRW subset classified by whether their full text names Kinetics pre-training or ImageNet initialisation of the visual front end; hits read and classified as used or mentioned; the whole wiki searched for the same patterns before 2019-06. Boundary: pre-training on the target corpus itself or on another lip-reading corpus does not count; audio pre-training does not count.
- Used in: [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../../reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/)

## visual-speech-speaker-adaptation

- Table: [`visual-speech-speaker-adaptation.csv`](visual-speech-speaker-adaptation.csv) (1526 slot-filled, 76 pattern match, usual design in 19, 3 read in full)
- Inclusion rule: Lip-reading decoders in the filtered population, classified by how they adapt or normalise a visual recognizer to a speaker: model adaptation (MLLR, MAP), feature or speaker mean normalisation, fine-tuning on target-speaker data, speaker embeddings or adaptors (i-vectors, user-dependent padding, LHUC), adversarial speaker removal. Boundary: a study counts under every design its full text names, related-work mentions included (upper bound); acoustic-only adaptation without a visual stream is excluded; versions count once; dated against 2008-09.
- Used in: [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../../reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/), [Improving Speaker-Independent Lipreading with Domain-Adversarial Training](../../reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training/), [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../../reviews/lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/), [Speaker-adaptive Lip Reading with User-dependent Padding](../../reviews/speaker-adaptive-lip-reading-with-user-dependent-padding/), [The challenge of multispeaker lip-reading](../../reviews/the-challenge-of-multispeaker-lip-reading/)

## word-concatenation-sentence-training-data

- Table: [`word-concatenation-sentence-training-data.csv`](word-concatenation-sentence-training-data.csv) (1526 slot-filled, 54 pattern match, usual design in 17, 3 read in full)
- Inclusion rule: The same 54-study population as M06/wearable-silent-sentence-decoding, classified by how sentence-level training data are obtained or enlarged: synthetic sentences concatenated from recorded word samples, additive noise, time masking or warping; a study counts under every design its full text names (upper bound); a study that names concatenation only to reject it is counted and read.
- Used in: [Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm](../../reviews/silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith/)

## word-lipreading-temporal-augmentation

- Table: [`word-lipreading-temporal-augmentation.csv`](word-lipreading-temporal-augmentation.csv) (1526 slot-filled, 156 pattern match, usual design in 40, 3 read in full)
- Inclusion rule: The same word-level LRW / LRW-1000 population, classified by the training-time data handling their full text names: variable-length temporal cropping, time masking, random frame dropping or temporal jitter, mixup, word-boundary indicators, spatial crop and flip, and multi-stage training. Boundary: pattern counts include related-work mentions (upper bound); versions count once by key; dated as for the M06 topic.
- Used in: [Combining Residual Networks with LSTMs for Lipreading](../../reviews/combining-residual-networks-with-lstms-for-lipreading/), [Learn an Effective Lip Reading Model without Pains](../../reviews/learn-an-effective-lip-reading-model-without-pains/), [Lipreading using Temporal Convolutional Networks](../../reviews/lipreading-using-temporal-convolutional-networks/), [Training Strategies for Improved Lip-reading](../../reviews/training-strategies-for-improved-lip-reading/)
