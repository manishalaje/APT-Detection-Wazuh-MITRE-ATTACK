# Zenodo deposit and DOI workflow

**Current state: pre-deposit only. No Zenodo record or DOI has been created.**

## Package
Use the reviewed `JISA_Zenodo_PreDeposit_Package_DRAFT.zip` prepared alongside the manuscript. It contains sanitized datasets, explanatory figures, generation source, documentation and selected implementation snapshots. It does not contain raw endpoint telemetry, PCAPs, host identifiers, credentials or the manuscript itself.

## Before upload
1. Review every file in the ZIP, including the Sysmon/Wazuh source snapshots, for privacy, secrets, local paths, and institutional permission to release.
2. Decide the reuse licence(s) for code, data and figures. The current repository has no licence and the pre-deposit archive intentionally leaves this unresolved.
3. Confirm creator name, ORCID, affiliation, title, description, keywords and version in `docs/zenodo_metadata_template.json`.
4. Run and verify the SHA-256 manifest after the final package is frozen.
5. Confirm that no private GitHub URL is presented as a public access link.

## Create the Zenodo record
1. Sign in to Zenodo and create a new upload.
2. Upload the pre-deposit ZIP as a dataset/companion-material record.
3. Complete creator, affiliation, ORCID, description, keywords, version, publication date and licence metadata.
4. Review the file list and metadata before publishing.
5. Publish only after all rights and privacy checks are complete.

## After publication
1. Copy the DOI and persistent record URL from the published Zenodo record; never invent or pre-fill a DOI.
2. Replace the manuscript's data-availability placeholder with the actual DOI URL.
3. Update the repository's README/status document with the actual record URL and version.
4. Preserve the exact deposited ZIP and checksum manifest as the citable release.
5. If the GitHub repository is later made public, link its repository URL to the Zenodo record only after a separate repository review and owner approval.

## Important
This workflow is a checklist, not proof that a deposit has occurred. The Zenodo account owner must perform the upload, confirm rights and publish the record.