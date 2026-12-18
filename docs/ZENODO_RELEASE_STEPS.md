# Zenodo version history and release correction — 18 December 2026

## Published version 1.0.0
Record: https://zenodo.org/records/25369085  
Version DOI: https://doi.org/10.5281/zenodo.25369085

The record owner supplied screenshots of this published Dataset record and the original ZIP. The downloaded 47,794-byte archive matched the screenshot's MD5 (fc26ab31668b18b6c706b5e6fad7a285); its SHA-256 was 8e072e062750b993597854342c4935988d9a89ea1915da6ad5b08397609cd41b. All 35 entries in its original internal SHA-256 manifest passed before edits.

## Published version 1.0.1
Record: https://zenodo.org/records/25391972  
Version DOI: https://doi.org/10.5281/zenodo.25391972

The record URL was provided by the record owner after publication. Zenodo's official DOI guidance states that a version DOI can be resolved using `https://doi.org/10.5281/zenodo.[record ID]`; for record 25391972, the version DOI is https://doi.org/10.5281/zenodo.25391972. The web verifier could not retrieve the live record page, so title, uploaded filename, metadata and current file listing have not been independently re-inspected after publication.

### Post-publication archive issue
A direct inspection of the exact ZIP that was uploaded as v1.0.1 found outdated release-state wording in its internal README, CITATION.cff, LICENSES.md and RELEASE_NOTES_v1.0.1.md. Those files still described v1.0.1 as a draft/unpublished candidate with no DOI. The Zenodo record itself is published, but the internal documentation is inconsistent with that publication state.

Do not attempt to alter the published v1.0.1 files in place. Preserve v1.0.1 as a historical version and correct the archive in a new version.

## Prepared version 1.0.2 correction candidate
Local candidate: `APT_Wazuh_Zenodo_Companion_v1.0.2_PREPARED.zip`  
SHA-256: `baf114ed22a547b6438384418357f3cd2dae2ba1f923905c1b2285349fe4b13c`  
Status: prepared locally; not yet published; no DOI assigned.

The v1.0.2 candidate:
- Removes obsolete preparation-state wording.
- Records the published v1.0.0 and v1.0.1 version DOIs.
- Updates citation metadata to version 1.0.2 without guessing a DOI before publication.
- Replaces the v1.0.1 preparation note with a factual release-history note.
- Preserves CSV measurements, scripts, Sysmon/Wazuh XML and licence text files unchanged.
- Passed ZIP integrity, 38 internal SHA-256 checks and a stale release-state text scan.

## Publishing v1.0.2
When ready, open the published Zenodo record and select **New version**. Upload the v1.0.2 candidate as the only archive in that version. Review metadata and the file list carefully. Do not import the older v1.0.0 or v1.0.1 ZIPs alongside it. Do not click Publish until the exact archive and metadata have been approved.

After publication, use the version DOI shown on the v1.0.2 record. Update the JISA manuscript citation to v1.0.2 only after the DOI is confirmed. Until then, the manuscript's current v1.0.0 citation remains valid and unchanged.

## Official guidance
- Zenodo DOI construction: https://support.zenodo.org/help/en-gb/18-general/216-what-is-a-doi
- Zenodo DOI versioning: https://support.zenodo.org/help/en-gb/1/97
- Zenodo record lifecycle and versioning: https://help.zenodo.org/docs/deposit/about-records/
