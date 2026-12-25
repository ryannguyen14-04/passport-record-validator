# Passport record validator

Parse fictional records and flag missing fields, duplicate keys and inconsistent dates.

**Python 3.10+ · Standard library** · Project milestone October 2025

## Run locally

From the repository directory, run

~~~sh
python passport.py
python -m unittest -v
~~~

## What to check

One record passes, one has a short ID and one expires before issue. The validation rules are fictional. Use synthetic inputs only.

## Data flow

```mermaid
flowchart LR
  A["Synthetic text"] --> B["Field and date checks"] --> C["Per-record errors"]
```

## Validation

The fixture has one passing and two failing records.

## Design decision

Repeated fields can obscure errors. The parser reports duplicates instead of quietly accepting the last value.

## Next step

Add a test for every malformed field and duplicate combination.

---

Standalone reconstruction using sample inputs. [Engineering portfolio](https://ryannguyen14-04.github.io/)
