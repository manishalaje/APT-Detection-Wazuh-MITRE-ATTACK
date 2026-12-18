# Live identity and Zenodo record verification

Audit date: 18 December 2026. Evidence source: screenshots supplied by the record owner in the project conversation.

## ORCID screenshot observations

- Signed-in account label: Manish A M.
- ORCID identifier displayed: https://orcid.org/0009-0006-8567-4486.
- Names section displays: Manish A M.
- The eye icon beside the name is green, indicating the name is set to public visibility in the screenshot.
- The email address is shown with a hidden/private visibility icon.
- No Education or Employment record is visible in the supplied screenshot. Do not claim that the profile's public affiliation has been checked.
- The screenshot does not show the full public-record preview or Editorial Manager account association.

## Zenodo screenshot observations

- Browser URL: https://zenodo.org/records/25369085.
- DOI shown in the Details panel: 10.5281/zenodo.25369085.
- Resource type shown: Dataset.
- Files panel shows one uploaded archive: APT_Wazuh_Zenodo_PreDeposit_MIT_CC_BY4.zip.
- Displayed file size: 47.8 kB.
- The in-browser archive preview visibly shows the root folder APT-Wazuh-Research-Companion and, in the portion captured, CITATION.cff, LICENSE-CC-BY-4.0.txt, LICENSE-MIT.txt, LICENSES.md, README.md, README_ZENODO_PREDEPOSIT.md, SHA256SUMS.txt and a dataset folder.
- The screenshot does not expose every file, complete metadata, creator affiliation, exact licence metadata, access conditions or the archive's full checksum.

## Release artifact reconciliation

The latest uploaded JISA working package was inspected on 18 December 2026. It contains data_and_code/JISA_Zenodo_PreDeposit_Package_EvidenceReconciled_DRAFT.zip, whose own README explicitly says it is a JISA-specific submission-support package, not the published v1.0.0 payload and not a Zenodo successor candidate.

The latest working package does not contain the exact APT_Wazuh_Zenodo_PreDeposit_MIT_CC_BY4.zip bytes shown in the Zenodo screenshot. It also does not contain a complete APT_Wazuh_Zenodo_Companion_v1.0.1_DRAFT.zip file previously mentioned in project notes. Therefore:
- Do not claim the original v1.0.0 bytes are preserved in the latest working package.
- Do not upload the JISA-specific ZIP as a Zenodo version update.
- Do not claim that the v1.0.1 successor ZIP is currently built.
- Recover the exact published ZIP, checksum it, then build the successor separately from that source.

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
| Full Zenodo metadata and licence fields | Not shown; unverified |
| Exact published ZIP bytes and SHA-256 | Not recovered into current workspace |
| Complete v1.0.1 successor archive | Built as unpublished draft; SHA-256 verified |

This verification note records visible evidence only. It does not authenticate the screenshot independently or substitute for checking the record owner's Zenodo/ORCID accounts.


## v1.0.1 successor candidate built

The unpublished candidate APT_Wazuh_Zenodo_Companion_v1.0.1_DRAFT.zip was built from the recovered v1.0.0 archive. Its SHA-256 is ec772a3fce57faa7fca7edf3bebe36770904be48accfee79e73e288372085f77. The original CSV measurements, analysis scripts and MIT/CC BY 4.0 licence text files were preserved byte-for-byte. The candidate has passed ZIP integrity and internal SHA-256 manifest validation. It has no DOI; a DOI must not be invented before Zenodo publication.
