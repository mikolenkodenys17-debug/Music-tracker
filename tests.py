import tempfile
from pathlib import Path
import storage
from logic import add_record, find_records, delete_record, report

with tempfile.TemporaryDirectory() as folder:
    storage.DATA = Path(folder) / "test.txt"

    assert storage.load_records() == []

    a = add_record("FEIN", "Travis Scott", "Rap", 3.2)
    b = add_record("Starboy", "The Weeknd", "Pop", 3.5)

    assert a["title"] == "FEIN"
    assert b["artist"] == "The Weeknd"

    assert len(find_records("Travis")) == 1
    assert len(find_records("Unknown")) == 0

    assert report()["total_tracks"] == 2
    assert report()["total_duration"] == 6.7
    assert report()["artists"] == 2

    try:
        add_record("Test", "Artist", "Rap", -1)
    except ValueError:
        pass
    else:
        raise AssertionError("Validation failed")

    with storage.DATA.open("a", encoding="utf-8") as f:
        f.write("broken record\n")

    assert len(storage.load_records()) == 2

    delete_record(1)
    assert report()["total_tracks"] == 1

    delete_record(1)
    assert report()["total_tracks"] == 0

print("All tests passed!")
