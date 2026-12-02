import csv
from pathlib import Path
from tempfile import TemporaryDirectory

content = (
    b'organization,notes\r\n'
    b'Example Engineering,"Call on Tuesday\nUse main switchboard"\r\n'
    b'Example Studio,No notes\r\n'
)

with TemporaryDirectory() as directory:
    fixture = Path(directory) / "contacts.csv"
    fixture.write_bytes(content)
    with fixture.open(encoding="utf-8", newline="") as stream:
        records = list(csv.reader(stream, strict=True))

header, *data = records
assert len(records) == 3
assert all(len(record) == len(header) for record in data)
assert data[0][1] == "Call on Tuesday\nUse main switchboard"

print(f"physical_lines={len(content.splitlines())}")
print(f"file_records_including_header={len(records)}")
print(f"data_records={len(data)}")
print(f"embedded_note={data[0][1]!r}")
