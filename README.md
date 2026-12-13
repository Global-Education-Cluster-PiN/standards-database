# EiE Operational Standards Database – public dashboard

Global Education Cluster · minimum operational standards agreed by education clusters,
mapped to the INEE Minimum Standards and the HNRP menu of activities.

**Open the dashboard:** https://global-education-cluster-pin.github.io/standards-database/

## What you can do
- **Find standards** – search by keyword, or filter by country, activity, dimension,
  INEE standard or HNRP indicator. Open *Details* to see the source document and how
  other countries set the same standard.
- **Country profile** – everything for one country, with **Print / save as PDF**.
- **Compare countries** – which countries have standards for which activity.
- **INEE coverage** – which INEE Minimum Standards have examples, and where the gaps are.
- **Source documents** – the documents the standards come from.

## How it is updated
The data is refreshed automatically every week from the Global Education Cluster's
master database. The source file itself is not stored in this repository.

| File | What it is |
|---|---|
| `index.html` | The dashboard page. |
| `data.json` | The data the page shows. Rebuilt automatically – do not edit by hand. |
| `scripts/build_data.py` | Builds `data.json` from the master database. |
| `.github/workflows/refresh.yml` | The weekly refresh. |

## Embed on a website
```html
<iframe src="https://global-education-cluster-pin.github.io/standards-database/"
        title="EiE Operational
