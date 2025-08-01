# Chinese Named Entity Recognition (NER) Project

A Chinese Named Entity Recognition system with sentiment analysis capabilities, built with PyTorch and Flask. This project implements state-of-the-art NER models with optional CRF layers and provides both command-line training and web-based inference interfaces.

## Features

- **Multiple Model Architectures**: Support for CNN and BiLSTM base models
- **CRF Integration**: Optional Conditional Random Field layer for improved sequence labeling
- **Pre-trained Word Embeddings**: Integration with pre-trained word vectors
- **Sentiment Analysis**: Entity-level sentiment classification (Support/Neutral/Oppose)
- **Web Interface**: Flask-based web application for interactive NER prediction
- **BMES Tagging Scheme**: Uses Begin-Middle-End-Single annotation format
- **Comprehensive Evaluation**: Detailed metrics and confusion matrix reporting

## Installation

1. **Environment Setup**
   ```bash
   conda activate kuiper
   ```

2. **Install Dependencies**
   ```bash
   pip install torch flask numpy tqdm
   ```

## Usage

### Training Models

The main training script supports various model configurations:

```bash
# Basic CNN model
python main.py --model cnn

# CNN with CRF
python main.py --model cnn --crf

# BiLSTM with pre-trained word vectors
python main.py --model bilstm --use_w2v

# BiLSTM with CRF and word vectors
python main.py --model bilstm --crf --use_w2v
```

### Web Interface

Start the web application for interactive NER prediction:

```bash
python app2.py
```

The web interface will be available at `http://localhost:8080`

## Model Architecture

### Base Models
- **CNN**: Multi-layer convolutional neural network
- **BiLSTM**: Bidirectional Long Short-Term Memory network

### CRF Layer
Optional Conditional Random Field layer for improved sequence labeling by considering label dependencies.

### Word Embeddings
- Random initialization
- Pre-trained word vectors (Word2Vec format)

## Data Format

The project uses BMES (Begin-Middle-End-Single) tagging scheme:

- **B-XXX**: Beginning of entity type XXX
- **M-XXX**: Middle of entity type XXX  
- **E-XXX**: End of entity type XXX
- **S-XXX**: Single token entity type XXX
- **O**: Outside any entity

### Entity Types
The system recognizes various entity types including:
- **ORGN**: Organization names
- **ORGP**: Political organizations
- **ORGM**: Other organizations
- And more entity types with sentiment annotations

## Configuration

Training parameters can be modified in `models/config.py`:

```python
class TrainingConfig:
    batch_size = 64
    lr = 0.01
    epoches = 50
    emb_size = 100
```

## Evaluation Metrics

The system provides comprehensive evaluation including:
- Precision, Recall, and F1-score
- Confusion matrix
- Per-entity type performance

## Sentiment Analysis

The system not only identifies named entities but also classifies their sentiment:
- **Support (P)**: Positive sentiment
- **Neutral (M)**: Neutral sentiment  
- **Oppose (N)**: Negative sentiment

## License

This project is for educational and research purposes. 