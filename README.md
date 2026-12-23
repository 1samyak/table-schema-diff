# Table Schema Diff

See what changed between two CSV headers before switching a downstream reader to a new export. The utility reads the first row of each file, not the body.

```sh
printf 'id,price,qty\n1,100,2\n' > previous.csv
printf 'id,currency,price,qty\n1,USD,100,2\n' > current.csv
python table_schema_diff.py previous.csv current.csv
```

currency is reported as added, and price and qty both moved by one position. shared_order_changed is false because the relative order of the shared fields remained the same. This distinction is useful for separating harmless insertions from reordering in a positional parser.

## Report fields

- added, removed: names only on one side.
- moved: zero-based previous/current positions of shared names that moved.
- shared_order_changed: whether the relative ordering of shared columns changed.
- identical: whether headers match exactly.

Labels retain case and spaces; blank or duplicate column names fail validation. No inference of types, constraints or row-level differences. Valid comparisons emit JSON and exit 0 even if the headers differ; unreadable/invalid inputs exit 2.

Requires Python 3.10+ with no third-party packages.

```sh
python -m unittest -v
```

MIT licensed.
