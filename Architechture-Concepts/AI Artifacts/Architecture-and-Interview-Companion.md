# Architecture Design and Interview Companion

> **Purpose:** This companion adds the architecture reasoning, decision frameworks, reference diagrams, production concerns, and architect-level interview practice that help connect the detailed source material across this knowledge base.
>
> **Content provenance:** The original archived sources remain the preserved knowledge base. This companion is additive editorial material prepared to connect and deepen those sources. Examples labelled *illustrative* are reference designs, not claims that a particular implementation was deployed.

> **Expanded diagrams and case studies:** For more detailed sequence diagrams, deployment views, Azure reference flows, RAG failure diagnosis, agent approval state machines, five case studies and an additional interview bank, continue to [Advanced Architecture Deep Dives and Case Studies](Advanced-Architecture-Deep-Dives-and-Case-Studies.md).

## How to use this companion

1. Use the dedicated topic documents for detailed concepts, source examples, code and original diagrams.
2. Use this companion to reason across topics and explain complete architectures.
3. Practise the interview questions aloud. Start with the short answer, then expand into design choices, trade-offs, failure modes, security and operations.
4. When discussing personal project experience, distinguish what you designed, implemented, prototyped, evaluated and merely explored. Do not describe a POC as production experience.

## 1. A repeatable architecture-design method

A strong architecture answer starts with the problem, not a product list.

### 1.1 Architecture discovery checklist

| Area | Questions to clarify | Typical output |
|---|---|---|
| Business outcome | Who is the user? What decision or workflow improves? What is out of scope? | Problem statement and success measures |
| Workload | Users, requests/sec, peak-to-average ratio, payload sizes, batch size, read/write mix? | Workload profile |
| Quality attributes | Availability, latency, throughput, durability, recovery, privacy, cost? | Prioritized NFRs |
| Data | System of record, ownership, sensitivity, retention, consistency, residency? | Data-flow and classification model |
| Integration | Synchronous API, asynchronous messaging, eventing, batch, file transfer? | Integration contract map |
| Security | Identity, authorization, network boundaries, secrets, audit, threat model? | Security architecture |
| Operations | SLOs, dashboards, alerts, runbooks, deployment, rollback, DR? | Operational model |
| Constraints | Existing platform, skills, licensing, deadlines, regulations, vendor limits? | Decision constraints |

### 1.2 Translate requirements into measurable NFRs

Avoid statements such as “highly scalable” or “secure” without measurable acceptance criteria.

Examples to negotiate with stakeholders:

- Availability: 99.9% monthly service availability, with exclusions explicitly defined.
- Latency: p95 API response time below an agreed threshold for a defined request class.
- Throughput: sustain a stated average and peak request rate with a stated payload distribution.
- Recovery: define Recovery Time Objective (RTO) and Recovery Point Objective (RPO).
- Durability: define acceptable message loss and data-loss scenarios.
- Security: enforce authenticated identities, least privilege, encryption, auditability and data classification.
- AI quality: define retrieval recall/precision, groundedness, answer acceptance, refusal behaviour and human-review rate.
- Cost: define cost per transaction, per document, per successful task or per 1,000 requests.

These are example targets only; derive actual values from business impact and workload measurements.

### 1.3 Architecture workflow

```mermaid
flowchart TD
  A[Business problem and users] --> B[Functional requirements]
  B --> C[Workload and NFRs]
  C --> D[Domain and data boundaries]
  D --> E[Candidate architecture options]
  E --> F[Security and failure analysis]
  F --> G[Cost and capacity estimate]
  G --> H[Prototype high-risk assumptions]
  H --> I[Architecture decision records]
  I --> J[Implementation and verification]
  J --> K[Production telemetry and feedback]
  K -->|new evidence| C
```

### 1.4 Use C4 views at the right level

- **System context:** the system, users and external dependencies.
- **Container:** deployable applications, APIs, databases, queues and major runtime boundaries.
- **Component:** responsibilities inside a container.
- **Code:** only where implementation detail is necessary.

Do not force every architecture into one unreadable diagram. Use separate views for runtime, deployment, data flow, identity/security and failure handling.

### 1.5 Architecture Decision Record (ADR) template

For every consequential decision, record:

- **Title and status:** proposed, accepted, superseded or rejected.
- **Context:** problem, constraints and evidence.
- **Decision:** what was selected.
- **Alternatives:** credible options considered.
- **Trade-offs:** benefits, costs and risks.
- **Consequences:** operational, security, delivery and migration implications.
- **Review trigger:** what new evidence would cause reconsideration.

## 2. System-design architecture patterns

### 2.1 Reference architecture: scalable transaction platform

```mermaid
flowchart TB
  C[Web, mobile and partner clients] --> EDGE[DNS, WAF and API gateway]
  EDGE --> API[Stateless API services]
  API --> AUTH[Identity and policy enforcement]
  API --> CACHE[(Distributed cache)]
  API --> DB[(Transactional database)]
  API --> OUTBOX[Transactional outbox]
  OUTBOX --> BUS[Message broker]
  BUS --> W1[Worker: notifications]
  BUS --> W2[Worker: document processing]
  BUS --> W3[Worker: downstream integration]
  W1 --> EXT[External systems]
  W2 --> OBJ[(Object storage)]
  W3 --> EXT
  OBS[Logs, metrics, traces and audit] -. telemetry .-> API
  OBS -. telemetry .-> BUS
  OBS -. telemetry .-> W1
```

**Design reasoning**

- Keep request-serving services stateless where practical so instances can scale horizontally.
- Use a cache for repeatable reads, but define TTL, invalidation, stale-data tolerance and cache-outage behaviour.
- Keep transactional writes in the system of record.
- Use a transactional outbox when a database update and event publication must not diverge.
- Use asynchronous workers for work that can complete after the user-facing request.
- Make consumers idempotent because message delivery may be at least once.
- Apply backpressure, bounded concurrency and dead-letter handling.
- Keep telemetry correlated across HTTP requests and message processing.

### 2.2 Choose communication style deliberately

| Style | Use when | Main risks and controls |
|---|---|---|
| Synchronous REST/gRPC | Caller needs an immediate result and dependency latency is acceptable | Timeouts, retries, cascading failure; use budgets, circuit breakers and bulkheads |
| Queue-based messaging | Work can be processed later; smoothing traffic and decoupling are valuable | Duplicates, ordering, poison messages; use idempotency, DLQ and replay controls |
| Pub/sub events | Multiple consumers react to a business fact | Schema evolution, fan-out and eventual consistency; version contracts and monitor subscriptions |
| Batch/file integration | Large scheduled exchanges or partner constraints | Late files, partial loads and replay; use manifests, checksums and reconciliation |
| Streaming | Continuous high-volume event processing and low-latency reactions | Partitioning, lag and ordering; plan keys, retention and consumer recovery |

### 2.3 Resilience patterns and when to use them

- **Timeout:** cap how long a caller waits. A timeout does not prove the downstream operation failed; it may have completed after the caller stopped waiting.
- **Retry:** use only for transient failures and operations safe to repeat. Apply exponential backoff with jitter, bounded attempts and an overall deadline.
- **Circuit breaker:** stop repeatedly calling a dependency that is likely unhealthy; define open, half-open and closed behaviour.
- **Bulkhead:** isolate thread pools, concurrency limits or queues so one dependency cannot consume all resources.
- **Rate limit:** protect a service and enforce fair usage by identity, tenant or client.
- **Load shedding:** reject lower-priority work before the system becomes unstable.
- **Dead-letter queue:** isolate messages that cannot be processed; define ownership, alerting, repair and replay.
- **Idempotency:** make repeated delivery or client retry safe using a stable operation key and stored outcome.
- **Saga:** coordinate a multi-service business transaction through local transactions and compensating actions; it is not a distributed database rollback.

### 2.4 Data and consistency decisions

| Need | Possible approach | Trade-off |
|---|---|---|
| Strong consistency within one aggregate | Relational transaction | Limits transaction boundary to one database |
| Cross-service workflow | Saga and events | Eventual consistency and compensation complexity |
| Fast repeated reads | Cache or read model | Staleness and invalidation complexity |
| Search across documents | Search index | Index is derived data; reindex and source-of-truth strategy required |
| High-volume event history | Append-only event log | Schema evolution, retention and replay governance |
| Cross-region resilience | Replication and failover | Consistency, write conflict and recovery complexity |

Do not introduce CQRS, event sourcing, microservices or a distributed cache merely because they are fashionable. Use them when the problem justifies their operational cost.

## 3. Azure enterprise integration architecture

### 3.1 Reference architecture: API-led and event-driven integration

```mermaid
flowchart TB
  CH[Web, mobile, partner and SaaS clients] --> APIM[Azure API Management]
  APIM --> LA[Logic Apps: workflow orchestration]
  APIM --> FN[Azure Functions: focused compute]
  LA --> SB[Azure Service Bus: commands and work queues]
  FN --> EG[Azure Event Grid: event distribution]
  SB --> W[Worker / Function consumers]
  EG --> SUB[Event subscribers]
  W --> CORE[Core systems and partner APIs]
  SUB --> CORE
  ID[Managed identities and Entra ID] -. identity .-> APIM
  ID -. identity .-> LA
  ID -. identity .-> FN
  KV[Key Vault] -. secrets and certificates .-> APIM
  OBS[Azure Monitor and Application Insights] -. telemetry .-> LA
  OBS -. telemetry .-> FN
  OBS -. telemetry .-> W
```

**Responsibility boundaries**

- **API Management:** API façade, authentication/authorization policies, throttling, routing, versioning and developer onboarding. Avoid placing complex business orchestration in gateway policies.
- **Logic Apps:** connector-rich workflow orchestration, approvals, scheduled flows and integration steps. Consider execution history, connector limits, state, retry behaviour and workflow idempotency.
- **Azure Functions:** focused event-driven or HTTP compute, transformation, validation and custom code. Keep functions cohesive and avoid hidden long-running state.
- **Service Bus:** durable enterprise messaging, commands, competing consumers, sessions where ordering is required, dead-lettering and duplicate detection. It is not a general broadcast event router.
- **Event Grid:** event distribution and routing to subscribers. Consumers should tolerate duplicate delivery and should not assume global ordering.
- **Key Vault:** secrets, keys and certificates. Prefer managed identity and secretless service-to-service access where supported.
- **Azure Monitor / Application Insights:** correlated telemetry, metrics, logs, traces, alerting and operational diagnosis.

### 3.2 Service Bus versus Event Grid

| Dimension | Service Bus | Event Grid |
|---|---|---|
| Primary purpose | Enterprise messaging and commands | Event distribution and routing |
| Typical pattern | Queue, topic/subscription | Event publisher to event subscribers |
| Consumer model | Competing consumers; topic subscriptions | Push-based event delivery to handlers |
| Ordering | Sessions can provide ordered processing within a session | Do not assume global ordering |
| Poison-message handling | Dead-letter queue is a first-class pattern | Retry/failed delivery handling depends on delivery configuration and destination |
| Use case | “Process this payment request” | “A document was uploaded” |

A useful rule: a command asks a specific receiver to do something; an event announces that something has happened.

### 3.3 Integration reliability checklist

- Define a contract: schema, required fields, correlation ID, tenant ID, event ID and version.
- Define delivery semantics and idempotency strategy.
- Set timeout and retry budgets across the complete call chain, not independently at every hop.
- Avoid retry multiplication: three retries at each of four layers can create a large number of downstream attempts.
- Use dead-letter queues with alerts, ownership, investigation procedures and controlled replay.
- Define message TTL, lock/visibility timeout, concurrency and maximum delivery count.
- Decide how schema changes are introduced and how old consumers remain compatible.
- Use outbox/inbox patterns where database and messaging consistency matters.
- Protect partner endpoints with rate limits, circuit breakers and bounded concurrency.
- Track business completion, not merely technical message acceptance.

### 3.4 Interview scenario: an insurer receives claim documents

**Illustrative flow**

1. A client or partner submits claim metadata and documents through an authenticated API.
2. APIM validates the API contract, applies access policies and rate limits, and routes the request.
3. The service stores the document in object storage and records metadata in the system of record.
4. An event or durable message starts document-processing work.
5. A worker extracts text, classifies document type and validates required information.
6. The workflow records outcomes and routes exceptions or low-confidence cases to human review.
7. The claims system receives a status update; notifications are sent asynchronously.
8. Telemetry links the original submission to extraction, validation, review and final disposition.

**Important design questions**

- What happens if storage succeeds but message publication fails? Consider an outbox or reliable event-publication strategy.
- What if the same submission is delivered twice? Use a business idempotency key.
- What if OCR or a partner service is unavailable? Retry within a deadline, isolate the dependency and expose a recoverable state.
- What if a document is corrupt or unsupported? Quarantine it, record the reason and provide a controlled resubmission path.
- What if extraction confidence is low? Route to human review rather than silently accepting a potentially incorrect value.
- How are sensitive documents protected? Enforce identity, authorization, encryption, retention, audit and access-aware retrieval.

## 4. Production RAG and enterprise knowledge architecture

### 4.1 Reference architecture

```mermaid
flowchart TB
  subgraph ING[Offline ingestion]
    SRC[SharePoint, blob, databases and files] --> CON[Connectors and change detection]
    CON --> EXT[Text and layout extraction]
    EXT --> CLEAN[Normalize, classify and redact]
    CLEAN --> CH[Semantic / structural chunking]
    CH --> META[Metadata and ACL enrichment]
    CH --> EMB[Embedding generation]
    META --> IDX[(Search index)]
    EMB --> IDX
  end
  subgraph QRY[Online query path]
    USER[User query] --> AUTH[Identity and authorization]
    AUTH --> QP[Query rewrite / expansion]
    QP --> RET[Hybrid lexical + vector retrieval]
    IDX --> RET
    RET --> FILTER[ACL filter and metadata constraints]
    FILTER --> RERANK[Rerank and context selection]
    RERANK --> PROMPT[Grounded prompt assembly]
    PROMPT --> LLM[LLM]
    LLM --> CHECK[Grounding, policy and output checks]
    CHECK --> ANSWER[Answer with citations]
  end
  MON[Evaluation, traces, feedback and audit] -. observes .-> ING
  MON -. observes .-> QRY
```

### 4.2 Design the ingestion path

1. **Connect:** support initial load and incremental change detection.
2. **Extract:** preserve useful structure such as headings, tables, page numbers and document metadata.
3. **Normalize:** handle encoding, duplicate files, boilerplate and malformed content.
4. **Classify:** apply document type, sensitivity, business domain, owner and retention metadata.
5. **Chunk:** choose a strategy that preserves semantic units and retrieval context.
6. **Enrich:** attach stable document ID, chunk ID, source URI, version, timestamp and access-control metadata.
7. **Embed and index:** record embedding model/version and index schema version.
8. **Reconcile:** detect deleted or changed source documents and remove or update stale chunks.

### 4.3 Retrieval design decisions

- **Vector retrieval:** useful for semantic similarity and paraphrased questions.
- **Keyword/BM25 retrieval:** useful for exact identifiers, policy numbers, product names and technical terms.
- **Hybrid retrieval:** combines semantic and lexical evidence; tune fusion and weights against a representative query set.
- **Metadata filtering:** narrows by tenant, document type, date, status and business domain.
- **Authorization filtering:** enforce user permissions before content reaches the prompt. A citation filter after generation is too late.
- **Reranking:** improves ordering of candidate passages at added latency and cost.
- **Query rewriting:** can improve ambiguous or conversational queries but may distort exact terms; preserve original query signals.
- **Context assembly:** deduplicate overlapping chunks, retain source attribution and fit the model context budget.

### 4.4 RAG evaluation matrix

| Layer | Example measurements | Failure signal |
|---|---|---|
| Ingestion | Coverage, parse success, freshness, duplicate rate | Important sources missing or stale |
| Retrieval | Recall@k, precision@k, MRR/nDCG | Relevant evidence not retrieved |
| Reranking | Relevant passages promoted | Strong evidence buried |
| Generation | Faithfulness, answer relevance, citation correctness | Unsupported or incomplete answer |
| Safety | Unauthorized retrieval, sensitive-data leakage, refusal quality | Data exposure or unsafe output |
| Operations | p50/p95 latency, cost/query, errors, token usage | Unpredictable cost or poor user experience |
| Product outcome | Task completion, acceptance, escalation rate | Technically correct system not useful |

Create a representative evaluation dataset from real user questions, expected source passages, acceptable answers and known unanswerable questions. Evaluate retrieval and generation separately so failures can be diagnosed.

### 4.5 RAG interview questions

**Q: Why not use vector search alone?**

A: Vector search is strong for semantic similarity, but it can underperform for exact identifiers, codes and rare terms. Hybrid retrieval combines lexical and semantic signals. The weights and ranking method should be evaluated on the domain's actual query set.

**Q: How do you prevent one user from retrieving another user's documents?**

A: Establish the authenticated identity, resolve trusted group/tenant permissions, and enforce authorization filters at retrieval time. Do not rely on the LLM prompt to enforce access. Test with negative authorization cases and log the policy decision without exposing sensitive content.

**Q: How do you handle document updates and deletions?**

A: Use stable source and chunk identifiers, version metadata, change detection and deletion propagation. Reprocess changed documents and remove stale chunks. Track ingestion checkpoints so failures can resume safely.

**Q: How do you reduce hallucinations?**

A: Improve evidence quality first: retrieval recall, ACL filtering, reranking and context assembly. Then instruct the model to answer from supplied evidence, cite sources, express uncertainty and abstain when evidence is insufficient. Measure faithfulness and citation correctness rather than relying on prompt wording alone.

**Q: When would you choose Azure AI Search over a self-managed vector database?**

A: Compare hybrid retrieval, filters, operational burden, scale, regional needs, integrations, cost, data residency and team expertise. Azure AI Search can be attractive when managed search and Azure integration are priorities; a database extension such as pgvector may fit when vector retrieval should live alongside application data. Benchmark the workload rather than choosing by brand.

## 5. Enterprise agent and tool-use architecture

### 5.1 Reference architecture with bounded autonomy

```mermaid
flowchart TD
  U[User request] --> AUTH[Identity, tenant and policy checks]
  AUTH --> ORCH[Orchestrator / state machine]
  ORCH --> PLAN[Plan or select workflow step]
  PLAN --> GUARD[Tool policy and argument validation]
  GUARD --> APPROVE{Approval required?}
  APPROVE -- Yes --> HITL[Human approval]
  APPROVE -- No --> EXEC[Tool execution]
  HITL -->|Approved| EXEC
  HITL -->|Rejected| STOP[Stop and explain]
  EXEC --> RESULT[Validate and normalize result]
  RESULT --> ORCH
  ORCH --> DONE{Goal complete?}
  DONE -- No --> PLAN
  DONE -- Yes --> OUT[Response with action summary]
  AUDIT[Tool audit, traces and cost limits] -. observes .-> ORCH
  AUDIT -. observes .-> EXEC
```

### 5.2 Agent versus workflow

Use a deterministic workflow when steps and transitions are known, repeatable and auditable. Use an agent when the system must select among tools or adapt its next action based on uncertain context. A hybrid is often strongest: deterministic boundaries and policy around a model-driven decision step.

| Dimension | Deterministic workflow | Agentic approach |
|---|---|---|
| Control flow | Predefined | Model-selected within constraints |
| Predictability | Usually higher | More variable |
| Tool selection | Configured | Context-dependent |
| Testing | Conventional path tests | Path, tool, adversarial and evaluation tests |
| Governance | Easier to enumerate | Requires strict tool and action boundaries |
| Best fit | Stable business processes | Bounded tasks with variable steps |

### 5.3 Tool contract requirements

Every tool should define:

- Name, purpose and version.
- Strict input schema and validation.
- Authenticated execution identity and permission scope.
- Read-only versus write capability.
- Idempotency and duplicate-action behaviour.
- Timeout, retry and cancellation semantics.
- Output schema, size limit and sensitivity classification.
- Audit fields: caller, tool, arguments summary, decision, result status and correlation ID.
- Human approval requirement for high-impact actions.

Treat tool output as untrusted input. A document, webpage or tool response can contain prompt-injection instructions. It must not override system policy or authorize additional actions.

### 5.4 Multi-agent design: when is it justified?

Use multiple agents only when there are separable responsibilities, meaningful parallelism, independent context or specialized tools that justify coordination overhead. Otherwise, a single orchestrator with well-defined tools is simpler.

Common patterns:

- **Supervisor:** one coordinator delegates to specialist agents.
- **Sequential handoff:** one specialist's output becomes the next specialist's input.
- **Parallel specialists:** independent research tasks run concurrently, followed by synthesis.
- **Critic/reviewer:** a separate evaluator checks a draft or result.
- **Human-in-the-loop:** a person approves, edits or resolves uncertainty.

Potential failure modes include duplicated work, conflicting outputs, circular delegation, token/cost explosion, inconsistent shared state and unclear accountability. Set maximum steps, time budgets, tool budgets and explicit termination conditions.

### 5.5 Agent interview questions

**Q: How do you stop an agent from taking an unauthorized action?**

A: Do not rely on model instructions alone. Enforce authorization in the tool service, scope identity to the user and tenant, allowlist tools and operations, validate arguments, separate read and write capabilities, and require human approval for consequential actions. Log every invocation.

**Q: Why use LangGraph or a state-machine approach?**

A: A graph can make state, transitions, branching, retries and human approval explicit. It supports more controlled orchestration than an unconstrained loop. The design still needs state persistence, idempotent tools, timeout limits and recovery behaviour.

**Q: When should a multi-agent system be avoided?**

A: When tasks are simple, sequential and well-defined; when latency/cost budgets are tight; when shared state is difficult to govern; or when a single agent with tools is sufficient. More agents increase coordination and failure surface.

**Q: How would you integrate MCP?**

A: Treat MCP as a protocol boundary for exposing tools/resources to compatible clients. Authenticate the client and server, constrain available capabilities, validate schemas, protect secrets, log calls and treat returned content as untrusted. MCP connectivity does not itself guarantee authorization or safe execution.

## 6. Security, privacy and responsible AI controls

### 6.1 Cross-cutting control model

```mermaid
flowchart TB
  ID[Identity and tenant context] --> AUTHZ[Authorization and least privilege]
  AUTHZ --> APP[Application and orchestration]
  APP --> DATA[Data stores and search indexes]
  APP --> MODEL[Model endpoints]
  APP --> TOOLS[External tools and APIs]
  DATA --> PROTECT[Classification, encryption, retention and deletion]
  MODEL --> GUARD[Input/output validation and safety]
  TOOLS --> TOOLPOL[Tool allowlist, schema and action approval]
  AUDIT[Audit, telemetry and incident response] -. monitors .-> APP
  AUDIT -. monitors .-> DATA
  AUDIT -. monitors .-> MODEL
  AUDIT -. monitors .-> TOOLS
```

### 6.2 Security review checklist

- Identity: use managed/workload identities where possible; avoid embedded credentials.
- Authorization: enforce least privilege at every data and tool boundary.
- Network: minimize public exposure; use private connectivity where requirements justify it.
- Secrets: centralize storage, rotation, access policies and audit.
- Data: classify, minimize, encrypt, mask where appropriate, and define retention/deletion.
- APIs: validate inputs, authenticate callers, rate-limit and protect against replay.
- Messaging: authorize publishers/consumers and avoid sensitive data in message metadata.
- AI prompts: defend against prompt injection and data exfiltration; do not treat retrieved content as trusted instructions.
- Model output: validate structure and business rules before downstream use.
- Tools: separate read/write tools and require approval for high-impact operations.
- Audit: record access and actions with correlation IDs, while avoiding unnecessary sensitive payload logging.
- Supply chain: scan dependencies, images and build artifacts; secure CI/CD identities and secrets.

### 6.3 AI-specific threat scenarios

| Threat | Example | Control direction |
|---|---|---|
| Direct prompt injection | User asks model to ignore constraints | Policy enforcement outside the prompt; output and tool controls |
| Indirect prompt injection | Retrieved document instructs the model to reveal data | Treat retrieved text as untrusted; isolate instructions from evidence; restrict tools |
| Data exfiltration | Model includes confidential retrieved content in response | Authorization-aware retrieval, data minimization, output checks |
| Excessive agency | Agent can write to systems beyond task scope | Narrow tools, scoped identity, approval and budgets |
| Insecure output handling | Generated SQL/HTML/code executed without validation | Parameterization, sandboxing, schema validation and human review |
| Denial of wallet | Repeated long-context or tool loops | Token, time, concurrency and tool-call budgets |
| Sensitive logging | Prompts and documents stored in traces | Redaction, access control and retention limits |

## 7. Reliability, deployment and LLMOps

### 7.1 Production lifecycle

```mermaid
flowchart LR
  DEV[Code, prompt and config] --> CI[Build, scan and test]
  CI --> EVAL[Offline quality and safety evaluation]
  EVAL --> STAGE[Staging and integration tests]
  STAGE --> CANARY[Canary / controlled rollout]
  CANARY --> PROD[Production traffic]
  PROD --> OBS[Telemetry and user feedback]
  OBS --> DRIFT[Quality, cost and drift analysis]
  DRIFT --> IMP[Prompt, model, retrieval or code improvement]
  IMP --> CI
```

### 7.2 What to monitor

**Application:** request volume, latency percentiles, errors, saturation, dependency failures.

**Integration:** queue depth, oldest message age, delivery attempts, DLQ count, workflow duration, partner API failure rate.

**RAG:** ingestion freshness, retrieval latency, recall evaluation, citation correctness, no-answer rate, unauthorized retrieval tests.

**LLM:** model/version, prompt version, token counts, latency, refusal rate, safety outcomes, cost per task, fallback frequency.

**Agents:** steps per task, tool selection, tool failures, approval rate, loop termination, human intervention, successful task completion.

Do not log raw prompts, documents or tool arguments by default if they contain sensitive information. Define redaction, access and retention first.

### 7.3 Release and rollback strategy

- Version prompts, models, embeddings, chunking settings, index schema and tool contracts.
- Run offline evaluations before deployment.
- Use shadow or canary traffic when practical.
- Compare quality, latency, error and cost against the previous version.
- Keep a rollback path for model, prompt, index and application changes.
- Use feature flags for risky capabilities.
- Define operational ownership and incident runbooks before launch.

## 8. Capacity, latency and cost estimation

Architecture interviews often reward transparent assumptions more than a falsely precise number.

### 8.1 Basic estimation formulas

- Average requests/second = daily requests / 86,400.
- Estimated peak RPS = average RPS × measured or assumed peak factor.
- Daily storage = daily records × average record size.
- Retained storage = daily storage × retention days, adjusted for compression and replication.
- Queue drain time ≈ queued messages / sustainable consumer throughput.
- Concurrency ≈ arrival rate × average processing time (Little's Law, when the system is stable and definitions are consistent).
- Monthly availability budget = total minutes in month × (1 − availability target).

State the assumptions, then validate with load tests and production telemetry.

### 8.2 AI cost model

Estimate separately:

- Input and output tokens per request.
- Embedding tokens and re-embedding frequency.
- Search/index capacity and storage.
- OCR/document extraction cost.
- Reranking and moderation calls.
- Tool/API execution and orchestration overhead.
- Retries, failed requests and human-review operations.
- Observability, networking and data storage.

Cost per successful task is often more meaningful than cost per model call.

## 9. Architect-level interview framework

### 9.1 A structured answer in seven moves

1. **Clarify:** users, business goal, constraints and scope.
2. **Quantify:** workload, scale, latency, availability and data sensitivity.
3. **Decompose:** identify domains, services, data stores and integration boundaries.
4. **Draw:** present a high-level architecture and one important sequence.
5. **Justify:** explain why each major technology or pattern is appropriate.
6. **Stress-test:** cover failure, security, scale, consistency, cost and operations.
7. **Close:** summarize trade-offs, assumptions and what you would validate in a POC.

### 9.2 Architecture interview questions with answer guidance

#### A. System design

**1. Design a URL shortener for high read traffic.**

Cover: API contract, key generation, collision strategy, database key-value access, cache, analytics pipeline, abuse protection, expiry, hot keys and availability. Explain why redirect reads and analytics writes may be separated.

**2. Design a notification platform supporting email, SMS and push.**

Cover: preference service, template management, event intake, queue, channel workers, provider abstraction, retries, idempotency, DLQ, rate limits, delivery status and consent. Discuss provider outage and duplicate notifications.

**3. Design an order-processing system across multiple services.**

Cover: order state machine, inventory reservation, payment authorization, saga/compensation, outbox, idempotent consumers, event versioning and reconciliation. Explain why a single distributed ACID transaction is usually not the right assumption.

**4. How would you scale a service from 100 to 10,000 requests per second?**

Start with measurement and bottleneck identification. Discuss horizontal scaling, statelessness, cache, database indexes/read replicas/partitioning, async work, backpressure, rate limiting, load testing and cost. Do not assume adding instances fixes a saturated database.

#### B. Azure integration and cloud architecture

**5. Design an integration platform connecting an insurer's core systems, partners and SaaS applications.**

Cover APIM, Logic Apps, Functions, Service Bus, Event Grid, identity, Key Vault, observability, contract governance, tenant boundaries, throttling and operational ownership. Explain the difference between command messaging and event distribution.

**6. When would you choose Logic Apps over Azure Functions?**

Discuss connector-rich workflows, low-code orchestration and operational workflow visibility versus custom code, reusable libraries, compute control and developer testing. They can complement each other. Compare runtime, hosting, connector needs, state, latency, cost and team skills.

**7. How do you guarantee reliable processing when a database write and message publication must both happen?**

Explain the dual-write problem. Introduce the transactional outbox: persist business state and an outbox record in one database transaction; publish asynchronously; mark delivery; make consumers idempotent. Discuss relay recovery and duplicate delivery.

**8. How do you design an integration for an unreliable third-party API?**

Use timeout budgets, bounded retries with jitter, circuit breaker, bulkhead, rate limiting, queue buffering, idempotency, status tracking and reconciliation. Clarify which errors are retryable and how to handle uncertain outcomes.

#### C. RAG and enterprise AI

**9. Design a secure knowledge assistant for underwriting or claims teams.**

Cover source ingestion, extraction, chunking, metadata, embeddings, hybrid retrieval, ACL filtering, reranking, prompt assembly, citations, abstention, evaluation, feedback and monitoring. Include document freshness and deletion propagation.

**10. How do you select chunk size and overlap?**

Explain that there is no universal optimum. Consider document structure, semantic completeness, embedding model, query patterns, context budget and retrieval metrics. Benchmark alternatives using a representative query/evidence dataset. Preserve headings, page numbers and source metadata.

**11. How do you evaluate whether RAG is actually improving answers?**

Separate retrieval evaluation from generation evaluation. Measure recall/precision and ranking, then faithfulness, answer relevance, citation accuracy, task completion and latency/cost. Compare against a baseline and include unanswerable questions.

**12. How do you prevent cross-tenant data leakage in RAG?**

Use authenticated identity and trusted tenant context; enforce filters at query time; scope index access and storage; test adversarial cross-tenant queries; audit policy decisions. The LLM must never decide its own access rights.

#### D. Agentic AI

**13. Design an agent that analyses a backlog and recommends actions.**

Use read-only tools first: fetch issues, normalize fields, summarize themes, identify dependencies and propose prioritization. Keep write actions separate, require explicit approval, validate tool arguments and record an audit trail. Define budgets and termination criteria.

**14. How do you make an agent workflow deterministic enough for enterprise use?**

Constrain the model to bounded decisions; use typed state and tool schemas; validate every transition; externalize policy; make tools idempotent; add retries/timeouts and human checkpoints; evaluate paths and adversarial cases.

**15. What is the difference between MCP and an agent framework?**

MCP standardizes how compatible clients and servers expose tools/resources through a protocol. An agent framework provides application-level orchestration, state, planning and execution patterns. MCP does not itself supply the business workflow, authorization model or safe autonomy.

#### E. Security, reliability and leadership

**16. How do you secure a production AI application?**

Discuss identity, least privilege, private networking where required, secrets, data classification, authorization-aware retrieval, prompt injection, tool allowlists, output validation, audit, retention and human approval. Explain controls at the enforcement point, not just prompt instructions.

**17. A workflow is intermittently failing. How do you troubleshoot it?**

Follow correlation IDs across API, workflow, broker and downstream system. Inspect traces, dependency latency, retries, queue age, DLQ, throttling and recent deployments. Form a hypothesis, mitigate user impact, preserve evidence and add a permanent corrective action.

**18. How do you handle disagreement with a stakeholder over architecture?**

Restate the business goal, identify constraints, compare options against measurable criteria, document trade-offs and risks, propose a low-cost validation for uncertain assumptions, record the decision and agree on review triggers.

### 9.3 Cross-question prompts to practise after every answer

- What changes if traffic grows by 10×?
- What is the first bottleneck?
- What happens if this dependency is unavailable for 30 minutes?
- Can this operation be safely retried?
- What is the system of record?
- Where is authorization enforced?
- How is data deleted or corrected?
- How do you deploy and roll back this change?
- What would you monitor and alert on?
- What is the main cost driver?
- What alternative did you reject and why?
- What evidence would make you change the design?

## 10. Project-story preparation: explain experience accurately

Use a consistent structure:

- **Context:** client domain, users, business problem and constraints.
- **Your role:** what you personally owned versus what the wider team delivered.
- **Architecture:** components, data flow, identity and integration boundaries.
- **Decision:** why the selected design was appropriate.
- **Implementation:** what you personally designed, coded, configured or reviewed.
- **Challenge:** one concrete technical or delivery problem.
- **Outcome:** measured result if known; otherwise describe the delivered capability without inventing metrics.
- **Learning:** what you would improve next.

### Story 1 — Enterprise integration platform

Prepare to explain API strategy, APIM policies, Logic Apps versus Functions, Service Bus versus Event Grid, managed identity, Key Vault, retry/idempotency, monitoring, partner failures and deployment governance.

### Story 2 — Insurance knowledge assistant

Prepare to explain document ingestion, extraction, chunking, PostgreSQL/pgvector, embedding generation, similarity retrieval, metadata and authorization filtering, LangGraph workflow orchestration, citations, evaluation and PII controls. Be ready to distinguish prototype, pilot and production scope.

### Story 3 — Claims document intelligence

Prepare to explain document classification, information extraction, business-rule validation, exception handling, human review, secure LLM calls, PII masking and how the workflow integrates with the claims platform. State clearly which capabilities were implemented and which were evaluated.

### Story 4 — Finance knowledge assistant

Prepare to explain Azure AI Search, keyword/BM25 and vector/hybrid retrieval, invoice/contract corpus, access control, finance-data protection, source citations and freshness.

### Story 5 — Agent and MCP prototypes

Prepare to explain the problem that required tool connectivity, the MCP client/server boundary, tool schemas, authentication, read/write separation, prompt-injection risks, audit, and why a prototype is not equivalent to a production-grade agent platform.

## 11. Practical architecture exercises

Use these as design assignments. Draw a context diagram, container diagram, sequence diagram and failure-mode view for each.

1. **Claims intake:** 400+ daily claims, multiple document types, extraction, validation and human review. Identify peak volume rather than assuming daily average is peak.
2. **Underwriting knowledge assistant:** policy and risk documents, access-aware retrieval, citations, freshness and audit.
3. **Finance assistant:** invoice/contract search, exact identifiers, hybrid retrieval, tenant security and source references.
4. **Partner integration hub:** API onboarding, throttling, durable messaging, retries, schema evolution and partner outages.
5. **Agentic backlog assistant:** read-only analysis, prioritization recommendations, human-approved write actions and audit.
6. **Multi-region customer API:** availability target, data residency, replication, failover, RTO/RPO and consistency trade-offs.

For each exercise, produce:
- Requirements and assumptions.
- NFR table.
- C4 context and container diagrams.
- Main request/event sequence.
- Data model and ownership.
- Identity and threat model.
- Failure-mode analysis.
- Capacity and cost estimate.
- ADRs for three major decisions.
- Test strategy and operational dashboard.

## 12. Final architect readiness checklist

- [ ] Can explain the business problem before naming technologies.
- [ ] Can translate vague NFRs into measurable targets.
- [ ] Can draw a clear context, container and sequence diagram.
- [ ] Can explain sync versus async and command versus event.
- [ ] Can reason about retries, idempotency, outbox, DLQ and sagas.
- [ ] Can justify Azure service boundaries and alternatives.
- [ ] Can explain RAG ingestion, retrieval, evaluation and authorization.
- [ ] Can distinguish deterministic workflows from agentic behaviour.
- [ ] Can secure tools and data outside the model prompt.
- [ ] Can discuss observability, rollout, rollback, DR and cost.
- [ ] Can explain trade-offs and failure scenarios without overclaiming.
- [ ] Can clearly separate personal implementation, team delivery, POC and production experience.

## Related detailed topic files

- [System Design and Software Architecture](System-Design-and-Software-Architecture.md)
- [Azure and Cloud](Azure-and-Cloud.md)
- [RAG and AI Search](RAG-and-AI-Search.md)
- [AI Agents and Multi-Agent Systems](AI-Agents-and-Multi-Agent-Systems.md)
- [Generative AI and LLMs](Generative-AI-LLMs.md)
- [Security, Authentication and Privacy](Security-Authentication-and-Privacy.md)
- [Reliability and Observability](Reliability-and-Observability.md)
- [.NET and Application Development](.NET-and-Application-Development.md)
- [Interview Preparation](Interview-Preparation.md)
