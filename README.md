# Table Schema Diff

Compare the column names of two CSV files. A useful preflight for data pipelines before changing a producer or downstream schema.

```
python table_schema_diff.py previous.csv current.csv
python -m unittest -v
```

The report includes added/removed columns, absolute position changes of shared columns, and whether shared columns have been reordered. An insertion can move positions without reordering the shared columns. Case and spaces in names are preserved; blank or duplicate labels are rejected. Does not attempt to infer types or compare data rows.

Python 3.10+, standard library only. MIT licensed. Issues and contributions welcome.
