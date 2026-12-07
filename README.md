# Microsoft Fabric Real-Time Operations Monitoring

[![Microsoft Fabric](https://img.shields.io/badge/Microsoft_Fabric-Real--Time_Intelligence-742774)](#)
[![Eventhouse](https://img.shields.io/badge/Eventhouse-KQL_Database-0078D4)](#)
[![Eventstream](https://img.shields.io/badge/Fabric-Eventstream-0078D4)](#)
[![KQL](https://img.shields.io/badge/KQL-Operational_Telemetry-00A4EF)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A Microsoft Fabric portfolio project for monitoring equipment telemetry with Eventhouse, a KQL database, Eventstream, a Fabric Notebook, a KQL Queryset, Real-Time Dashboards, and an Activator rule. The solution demonstrates operational analytics, threshold-based alerting, native Fabric Git integration, and source-controlled Real-Time Intelligence artifacts.

> [!NOTE]
> The baseline implementation was built on a static 10-row sample telemetry dataset covering a 10-minute interval. The workspace has since been expanded with an Eventstream (`es_ops_test`), a Notebook (`Notebook_1`), a KQL Queryset (`Operations_Analytics`), and a second Real-Time Dashboard (`Real-Time Operations Dashboard - Str...`) <!-- TODO: replace truncated name and clarify whether data is now streamed continuously/periodically via Notebook_1 -> es_ops_test -> Eventhouse -->.

## Solution overview

The solution stores equipment telemetry in the `eh_real_time_operations` KQL database (including the `operations_events` table) and uses Real-Time Intelligence components to:

- ingest and route operational telemetry (`es_ops_test`, `Notebook_1` <!-- TODO: verify ingestion flow -->)
- detect critical operating conditions and run ad-hoc analysis (`Operations_Analytics`)
- compare equipment and facilities
- visualize temperature trends and streaming telemetry across Real-Time Dashboards
- monitor operational status
- evaluate temperature thresholds with Activator

### Fabric items

| Item | Fabric type | Git status (at capture) | Purpose |
| --- | --- | --- | --- |
| `eh_real_time_operations` | Eventhouse | Synced | Hosts the Real-Time Intelligence data layer. |
| `eh_real_time_operations` | KQL Database | Synced | Stores the `operations_events` telemetry table <!-- TODO: add any new tables if created -->. |
| `es_ops_test` | Eventstream | Uncommitted | `[VERIFY: Ingests and routes streaming equipment telemetry into eh_real_time_operations.]` |
| `Notebook_1` | Notebook | Uncommitted | `[VERIFY: Generates/simulates telemetry events or performs data processing/validation.]` |
| `Operations_Analytics` | KQL Queryset | Uncommitted | `[VERIFY: Stores reusable KQL queries for operational analytics and data validation.]` |
| `Real-Time Operations Dashboard` | Real-Time Dashboard | Synced | Presents four baseline operational-monitoring visuals. |
| `Real-Time Operations Dashboard - Str...` <!-- TODO: replace with full item name --> | Real-Time Dashboard | Uncommitted | `[VERIFY: Presents streaming operational-monitoring visuals.]` |
| `Critical Equipment Temperature Activator` | Activator | Synced | Evaluates equipment-level temperature conditions and records activations. |

## Architecture

```text
Static sample telemetry / Notebook_1 [VERIFY: telemetry generator or analytics]
        |
        v
es_ops_test (Eventstream) [VERIFY: connection & transformations]
        |
        v
eh_real_time_operations Eventhouse
        |
        v
eh_real_time_operations KQL Database
        |
        +------------------------------+-------------------------------+-------------------------------+
        |                              |                               |                               |
        v                              v                               v                               v
Real-Time Operations Dashboard   Real-Time Operations Dashboard   Operations_Analytics            Fabric Activator
4 KQL-based visuals              - Str... [VERIFY full name]      KQL Queryset                    equipment-level rule
```

## Telemetry schema

The `operations_events` table contains 11 columns:

| Column | KQL type | Meaning |
| --- | --- | --- |
| `event_id` | `string` | Unique event identifier. |
| `event_time` | `datetime` | Event timestamp. |
| `facility_id` | `string` | Facility identifier. |
| `equipment_id` | `string` | Equipment identifier. |
| `event_type` | `string` | Event category. |
| `severity` | `string` | Severity classification. |
| `temperature_c` | `real` | Temperature in degrees Celsius. |
| `vibration_mm_s` | `real` | Vibration velocity in millimetres per second. |
| `pressure_bar` | `real` | Pressure in bar. |
| `energy_kw` | `real` | Power in kilowatts. |
| `status` | `string` | Operational status. |

<!-- TODO: If the Eventstream writes to a new KQL table or modifies the schema, document the updated schema and sample profile here. -->

### Verified baseline sample profile

| Metric | Result |
| --- | ---: |
| Rows | 10 |
| Distinct event IDs | 10 |
| Duplicate event IDs | 0 |
| Facilities | 3 |
| Equipment identifiers | 9 |
| Event types | 3 |
| Severity levels | 3 |
| Status values | 4 |
| Missing required identifiers | 0 |
| Missing event timestamps | 0 |
| Rows with missing measurements | 0 |
| Rows outside broad technical validation ranges | 0 |
| Event-time range | 2026-11-06 18:00:00 to 2026-11-06 18:09:00 UTC |
| Maximum observed temperature | 96.4 °C |
| Observed vibration range | 1.8 to 10.1 mm/s |

Observed category values include:

- `event_type`: `Telemetry`, `Anomaly`, `Maintenance`
- `severity`: `Low`, `Medium`, `High`
- `status`: `Running`, `Warning`, `Critical`, `Maintenance`

## Real-Time Dashboards

### 1. Real-Time Operations Dashboard (Baseline)

The baseline dashboard contains four visuals:

1. **Critical Events**: KPI for events classified as critical.
2. **Maximum Temperature by Equipment (°C)**: column chart comparing maximum equipment temperature.
3. **Average Temperature by Facility**: bar chart comparing facilities.
4. **Average Temperature Over Time**: time-series chart ordered by `event_time`.

The dashboard uses the `eh_real_time_operations` KQL database as its data source and applies a one-hour dashboard time range.

### 2. Real-Time Operations Dashboard - Str... <!-- TODO: update full name & visuals -->

- `[VERIFY: Document the data source/table, refresh mode, time range, and visuals included in the streaming dashboard.]`

### Critical-event logic

The baseline dashboard classification uses the following logic:

```kql
status == "Critical"
or temperature_c >= 85.0
or vibration_mm_s >= 8.0
```

The Activator rule is configured as an equipment-level temperature rule evaluated every five minutes. Its documented temperature condition is greater than `85 °C`.

> [!IMPORTANT]
> The dashboard uses `temperature_c >= 85.0`, while the Activator rule uses a strict `> 85` threshold. A reading of exactly `85.0 °C` is therefore critical on the dashboard but does not satisfy the Activator temperature condition. This difference is documented explicitly and should be changed only through the Microsoft Fabric user interface if a single business threshold is required.

## KQL Queryset (`Operations_Analytics`) & Notebook (`Notebook_1`)

<!-- TODO: Summarize what queries are in Operations_Analytics and what Notebook_1 executes (e.g., event simulation to Eventstream custom endpoint, batch ingestion, or data-quality checks). -->

- **`Operations_Analytics`**: Centralizes analytical KQL queries against `eh_real_time_operations` `[VERIFY: list main query categories]`.
- **`Notebook_1`**: `[VERIFY: describe notebook purpose, libraries used, and target endpoint/table]`.

## Activator behavior and capacity note

The Activator evaluates each `equipment_id` every five minutes. With nine equipment identifiers, this produces up to:

```text
12 evaluations per hour × 24 hours × 9 equipment identifiers = 2,592 evaluated rows per day
```

In the trial environment, Activator accounted for approximately 74% of Eventhouse query activity during observation. This is acceptable for a short portfolio demonstration, so stop or disable the rule (as well as any continuous Notebook/Eventstream runs) when continuous evaluation is no longer needed, especially on limited trial capacity.

## Native Fabric Git integration

The workspace (`08_Fabric Real-Time Operations`) is connected to the `main` branch of `kamilsoszka/08_Fabric-Real-Time-Operations`.

Currently synchronized baseline artifacts in Git:

```text
08_Fabric-Real-Time-Operations/
├── Critical Equipment Temperature Activator.Reflex/
├── Real-Time Operations Dashboard.KQLDashboard/
├── eh_real_time_operations.Eventhouse/
├── LICENSE
└── README.md
```

Pending uncommitted Fabric items (4 changes visible in Fabric Source control):

- `es_ops_test.Eventstream/`
- `Notebook_1.Notebook/`
- `Operations_Analytics.KQLQueryset/`
- `Real-Time Operations Dashboard - Str....KQLDashboard/` *(exact folder name generated upon commit)*

The KQL database is represented within the Eventhouse artifact rather than as a separate top-level repository folder.

### Source-control policy

- Fabric item definitions are generated and committed through native Microsoft Fabric Git integration.
- Fabric-generated JSON and platform metadata are not edited manually in GitHub.
- Functional changes to Eventhouse, the KQL database, Eventstream, Notebook, KQL Queryset, Real-Time Dashboards, or Activator are made in Microsoft Fabric and then committed through the Fabric Source control panel.
- Manual repository content is limited to project documentation and licensing.

## Git restoration test

A clean-workspace restoration test was previously performed twice against the `main` branch for the baseline four items.

### Verified behavior

- The source workspace synchronized the baseline Fabric items successfully.
- Native folders for Activator, Eventhouse, and Real-Time Dashboard were committed by Microsoft Fabric.
- The source dashboard remained functional and displayed all four visuals.
- Re-saving the dashboard in Fabric generated and committed a new native definition.

### Current limitation

Creation of the Real-Time Dashboard in a new empty workspace failed with:

```text
Error code: InvalidArtifactDefinitionFormat
Error message: Invalid payload in definition part
Affected artifact: Real-Time Operations Dashboard.KQLDashboard
```

The same error occurred after Fabric regenerated and recommitted `RealTimeDashboard.json`. The generated definition was not manually modified. Because the Git update was transactional, the target workspace remained empty after the failed operation.

**Restoration status:**

| Scope | Result |
| --- | --- |
| Source workspace functionality | PASS (baseline); `[VERIFY after committing new items]` |
| Native Fabric-to-Git synchronization | PASS (4 baseline items synced; 4 new items pending commit) |
| Full restoration into a clean workspace | FAIL (last tested on baseline; blocked by Fabric KQL Dashboard definition validation) |
| Manual modification of Fabric-generated definitions | Not used |

This repository must not be presented as fully recoverable through Fabric Git until Microsoft Fabric accepts all native definitions—including KQL Dashboards—in a clean workspace.

## Validation checklist

### Data & ingestion layer

- [x] `operations_events` has 11 correctly typed columns.
- [x] All 10 baseline sample events have unique `event_id` values.
- [x] Required identifiers and timestamps are populated.
- [x] Telemetry measurements are populated.
- [x] Measurement columns use the KQL `real` type.
- [x] Event timestamps use the KQL `datetime` type.
- [ ] Eventstream (`es_ops_test`) and Notebook (`Notebook_1`) committed and verified end-to-end.

### Analytics & Dashboards

- [x] All four baseline visuals render in the source workspace.
- [x] Dashboard queries run against `eh_real_time_operations`.
- [x] Temperature units are shown in the equipment visual title.
- [x] Critical-event logic is documented.
- [ ] `Operations_Analytics` KQL Queryset and streaming dashboard committed and documented.
- [ ] Dashboard creation from Git succeeds in a clean workspace. Currently blocked by a Fabric definition-validation error (retest pending after new commits).

### Activator

- [x] Rule is grouped by `equipment_id`.
- [x] Rule is evaluated every five minutes.
- [x] Three test activations were observed.
- [x] Capacity impact was reviewed.
- [ ] Dashboard and Activator boundary semantics are identical. They currently differ at exactly `85.0 °C`.

## Reproduction guidance

### Preferred path

Use native Microsoft Fabric Git integration:

1. Create an empty Fabric workspace on a supported capacity.
2. Open **Workspace settings** and select **Git integration**.
3. Select **GitHub**.
4. Connect to `kamilsoszka/08_Fabric-Real-Time-Operations`.
5. Select the `main` branch.
6. Leave the Git folder empty because artifacts are stored at the repository root.
7. Select **Connect and sync**.
8. Review the result in the workspace and Source control panel.

> [!WARNING]
> At the time of the documented test, the update failed while creating `Real-Time Operations Dashboard` with `InvalidArtifactDefinitionFormat`. Do not manually edit the Fabric-generated definition merely to bypass this limitation. Retest after committing the updated workspace items and after relevant Microsoft Fabric updates.

### Manual reconstruction fallback

If the Git limitation persists, the source workspace remains the authoritative working implementation. A manual reconstruction should follow the documented architecture, schema, Eventstream/Notebook ingestion logic, dashboard visuals, KQL logic, and Activator settings. Manual reconstruction is a fallback, not proof that native Git disaster recovery works.

## Security and operational considerations

- The sample data is synthetic demonstration telemetry and contains no customer or production information.
- `Pass-through identity` is used by the dashboard data-source connection.
- Do not commit secrets, tokens, Eventstream SAS keys/connection strings, credentials, or private connection information (especially inside `Notebook_1`).
- Validate workspace roles and GitHub permissions before connecting a new workspace.
- Monitor Activator, Eventstream, and Notebook capacity usage on trial or constrained Fabric capacities.
- Disable continuous rule evaluation and streaming generators when the demonstration is not actively needed.

## AI-assisted development disclosure

Developed by Kamil Soszka with AI assistance used as a development partner for architecture review, code refinement, documentation, validation, and troubleshooting. All environment operations, implementation decisions, testing, and final acceptance were performed by the project owner.

## Skills demonstrated

- Microsoft Fabric Real-Time Intelligence
- Eventhouse and KQL Database
- Eventstream ingestion and routing
- Fabric Notebooks (PySpark / Python telemetry simulation or processing)
- KQL Queryset & Kusto Query Language (KQL)
- Real-Time Dashboard design
- Fabric Activator rules
- operational telemetry modeling
- data-quality validation
- native Fabric Git integration
- reproducibility testing
- technical documentation
- capacity-awareness and troubleshooting

## Known limitations

- `[VERIFY: Update if Eventstream/Notebook now provide continuous simulated streaming beyond the original 10-minute static dataset.]`
- Four newly added workspace artifacts are currently uncommitted in Fabric Source control (`es_ops_test`, `Notebook_1`, `Operations_Analytics`, and the second Real-Time Dashboard).
- Dashboard and Activator differ at the exact `85.0 °C` boundary.
- Full clean-workspace restoration was previously blocked by a native Fabric KQL Dashboard definition error (`InvalidArtifactDefinitionFormat`).
- Service-side identities, Eventstream endpoints, permissions, and runtime configuration must be validated separately in each workspace.

## License

This project is licensed under the [MIT License](LICENSE).
