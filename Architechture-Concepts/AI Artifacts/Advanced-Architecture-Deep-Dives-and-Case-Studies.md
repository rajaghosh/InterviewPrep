# Advanced Architecture Deep Dives, Diagrams and Case Studies

> **Companion status:** Additive learning material. It expands the preserved source archive and the Architecture Design and Interview Companion. Diagrams in this file are newly authored conceptual reference diagrams, not recovered client diagrams or claims about a deployed environment.
>
> **How to read the diagrams:** Follow arrows for request/data flow; dotted arrows represent telemetry, governance or supporting relationships. Each diagram intentionally shows one architectural concern at a time. Real deployments will vary by scale, region, compliance and service tier.

## 1. From requirements to architecture views

A useful architecture pack is a set of views, not one overloaded picture. Start with the business context, then show runtime containers, critical sequences, deployment boundaries, data ownership and failure recovery.

### 1.1 Architecture view set

```mermaid
flowchart TD
  REQ[Business goals and constraints] --> CTX[1. System context]
  CTX --> CONT[2. Container / deployment units]
  CONT --> COMP[3. Components and responsibilities]
  COMP --> SEQ[4. Critical sequence diagrams]
  SEQ --> DATA[5. Data ownership and lifecycle]
  DATA --> SEC[6. Identity and threat boundaries]
  SEC --> FAIL[7. Failure and recovery views]
  FAIL --> ADR[8. ADRs, NFRs and validation plan]
```

### 1.2 Quality attribute scenario

```mermaid
flowchart LR
  STIM[Stimulus: partner sends burst traffic] --> ENV[Environment: normal load plus dependency slowdown]
  ENV --> SYS[System: API and asynchronous processing]
  SYS --> RESP[Response: throttle, queue, process within limits]
  RESP --> MEASURE[Measure: p95 latency, queue age, errors, recovery]
```

Turn vague requirements into a scenario with a stimulus, environment, affected component, expected response and measurable result.

## 2. Distributed application architecture

### 2.1 Synchronous request sequence

```mermaid
sequenceDiagram
  autonumber
  participant C as Client
  participant G as API Gateway
  participant A as API Service
  participant I as Identity Provider
  participant D as Database
  C->>G: HTTPS request + access token
  G->>I: Validate token / policy
  I-->>G: Identity and claims
  G->>A: Authorized request + correlation ID
  A->>D: Parameterized query / transaction
  D-->>A: Result
  A-->>G: Response
  G-->>C: HTTP response
```

**Design notes**

- Validate token signature, issuer, audience, expiry and required claims.
- Enforce resource-level authorization in the service, not only at the gateway.
- Propagate a correlation/trace context.
- Apply a request deadline and pass a smaller remaining timeout to downstream calls.
- Use parameterized database access and bounded connection pools.
- Avoid returning internal exception details to clients.

### 2.2 Asynchronous command processing

```mermaid
sequenceDiagram
  autonumber
  participant C as Client
  participant API as API
  participant DB as Transactional DB
  participant O as Outbox Publisher
  participant Q as Message Broker
  participant W as Worker
  participant X as External System
  C->>API: Submit command + idempotency key
  API->>DB: Store business record + outbox row in one transaction
  DB-->>API: Commit
  API-->>C: Accepted + operation ID
  O->>DB: Read unpublished outbox rows
  O->>Q: Publish message
  Q-->>O: Acknowledge
  O->>DB: Mark outbox row published
  Q->>W: Deliver message
  W->>DB: Check inbox / idempotency key
  W->>X: Execute business action
  X-->>W: Outcome
  W->>DB: Persist outcome and processed marker
```

The outbox closes the database-plus-broker dual-write gap. It does not make delivery exactly once: duplicate publication or delivery can still occur, so consumers must be idempotent.

### 2.3 Saga orchestration and compensation

```mermaid
flowchart TD
  START[Create order] --> INV[Reserve inventory]
  INV --> PAY[Authorize payment]
  PAY --> SHIP[Create shipment]
  SHIP --> DONE[Confirm order]
  INV -->|Failure| FAIL[Reject order]
  PAY -->|Failure| RELINV[Release inventory]
  RELINV --> FAIL
  SHIP -->|Failure| REFUND[Void / refund payment]
  REFUND --> RELINV
  RELINV --> FAIL
```

Compensation is a new business action, not a time machine. A refund may fail and require reconciliation. Define compensation ownership, retries, terminal states and manual repair paths.

### 2.4 Multi-region deployment topology

```mermaid
flowchart TB
  USER[Global users] --> DNS[Global DNS / traffic manager]
  DNS --> R1
  DNS --> R2
  subgraph R1[Region A]
    W1[WAF / Gateway] --> APP1[Application instances]
    APP1 --> DB1[(Regional data)]
    Q1[(Regional broker)]
  end
  subgraph R2[Region B]
    W2[WAF / Gateway] --> APP2[Application instances]
    APP2 --> DB2[(Regional data)]
    Q2[(Regional broker)]
  end
  DB1 <-->|Replication / conflict policy| DB2
  OBS[Centralized observability and control plane] -.-> R1
  OBS -.-> R2
```

**Questions to resolve before choosing active-active or active-passive**

- Is the data model compatible with concurrent writes?
- What is the consistency model and conflict-resolution policy?
- Are dependencies available in both regions?
- How are secrets, certificates, DNS and network routes recovered?
- What are the tested RTO/RPO values?
- How is failback performed after the primary region recovers?
- Does data residency constrain replication?

Do not infer that multi-region hosting automatically provides disaster recovery. Test the full recovery procedure.

## 3. API and integration architecture

### 3.1 API lifecycle and governance

```mermaid
flowchart LR
  DESIGN[API design and contract] --> REVIEW[Security, domain and compatibility review]
  REVIEW --> BUILD[Implementation and automated tests]
  BUILD --> PUBLISH[Gateway publication and catalog]
  PUBLISH --> CONSUME[Consumer onboarding]
  CONSUME --> MON[Usage, errors and latency monitoring]
  MON --> CHANGE[Versioning and deprecation plan]
  CHANGE --> DESIGN
```

Governance should include ownership, naming, authentication, authorization, rate limits, error contracts, version compatibility, documentation, service-level objectives and deprecation policy.

### 3.2 API gateway versus orchestration boundary

```mermaid
flowchart TB
  CLIENT[Consumer] --> GW[API Gateway]
  GW -->|Auth, quota, routing, protocol policy| SVC[Domain API]
  SVC -->|Business decisions and transaction rules| DOMAIN[Domain services]
  DOMAIN -->|Durable work| BROKER[Message broker]
  DOMAIN -->|Workflow coordination| ORCH[Workflow orchestrator]
  ORCH --> SYS[Downstream systems]
```

Keep gateway policies focused on cross-cutting API concerns. Put domain decisions and long-running workflow state in services or workflow orchestration.

### 3.3 Enterprise integration error taxonomy

| Failure class | Example | Typical handling |
|---|---|---|
| Caller validation | Invalid schema or missing field | Reject with actionable 4xx response |
| Authentication/authorization | Expired token or insufficient permission | Reject; do not retry blindly |
| Transient dependency | 429, temporary 5xx, network reset | Bounded retry with jitter and deadline |
| Permanent business rejection | Invalid policy status | Record business outcome; no technical retry |
| Unknown outcome | Timeout after partner may have committed | Query status or reconcile using idempotency key |
| Poison message | Repeated deserialization or invariant failure | DLQ, alert, repair and controlled replay |

## 4. Azure integration reference designs

### 4.1 Request/response integration with APIM

```mermaid
flowchart LR
  PARTNER[Partner client] --> APIM[Azure API Management]
  APIM --> POL[JWT validation, quota, schema and routing policies]
  POL --> API[.NET Web API / Function]
  API --> MI[Managed identity]
  MI --> DATA[(Azure SQL / storage)]
  API --> KV[Key Vault for exceptional secrets]
  API -. traces and metrics .-> APPINS[Application Insights]
  APIM -. gateway diagnostics .-> MON[Azure Monitor]
```

**Implementation guidance**

- Keep APIM policy logic small, reviewable and testable.
- Validate the token and required claims, then enforce business authorization in the API.
- Use managed identity for supported Azure service access.
- Store only secrets that cannot be replaced by identity-based authentication.
- Emit a correlation ID and trace context from edge to dependency.
- Return stable error contracts; do not leak stack traces or secret-bearing headers.

### 4.2 Event-driven document processing on Azure

```mermaid
flowchart TB
  CLIENT[Submission API] --> APIM[APIM]
  APIM --> FN1[Function: validate and register]
  FN1 --> BLOB[(Blob Storage)]
  FN1 --> SQL[(Metadata / operation record)]
  SQL --> OUTBOX[Outbox relay]
  OUTBOX --> SB[Service Bus queue]
  SB --> FN2[Function: extraction and validation]
  FN2 --> OCR[OCR / document intelligence]
  FN2 --> RULES[Business rules]
  RULES --> RESULT[(Processing status)]
  RESULT --> NOTIFY[Notification / callback]
  SB --> DLQ[Dead-letter queue]
  DLQ --> OPS[Alert, inspect, repair and replay]
  AI[Application Insights] -. telemetry .-> FN1
  AI -. telemetry .-> FN2
```

Use Service Bus when durable work processing, competing consumers, dead-lettering or sessions are required. Consider Event Grid when the primary need is distributing a fact to multiple subscribers. The choice follows semantics, not a blanket preference.

### 4.3 Azure service selection decision tree

```mermaid
flowchart TD
  START[What is the integration need?] --> API{Immediate request/response?}
  API -->|Yes| APIM[APIM + API service]
  API -->|No| MSG{Durable command or work item?}
  MSG -->|Yes| SB[Service Bus]
  MSG -->|No| EVT{Distribute an event to subscribers?}
  EVT -->|Yes| EG[Event Grid]
  EVT -->|No| WF{Connector-rich or long-running workflow?}
  WF -->|Yes| LA[Logic Apps]
  WF -->|No| FN[Function / worker / batch process]
```

The decision tree is a starting point. Also evaluate throughput, ordering, payload limits, connector availability, hosting model, networking, operational skills and cost.

## 5. Data architecture and lifecycle

### 5.1 Operational data plus search projection

```mermaid
flowchart LR
  CMD[Command / API] --> DOMAIN[Domain service]
  DOMAIN --> DB[(System of record)]
  DB --> CDC[Outbox / CDC / change feed]
  CDC --> PROJ[Projection worker]
  PROJ --> SEARCH[(Search index)]
  PROJ --> CACHE[(Read cache)]
  QUERY[Read query] --> SEARCH
  QUERY --> DB
```

The search index and cache are derived projections, not authoritative records. Define rebuild, backfill, deletion propagation, consistency lag and reconciliation.

### 5.2 Data governance lifecycle

```mermaid
flowchart LR
  CREATE[Create / collect] --> CLASSIFY[Classify and assign owner]
  CLASSIFY --> STORE[Store with access controls]
  STORE --> USE[Process and share under policy]
  USE --> AUDIT[Audit and monitor]
  AUDIT --> RETAIN[Retention evaluation]
  RETAIN -->|Required| STORE
  RETAIN -->|Expired / deletion request| DELETE[Delete or anonymize]
  DELETE --> VERIFY[Verify downstream copies and indexes]
```

Data deletion must consider replicas, caches, search indexes, backups, exports, logs and downstream consumers. A delete in the source database alone may not complete the lifecycle obligation.

## 6. Production RAG architecture deep dive

### 6.1 Document ingestion with versioning and ACLs

```mermaid
flowchart TD
  SRC[Source repositories] --> WATCH[Change detection and connector]
  WATCH --> HASH[Content hash and source version]
  HASH --> PARSE[Format-aware extraction]
  PARSE --> STRUCT[Preserve headings, tables and page locations]
  STRUCT --> CLASS[Classification, sensitivity and ACL extraction]
  CLASS --> CHUNK[Structure-aware chunking]
  CHUNK --> EMB[Embedding model + model version]
  CHUNK --> KEY[Stable document/chunk IDs]
  EMB --> INDEX[(Vector + lexical index)]
  KEY --> INDEX
  INDEX --> RECON[Freshness and deletion reconciliation]
```

Keep a document manifest so each indexed chunk can be traced to source, version, extraction version, chunking configuration, embedding model and ACL snapshot. Reprocessing should be repeatable.

### 6.2 Hybrid retrieval and reranking

```mermaid
flowchart TB
  Q[User question] --> NORM[Normalize and preserve original query]
  NORM --> V[Vector retrieval]
  NORM --> K[BM25 / lexical retrieval]
  V --> FUSE[Rank fusion]
  K --> FUSE
  FUSE --> ACL[Authorization and metadata filter]
  ACL --> RERANK[Cross-encoder / semantic reranker]
  RERANK --> DEDUP[Deduplicate and diversify]
  DEDUP --> CTX[Context assembly with citations]
  CTX --> LLM[Grounded generation]
```

Authorization must be enforced before content is passed into the model. Depending on the index and query design, apply trusted filters during candidate retrieval and re-check access before context assembly.

### 6.3 RAG answer verification sequence

```mermaid
sequenceDiagram
  autonumber
  participant U as User
  participant A as RAG API
  participant P as Policy / ACL
  participant S as Search
  participant L as LLM
  participant V as Validator
  U->>A: Question
  A->>P: Resolve identity and allowed scope
  P-->>A: Trusted access context
  A->>S: Hybrid query with ACL constraints
  S-->>A: Ranked authorized passages + source metadata
  A->>L: Question + bounded evidence + citation IDs
  L-->>A: Draft answer and cited evidence
  A->>V: Check citations, policy and output schema
  V-->>A: Valid / revise / abstain
  A-->>U: Answer with source links or safe abstention
```

A validator cannot prove factual truth in every case. Combine automated checks with evaluation datasets, human review for high-impact use cases and user feedback.

### 6.4 RAG failure diagnosis tree

```mermaid
flowchart TD
  BAD[Answer is wrong or incomplete] --> RET{Was the right evidence retrieved?}
  RET -->|No| ING{Was the source ingested and current?}
  ING -->|No| FIX1[Fix connector, extraction, freshness or deletion]
  ING -->|Yes| FIX2[Review chunking, query, filters, hybrid ranking and reranker]
  RET -->|Yes| GEN{Did generation use the evidence correctly?}
  GEN -->|No| FIX3[Review prompt, context assembly, model and output validation]
  GEN -->|Yes| UX[Review question ambiguity, citation UX and user expectation]
```

This diagnosis separates ingestion, retrieval and generation defects. Avoid reflexively changing the prompt when the evidence was never retrieved.

## 7. Agentic AI and controlled tool execution

### 7.1 Agent runtime with policy enforcement

```mermaid
flowchart TB
  USER[User task] --> AUTH[Authenticate and resolve tenant]
  AUTH --> ORCH[Orchestrator with bounded state]
  ORCH --> MODEL[Model proposes next step]
  MODEL --> POLICY[Policy engine and tool allowlist]
  POLICY --> SCHEMA[Validate tool name and arguments]
  SCHEMA --> RISK{Action risk level}
  RISK -->|Read-only / low risk| EXEC[Execute with scoped identity]
  RISK -->|High impact| HUMAN[Human approval]
  HUMAN -->|Approve| EXEC
  HUMAN -->|Reject| STOP[Stop / explain]
  EXEC --> RESULT[Normalize and validate tool result]
  RESULT --> ORCH
  ORCH --> LIMIT{Step, time and cost budgets remain?}
  LIMIT -->|Yes, continue| MODEL
  LIMIT -->|No| SAFE[Stop safely and summarize]
  ORCH --> DONE[Final response]
  AUDIT[Audit log and traces] -.-> ORCH
  AUDIT -.-> EXEC
```

### 7.2 Tool execution security boundary

```mermaid
flowchart LR
  AGENT[Agent runtime] --> GATE[Tool gateway]
  GATE --> AUTHZ[Authorization decision]
  AUTHZ --> VALID[Schema and policy validation]
  VALID --> IDEM[Idempotency / replay protection]
  IDEM --> ADAPTER[Tool adapter]
  ADAPTER --> EXT[External enterprise system]
  EXT --> ADAPTER
  ADAPTER --> REDACT[Output minimization and redaction]
  REDACT --> AGENT
  AUDIT[Immutable audit trail] -. records .-> GATE
  HUMAN[Approval service] -. approval token .-> AUTHZ
```

The model should not hold broad credentials. The tool gateway or adapter should enforce the user's permitted scope and produce an auditable action record.

### 7.3 Human approval state machine

```mermaid
stateDiagram-v2
  [*] --> Proposed
  Proposed --> Validated: Schema and policy pass
  Validated --> AwaitingApproval: High-impact action
  Validated --> Executing: Low-risk permitted action
  AwaitingApproval --> Executing: Approved
  AwaitingApproval --> Rejected: Rejected
  AwaitingApproval --> Expired: Approval timeout
  Executing --> Succeeded: Verified result
  Executing --> Failed: Tool error
  Failed --> Retryable: Transient and safe
  Retryable --> Executing: Within retry budget
  Failed --> ManualReview: Uncertain or permanent
  Succeeded --> [*]
  Rejected --> [*]
  Expired --> [*]
  ManualReview --> [*]
```

Approval must bind to the exact action, arguments, target and expiry. If the proposed action changes after approval, require a new approval.

### 7.4 Single-agent, workflow and multi-agent choice

```mermaid
flowchart TD
  TASK[Task requirements] --> KNOWN{Are steps known and stable?}
  KNOWN -->|Yes| WF[Deterministic workflow]
  KNOWN -->|No| TOOLS{Does task need bounded tool choice?}
  TOOLS -->|Yes| ONE[Single agent with tools]
  TOOLS -->|No| HUMAN[Human-led process or conventional software]
  ONE --> PAR{Independent specialist work or context separation materially helps?}
  PAR -->|No| KEEP[Keep single agent]
  PAR -->|Yes| MULTI[Consider supervisor / specialist agents]
  MULTI --> COST[Validate coordination, latency, cost and failure overhead]
```

Multi-agent orchestration is not automatically more capable. Require a measurable benefit over a single orchestrator.

## 8. Security and threat modelling

### 8.1 Zero-trust request path

```mermaid
flowchart LR
  CLIENT[User or workload] --> IDP[Identity provider]
  IDP --> TOKEN[Token with scoped claims]
  TOKEN --> EDGE[Gateway]
  EDGE --> AUTHZ[Service authorization]
  AUTHZ --> APP[Application]
  APP --> DATA[Data access under workload identity]
  APP --> TOOL[Tool access under scoped identity]
  LOG[Audit and continuous monitoring] -.-> EDGE
  LOG -.-> AUTHZ
  LOG -.-> APP
  LOG -.-> DATA
  LOG -.-> TOOL
```

Authenticate and authorize at each meaningful boundary. Network location alone is not proof of trust.

### 8.2 Threat modelling workflow

```mermaid
flowchart TD
  SCOPE[Define system boundary and assets] --> FLOW[Draw data flows and trust boundaries]
  FLOW --> ACTOR[Identify users, services and attackers]
  ACTOR --> THREAT[Enumerate threats and abuse cases]
  THREAT --> CONTROL[Select preventive and detective controls]
  CONTROL --> TEST[Security tests and operational detection]
  TEST --> RESIDUAL[Record residual risk and owner]
  RESIDUAL --> REVIEW[Review after material change]
```

For AI systems include indirect prompt injection, retrieval poisoning, tool abuse, sensitive output, model denial-of-wallet and unsafe generated code/actions.

## 9. Observability and production operations

### 9.1 Correlated observability across an async workflow

```mermaid
flowchart LR
  API[API request] --> TRACE[Trace context]
  TRACE --> WF[Workflow]
  WF --> PUB[Publish message]
  PUB --> CON[Consumer]
  CON --> DEP[Downstream dependency]
  LOGS[Structured logs] -. correlation IDs .-> TRACE
  METRICS[Metrics and SLOs] -.-> WF
  ALERTS[Alerts and runbooks] -.-> METRICS
  AUDIT[Business audit events] -.-> API
  AUDIT -.-> CON
```

Trace context should cross process and message boundaries where supported. Business audit records and diagnostic traces serve different purposes and should have different access and retention policies.

### 9.2 Incident response loop

```mermaid
flowchart TD
  DETECT[Alert or customer report] --> TRIAGE[Assess severity and blast radius]
  TRIAGE --> MITIGATE[Protect users and stabilize service]
  MITIGATE --> DIAG[Correlate traces, logs, metrics and changes]
  DIAG --> FIX[Correct root cause or rollback]
  FIX --> VERIFY[Validate recovery and data integrity]
  VERIFY --> REVIEW[Blameless post-incident review]
  REVIEW --> ACTION[Owners, due dates, tests and runbook updates]
  ACTION --> DETECT
```

## 10. .NET application architecture patterns

### 10.1 Layered application boundaries

```mermaid
flowchart TB
  API[ASP.NET Core API / endpoint] --> APP[Application layer: use cases]
  APP --> DOMAIN[Domain layer: invariants and business rules]
  APP --> PORTS[Interfaces / ports]
  PORTS --> INFRA[Infrastructure adapters]
  INFRA --> DB[(SQL Server / PostgreSQL)]
  INFRA --> BUS[Message broker]
  INFRA --> EXT[External APIs]
  API --> AUTH[Authentication and authorization]
  API -. telemetry .-> OBS[OpenTelemetry / Application Insights]
```

Keep domain rules independent from transport and persistence details. The architecture should not become ceremony: use the simplest boundaries that protect meaningful business logic.

### 10.2 Resilient outbound HTTP call

```mermaid
flowchart TD
  CALL[Outbound HTTP request] --> DEADLINE[Set overall deadline]
  DEADLINE --> LIMIT[Concurrency / bulkhead limit]
  LIMIT --> CB{Circuit open?}
  CB -->|Yes| FAIL[Fail fast or queue safely]
  CB -->|No| SEND[Send request]
  SEND --> OK{Success?}
  OK -->|Yes| RETURN[Return validated response]
  OK -->|No| TRANS{Transient and retry-safe?}
  TRANS -->|No| ERROR[Return mapped error]
  TRANS -->|Yes| RETRY{Retry budget remains?}
  RETRY -->|Yes| BACKOFF[Backoff with jitter]
  BACKOFF --> SEND
  RETRY -->|No| ERROR
```

Retries should be centralized and bounded. Avoid stacking independent retry policies across API, SDK, workflow and gateway layers.

## 11. Architecture case studies

### Case study A — Insurance claims intake and document intelligence

**Problem statement:** accept claim submissions from multiple channels, process documents, validate completeness, route exceptions to reviewers and update the claims platform.

**Suggested architecture**

```mermaid
flowchart TB
  CH[Portal / broker / partner] --> APIM[APIM]
  APIM --> SUB[Submission API]
  SUB --> BLOB[(Document storage)]
  SUB --> META[(Claim metadata)]
  SUB --> OUT[Outbox]
  OUT --> SB[Service Bus]
  SB --> ORCH[Processing orchestrator]
  ORCH --> DOC[OCR / extraction]
  DOC --> CLASS[Document classification]
  CLASS --> RULE[Completeness and business-rule validation]
  RULE --> DEC{Confidence and policy checks}
  DEC -->|Pass| CLAIM[Claims platform update]
  DEC -->|Uncertain / missing| HITL[Human review queue]
  HITL --> CLAIM
  CLAIM --> NOTIFY[Status notification]
  SB --> DLQ[DLQ and operational repair]
  OBS[Monitoring, audit and quality evaluation] -.-> ORCH
```

**Design choices to explain**

- Durable submission before expensive asynchronous processing.
- Idempotency key based on submission identity and version.
- Store document binaries separately from searchable metadata.
- Distinguish extraction confidence from business-rule validity.
- Human review for ambiguous, incomplete or high-impact decisions.
- Preserve original source document, extracted values, model/prompt version and reviewer corrections.
- Ensure retries cannot create duplicate claims or notifications.

**Interview follow-ups**

1. What if the same claim is submitted twice?
2. How do you handle a document that is unreadable?
3. How do you prevent one adjuster from retrieving another claim's documents?
4. What happens when the OCR service is throttled?
5. How do you measure extraction quality and reviewer override rate?
6. How do you replay failed messages without duplicating downstream actions?

### Case study B — Underwriting knowledge assistant

**Problem statement:** help authorized underwriting users find evidence in policy, risk and reference documents and produce cited answers.

```mermaid
flowchart TB
  DOCS[Policy, risk and reference repositories] --> ING[Ingestion and change detection]
  ING --> PARSE[Layout-aware extraction]
  PARSE --> ACL[Classification and access metadata]
  ACL --> CHUNK[Structure-aware chunks]
  CHUNK --> IDX[(Hybrid search index)]
  USER[Underwriter] --> ID[Enterprise identity]
  ID --> QUERY[Question and scope]
  QUERY --> RET[Hybrid retrieval with ACL filters]
  IDX --> RET
  RET --> RANK[Reranking and evidence selection]
  RANK --> GEN[LLM answer with citations]
  GEN --> CHECK[Grounding and policy validation]
  CHECK --> UI[Answer, evidence and abstention]
  FEED[Feedback and evaluation set] -.-> RET
  FEED -.-> GEN
```

**Trade-offs**

- Search index versus database vector extension.
- Chunk size and overlap versus context precision.
- Hybrid retrieval versus vector-only.
- Freshness versus ingestion cost.
- Strict abstention versus answer coverage.
- Central index versus domain-specific indexes.

### Case study C — Finance assistant for credit line and repayment information

**Problem statement:** answer natural-language questions over contracts, invoices, credit-line records and repayment schedules while protecting financial information.

```mermaid
flowchart LR
  USER[Finance user] --> AUTH[Identity and account scope]
  AUTH --> ROUTE[Intent and data-source routing]
  ROUTE --> DOC[Contract / invoice search]
  ROUTE --> DB[Structured account query]
  DOC --> EVIDENCE[Evidence normalization]
  DB --> EVIDENCE
  EVIDENCE --> RULE[Authorization, freshness and calculation checks]
  RULE --> LLM[Response composition]
  LLM --> CITE[Citations and calculation explanation]
  CITE --> USER
  AUDIT[Access and query audit] -.-> AUTH
  AUDIT -.-> DB
  AUDIT -.-> DOC
```

Use structured queries for authoritative numeric values and schedules. Use RAG for unstructured contract evidence. Do not ask an LLM to calculate or invent a financial balance when a trusted system of record can return it.

### Case study D — Enterprise partner integration hub

**Problem statement:** onboard multiple partners with different API contracts, throughput limits, security mechanisms and reliability characteristics.

```mermaid
flowchart TB
  P1[Partner A] --> EDGE[APIM / partner gateway]
  P2[Partner B] --> EDGE
  P3[Partner C] --> EDGE
  EDGE --> ADAPT[Partner-specific adapters]
  ADAPT --> CANON[Canonical domain contract]
  CANON --> ROUTE[Routing and orchestration]
  ROUTE --> Q[Durable queues]
  Q --> CORE[Internal domain services]
  CORE --> EVENT[Business events]
  EVENT --> CALLBACK[Partner callbacks / status API]
  OPS[Partner onboarding, certificates, quotas and monitoring] -.-> EDGE
  OPS -.-> ADAPT
  OPS -.-> Q
```

Avoid leaking partner-specific schemas into every internal service. Use adapters and a canonical contract only where they reduce coupling; do not create a giant universal model that loses domain meaning.

### Case study E — Agentic backlog analyst

**Problem statement:** analyze work items, identify themes/dependencies and recommend prioritization. Writing to the backlog is a separate, approval-gated capability.

```mermaid
flowchart TB
  USER[Product owner] --> AGENT[Orchestrator]
  AGENT --> READ[Read-only issue tools]
  READ --> DATA[Issues, labels, comments and links]
  DATA --> ANALYZE[Cluster themes and identify dependencies]
  ANALYZE --> REVIEW[Generate evidence-backed recommendations]
  REVIEW --> HUMAN[Product owner review]
  HUMAN -->|Approve selected update| WRITE[Scoped write tool]
  HUMAN -->|Reject / edit| END[Return recommendation only]
  WRITE --> JIRA[Backlog system]
  JIRA --> AUDIT[Action audit and result]
```

The agent should cite issue IDs and evidence, distinguish facts from recommendations, and never silently change priority, assignee or status.

## 12. Interview question bank — architecture reasoning and answer outlines

Use the answer outline as a structure, not a memorized script. Adapt assumptions to the problem.

### System design and distributed systems

**1. How would you design a highly available order-processing platform?**

Clarify volume, latency, availability, payment and inventory constraints. Decompose order, inventory, payment and fulfillment boundaries. Use synchronous validation where immediate feedback is required and durable events for long-running steps. Explain saga compensation, outbox, idempotency, state transitions, reconciliation and operational dashboards. Discuss regional recovery and consistency.

**2. How do you choose between a monolith and microservices?**

Start with domain boundaries, team ownership, deployment independence and scaling differences. A modular monolith can preserve clear boundaries with lower operational overhead. Split services when independent release, ownership, isolation or scaling justifies network, data consistency and observability costs.

**3. Explain eventual consistency to a business stakeholder.**

State that separate services update at different times, so a read may briefly show an older state. Explain the expected convergence time, user-visible status, retry/reconciliation behaviour and which operations require immediate consistency. Do not hide inconsistency behind vague language.

**4. How do you prevent duplicate processing?**

Use stable business idempotency keys, durable inbox/processed records, unique constraints and idempotent downstream APIs. Acknowledge messages only after durable completion. Explain retention of idempotency records and how to handle unknown external outcomes.

**5. How would you handle a hot partition or hot key?**

Measure key skew, identify the source of concentration, consider key redesign or salting, isolate hot tenants, cache reads, partition workload and control concurrency. Explain ordering implications and how to migrate existing data.

### Azure and integration

**6. Service Bus queue, Service Bus topic or Event Grid — how do you decide?**

Queue for competing consumers and durable command/work processing; topic/subscriptions for multiple independent message consumers with brokered messaging semantics; Event Grid for event routing and notification to subscribers. Compare ordering, delivery, filtering, dead-lettering, throughput, retention and operational needs.

**7. How would you make a Logic Apps workflow safe to retry?**

Identify each side effect, add idempotency keys, use durable state, configure bounded retry only for transient errors, isolate non-retryable business failures and define compensation/reconciliation. Be explicit about connector retry behaviour and duplicate side effects.

**8. How do you secure service-to-service calls in Azure?**

Prefer managed identity/workload identity where supported, scope roles narrowly, validate caller identity and claims, use private networking when required, store unavoidable secrets in Key Vault, rotate credentials and audit access. Explain that network isolation does not replace authorization.

**9. How do you evolve an API without breaking consumers?**

Use compatibility rules, additive changes, tolerant readers, contract tests, explicit versions for breaking changes, consumer communication, usage telemetry and a deprecation window. Avoid changing semantics while keeping the same schema.

### RAG and GenAI

**10. How would you choose between pgvector and Azure AI Search?**

Compare hybrid lexical/vector capability, metadata filters, scale, operational model, transactional proximity, index lifecycle, security, regional requirements, team skill and cost. Benchmark representative data and queries. A database extension may simplify data locality; managed search may reduce search operations and provide integrated retrieval features.

**11. What causes poor RAG retrieval even when embeddings are good?**

Extraction errors, broken document structure, poor chunk boundaries, missing metadata, stale index, query mismatch, ACL filter errors, vector-only search for exact terms, weak candidate depth and reranking problems. Diagnose each stage with retrieval test cases.

**12. How do you evaluate a RAG system before release?**

Create a versioned dataset of questions, expected evidence and answer criteria. Measure retrieval recall/ranking separately from answer faithfulness, relevance and citation accuracy. Add unanswerable and adversarial cases, access-control tests, latency and cost. Compare against a baseline and run regression evaluations on every material change.

**13. How do you keep citations trustworthy?**

Carry source IDs and page/section metadata through retrieval and context assembly. Require the model to cite only supplied evidence IDs. Validate that each citation exists and supports the associated claim as far as automated checks can establish. Provide source links and evaluate citation precision with human review.

### Agentic AI and MCP

**14. What is the safest architecture for an agent that can update enterprise records?**

Separate planning from execution. Expose narrow typed tools, enforce user-scoped authorization at the tool service, validate inputs and business invariants, use idempotency and audit, and require approval for material writes. Set step/time/token/tool budgets and provide cancellation and recovery.

**15. How do you defend against indirect prompt injection in retrieved content?**

Treat retrieved text as data, not instructions. Keep policy outside the model, constrain tools, separate system instructions from evidence, validate tool calls independently, restrict data scope, and test malicious documents. Do not assume delimiters or a prompt warning alone are sufficient.

**16. When would you use MCP instead of a custom tool API?**

Use MCP when interoperable tool/resource exposure across compatible clients is valuable and the protocol fits the environment. Use a custom API when domain-specific contracts, lifecycle, performance or governance require it. MCP still needs authentication, authorization, network controls, schema validation, auditing and tool risk management.

### Security, reliability and leadership

**17. What is your approach to a production incident in an AI workflow?**

Triage impact and blast radius; identify model, prompt, index, data and tool versions; trace a sample request end to end; determine whether failure is ingestion, retrieval, generation, policy, dependency or orchestration; mitigate safely; preserve evidence; communicate; then add regression tests and monitoring.

**18. How do you explain a design trade-off to executives?**

Frame options around business outcomes, risk, time-to-value, operating cost and reversibility. Present a recommended option, assumptions, consequences and trigger for revisiting the decision. Avoid unexplained technical jargon.

**19. How would you estimate the cost of an enterprise RAG solution?**

Estimate ingestion volume and refresh frequency, extraction/OCR, embedding, index capacity, query volume, tokens per request, reranking, model calls, observability, storage/network and human review. Model average and peak usage, retries and growth. Report cost per successful task and sensitivity to key assumptions.

**20. How do you decide what should be human-reviewed?**

Assess impact, reversibility, confidence, ambiguity, regulatory requirements and error cost. Require review for high-impact or irreversible decisions, low-confidence extraction, conflicting evidence and policy exceptions. Track reviewer override and disagreement rates to improve the workflow.

## 13. Implementation walkthrough templates

For each project, document the following in a repeatable way:

### 13.1 API implementation walkthrough

1. Define request/response DTOs and validation.
2. Authenticate and authorize the caller.
3. Resolve tenant and correlation context from trusted claims.
4. Execute a use case through an application service.
5. Enforce domain invariants.
6. Persist changes in a transaction.
7. Publish events through an outbox when needed.
8. Return a stable response and operation ID.
9. Emit traces, metrics and security audit events.
10. Test success, validation, authorization, concurrency and dependency failure.

### 13.2 RAG implementation walkthrough

1. Select a representative, permission-aware corpus.
2. Build a repeatable ingestion manifest.
3. Extract text and structural metadata.
4. Choose chunking based on evaluation, not convention.
5. Generate embeddings and retain model/version metadata.
6. Index lexical, vector and filterable fields.
7. Implement identity-aware hybrid retrieval.
8. Rerank and assemble bounded evidence with citations.
9. Generate a grounded answer or abstain.
10. Evaluate retrieval, answer quality, safety, latency and cost.

### 13.3 Agent implementation walkthrough

1. Define task boundaries and prohibited actions.
2. Choose workflow or agent based on uncertainty.
3. Model state and termination conditions.
4. Define typed, narrow tools.
5. Enforce authorization and idempotency in tool adapters.
6. Add approval for high-impact actions.
7. Add budgets, timeouts and cancellation.
8. Validate tool outputs and treat them as untrusted.
9. Trace every step and audit consequential actions.
10. Evaluate success, tool choice, safety and cost.

## 14. Practical study and design sequence

| Stage | Study focus | Deliverable |
|---|---|---|
| 1 | Requirements, NFRs, C4 and ADRs | Architecture pack for a sample application |
| 2 | APIs, databases, caching and distributed systems | Scalable transaction design |
| 3 | Messaging, events, sagas and resilience | Reliable async workflow |
| 4 | Azure integration services | Azure integration reference architecture |
| 5 | RAG ingestion, retrieval and evaluation | Secure knowledge assistant design |
| 6 | Agents, MCP and tool governance | Bounded agent workflow |
| 7 | Security, observability, deployment and DR | Production-readiness review |
| 8 | Case studies and interview drills | Verbal design walkthrough and trade-off defence |

## 15. Diagram comprehension exercises

For each diagram in this file, practise answering:

1. What is the business purpose of each component?
2. Which components are synchronous and which are asynchronous?
3. Where is the system of record?
4. Where is identity authenticated and authorization enforced?
5. What happens if each dependency is unavailable?
6. Which operations can be retried safely?
7. Where can duplicates or stale data appear?
8. What is measured, alerted and audited?
9. What is the expected scaling bottleneck?
10. Which design choice would you revisit at 10× scale?

## Related knowledge-base documents

- [Architecture Design and Interview Companion](Architecture-and-Interview-Companion.md)
- [System Design and Software Architecture](System-Design-and-Software-Architecture.md)
- [Azure and Cloud](Azure-and-Cloud.md)
- [RAG and AI Search](RAG-and-AI-Search.md)
- [AI Agents and Multi-Agent Systems](AI-Agents-and-Multi-Agent-Systems.md)
- [Security, Authentication and Privacy](Security-Authentication-and-Privacy.md)
- [Reliability and Observability](Reliability-and-Observability.md)
- [.NET and Application Development](.NET-and-Application-Development.md)
- [Interview Preparation](Interview-Preparation.md)
