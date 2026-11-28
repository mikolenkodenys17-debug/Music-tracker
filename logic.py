import math
from storage import load_records, add_track, delete_track

def add_record(title, artist, genre, duration):
    title = title.strip()
    artist = artist.strip()
    genre = genre.strip()
    duration = float(duration)

    if not title or not artist or not genre:
        raise ValueError("Empty fields")

    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("Invalid duration")

    record = {
        "title": title,
        "artist": artist,
        "genre": genre,
        "duration": duration
    }

    record["id"] = add_track(record)
    return record

def find_records(query):
    return [
        r for r in load_records()
        if any(query.lower() in r[k].lower()
               for k in ("title", "artist", "genre"))
    ]

def delete_record(track_id):
    return delete_track(track_id)

def report():
    records = load_records()
    return {
        "total_tracks": len(records),
        "total_duration": round(sum(r["duration"] for r in records), 2),
        "artists": len(set(r["artist"] for r in records))
    }
