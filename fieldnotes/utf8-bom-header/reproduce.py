import codecs
import csv
from io import StringIO

unmarked = b"email,organization\r\nteam@example.com,Example Studio\r\n"
marked = codecs.BOM_UTF8 + unmarked


def first_header(content: bytes, encoding: str) -> str:
    stream = StringIO(content.decode(encoding), newline="")
    return next(csv.reader(stream, strict=True))[0]


plain = first_header(marked, "utf-8")
accepted_marked = first_header(marked, "utf-8-sig")
accepted_unmarked = first_header(unmarked, "utf-8-sig")
assert plain == "\ufeffemail"
assert accepted_marked == accepted_unmarked == "email"
print(f"marked_plain_utf8_first_header={plain!r}")
print(f"marked_utf8_sig_first_header={accepted_marked!r}")
print(f"unmarked_utf8_sig_first_header={accepted_unmarked!r}")
