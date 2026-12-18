# Zenodo deposit and version history — screenshot-verified audit (18 December 2026)

## Published version 1.0.0

- Record: https://zenodo.org/records/25369085
- DOI: https://doi.org/10.5281/zenodo.25369085
- Resource type shown on the record: Dataset.
- File shown in the record's Files panel: APT_Wazuh_Zenodo_PreDeposit_MIT_CC_BY4.zip.
- Displayed file size: 47.8 kB.
- The in-browser archive preview shows a root folder named APT-Wazuh-Research-Companion and, in the visible portion, CITATION.cff, LICENSE-CC-BY-4.0.txt, LICENSE-MIT.txt, LICENSES.md, README.md, README_ZENODO_PREDEPOSIT.md, and SHA256SUMS.txt, followed by a dataset folder.

The record URL, DOI, resource type, filename and displayed size were confirmed from the author's 18 December 2026 screenshots. The preview screenshot also confirms that the historical archive still contains the filename README_ZENODO_PREDEPOSIT.md. The screenshots do not expose all record metadata or the complete archive tree; do not infer unshown fields from them.

## Post-publication documentation issue

The published filename retains the phrase PreDeposit, and the visible archive tree contains README_ZENODO_PREDEPOSIT.md. Earlier repository audits also recorded stale pre-deposit/no-DOI wording in the published archive's README/Citation/license documentation. These are issues in the historical v1.0.0 snapshot; they must not be represented as already fixed in that immutable version.

Do not replace, delete or silently relabel the published v1.0.0 record. Preserve it as the historical release and make corrections only in a separately reviewed successor version.

## Important working-file correction

The currently inspected JISA submission package contains data_and_code/JISA_Zenodo_PreDeposit_Package_EvidenceReconciled_DRAFT.zip. Its internal README explicitly identifies it as a JISA-specific submission-support archive, not the published v1.0.0 payload and not a Zenodo successor candidate. Do not upload this JISA working archive as a Zenodo version update.

The previously used documentation statement that an exact byte-for-byte copy of the v1.0.0 ZIP is present at data_and_code/Zenodo_Archive_v1.0.0_DOI_10.5281_zenodo.25369085.zip is not supported by the contents of the latest working package inspected on 18 December 2026: that path/file is absent. The exact original archive has not yet been recovered into the current work area, and its checksum has not been independently compared.

A separate APT_Wazuh_Zenodo_Companion_v1.0.1_DRAFT.zip candidate has now been built from the recovered source archive. Its SHA-256 is ec772a3fce57faa7fca7edf3bebe36770904be48accfee79e73e288372085f77. It is unpublished and has no DOI. The candidate preserves the registry CSV and licence texts unchanged, adds explicit documentation of the unresolved P01/P02 expected-rule conflict, and has passed ZIP integrity and internal SHA-256 manifest checks. The record owner must review its exact contents and metadata before any upload.

## Required inputs before constructing a successor

1. Download the exact APT_Wazuh_Zenodo_PreDeposit_MIT_CC_BY4.zip file from the published record and place it in the release-work area. Do not use the JISA-specific working ZIP as a substitute.
2. Compute and record the downloaded archive's SHA-256 and compare it with any checksum or evidence retained from the original publication. A mismatch must be investigated before editing.
3. Inspect the complete original archive tree, every README/CITATION/license statement, path references, source files and included data. Validate that no credentials, private IPs, hostnames, agent IDs, personal file paths, raw logs or other sensitive material are exposed.
4. Preserve the original v1.0.0 bytes unchanged. Prepare a separate successor directory from an extracted copy; update only verified stale documentation, release metadata, citation/version notes and registry evidence notes. Preserve the existing licence scope and obtain author approval before changing or extending licensing.
5. Regenerate a complete SHA-256 manifest after the final contents are frozen. Test ZIP integrity and extract the candidate into a clean directory to verify paths and checksums.

## Publishing a successor

After the candidate is built and reviewed, the account owner can open the existing Zenodo record and use New version. Review the complete file list, title, description, creators, ORCID, affiliations, keywords, access, licences and version metadata before publication. Do not click Publish until the owner has approved the exact archive and metadata.

A new version must be cited using the version DOI Zenodo displays after publication. Until publication, the successor has no DOI. The current manuscript citation remains the published v1.0.0 DOI above unless and until a successor is actually published and the manuscript is intentionally updated to cite it.

## ORCID evidence from author screenshot

The ORCID account screenshot shows the signed-in account label Manish A M, identifier 0009-0006-8567-4486, the same name in the Names section, and a public-visibility eye beside that name. The email is shown with a hidden/private visibility icon. The screenshot does not show an education/affiliation entry or the full public-record view; those details remain unverified.

## Manuscript citation

For the currently published dataset version, cite only:

Manish, A. M. (2026). *APT Detection Using Wazuh and MITRE ATT&CK: Research Data and Experimental Artifacts* (Version 1.0.0). Zenodo. https://doi.org/10.5281/zenodo.25369085
