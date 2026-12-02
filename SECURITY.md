# Security and Data Handling Policy

## Scope

This repository preserves research files and provides a static SQLite explorer. The browser application reads selected database files in a local Web Worker and does not upload database contents to a backend.

## Data handling

- Treat the databases as research artifacts whose provenance, collection period, schema, licensing, and disclosure status require independent review.
- Do not add personal, confidential, or restricted records, credentials, or private exports.
- Before redistribution or analysis, review the original source terms, data dictionary, schema, transformations, and applicable privacy requirements.
- Do not upload database contents or extracts to public issues, pull requests, CI logs, or artifacts.
- The pinned `sql.js` 1.17.0 inline JavaScript/WebAssembly runtime is vendored at `vendor/sql.js/sql-wasm-inline.js` during local setup and CI, then served from this site's own origin. The browser worker imports that local path; it does not request the runtime from jsDelivr or another third-party CDN at runtime. The selected database is processed in the worker's memory and is not uploaded to a backend or sent to the package registry/CDN.
- CSV files are generated in the browser and downloaded to the user's device. Closing the database releases the worker's in-memory copy.
- Preserve original files and history; do not replace or migrate databases without a documented backup and review plan.

## Reporting

Report suspected vulnerabilities or data exposure privately through GitHub's private vulnerability reporting feature when available. Do not publish sensitive records in a report.
