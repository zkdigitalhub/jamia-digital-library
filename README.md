# جامعہ ڈیجیٹل لائبریری | Jamia Digital Library

A mobile-friendly Urdu (RTL) digital library interface for discovering books, viewing item details, opening source readers, saving favourites, and maintaining a GitHub-hosted JSON catalogue.

**Developed by:** ZK Digital Hub — Hafiz Khalid Mahmood

Repository: https://github.com/zkdigitalhub/jamia-digital-library

## Included

- `index.html` — responsive Urdu library web app.
- `database/books.json` — library-owned catalogue (starts empty).
- `database/categories.json` — subject categories.
- `scripts/update_catalog.py` — fetches public Urdu text-item metadata from Internet Archive; does not download or re-host PDFs.
- `.github/workflows/update-catalog.yml` — manual and weekly metadata refresh.
- `manifest.webmanifest`, `sw.js`, `icon.svg` — installable PWA shell and basic offline caching.

## Publish on GitHub Pages

1. Upload all repository files and folders to the `main` branch.
2. Open **Settings → Pages**.
3. Under Build and deployment, select **Deploy from a branch**, choose `main` and `/ (root)`, then Save.
4. Open the Pages URL shown by GitHub. The first visit needs an internet connection to load the live catalogue APIs and web fonts.

## Catalogue format

The front end reads `database/books.json` from the raw GitHub URL. You may use either a JSON array or an object containing a `books` array. Example:

```json
{
  "schema_version": 1,
  "books": [
    {
      "id": "your-book-id",
      "title": "کتاب کا عنوان",
      "author": "مصنف",
      "category": "قرآن و تفسیر",
      "source": "Publisher / Archive",
      "source_id": "source-identifier",
      "cover": "https://example.org/cover.jpg",
      "pdf_url": "https://example.org/authorized-book.pdf",
      "read_url": "https://example.org/read",
      "cloud_path": "books/example.pdf",
      "license": "Permission / licence details",
      "verified": true
    }
  ]
}
```

Only add direct PDF links when you have permission to distribute the file. For public Cloudflare R2 or Supabase Storage, set `cloudPublicBaseUrl` in the `CONFIG` object in `index.html` and put the relative object path in `cloud_path`.

## Live sources

- Internet Archive Advanced Search API: `https://archive.org/advancedsearch.php`
- Internet Archive item metadata: `https://archive.org/metadata/{identifier}`
- Item reader: `https://archive.org/details/{identifier}`

The scheduled workflow creates discovery metadata records only. A catalogue entry is **not** proof that a PDF is available, public domain, or licensed for redistribution. Check the original item and rights statement before downloading, storing, or sharing a file.

## Notes and limits

- The app's own JSON catalogue is the primary source. Internet Archive provides live discovery results as a fallback.
- Search results depend on public source metadata and can contain incomplete or incorrectly tagged records.
- Favourites and the user's saved list are stored in that browser's local storage; they do not sync across devices.
- PWA shell caching requires HTTPS (GitHub Pages provides HTTPS). Live API searches need an internet connection.
- Cloud storage is optional and is not pre-connected. No secret keys are embedded in the front-end.
