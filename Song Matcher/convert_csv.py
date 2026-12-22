import json
import random
import re
from pathlib import Path

songs_path = Path(__file__).with_name("songs.json")
with songs_path.open(encoding="utf-8") as f:
    songs = json.load(f)


def recommend_song(caption, chosen_genre, catalog):
    caption_words = set(re.findall(r"[a-z0-9']+", caption.lower()))

    if chosen_genre.lower() != "any":
        filtered = [
            s for s in catalog if s.get("genre", "").lower() == chosen_genre.lower()
        ]
    else:
        filtered = catalog

    if not filtered:
        return None, []

    scored = []
    for song in filtered:
        moods = [w.lower() for w in song.get("moods", [])]
        mood_matches = [w for w in moods if w in caption_words]

        title_artist_text = f"{song.get('title', '')} {song.get('artist', '')}".lower()
        text_matches = [
            w for w in caption_words if len(w) > 2 and w in title_artist_text
        ]

        # Weight mood matches higher than title/artist matches
        score = len(mood_matches) * 2 + len(text_matches)
        scored.append((score, mood_matches, song))

    max_score = max(item[0] for item in scored)
    top_candidates = [item for item in scored if item[0] == max_score]
    best_score, best_matches, best_song = random.choice(top_candidates)

    return best_song, best_matches


# --- Run the program ---
caption = input("Paste your Instagram caption: ")
genre = input("Pick a genre (Hip-Hop, R&B, Pop, or Any): ")

song, matched_keywords = recommend_song(caption, genre, songs)

if song:
    print(
        f"\nRecommended Song: '{song.get('title')}' "
        f"by {song.get('artist')} ({song.get('genre')})"
    )
    if matched_keywords:
        print(f"Why it fits: matched vibe words {matched_keywords}")
    else:
        print("Why it fits: top pick from your selected genre.")
else:
    print("\nNo songs found for that genre.")