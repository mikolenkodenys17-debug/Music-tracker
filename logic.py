import math
from storage import load_records, save_records

def add_record(title, artist, genre, duration):
    title = title.strip()
    artist = artist.strip()
    genre = genre.strip()
    duration = float(duration)

    if not title or not artist or not genre:
        raise ValueError("Empty fields")

    if any(c in s for s in (title, artist, genre) for c in ";\n\r"):
        raise ValueError("Invalid characters")

    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("Invalid duration")

    record = {
        "title": title,
        "artist": artist,
        "genre": genre,
        "duration": duration
    }

    records = load_records()
    records.append(record)
    save_records(records)
    return record

def find_records(query):
    return [
        r for r in load_records()
        if any(query.lower() in r[k].lower()
               for k in ("title", "artist", "genre"))
    ]

def delete_record(index):
    records = load_records()
    if index < 1 or index > len(records):
        raise ValueError("Invalid index")
    records.pop(index - 1)
    save_records(records)

def report():
    records = load_records()
    return {
        "total_tracks": len(records),
        "total_duration": round(sum(r["duration"] for r in records), 2),
        "artists": len(set(r["artist"] for r in records))
    }
