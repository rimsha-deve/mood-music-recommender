# 🎵 Mood-Based Music Recommender

> *"The right song for every emotion."*

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.x-013243?style=flat&logo=numpy&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-success?style=flat)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat)

---

## 📌 Overview

A command-line music recommendation system built with **Python** and **NumPy**.  
Enter your current mood — get an instant song recommendation that automatically  
opens on YouTube. No API keys. No subscriptions. Just music. 🎶

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎭 Mood Detection | Supports 4 moods — energetic, chill, sad, happy |
| 🔀 Smart Shuffle | No song repeats until entire playlist is exhausted |
| 🌐 Auto Launch | Opens YouTube automatically after 5 seconds |
| 📊 Mood Analytics | Tracks and analyzes your mood history |
| 🏆 Mood Report | Displays most frequent mood on exit |
| ⚡ NumPy Powered | Core logic built entirely on NumPy arrays |

---

## 🛠️ Tech Stack

```
Language   →  Python 3.x
Core Lib   →  NumPy
Browser    →  webbrowser (built-in)
Timer      →  time (built-in)
```

---

## 🚀 Getting Started

**Clone the repository**
```bash
git clone https://github.com/rimsha-deve/mood-music-recommender.git
cd mood-music-recommender
```

**Install dependencies**
```bash
pip install numpy
```

**Run the program**
```bash
python music.py
```

---

## 💻 Usage

```bash
Enter your mood? energetic

Time to get energetic! Here's your track 🎵
chitiyan kalayian
# YouTube opens automatically in 5 seconds
```

**Available moods:**
```
energetic | chill | sad | happy | exit
```

---

## 📊 Session Report

On exit, the program generates a full mood report:

```
🎵================================🎵
       Your Mood History
🎵================================🎵
['energetic', 'sad', 'happy', 'chill']
😄 Happy     : 1 times
😢 Sad       : 1 times
⚡ Energetic : 1 times
😎 Chill     : 1 times
🎵================================🎵
🏆 Most frequent mood: energetic!
```

---

## 🧠 NumPy Concepts Applied

```python
np.array()          # Data storage
np.random.choice()  # Random selection
np.random.randint() # Index generation  
np.sum()            # Mood frequency count
```

---

## 📁 Project Structure

```
mood-music-recommender/
│
├── music.py        # Main application
└── README.md       # Documentation
```

---

## 🔮 Roadmap

- [ ] Add GUI with Tkinter
- [ ] Integrate Spotify API
- [ ] Save session history to CSV
- [ ] Visualize mood trends with Matplotlib
- [ ] Add more mood categories

---

## 👩‍💻 Author

**Rimsha Shaukat**  
Aspiring AI/ML Engineer | Python Developer  
📍 Lahore, Pakistan

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin)](https://linkedin.com/in/rimsha-shaukat-ai)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=flat&logo=github)](https://github.com/rimsha-deve)

---

*Built with 💙 from Lahore, Pakistan*  
⭐ *Star this repo if you found it useful!*
