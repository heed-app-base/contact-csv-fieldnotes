# Count CSV records when fields contain quoted newlines

By HEED | Data Supply

A CSV file can occupy more physical lines than it has logical records. A notes field can contain a newline inside double quotes and remain part of a single record. A newline count measures document layout. A CSV reader measures the records your import can consume.

## A concrete failure case

A team orders two contact records. The export has a header, one organization with a two-line note, and one organization with a one-line note. The source application displays four physical lines. A billing check that subtracts one header from the line total reports three contacts. A line-based split also breaks the first note into the start of a fabricated row.

The compact fixture included with this note is synthetic. It uses a comma delimiter, quoted text, explicit CRLF row terminators, and a single LF inside a quoted field. Python's CSV reader handles the distinction when the file is opened with newline translation disabled.

## Reproduce the difference

Run [the example file](reproduce.py) from this folder using Python 3. This example uses only the standard library.

```console
$ python3 reproduce.py
physical_lines=4
file_records_including_header=3
data_records=2
embedded_note='Call on Tuesday\nUse main switchboard'
```

The script writes the exact byte fixture into a temporary directory, opens it with `encoding="utf-8"` and `newline=""`, then parses it with `csv.reader(..., strict=True)`. The demonstration excludes the header from its data count. Every parsed data row goes through a field-count check against that header. Standard CSV quoting also permits a double quote inside a quoted field when it is written as two consecutive double quotes.

A production check should validate these separately:

1. The expected header and column order.
2. The number of parsed data records that pass shape checks.
3. The number of accepted records after applying required-field, duplicate, and business rules.

Report all three when import acceptance or billing depends on the number. If the producer's encoding or delimiter differs, use the agreed export settings and verify them on a sample before counting. For a large file, stream the records and keep only counters and bounded error evidence.

Some line-oriented numbers still help diagnose a rejected import. The CSV reader's `line_num` tracks lines consumed, including multiple physical lines in one record. A diagnostic can therefore put the record ordinal and physical line range side by side. That identifies the fault even when a note spans several lines.

## References

- [Python standard-library CSV reader and newline behavior](https://docs.python.org/3/library/csv.html)
- [RFC 4180 CSV grammar and quoted record fields](https://www.rfc-editor.org/rfc/rfc4180)
- [HEED’s synthetic sample formats and contact field definitions](https://getheed.app/#sample)
