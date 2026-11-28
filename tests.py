import tempfile
from pathlib import Path
from math import isclose

import storage
from logic import add_record, find_records, report

with tempfile.TemporaryDirectory() as folder:
    storage.DB = Path(folder) / "test.db"
    storage.init_db()

    track = add_record("FEIN", "Travis Scott", "Rap", 3.2)
    assert track.title == "FEIN"

    track = add_record("Starboy", "The Weeknd", "Pop", 3.5)
    assert track.artist == "The Weeknd"

    assert len(find_records("Travis")) == 1
    assert len(find_records("Unknown")) == 0

    assert report()["total_tracks"] == 2
    assert isclose(report()["total_duration"], 6.7)
    assert report()["artists"] == 2

    try:
        add_record("Test", "Artist", "Rap", -1)
    except ValueError:
        pass
    else:
        raise AssertionError("Validation failed")

print("All tests passed!")
