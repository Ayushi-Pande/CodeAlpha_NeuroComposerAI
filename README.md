# 🎵 NeuroComposer AI

<div align="center">

### AI-Powered Music Generation Platform

Generate original MIDI compositions using intelligent note-sequence learning, emotion-based music generation, and an interactive web dashboard.

![Python](https://img.shields.io/badge/Python-3.14.2-blue?style=for-the-badge)
![Flask](https://img.shields.io/badge/Flask-Web%20Application-black?style=for-the-badge)
![Music21](https://img.shields.io/badge/Music21-MIDI%20Processing-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Project-Completed-success?style=for-the-badge)

</div>

---

# 📖 Overview

NeuroComposer AI is an Artificial Intelligence-powered music generation system designed to create original musical compositions from MIDI datasets. The platform analyzes musical note patterns, extracts note sequences, and generates new compositions based on emotion-driven generation strategies.

The project demonstrates the integration of Artificial Intelligence concepts, music information processing, sequence modeling, backend development, and modern web technologies within a complete end-to-end application.

---

# ✨ Key Features

## 🎼 MIDI Dataset Processing

- Automatic MIDI file discovery
- Note extraction and parsing
- Chord recognition
- Dataset preprocessing
- Musical vocabulary creation

## 🤖 AI Music Generation

- Intelligent sequence generation
- Pattern-based composition creation
- Dynamic note transitions
- MIDI file generation
- Real-time music creation

## 🎭 Emotion-Based Composition

Generate music based on different emotional themes:

- 😊 Happy
- 😔 Sad
- 😌 Calm
- ⚡ Energetic

Each emotion produces different musical structures and generation behavior.

## 🌐 Interactive Dashboard

- Modern user interface
- Dataset statistics visualization
- Music generation controls
- Download generated compositions
- Responsive design

---

# 🏗️ System Architecture

```text
MIDI Dataset
      │
      ▼
Data Preprocessing
      │
      ▼
Note Extraction
      │
      ▼
Vocabulary Building
      │
      ▼
Sequence Modeling
      │
      ▼
Music Generation Engine
      │
      ▼
MIDI Composition Export
      │
      ▼
Flask Web Dashboard
```

---

# 🛠️ Technology Stack

## Backend

- Python 3.14.2
- Flask

## Music Processing

- music21
- pretty_midi
- mido

## Data Processing

- NumPy
- Pandas

## Frontend

- HTML5
- CSS3
- JavaScript

## Development Tools

- Git
- GitHub
- VS Code

---

# 📂 Project Structure

```text
CodeAlpha_NeuroComposerAI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── dataset/
│   ├── classical/
│   ├── jazz/
│   └── piano/
│
├── generated_music/
│
├── model/
│   ├── __init__.py
│   ├── preprocess.py
│   ├── train.py
│   ├── generate.py
│   └── emotion_mapper.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
│
├── templates/
│   └── index.html
│
└── notes.pkl
```

---

# 🚀 Installation & Setup

## 1. Clone the Repository

```bash
git clone <repository-url>
cd CodeAlpha_NeuroComposerAI
```

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## 3. Prepare Dataset

Place MIDI files inside:

```text
dataset/
├── classical/
├── jazz/
└── piano/
```

Supported formats:

```text
.mid
.midi
```

---

# ⚙️ Data Preprocessing

Extract notes and chords from the dataset:

```bash
python model/preprocess.py
```

Generated Output:

```text
notes.pkl
```

---

# 🧠 Training Data Preparation

Create training sequences:

```bash
python model/train.py
```

Generated Files:

```text
model/X.npy
model/y.npy
model/note_to_int.json
model/int_to_note.json
```

---

# 🎵 Generate Music

Run the music generation engine:

```bash
python model/generate.py
```

Generated Output:

```text
generated_music/generated_song.mid
```

---

# 🌐 Launch the Web Dashboard

Start the Flask application:

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

---

# 📡 API Documentation

## Get Application Status

```http
GET /api/status
```

### Response

```json
{
  "project": "NeuroComposer AI",
  "status": "running",
  "version": "1.0"
}
```

---

## Get Dataset Statistics

```http
GET /api/stats
```

---

## Generate Music

```http
POST /api/generate
```

### Request Body

```json
{
  "emotion": "happy"
}
```

### Response

```json
{
  "success": true,
  "emotion": "happy",
  "generated_notes": 401,
  "file": "generated_song.mid"
}
```

---

## Download Generated Composition

```http
GET /api/download
```



# 🎯 Project Workflow

### Step 1

Collect MIDI music files from different musical categories.

### Step 2

Preprocess MIDI data and extract notes and chords.

### Step 3

Create note vocabularies and training sequences.

### Step 4

Generate new note patterns using the music generation engine.

### Step 5

Convert generated patterns into MIDI compositions.

### Step 6

Download and use generated music files.

---

# 📈 Future Enhancements

- Deep Learning-based LSTM Model
- Transformer-Based Music Generation
- WAV and MP3 Export Support
- Multi-Instrument Composition
- Genre Classification
- Cloud Deployment
- Real-Time Music Streaming
- User Authentication System
- AI Music Recommendation Engine

---

# 🎓 Learning Outcomes

This project demonstrates practical experience in:

- Artificial Intelligence Fundamentals
- Music Information Retrieval
- Sequence Modeling
- Data Preprocessing
- Backend API Development
- Flask Web Development
- Frontend Integration
- Software Engineering Practices
- Git & GitHub Workflow

---

# 🏆 Internship Project

### Program

CodeAlpha Artificial Intelligence Internship

### Task

**Music Generation with AI**

### Objectives Achieved

- MIDI Dataset Collection
- Data Preprocessing
- Musical Note Extraction
- Sequence Modeling
- Music Generation
- MIDI Export
- Interactive Dashboard Development

---

# 👨‍💻 Developer

**Name:** Ayushi Pandey

**GitHub:** https://github.com/Ayushi-Pande

**LinkedIn:** www.linkedin.com/in/ayushi-pandey-ai

**Email:** ayushipande222161@gmail.com

---

# 📄 License

This project is developed for educational, research, and internship purposes.

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a Star on GitHub.

</div>
