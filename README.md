# Sales Insights Dashboard

A local dashboard that turns sales CSV data into revenue, profit and margin metrics with monthly and category breakdowns.

## Run

Requires Python 3.9+. No external packages or API keys are needed.

```bash
python3 app.py
```

Open http://127.0.0.1:8765 and select **Load example**. Paste CSV with columns `date,category,revenue,cost`. Use ISO dates and a single currency.

## Design

```text
CSV → Python validation and decimal arithmetic → aggregates → browser charts
```

Profit is revenue minus cost. Margin is profit divided by revenue and is unavailable when revenue is zero. Negative inputs and refunds are currently unsupported.

## Test

```bash
python3 -m unittest -v
```

The included example is fictional. MIT license. See [LICENSE](LICENSE).
