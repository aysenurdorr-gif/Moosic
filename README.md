# 🎧 Moosic: Hybrid Unsupervised Learning for Smart Playlist Curation

## 📌 Project Overview
Moosic is an advanced music recommendation prototype that moves beyond simple genre tagging. By analyzing a dataset of **5,000 songs**, we developed a **Hybrid Curation Engine** that uses unsupervised machine learning to group music based on its structural and emotional "Musical DNA."

This was a collaborative project built by a **team of 4**. While data cleaning and pipeline architecture were executed together, my individual focus and core contributions were leading the **Audio Feature Selection Matrix** and designing the core architecture of the **Hybrid Curation Engine** that scales the library into exactly 22 optimized playlists.

---

## 🙋 My Contribution
I personally owned and executed two of the most critical phases of this data science pipeline:
1.  **Feature Analysis & Engineering ("Which Audio Features Did We Use"):** I analyzed and mapped out Spotify's technical audio features to isolate the parameters that best represent human emotional perception and rhythmic continuity.
2.  **Engine Architecture ("The Hybrid Curation Engine: 22 Playlists"):** I designed the dual-algorithm strategy that combines **HDBSCAN** (The Bouncer) and **K-Means** (The Cake Cutter). I engineered the post-clustering logic that successfully segmented 5,000 diverse tracks into **22 distinct, highly cohesive playlists** without creating data orphans.

---

## 🎛️ Which Audio Features Did We Use? *(My Focus Areas)*
To map out the unique identity of 5,000 songs, I selected and calibrated 9 core Spotify audio features. This enabled our unsupervised models to "hear" and group tracks based on technical and emotional properties rather than static metadata:

| Feature | Description & Analytical Value |
| :--- | :--- |
| **💃 Danceability** | Evaluates rhythm strength, beat stability, and tempo regularity; ideal for isolating danceable grooves. |
| **⚡ Energy** | A perceptual measure of intensity and activity; differentiates fast/heavy tracks from calm ones. |
| **🔊 Loudness** | The overall volume range in decibels (dB), used to scale and normalize sound dynamics. |
| **🗣️ Speechiness** | Detects the presence of spoken words, helping separate podcasts/rap from melodic instruments. |
| **🎸 Acousticness** | A confidence score tracking whether the instruments used are organic or synthetic. |
| **🎹 Instrumentalness** | Predicts the absence of vocals, critical for curating ambient or post-rock focus playlists. |
| **🏟️ Liveness** | Identifies the presence of an audience, allowing the model to isolate live concert recordings. |
| **🙂 Valence** | Captures musical positiveness; high valence yields happy/cheerful vibes, low valence tracks sound melancholic. |
| **⏱️ Tempo** | The estimated pace of the track in Beats Per Minute (BPM), governing the rhythmic flow between songs. |

---

## 🧠 The Hybrid Curation Engine: 22 Playlists *(My Core Engine)*
The defining breakthrough of our system is the **Hybrid Curation Engine**, which I structured to solve a major flaw in traditional clustering: forcing unique, outlier songs into rigid groups where they don't belong. 

By combining density-based clustering with centroid-based clustering, the engine achieves **Niche Precision** while guaranteeing **100% Library Coverage** across exactly **22 automated playlists**:

### Step 1: The Bouncer (HDBSCAN) — 15 Premium Niche Playlists
* **The Logic:** Acting as a "Bouncer" at a premier club, HDBSCAN scans the dataset to detect only high-density "families" of music, while intentionally rejecting "noise" (songs that are too unique to fit standard profiles).
* **The Result:** Curated **15 ultra-pure niche playlists** where the transitions are flawless, such as *Deep House* (heavy synthetic pulse and high danceability) and *Acoustic Soul* (high acousticness and warm emotional resonance).

### Step 2: The Cake Cutter (K-Means) — 7 Balanced Daily Mixes
* **The Logic:** Songs rejected as "noise" by the Bouncer are passed down to K-Means. K-Means acts as a "Cake Cutter," evenly slicing the remaining diverse catalog based on mathematical distances.
* **The Result:** Generates **7 flexible daily mixes**. This step is vital because it ensures **Full Library Coverage**—every single song gets automated into a playlist, without diluting the high purity of the 15 niches created in Step 1.

---

## 📊 Performance, Effectiveness & Limitations
* **Pure Musical Moods:** By using "Valence" and "Energy" as major levers, the engine successfully mimics human curation by matching the actual vibe that listeners recognize.
* **Technical vs. Emotional:** While technical similarity is high, the model currently lacks understanding of lyrical context or cultural background.
* **Future Roadmap:** To make **Moosic** smarter, we aim to integrate direct user feedback loops (likes, skips, saves) and Natural Language Processing (NLP) to analyze lyrics.

---

## 🛠️ Tools & Technologies Used
* **Language:** Python
* **Data Manipulation:** Pandas, NumPy
* **Machine Learning Modeling:** HDBSCAN, Scikit-Learn (K-Means, StandardScaler)
* **Visualization:** Matplotlib, Seaborn
* **Version Control:** Git & GitHub

---

## 👥 The Project Team
Developed collaboratively by a 4-person data science team with a shared focus on scaling unsupervised machine learning architectures.
