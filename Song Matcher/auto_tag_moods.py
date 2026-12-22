import json
from pathlib import Path

songs_path = Path(__file__).with_name("songs.json")
songs = json.loads(songs_path.read_text(encoding="utf-8"))

mood_buckets = [
    ["throwback", "smooth", "nostalgia", "slow", "classic"],
    ["confidence", "boss", "energy", "club", "bold"],
    ["heartbreak", "late", "sad", "moody", "alone"],
    ["summer", "sun", "happy", "roadtrip", "glow"],
    ["city", "night", "drive", "chill", "afterhours"],
]

keyword_rules = {
    ("love", "heart", "miss", "cry", "lonely"): ["romance", "heartbreak", "emotional"],
    ("night", "midnight", "dark", "moon", "sleep"): ["late", "night", "afterhours"],
    ("party", "dance", "club", "jump", "bounce"): ["upbeat", "party", "energy"],
    ("sun", "summer", "beach", "gold", "shine"): ["summer", "bright", "feelgood"],
}

for i, song in enumerate(songs):
    title_artist = f"{song.get('title', '')} {song.get('artist', '')}".lower()
    tags = []

    for keywords, rule_tags in keyword_rules.items():
        if any(word in title_artist for word in keywords):
            tags.extend(rule_tags)

    bucket = mood_buckets[i % len(mood_buckets)]
    for tag in bucket:
        if tag not in tags:
            tags.append(tag)

    song["moods"] = tags[:6]

songs_path.write_text(json.dumps(songs, indent=2), encoding="utf-8")
print(f"Assigned varied moods to {len(songs)} songs.")