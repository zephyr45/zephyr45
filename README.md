<img src="assets/header.svg" alt="Anurag — Java backend engineering. Reliability, distributed systems, open source." width="100%" />

I build with **Java and Spring Boot** and contribute fixes to open-source infrastructure. My recent work explores what happens when connections stop responding, ownership changes during replication, and concurrent writers share state.

**Focus:** backend reliability · distributed systems · regression testing  
**Toolkit:** Java · Spring Boot · SQL · Maven · Gradle · JUnit · Git

[Merged contributions](https://github.com/search?q=author%3Azephyr45+is%3Apr+is%3Amerged+-user%3Azephyr45&type=pullrequests) · [Current work](https://github.com/search?q=author%3Azephyr45+is%3Apr+is%3Aopen+-user%3Azephyr45&type=pullrequests) · [Featured project](https://github.com/zephyr45/signalpilot)

## Open-source contributions

Selected **merged** contributions. Each link includes the implementation, tests, and review discussion.

| Project | What I contributed | Pull request |
| :--- | :--- | :--- |
| **Apache Pulsar** | Bounded blocking BookKeeper state-store calls and startup waits so unresponsive requests fail instead of hanging indefinitely. | [#27978](https://github.com/apache/pulsar/pull/27978) |
| **Infinispan** | Preserved cross-site expiration metadata during ownership changes, with regression coverage for expiration and state-transfer races. | [#18689](https://github.com/infinispan/infinispan/pull/18689) |
| **JGroups** | Restored connection-close notifications after reconnect so repeated GossipRouter restarts trigger recovery; tested TCP and NIO clients. | [#1070](https://github.com/belaban/JGroups/pull/1070) |
| **Kestra / Jira** | Replaced JSON template interpolation with serialization and tested quotes, backslashes, and multiline request payloads. | [#107](https://github.com/kestra-io/plugin-jira/pull/107) |
| **Kestra / Serdes** | Exposed CSV record-size configuration to support larger field limits, with a regression test for the reported configuration. | [#429](https://github.com/kestra-io/plugin-serdes/pull/429) |

## Featured build · SignalPilot

**An incident command workbench with a self-hosted MCP server.**

Investigate an incident, inspect evidence, approve a simulated response, verify recovery, and export a postmortem. Built with **Java 21, Spring Boot, Spring AI, JDBC, and Flyway**, with H2/PostgreSQL support.

- Revision checks and transactional locking protect against stale actions.
- Idempotent request handling makes retries predictable.
- Operator approval is separate from the MCP tool surface.
- Integration tests, an independent MCP client check, and CI document the behavior.

[Source & quick start](https://github.com/zephyr45/signalpilot) · [Architecture](https://github.com/zephyr45/signalpilot/blob/main/docs/architecture.md) · [Verification](https://github.com/zephyr45/signalpilot/blob/main/docs/verification.md) · [Release & demo](https://github.com/zephyr45/signalpilot/releases/tag/v1.0.0)

<sub>A runnable hackathon prototype. Incident telemetry and recovery actions are simulated.</sub>

## Contribution activity

<!-- ACTIVITY:START -->
<img src="assets/activity.svg" alt="Public upstream contribution activity" width="100%" />

**5 merged PRs** across **5 upstream repositories** · **4 open PRs**

### Currently open

| Project | Pull request | Status |
| :--- | :--- | :--- |
| apache/pulsar | [\[fix\]\[fn\] Enable gRPC keepalive on the BookKeeper state store connections (#28278)](https://github.com/apache/pulsar/pull/28278) | Open |
| apache/seatunnel | [\[Fix\]\[Connector-V2\]\[Kafka\] Isolate transactional IDs by sink writer (#13060)](https://github.com/apache/seatunnel/pull/13060) | Open |
| apache/fluss | [\[kafka\] Stream JSON Produce value conversion (#4906)](https://github.com/apache/fluss/pull/4906) | Open |
| apache/fluss | [\[kafka\] Prevent Kafka endpoints on coordinator servers (#4890)](https://github.com/apache/fluss/pull/4890) | Open |

[View all contributions and live status](https://github.com/search?q=author%3Azephyr45+is%3Apr+-user%3Azephyr45&type=pullrequests)
<!-- ACTIVITY:END -->

<sub>Public upstream pull requests only. Activity refreshes daily when GitHub Actions runs; the contribution calendar below is maintained by GitHub.</sub>
