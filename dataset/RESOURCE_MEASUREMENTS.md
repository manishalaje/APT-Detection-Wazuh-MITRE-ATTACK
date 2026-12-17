# Resource measurement observations

This note documents the resource measurements published in:

- `system_resource_observations.csv`
- `process_resource_observations.csv`

The source files were collected from the Ubuntu Server 24.04 Wazuh lab VM on 15 December 2026 for the process-level observations. The VM had four vCPUs. Host-specific PIDs, hostnames, usernames, and raw process logs are not published.

## System-wide observations

The two `vmstat` source files are labelled `baseline` and `connected`. A total of 62 numeric records were parsed from each file. Average free memory was calculated from the `free` column, converting KiB to MiB using 1,024 KiB per MiB.

| Metric | Baseline | Connected |
|---|---:|---:|
| Average free memory (MiB) | 2,063.43 | 1,577.69 |
| User CPU (%) | 0.35 | 1.48 |
| System CPU (%) | 1.34 | 7.56 |
| User + system CPU (%) | 1.69 | 9.05 |
| Idle CPU (%) | 94.85 | 87.73 |
| I/O wait (%) | 0.08 | 0.08 |
| Steal CPU (%) | 0.00 | 0.00 |
| Guest CPU (%) | 0.00 | 0.00 |
| Sum of reported CPU fields (%) | 96.63 | 96.85 |

**CPU accounting limitation:** the reported CPU component averages sum to 96.63% and 96.85%, rather than approximately 100%. The source columns were retained as reported; no normalization or inferred missing category was applied. The user-plus-system measure is simply the sum of those two reported averages. Source files do not contain individual sample timestamps, so exact wall-clock windows cannot be reconstructed from these files alone.

## Process-level observations

The `process-resource-sample.txt` and `process-detection-repeat.txt` files each contain 60 process CPU samples and 60 memory samples for the listed processes. The files label the observations by local machine date/time. They are identified here as `baseline` and `detection-repeat`, respectively.

- RSS values are averages from the memory section of the process-monitoring output, converted from KiB to MiB.
- `avg_memory_percent` is the average reported process memory percentage.
- Detection-repeat CPU percentages are arithmetic means of the 60 raw per-second CPU records in the CPU section. The monitor's `Average:` rows are retained as a comparison check, not used as the published values. Most agree closely, but Java (3.693% raw mean versus 3.80% summary) and wazuh-modulesd (13.316% versus 13.28%) differ by 0.107 and 0.036 percentage points, respectively; those differences are disclosed in the CSV.
- The five `python3` processes are grouped for RSS and memory reporting. Their specific workload was not established from the captured process names, so no API/service identity is assigned to them.
- RSS is resident memory attributed to each process. It is not a measure of unique physical memory; shared pages mean that adding process RSS values does not produce an exact VM memory total.

### Baseline CPU exclusion

Baseline process CPU averages are intentionally left blank in the CSV. The monitor's `Average:` rows conflict with arithmetic means recalculated from the corresponding 60 raw CPU samples. For example:

| Process | Monitor average (%) | Recalculated raw mean (%) |
|---|---:|---:|
| Java | 0.40 | 3.495 |
| Suricata-Main | 0.79 | 6.345 |
| wazuh-analysisd | 2.54 | 0.496 |
| wazuh-modulesd | 1.05 | 9.208 |

The raw baseline CPU samples also include one impossible one-second reading for a `python3` process: 82,991% CPU on a four-vCPU VM. That reading is an unexplained measurement outlier. The process has since exited, so its command line could not be recovered. These inconsistencies prevent a defensible baseline process-CPU comparison; the baseline RSS measurements are retained because their separate memory samples and averages agree.

## Interpretation limits

These are short observation windows from one virtual machine, not a controlled performance benchmark. The baseline/connected and baseline/detection-repeat labels are preserved from the source files and should not be interpreted as proof that a single service or detection caused the observed differences. CPU percentages are observations for the measured intervals, not capacity guarantees. Additional repeated trials, synchronized timestamps, and a fully documented workload would be needed for stronger performance claims.
