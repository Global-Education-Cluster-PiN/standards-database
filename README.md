# EiE Operational Standards Database – public dashboard

Global Education Cluster · refreshed every Monday from the Standards Database Excel on Box.

```
Standards Database (Excel on Box) ──(every Monday)──▶ data.json ──▶ index.html (GitHub Pages) ──▶ iframe on educationcluster.net
```

| File | What it is |
|---|---|
| `index.html` | The dashboard (Find standards · Country profile · Compare countries · INEE coverage · Source documents). |
| `data.json` | The data the page shows. Rebuilt automatically – do not edit by hand. |
| `scripts/build_data.py` | Downloads the Excel from Box and writes `data.json`. |
| `.github/workflows/refresh.yml` | The weekly schedule. |

The Excel file is never stored here. The Box link is kept as an encrypted secret.

## Setup (same steps as the Nexus Mapping Tool)

1. **New repository** › Owner **Global-Education-Cluster-PiN** › name `standards-database` › **Public** › tick *Add README* › **Create repository**.
2. **Add file › Upload files** › drag in `index.html`, `data.json`, `requirements.txt`, `README.md` › **Commit changes**.
3. **Add file › Create new file** › name `scripts/build_data.py` › paste the content of `scripts/build_data.py` › **Commit changes**.
4. **Add file › Create new file** › name `.github/workflows/refresh.yml` › paste the content of `refresh_COPY_FOR_STEP_3.yml` › **Commit changes**.
5. **Settings › Secrets and variables › Actions › New repository secret** › Name `BOX_URL` › Secret:
   `https://educationcluster.box.com/shared/static/v7qre6tf9ruwlvldechkw3smtsxzwyle.xlsx` › **Add secret**.
6. **Settings › Pages** › Source **Deploy from a branch** › Branch **main**, **/ (root)** › **Save**.
7. **Actions › Weekly refresh from Box › Run workflow**. Green tick = working.

Site address: `https://global-education-cluster-pin.github.io/standards-database/`

## Embed on educationcluster.net (Drupal)
```html
<iframe src="https://global-education-cluster-pin.github.io/standards-database/"
        title="EiE Operational Standards Database" loading="lazy"
        style="width:100%;height:1800px;border:0"></iframe>
```
Use the **Full HTML** text format (Source mode) so Drupal keeps the iframe.

## Keeping the Excel compatible
- Keep the sheet names **Standards Database** and **List of Documents** and their header names
  (Country, Date, Type of document, Activity, Dimension, Standard, INEE Domain, INEE Standard, HNRP…;
  Country, Date, Document Name, Type of Document, Input?, Link on Box). Columns may be moved.
- Each standard is linked to its source document by **Country + Type of document**. Keep the type
  written the same way in both sheets.
- Use the same spelling for Activity and Dimension values (they become the filters).

## Printing a country profile
Country profile tab › choose a country › **Print / save as PDF**. Only the profile is printed.
