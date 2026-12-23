"""Compare CSV headers without reading the data rows."""
import argparse
import csv
import json


def read_header(path):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        return check_header(next(csv.reader(stream), []))


def check_header(fields):
    if not fields or any(not field.strip() for field in fields):
        raise ValueError("header must contain nonblank column names")
    if len(fields) != len(set(fields)):
        raise ValueError("duplicate column names")
    return fields


def compare(old, new):
    check_header(old)
    check_header(new)
    a = {name: i for i, name in enumerate(old)}
    b = {name: i for i, name in enumerate(new)}
    return {
        "added": [name for name in new if name not in a],
        "removed": [name for name in old if name not in b],
        "moved": {name: {"from": a[name], "to": b[name]} for name in old if name in b and a[name] != b[name]},
        "shared_order_changed": [n for n in old if n in b] != [n for n in new if n in a],
        "identical": old == new,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("previous")
    p.add_argument("current")
    args = p.parse_args()
    try:
        print(json.dumps(compare(read_header(args.previous), read_header(args.current)), indent=2))
    except (OSError, ValueError, csv.Error) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
