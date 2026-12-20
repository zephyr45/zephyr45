<img src="assets/header.svg" alt="Anurag Singh — Java backend engineering. Java, Spring Boot, distributed systems." width="100%" />

I build **Java / Spring Boot backends** and contribute reliability fixes to open-source systems. My work includes bounded timeouts, replication correctness, and connection recovery.

**Tools I use:** Java · Spring Boot · SQL · JUnit · Maven · Gradle · Git

[Project & demo](#featured-project) · [Merged contributions](#selected-open-source-work) · [Activity](#contribution-activity)

## Featured project

### [SignalPilot](https://github.com/zephyr45/signalpilot) · incident command workbench

Investigate an incident, review evidence, approve a simulated response, and verify recovery. A runnable prototype with a self-hosted **MCP server**, built with **Java 21, Spring Boot, JDBC, and Flyway**.

- **State consistency:** transactional locking and revision checks reject conflicting updates.
- **Safe retries:** request IDs replay the original response; conflicting reuse is rejected.
- **Regression coverage:** integration tests exercise concurrent writes, approval invalidation, and recovery gates.

[Run it](https://github.com/zephyr45/signalpilot#run-in-two-commands) · [Demo video](https://github.com/zephyr45/signalpilot/releases/download/v1.0.0/signalpilot-demo.mp4) · [Architecture](https://github.com/zephyr45/signalpilot/blob/main/docs/architecture.md) · [Read the tests](https://github.com/zephyr45/signalpilot/blob/main/src/test/java/dev/signalpilot/IncidentIntegrationTest.java) · [Verification](https://github.com/zephyr45/signalpilot/blob/main/docs/verification.md)

<sub>Hackathon prototype; incident telemetry and recovery actions are simulated.</sub>

## Selected open-source work

These contributions are **merged upstream**. PR links show my changes, tests, and maintainer discussions.

| Contribution | Change and regression coverage |
| :--- | :--- |
| **[Apache Pulsar #27978](https://github.com/apache/pulsar/pull/27978)** | Bounded BookKeeper state-store waits so stalled operations fail instead of hanging. Tests cover unresponsive futures and the startup timeout budget. |
| **[Infinispan #18689](https://github.com/infinispan/infinispan/pull/18689)** | Preserved cross-site expiration across ownership changes. Tests cover expiration during state transfer and protection of newer writes. |
| **[JGroups #1070](https://github.com/belaban/JGroups/pull/1070)** | Restored reconnect notifications after repeated router restarts. Tests exercise TCP and NIO recovery across multiple restart cycles. |

**Also merged in Kestra:** [JSON request serialization](https://github.com/kestra-io/plugin-jira/pull/107) · [CSV record-size configuration](https://github.com/kestra-io/plugin-serdes/pull/429)

## Contribution activity

<!-- ACTIVITY:START -->
<img src="assets/activity.svg" alt="Public upstream contribution activity" width="100%" />

**5 merged PRs** across **5 upstream repositories** · **5 open PRs**

<details>
<summary>Open pull requests (5)</summary>

| Project | Pull request | Status |
| :--- | :--- | :--- |
| hibernate/hibernate-reactive | [Release the cache lock when deleting a cached entity (#4714)](https://github.com/hibernate/hibernate-reactive/pull/4714) | Open |
| apache/pulsar | [Enable gRPC keepalive on the BookKeeper state store connections (#28278)](https://github.com/apache/pulsar/pull/28278) | Open |
| apache/seatunnel | [Isolate transactional IDs by sink writer (#13060)](https://github.com/apache/seatunnel/pull/13060) | Open |
| apache/fluss | [Stream JSON Produce value conversion (#4906)](https://github.com/apache/fluss/pull/4906) | Open |

</details>

[View all contributions and live status](https://github.com/search?q=author%3Azephyr45+is%3Apr+-user%3Azephyr45&type=pullrequests)
<!-- ACTIVITY:END -->

<sub>Public upstream pull requests only. Activity refreshes daily when GitHub Actions runs; the contribution calendar below is maintained by GitHub.</sub>
