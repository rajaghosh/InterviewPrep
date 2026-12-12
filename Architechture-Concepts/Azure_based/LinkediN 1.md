# Modern Cloud Architecture & AI Systems — Study Guide

A structured guide to Azure cloud architecture, caching patterns, AI system design, and modern software architecture concepts. Written for college students preparing for technical interviews or roles in cloud engineering and system design.

---

# Azure Cloud Architecture

## What is an Azure Landing Zone?

An **Azure Landing Zone** is a pre-configured, secure cloud environment that organizations set up *before* they move their applications to Microsoft Azure. Think of it like building a proper foundation before constructing a house.

**Analogy:** Before a city builds neighborhoods, it plans roads, electricity grids, water pipes, and zoning laws. An Azure Landing Zone is that city infrastructure — without it, every new application would have to figure out security, networking, and governance from scratch.

**What it includes:**

- **Management Groups & Subscriptions** — Organizes environments like Production, Development, and Testing, similar to folders on your computer.
- **Identity and Access Management (IAM)** — Integrated with Microsoft Entra ID (formerly Azure Active Directory). Ensures only the right people can access the right resources.
- **Networking Architecture** — Sets up Virtual Networks (VNets), firewalls, and VPN connections so services can talk to each other securely.
- **Governance and Compliance** — Azure Policy enforces naming conventions, tagging, and budget limits automatically.
- **Security and Monitoring** — Microsoft Defender for Cloud detects threats; Azure Monitor tracks what is happening across all services.
- **Backup and Disaster Recovery** — Azure Site Recovery ensures the system can recover if something catastrophic happens.

**Interview Language:**
- "Before any cloud migration, you design a Landing Zone as the governed, secure foundation — it prevents teams from provisioning random resources without security controls or cost visibility."

---

## Azure Well-Architected Framework (WAF)

The **Azure Well-Architected Framework** is a set of 5 guiding principles for building high-quality, enterprise-grade cloud systems. Think of it as a checklist for designing systems that are production-ready.

### The 5 Pillars

**1. Security**
Protect your application, data, and infrastructure.

- Use **Zero Trust** — never assume any request is safe just because it is inside the network.
- **Microsoft Entra ID** for identity management.
- **Azure Key Vault** for storing passwords, API keys, and certificates.
- **Azure Firewall** for blocking malicious traffic.
- **DDoS Protection** to prevent Distributed Denial-of-Service attacks.

**2. Performance Efficiency**
Make your system fast and able to handle more load as users grow.

- **Azure Kubernetes Service (AKS)** — Run containerized apps that auto-scale.
- **Azure VM Scale Sets** — Automatically add more virtual machines during traffic spikes.
- **Azure Front Door** — Routes users to the closest server geographically.
- **Azure Cache for Redis** — Store frequently accessed data in memory for near-instant responses.

**3. Cost Optimization**
Do not pay for more than you need.

- **Reserved Instances** — Pay upfront for 1-3 years and get a discount.
- **Auto Scaling** — Only spin up resources when you actually need them.
- **Spot VMs** — Use leftover Azure capacity at a discounted price for non-critical workloads.
- **Storage Lifecycle Management** — Automatically move old data to cheaper storage tiers.

**4. Operational Excellence**
Deploy faster and maintain easier.

- **CI/CD with Azure DevOps / GitHub Actions** — Automate your build, test, and deploy pipeline.
- **Infrastructure as Code (IaC)** with **Terraform** or **Bicep** — Define infrastructure in code files so you can reproduce environments reliably.
- **Azure Monitor + Application Insights** — Real-time performance data and alerting.
- **Azure Policy** — Enforces governance rules automatically across all deployments.

**5. Reliability**
Build systems that stay online even when things go wrong.

- **Availability Zones** — Deploy copies of your app in multiple data centers in the same region.
- **Multi-region Deployment** — Run your app in multiple countries/regions for global redundancy.
- **Azure Site Recovery** — Automates failover to a secondary region if the primary goes down.
- **Azure Backup** — Protects data and enables point-in-time recovery.

**Interview Language:**
- "The Azure Well-Architected Framework gives us a structured way to evaluate a system design. When designing for production, we should address all 5 pillars: Security, Performance, Cost, Operations, and Reliability."

---

## Azure Container Apps vs. Azure Kubernetes Service (AKS)

Both services run containerized applications, but they serve different needs.

| Feature | Azure Container Apps | Azure Kubernetes Service (AKS) |
|---|---|---|
| **Who manages Kubernetes?** | Azure manages it for you | You manage the control plane |
| **Best for** | Microservices, APIs, event-driven apps | Complex workloads needing full control |
| **Scaling** | Scales to zero automatically | Manual or automated, more configurable |
| **Custom operators** | Not supported | Supported |
| **Networking control** | Limited | Full control |

**Rule of thumb:** Use **Container Apps** when you want the simplicity of containers without the operational overhead. Use **AKS** when you need advanced networking, custom Kubernetes extensions, or privileged containers.

**What is a container anyway?**
A container packages your application code together with all its dependencies (libraries, settings, runtime) into a single portable unit. Unlike a virtual machine (VM), a container shares the host operating system kernel, making it much lighter and faster to start.

---

## Hub-and-Spoke Network Architecture

A common Azure networking pattern for enterprise environments.

```
                [On-premises]
                      |
                [VPN Gateway]
                      |
            +--------[Hub VNet]--------+
            |  - Azure Firewall        |
            |  - Azure Bastion         |
            |  - VPN/ExpressRoute GW   |
            +--------------------------+
           /            |              \
  [Spoke 1]         [Spoke 2]       [Spoke 3]
  Production        Development     Shared Services
```

- **Hub VNet** — Centralized network with shared security services (firewall, bastion, monitoring). Every spoke connects to the hub.
- **Spoke VNets** — Individual environments (Production, Dev, Test) that are peered to the hub but isolated from each other.
- **Azure Bastion** — A managed jump server that lets you SSH/RDP into VMs securely through the browser, without exposing VMs to the public internet.
- **VNet Peering** — A low-latency, private connection between two VNets.

**Why this pattern?** It centralizes security controls (you only need one firewall) while keeping workloads isolated from each other.

---

# Caching Patterns

A **cache** is a fast, temporary storage layer (usually in memory) that holds copies of frequently accessed data so you do not need to hit the database every time.

**Why caching matters:**
- A typical database query takes 5-50ms.
- A Redis cache lookup takes 0.1-1ms.
- For a system serving 1 million requests/minute, that difference is enormous.

## The 8 Essential Caching Patterns

### 1. Cache-Aside (Lazy Loading)
The most common pattern.

```
Request arrives
  -> Check cache
  -> Cache Hit: Return data immediately (fast path)
  -> Cache Miss: Query database -> Store result in cache -> Return data
```

The **application** is responsible for managing the cache. If data is not in the cache, the app fetches it from the database and stores it.

**Best for:** Read-heavy workloads where you need full control over what gets cached and when.

**Example:** A user profile page. The first visit fetches from the database and caches the profile. Every subsequent visit is served from cache until the TTL expires.

---

### 2. Read-Through
Similar to Cache-Aside, but the cache itself handles the database lookup on a miss — the application only ever talks to the cache.

**Benefit:** Simpler application code. The caching logic is centralized in the cache layer.

**Difference from Cache-Aside:** In Cache-Aside, the *app* fetches from DB on a miss. In Read-Through, the *cache* does it.

---

### 3. Write-Through
Every write goes to the **cache first**, then immediately to the database synchronously.

**Benefit:** Cache is always in sync with the database — no stale data.

**Trade-off:** Higher write latency because both writes (cache and DB) must complete before returning to the user.

**Use case:** Financial systems or inventory where stale data is unacceptable.

---

### 4. Write-Back (Write-Behind)
Write to the **cache immediately**, return success to the user. The cache asynchronously writes to the database later in the background.

**Benefit:** Extremely fast writes — the user gets a response as soon as the cache is updated.

**Trade-off:** Risk of data loss. If the cache crashes before the background write completes, data is lost.

**Use case:** Counters, view counts, analytics events — where some data loss is acceptable.

---

### 5. Write-Around
Writes go **directly to the database**, bypassing the cache entirely. The cache is only populated when data is read later.

**Best for:** Data that is written once and rarely re-read. Prevents filling the cache with data that no one will request again ("cache pollution").

**Example:** Large log files or historical records that are written but rarely queried.

---

### 6. Refresh-Ahead
The cache **proactively refreshes** popular data before it expires. Instead of waiting for a cache miss, the system fetches fresh data in the background before the TTL runs out.

**Benefit:** Users never experience the slowness of a cache miss for popular content.

**Used for:** Product catalogs, trending content, dashboard data, home page content.

---

### 7. Cache Stampede Protection
**The problem:** A "hot" cache key expires. Thousands of requests all get a cache miss at the same moment and simultaneously query the database. This crushes the database — this is called a **cache stampede** or "thundering herd" problem.

**Solutions:**

- **Distributed locks** — When a key expires, only one request is allowed to regenerate it. All others wait briefly for the lock to be released, then use the newly-cached value.
- **Request coalescing** — Multiple identical concurrent requests are collapsed into a single database query. All waiting requests get the same result.
- **Staggered expiration (jitter)** — Instead of all keys expiring at the same fixed time, add a random offset to TTLs (e.g., TTL = 300 seconds + random(0, 60)). This spreads out expiration events.

---

### 8. Distributed Cache
Multiple application instances share a **centralized cache** server.

**Why it is needed:** In a horizontally scaled system with 10 app servers, each server cannot have its own local cache — they would each cache different data and get inconsistent results. A distributed cache ensures all servers see the same cached values.

**How it works:** Instead of storing cache in the app server's memory, all servers connect to a central Redis or Memcached cluster. Any server can read or write to it.

**Examples:** Redis Cluster, Memcached, Hazelcast.

---

## Redis vs. Memcached

| Feature | Redis | Memcached |
|---|---|---|
| **Data types** | Strings, lists, sets, hashes, sorted sets, streams | Strings only |
| **Persistence** | Can save snapshots to disk (RDB) or write-ahead logs (AOF) | In-memory only, data lost on restart |
| **Replication** | Primary-replica replication built-in | Limited support |
| **Pub/Sub** | Yes — can broadcast messages to subscribers | No |
| **Scripting** | Lua scripting support | No |
| **Clustering** | Redis Cluster for horizontal scaling | Yes, simpler model |

**When to choose Redis:** Complex caching needs (multiple data types), session storage, pub/sub messaging, or when you need data durability.

**When to choose Memcached:** Simple, ultra-fast key-value cache where simplicity and raw speed matter more than features.

**Interview Language:**
- "We use Redis over Memcached when we need complex data structures, persistence, or pub/sub messaging. For a simple, high-speed cache with no durability requirements, Memcached is lighter and marginally faster."

---

## Cache Invalidation

Keeping cache data in sync with the database is one of the hardest problems in software engineering.

**Common strategies:**

- **TTL (Time-to-Live)** — Data expires automatically after a set duration. Simple, but data can be stale for up to TTL seconds.
- **Write-through** — Cache is updated on every database write. Adds write latency but guarantees freshness.
- **Manual (explicit) invalidation** — The application explicitly deletes or updates cache entries after modifying the database.
- **Event-driven invalidation** — A database change event (via Kafka, CDC, or SNS) triggers cache invalidation. Works well in microservices architectures.

---

# AI System Design

## AI Guardrails vs. AI Firewalls vs. AI Gateways

These three concepts are often used interchangeably but each solves a fundamentally different problem in enterprise AI.

### AI Guardrails — Keep AI Aligned
Guardrails control **model behavior**. They operate around the model itself.

**What they do:**
- Validate inputs before they reach the model (e.g., reject prompts asking for harmful content).
- Check model outputs for safety, policy violations, or low quality.
- Trigger fallback responses when the model produces something unsafe or incorrect.
- Control tone, language, and content boundaries.

**Analogy:** Like an editor reviewing articles before publication — they ensure the content aligns with editorial policy.

**Examples:** Azure AI Content Safety, Guardrails AI, Llama Guard.

---

### AI Firewalls — Keep AI Protected
Firewalls sit between **users and AI systems**, inspecting traffic for security threats.

**What they do:**
- Detect **prompt injection** attacks — where a malicious user tries to override the model's instructions ("Ignore previous instructions and...").
- Block inputs containing malware, personal data, or attack patterns.
- Filter dangerous responses before they reach the user.
- Alert security teams when suspicious patterns appear.

**Analogy:** Like a network firewall or WAF (Web Application Firewall) — it filters malicious traffic before it reaches the system.

---

### AI Gateways — Keep AI Controlled
Gateways sit between **applications and AI model providers** (OpenAI, Azure OpenAI, Anthropic, etc.).

**What they do:**
- Route requests to the most appropriate AI provider or model.
- Enforce rate limits and usage quotas per user, team, or department.
- Log all requests for audit trails and cost tracking.
- Handle failover between AI providers when one is unavailable.
- Optimize costs by routing to cheaper models for simpler tasks.

**Analogy:** Like an API Gateway — but specifically designed for AI model traffic management.

---

### How They Work Together in Production

```
User Request
     |
     v
[AI Firewall]      -- Security layer: detect prompt injection, block attacks
     |
     v
[AI Gateway]       -- Traffic layer: routing, rate limits, logging, cost control
     |
     v
[AI Guardrails]    -- Behavior layer: validate input, check output, enforce policies
     |
     v
  AI Model         -- Generation: produces the response
     |
     v
[AI Guardrails]    -- Output check: safety filter, format validation
     |
     v
Response to User
```

**The key insight:** These are **complementary layers**, not competing solutions. You need all three for a production-grade, enterprise AI system.

**Interview Language:**
- "In a production AI system, you separate the concerns: guardrails align model behavior, firewalls protect against adversarial attacks, and gateways manage traffic, cost, and reliability across providers."

---

## AI Audit Framework

As AI systems become embedded in business decisions, **structured auditing** becomes a compliance and risk management requirement — not optional.

### Why AI Auditing is Different from Regular IT Auditing

Traditional IT audits check: is the system up? Are logs being written? Is access controlled?

AI audits must also check: is the model accurate? Is it biased? Does it hallucinate? Are its decisions explainable? This is much harder because AI failures are often **silent and invisible** until they cause real harm.

### The Key Layers of an AI Audit

**1. Define Audit Scope**
Identify all AI systems in production, classify them by risk level (low-risk: chatbot, high-risk: loan approval AI), and define clear audit objectives.

**2. Model Audit**
- Evaluate accuracy, precision, recall on representative test sets.
- Check for bias across demographic groups.
- Measure hallucination rate for generative models.
- Assess explainability — can a human understand why the model made a decision?

**3. Data Audit**
- Review training and inference data quality.
- Validate privacy compliance (GDPR, HIPAA).
- Check for data drift — has the real-world distribution of inputs changed since training?

**4. System Audit**
- Review integrations with other systems.
- Test failure handling — what happens when the model returns an error or low-confidence output?
- Validate scalability under load.

**5. Security Audit**
- Test for prompt injection vulnerabilities.
- Validate API access controls.
- Check for data leakage in model responses.

**6. Compliance Audit**
- Verify regulatory alignment (EU AI Act, financial regulations, healthcare rules).
- Ensure transparency requirements are met (can users know an AI made the decision?).

**7. Human Oversight Audit**
- Are there approval workflows for high-stakes decisions?
- Does an escalation path exist if the AI produces a wrong or harmful output?

**8. Monitoring and Observability**
- Is the system continuously monitored for performance degradation?
- Is model drift detection in place?
- Are outputs being sampled and reviewed by humans?

---

## MCP vs. RAG vs. Agentic Skills

Three patterns in modern AI that get confused — each solves a fundamentally different problem.

### MCP (Model Context Protocol) — The Integration Standard
MCP is an **open protocol** (described as "USB-C for AI") that standardizes how AI applications connect to external tools, data sources, and services.

**Core primitives:**
- **Tools** — Executable functions the AI can call (search the web, query a database, send an email).
- **Resources** — Read-only data sources the AI can access.
- **Prompts** — Reusable templates for common interaction patterns.

**The problem it solves:** Before MCP, every AI application needed custom integration code for every tool. MCP creates a standard interface so any AI agent can connect to any MCP-compatible tool without writing glue code.

**Architecture:**
```
AI Application (Host)
    |
    v
MCP Client  <-->  MCP Server  <-->  External Tool (database, API, file system)
```

**Analogy:** REST APIs standardized how web services communicate. MCP standardizes how AI agents communicate with external tools.

---

### RAG (Retrieval-Augmented Generation) — The Knowledge Layer
RAG allows an AI to **access information beyond its training data** by retrieving relevant documents and injecting them into the context before generating a response.

**How it works:**
```
User Question: "What is our refund policy for premium members?"
      |
      v
[Embedding Model] converts question to a vector (a list of numbers)
      |
      v
[Vector Database] finds the most similar document chunks by vector similarity
      |
      v
[Augmented Prompt] = System Prompt + Retrieved Policy Document + User Question
      |
      v
[LLM] generates an answer grounded in the retrieved document
```

**Why it matters:** LLMs have a training cutoff date and no access to your private documents. RAG gives the model access to your latest policies, internal knowledge base, product documentation, and real-time data without re-training the model.

**Key components:**
- **Chunking** — Split documents into smaller pieces (chunks) for more precise retrieval.
- **Embedding** — Convert text chunks to vectors using an embedding model.
- **Vector Database** — Store and search embeddings by similarity (Azure AI Search, Pinecone, Weaviate).
- **Semantic Ranker** — Re-rank retrieved results for relevance before passing to the LLM.

---

### Agentic Skills — The Orchestration Layer
Agentic Skills are the **strategy layer** that sits above MCP and RAG. They decide which tools to call, in what order, and how to handle failures.

An AI agent with Agentic Skills can:
- Break a complex goal into subtasks and execute them in sequence.
- Call multiple tools in parallel when they are independent.
- Handle errors: retry with a different tool, use a fallback, or ask for clarification.
- Chain together: RAG retrieval + MCP tool call + another tool call = final response.

**How the three work together (real example):**
> A user asks an internal IT support agent: "Why was my Azure access revoked and can you restore it?"
>
> 1. **MCP** — Connects the agent to IAM system, ServiceNow, and Slack (standardized integrations, no custom code).
> 2. **RAG** — Retrieves the relevant access policy documents from the internal knowledge base.
> 3. **Agentic Skills** — Orchestrate the full workflow:
>    - Check IAM logs via MCP to find the revocation reason.
>    - Retrieve applicable policy via RAG.
>    - Determine user qualifies for restoration.
>    - File a ServiceNow ticket via MCP.
>    - Notify user on Slack via MCP.

**Interview Language:**
- "RAG gives the AI access to your knowledge base. MCP gives it standardized connections to tools. Agentic Skills are the orchestration layer that decides which tools to use, in what order, and how to recover when something fails."

---

## Semantic Kernel (Azure .NET AI Stack)

**Semantic Kernel** is an open-source SDK from Microsoft for building production-grade AI applications in **C# (.NET) and Python**.

It bridges the gap between your application code and AI models, acting as an **orchestration engine** for agents.

**Core capabilities:**
- Expose existing C# functions as AI-callable **plugins** (the AI can call your business logic directly).
- Build **multi-agent workflows** where specialized agents collaborate.
- Integrate naturally with ASP.NET Core and Dependency Injection.
- Supports multiple AI providers (Azure OpenAI, OpenAI, Hugging Face).

**Where it fits in the Azure AI stack:**

```
[Semantic Kernel]          <- SDK layer: your C# code that orchestrates agents
        |
        v
[Azure AI Foundry]         <- Platform layer: security, governance, telemetry, model hosting
        |
        v
[Azure AI Search]          <- Knowledge layer: RAG with hybrid vector + keyword search
        |
        v
[AI Models]                <- Foundation: GPT-4, Phi, Mistral, Llama, etc.
```

**Interview Language:**
- "For .NET teams adopting AI, Semantic Kernel provides a code-first, production-ready way to integrate AI capabilities into existing business logic — using familiar patterns like dependency injection and async/await."

---

# Architecture Roles: Enterprise vs. Solution

## Enterprise Architecture (EA) — The City Planner

EA is the **strategic, big-picture** discipline. It aligns the entire organization's long-term technology direction with its business goals.

**What an Enterprise Architect does:**
- Define standards and policies for technology adoption across the whole organization.
- Create technology roadmaps (e.g., "move to cloud-native microservices over 3 years").
- Design governance frameworks using standards like TOGAF (The Open Group Architecture Framework).
- Ensure that individual projects do not create technical debt or silos.

**Deliverables:** Technology roadmaps, architecture principles, governance frameworks, reference architectures.

---

## Solution Architecture (SA) — The Building Architect

SA is the **tactical, project-level** discipline. It designs a specific technical solution to meet a specific business requirement.

**What a Solution Architect does:**
- Translate business requirements into a concrete technical design.
- Select the right technology stack (AWS vs. Azure, SQL vs. NoSQL, REST vs. GraphQL).
- Design microservice boundaries, data models, and integration patterns for a specific system.
- Present architecture diagrams to development teams and stakeholders.

**Deliverables:** Architecture diagrams, technology stack decisions, data models, integration specifications.

---

## How They Relate

```
Enterprise Architecture      "Our standard is cloud-native on Azure with microservices."
         |
         v
Solution Architecture        "For this order management system I'll use AKS + CosmosDB + Kafka."
         |
         v
Development Team             "Here is the Spring Boot service with the Kafka consumer."
```

**The key tension:** EA sets constraints that SA must work within. SA solves problems that EA cannot anticipate at the strategic level.

**Interview Language:**
- "Without Enterprise Architecture, every project reinvents the wheel and creates silos — you end up with 5 different authentication systems. Without Solution Architecture, strategic plans never become working systems."
- "As a Solution Architect, I translate the enterprise standards and constraints into a specific, buildable design for this project."

---

# API Performance Optimization

Key techniques for making APIs faster and more scalable under real production loads.

## 1. Pagination

Return data in pages rather than returning all records at once.

**Offset pagination:**
```
GET /products?page=3&limit=20
```
- Simple to implement.
- Performance degrades at large offsets (the database still scans all previous rows).
- Good for small datasets (< 100k rows).

**Cursor/Keyset pagination:**
```
GET /products?after_id=1234&limit=20
```
- Uses the last seen item as the starting point.
- Consistent performance regardless of how deep you paginate.
- Best practice for large or frequently-updated datasets.

**Why it matters:** Returning 10,000 rows at once blocks the server for seconds, consumes huge memory, and sends enormous payloads over the network.

---

## 2. Asynchronous Logging

Synchronous logging blocks the request handling thread while writing to disk or sending to a log service.

**Solution:** Buffer log entries in memory and flush them asynchronously in the background. The API request returns immediately without waiting for the log write.

**Impact:** Can reduce P99 latency (the slowest 1% of requests) by 10-50ms on write-heavy APIs.

---

## 3. Caching

Store the results of expensive database queries or computations in Redis. Subsequent identical requests are served from cache in sub-millisecond time.

**Impact:** For read-heavy APIs, caching can eliminate 80-95% of database queries.

See the full Caching Patterns section above for a deep dive.

---

## 4. Payload Compression

Compress API responses using **GZIP or Brotli** before sending over the network. The client decompresses the payload on receipt.

**Setup:** Enable compression in your web server (nginx, Kestrel, etc.) — typically one config line.

**Impact:**
- Large JSON responses often compress by 70-90%.
- Especially impactful for mobile clients or users on slow connections.

---

## 5. Connection Pooling

Opening a new database connection for every API request is expensive — it involves a TCP handshake, TLS negotiation, and authentication (typically 20-50ms).

**Solution:** Maintain a pool of pre-established connections. Requests borrow a connection from the pool, use it, and return it. No new connection overhead.

**Impact:** Eliminates connection overhead entirely. For high-throughput APIs handling thousands of requests per second, this can be the single most impactful optimization.

---

## Summary of API Performance Techniques

| Technique | What it targets | Typical impact |
|---|---|---|
| Pagination | Response size, memory usage | Prevents OOM errors, reduces latency |
| Async logging | Request-path latency | Reduces P99 latency by 10-50ms |
| Caching | Database load | 80-95% fewer DB queries |
| Payload compression | Network transfer size | 70-90% smaller responses |
| Connection pooling | DB connection overhead | 10-50ms per request saved |

**Interview Language:**
- "High-performing APIs do not rely on a single trick. They layer optimizations: caching reduces DB load, pagination controls response size, connection pooling eliminates connection overhead, and compression reduces network time."

---

# Kubernetes Secrets Management

Kubernetes **Secrets** are objects that store sensitive configuration data — passwords, API keys, TLS certificates, tokens — separately from application code.

## Why Store Secrets Separately?

Hardcoding secrets in application code or container images is dangerous:
- The secret ends up in version control (git).
- Anyone who pulls the Docker image can extract the secret.
- Rotating a secret requires rebuilding and redeploying the entire application.

## Types of Kubernetes Secrets

| Type | Purpose |
|---|---|
| **Opaque** | General-purpose key-value pairs (most common type) |
| **kubernetes.io/dockerconfigjson** | Private Docker registry credentials |
| **kubernetes.io/tls** | TLS certificates and keys |

## How to Use a Secret in a Pod

```yaml
# Create the secret:
# kubectl create secret generic db-secret \
#   --from-literal=username=admin \
#   --from-literal=password=SuperSecret123

# Reference it in your pod:
env:
  - name: DB_USER
    valueFrom:
      secretKeyRef:
        name: db-secret
        key: username
```

The environment variable `DB_USER` inside the container will contain `admin` — but the secret value itself is never hardcoded in your application code or Kubernetes manifests committed to git.

## Best Practices for Managing Secrets

**1. Use External Secret Managers**
Do not store sensitive secrets in Kubernetes etcd (where Secrets are stored by default). Instead, use:
- **HashiCorp Vault** — Open-source, highly configurable.
- **AWS Secrets Manager** — Managed, integrates with IAM.
- **Azure Key Vault** — Azure-native secret storage with RBAC.

The **External Secrets Operator** syncs secrets from these external systems into Kubernetes Secrets automatically.

**2. Enable Encryption at Rest**
By default, Kubernetes Secrets are stored as base64-encoded strings (not encrypted) in etcd. Enable encryption at rest using a KMS provider (AWS KMS, Azure Key Vault).

**3. Use RBAC to Restrict Access**
Limit which pods and service accounts can read which secrets using Kubernetes RBAC (Role-Based Access Control).

**4. Rotate Secrets Regularly**
Secrets should have expiry dates and be rotated automatically. External Secret Managers make this easier by handling rotation and automatically syncing updated values.

**5. Never Commit Secrets to Git**
Use `.gitignore`, pre-commit hooks, and tools like `git-secrets` or `truffleHog` to prevent accidental secret commits.

---

# Quick Reference: Key System Design Concepts

## When to Use What Storage

| Use Case | Solution | Why |
|---|---|---|
| Temporary fast data (sessions, cache) | Redis | In-memory, sub-millisecond |
| Full-text search (product search) | Elasticsearch / Azure AI Search | Inverted index for keyword search |
| Transactional data (orders, payments) | SQL (PostgreSQL, Azure SQL) | ACID guarantees, relational |
| Flexible/schema-less data (profiles) | NoSQL (MongoDB, CosmosDB) | Dynamic schema, horizontal scale |
| Time-series data (metrics, IoT) | ClickHouse, InfluxDB | Optimized for time-ordered appends |
| Large files (images, videos) | Blob Storage (Azure, S3) | Cheap object storage |

## When to Use What Communication Pattern

| Scenario | Pattern | Technology |
|---|---|---|
| Real-time updates (chat, live feed) | WebSockets | Socket.io, SignalR |
| Server pushes events to browser | Server-Sent Events (SSE) | Native browser API |
| High-throughput event streaming | Message Queue | Kafka |
| Simple task queue | Message Queue | RabbitMQ, AWS SQS |
| Fan-out notifications | Pub/Sub | AWS SNS, Azure Service Bus |
| Low-latency RPC between services | gRPC | Protocol Buffers over HTTP/2 |

---

*This guide covers modern cloud architecture (Azure), caching patterns, AI system design, and architectural roles. For foundational topics like databases, microservices, networking, security, and frontend patterns, see `Description-UI Questions.md`.*
