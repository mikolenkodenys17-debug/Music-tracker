from pathlib import Path
import math

DATA = Path("data.txt")

def load_records():
    records = []

    if not DATA.exists():
        return records

    for line in DATA.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue

        try:
            title, artist, genre, duration = line.split(";")
            duration = float(duration)

            if not math.isfinite(duration) or duration <= 0:
                raise ValueError()

            records.append({
                "title": title,
                "artist": artist,
                "genre": genre,
                "duration": duration
            })
        except ValueError:
            print("Invalid record:", line)

    return records

def save_records(records):
    with DATA.open("w", encoding="utf-8") as f:
        for r in records:
            f.write(
                f"{r['title']};{r['artist']};{r['genre']};{r['duration']}\n"
            )
