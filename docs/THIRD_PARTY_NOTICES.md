# Third-party notices and provenance boundaries

Copyright and license notices for project-authored material are in `LICENSE-MIT.txt`, `LICENSE-CC-BY-4.0.txt`, and `LICENSES.md`. Those licenses do not override third-party rights.

## MITRE ATT&CK®

This repository references MITRE ATT&CK® technique identifiers and selected technique names in project-authored rule mappings and aggregate tables. MITRE ATT&CK® and ATT&CK® are registered trademarks of The MITRE Corporation. MITRE's current Terms of Use grants a non-exclusive, royalty-free license for research, development, and commercial use, subject to its attribution and license conditions.

Required MITRE designation for ATT&CK material reproduced here:

> © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

The project does not claim MITRE endorsement. ATT&CK identifiers and tags in the repository are analytical associations and do not establish that a technique was successfully executed.

Terms and branding guidance:
- https://attack.mitre.org/resources/legal-and-branding/terms-of-use/
- https://attack.mitre.org/resources/legal-and-branding/

## Microsoft Sysinternals / Sysmon

The repository contains project-authored Sysmon XML configuration snapshots and documentation, but does not include the Sysmon executable or other Sysinternals binaries. Microsoft Sysinternals utilities are separately licensed; Microsoft's Sysinternals FAQ states that the utilities are not offered for third-party redistribution. Users should obtain Sysmon directly from Microsoft's Sysinternals distribution page and accept Microsoft's terms.

- Sysinternals Software License Terms: https://learn.microsoft.com/en-us/sysinternals/license-terms
- Sysinternals Licensing FAQ: https://learn.microsoft.com/en-us/sysinternals/license-faq
- Sysmon: https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon

The MIT notice in this repository applies only to the author's configuration text, to the extent it is original, and does not license Sysmon itself or Microsoft's documentation.

## Wazuh

The repository contains project-authored local Wazuh rule XML and references to Wazuh built-in rule identifiers. It does not include the Wazuh manager, agent, indexer, dashboard, or their source code. Wazuh components have their own component-specific licenses; users must consult the Wazuh distribution and notices for the exact component they install or redistribute.

- Wazuh licensing overview: https://documentation.wazuh.com/current/getting-started/

The MIT license applies only to locally authored rule/configuration files, not to Wazuh software or upstream rule content.

## Suricata

The repository contains project-authored summaries of selected alert observations, not the Suricata engine, upstream source code, or upstream documentation. Suricata source code is GPL-2.0; Suricata documentation is separately licensed CC BY-NC 4.0. Any future inclusion of Suricata source, documentation excerpts, signatures, or rules must be reviewed under the relevant upstream terms rather than assumed to be covered by this repository's dual license.

- Suricata licensing documentation: https://docs.suricata.io/en/suricata-7.0.14/licenses/

## Python and plotting libraries

The Python scripts import standard-library modules and use Matplotlib for figure generation. Matplotlib is an installation-time dependency and is not vendored in this repository. Third-party dependencies remain under their own licenses.

## File-level provenance rule

On 19 December 2026, the repository owner confirmed that the project-original XML configurations, local rules, scripts, tables, figures, documentation and experiment materials were created by the owner with AI assistance. This is an owner attestation, not independent verification. Any remembered/copied examples, vendor-provided material, external signatures, datasets, logos, icons and documentation excerpts must still be checked individually, retain their own notices, and must not be blanket-relicensed under MIT or CC BY 4.0.
