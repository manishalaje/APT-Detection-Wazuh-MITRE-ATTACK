# Licensing, copyright, and reuse

Copyright (c) 2026 Manish A. M. for project-authored material, except where
a file or section identifies a different rights holder or license.

This repository uses two licenses. The applicable license depends on the
material's role; the repository as a whole is not covered by one blanket
license.

## MIT License — project-authored code and configuration

The MIT License in `LICENSE-MIT.txt` applies to project-authored software and
configuration, including:

- Python analysis and helper scripts in `scripts/` and project-authored
  utilities in `tools/`.
- Project-authored Sysmon configuration snapshots in `sysmon/`.
- Project-authored Wazuh custom rules and configuration snippets in
  `wazuh-rules/`.

Only files written by the repository author are covered. Third-party code,
copied examples, dependencies, and vendor-provided material are excluded
unless their own license expressly permits relicensing under MIT.

## CC BY 4.0 — project-authored research materials

The Creative Commons Attribution 4.0 International notice in
`LICENSE-CC-BY-4.0.txt` applies to project-authored research materials,
including:

- Sanitized datasets, validation tables, and templates in `dataset/`.
- Research documentation, data dictionaries, and explanatory Markdown in
  `docs/`.
- Project-authored figures and descriptive results in `figures/` and
  `results/`.
- The top-level `README.md`, `CITATION.cff`, and project-authored release
  and provenance notes.

## Third-party material and limits

See [docs/THIRD_PARTY_NOTICES.md](docs/THIRD_PARTY_NOTICES.md) for current notices and official upstream license links for MITRE ATT&CK, Microsoft Sysinternals/Sysmon, Wazuh, and Suricata.


These licenses apply only to material the author has the right to license.
They do not relicense Wazuh, Sysmon, MITRE ATT&CK, Microsoft documentation,
Suricata, Python, external datasets, trademarks, standards, or other
third-party material. Such material remains subject to its own terms.
No endorsement by those projects or organizations is implied.

Do not publish raw telemetry, credentials, host-specific records, private
keys, personal data, or other material merely because a license file is
present. Review repository contents and Git history before enabling public
access. Files containing third-party or mixed-ownership content must retain
their own notices and are not covered by these project licenses unless
explicitly stated.
