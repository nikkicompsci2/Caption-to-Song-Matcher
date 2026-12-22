# Caption-to-Song Matcher
[Try the Caption Song Matcher] (https://nikkicompsci2.github.io/Caption-to-Song-Matcher/)

A lightweight Python command-line tool that matches Instagram captions and optional genre preferences to tracks from a curated JSON music catalog.

Built to explore how simple scripting and structured metadata can support social content, playlist curation, and artist marketing workflows—pairing everyday audience captions with the right track mood.

---

## Why I Built This

Choosing the right sound for a social post is a real creative bottleneck for artists, marketers, and content teams. This project turns a raw playlist export into a structured, mood-tagged catalog and uses weighted keyword scoring to recommend tracks based on the vibe of a caption.

I built it as a portfolio project while applying to music industry/music platform internships to connect my Computer Science coursework with my interest in music, creative content, and digital strategy.

---


## How It Works

1. **Loads the catalog:** Reads 30 tracks from `songs.json` spanning **Hip-Hop**, **R&B**, and **Pop**.
2. **Normalizes & scores input:** Cleans the user's caption, filters by genre (or searches `Any`), and scores each track:
   * `+2 points` for each matching **mood tag**
   * `+1 point` for matching words in the **title or artist**
3. **Breaks ties gracefully:** Selects randomly among top-scoring candidates so repeated runs don't stay stuck on the first song in the list.

---

## Project Files

| File | Purpose |
| :--- | :--- |
| `song_matcher.py` | Main CLI script that takes a caption and genre, scores the catalog, and outputs a track recommendation. |
| `songs.json` | Structured music dataset (30 tracks with `title`, `artist`, `genre`, and `moods`). |
| `auto_tag_moods.py` | Utility script that assigns varied mood buckets and keyword-based tags to `songs.json`. |
| `convert_csv.py` | Helper script to convert a Spotify playlist CSV export into `songs.json`. |
| `.gitignore` | Keeps macOS and VS Code clutter (`.DS_Store`, `__pycache__/`, `.vscode/`) out of the repo. |

---

## How to Run

No third-party packages are required—only Python 3.

```bash
python3 song_matcher.py
