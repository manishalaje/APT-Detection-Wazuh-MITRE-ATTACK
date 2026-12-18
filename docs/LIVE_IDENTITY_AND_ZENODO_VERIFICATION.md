# Live identity and Zenodo record verification

Audit date: 18 December 2026. Evidence source: screenshots supplied by the record owner, plus checksums of the recovered source archive and separately built candidate.

## ORCID screenshot observations

- Signed-in account label: Manish A M.
- ORCID identifier displayed: https://orcid.org/0009-0006-8567-4486.
- Names section displays: Manish A M.
- The eye icon beside the name is green, indicating the name is set to public visibility in the screenshot.
- The email address is shown with a hidden/private visibility icon.
- No Education or Employment record is visible in the supplied screenshot. Do not claim that the public affiliation has been checked.
- The screenshot does not show the full public-record preview or Editorial Manager account association.

## Zenodo screenshot observations

- Browser URL: https://zenodo.org/records/25369085.
- DOI shown in the Details panel: 10.5281/zenodo.25369085.
- Resource type shown: Dataset.
- Files panel shows one uploaded archive: APT_Wazuh_Zenodo_PreDeposit_MIT_CC_BY4.zip.
- Displayed file size: 47.8 kB.
- The in-browser archive preview visibly shows the root folder APT-Wazuh-Research-Companion and, in the portion captured, CITATION.cff, LICENSE-CC-BY-4.0.txt, LICENSE-MIT.txt, LICENSES.md, README.md, README_ZENODO_PREDEPOSIT.md, SHA256SUMS.txt and a dataset folder.
- The screenshot does not expose every file, complete metadata, creator affiliation, exact licence metadata or access conditions.

## Recovered v1.0.0 source archive

The author subsequently supplied the exact archive downloaded from the record. Its size is 47,794 bytes. Its MD5 fc26ab31668b18b6c706b5e6fad7a285 matches the MD5 displayed in the screenshot. Its SHA-256 is 8e072e062750b993597854342c4935988d9a89ea1915da6ad5b08397609cd41b. All 35 entries in its internal SHA-256 manifest passed before edits.

## v1.0.1 successor candidate

A separate candidate named APT_Wazuh_Zenodo_Companion_v1.0.1_DRAFT.zip has been built from the recovered source archive. Its SHA-256 is ec772a3fce57faa7fca7edf3bebe36770904be48accfee79e73e288372085f77. Its 37-entry internal manifest passed, as did ZIP integrity, clean extraction, Markdown relative-link, XML parsing, Python syntax, CSV shape and privacy text checks. The candidate is unpublished and has no DOI.

The candidate preserves CSV measurement values, analysis scripts, Sysmon/Wazuh XML and the MIT/CC BY 4.0 licence text files byte-for-byte. It documents the registry CSV's seven baseline-labelled and five tuned-labelled literal expected/stored-rule mismatches and the unresolved P01/P02 narrative conflict. It does not claim independently verified rule attribution or causal tuning.

## Verification status

| Item | Status |
|---|---|
| ORCID identifier format/checksum | Passed |
| ORCID account label and displayed name match author | Screenshot verified |
| ORCID public name visibility | Screenshot verified |
| ORCID public affiliation/education | Not shown; unverified |
| ORCID–Editorial Manager association | Unverified |
| Zenodo record page and DOI | Screenshot verified |
| Zenodo resource type and visible archive name/size | Screenshot verified |
| Source archive MD5 against screenshot | Matched |
| Source archive internal SHA-256 manifest | 35/35 passed |
| v1.0.1 candidate internal SHA-256 manifest | 37/37 passed |
| Candidate ZIP integrity and clean extraction | Passed |
| Candidate publication/DOI | Not published; no DOI |

This note records visible screenshot evidence and local file checks. It does not substitute for checking the complete record metadata and file list in the record owner's Zenodo account.

## New-version handling

Zenodo's current guidance says files are not automatically copied into a new-version draft; an explicit Import files action is available. Because the v1.0.1 candidate is a complete replacement ZIP for the one-file v1.0.0 archive, upload the candidate as the only file in the new-version draft. Do not import or re-add the old ZIP alongside it. Confirm the file list, metadata, creator/ORCID, affiliation, access and licence fields before publication.

Official guidance:
- https://help.zenodo.org/docs/deposit/manage-versions/
- https://help.zenodo.org/docs/about/whats-changed/
