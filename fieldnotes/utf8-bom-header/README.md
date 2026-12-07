# Validate CSV headers when UTF-8 files include a byte-order mark

By HEED | Data Supply

Two files can display the same first header in a spreadsheet and differ when a program reads it. Some UTF-8 CSV exporters put the bytes EF BB BF at the start. A plain UTF-8 decoder exposes that marker as U+FEFF. The first field looks like `email` on screen, while a strict key comparison sees the marker followed by the field name.

## Reproduce the mismatch

The included [Python 3 program](reproduce.py) reads two in-memory files with the same synthetic header and data. One has a UTF-8 byte-order mark and one lacks it. Decode the marked input with plain UTF-8 and the first header leaks the marker. Decode both inputs with `utf-8-sig` and the matching keys come back consistently.

```console
$ python3 reproduce.py
marked_plain_utf8_first_header='\ufeffemail'
marked_utf8_sig_first_header='email'
unmarked_utf8_sig_first_header='email'
```

A byte-order mark at the start is an encoding issue. Case, order, duplication and missing names are schema issues. Validate both layers explicitly. For a known UTF-8 export, open the stream with `encoding="utf-8-sig"` and `newline=""`. Read the header as a normal CSV record. Check for duplicate column names before constructing dictionaries, where duplicate keys can otherwise overwrite an earlier value. Validate the expected order and exact names at the same boundary.

A format contract can choose whether to accept or reject marked files. When you accept both, log the encoding and whether the marker was present as file-level QA information. Keep original raw bytes for reproducibility. When a supplier uses another encoding, ask for the precise declaration. Blind byte replacement can silently corrupt values inside records that happen to share the same sequence.

The check belongs before per-row validation. A header failure should surface as a file interpretation problem, with a clear expected-versus-observed column list. That keeps distinct from missing email values in an otherwise correctly parsed file.

## References

- [Python's UTF-8-SIG codec behavior](https://docs.python.org/3/library/codecs.html#encodings-and-unicode)
- [Python standard-library CSV parser](https://docs.python.org/3/library/csv.html)
- [HEED’s synthetic sample formats and contact field definitions](https://getheed.app/#sample)
