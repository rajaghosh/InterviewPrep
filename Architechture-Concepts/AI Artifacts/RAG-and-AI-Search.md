# RAG and AI search

> Consolidated from 9 source document(s). Each source is retained in full below, including repeated material and diagrams. Exact duplicates and likely topic overlap are recorded in `Duplicate-Context-Register.md`.



## Topic orientation

Knowledge ingestion, chunking, embeddings, indexing, retrieval strategies, grounding, evaluation and production RAG.

**How to use this file:** Start with the overview diagram, then use the contents list to navigate the source documents. Original source sections are retained below; where a source required recovery, it is included in a clearly labelled verbatim preservation supplement. Repeated material is intentionally retained rather than silently discarded.

## Architecture and interview companion
For expanded diagrams, detailed sequences, end-to-end case studies and architect-level interview practice, see [Advanced Architecture Deep Dives and Case Studies](Advanced-Architecture-Deep-Dives-and-Case-Studies.md).


For a complete production RAG architecture, ingestion/retrieval design, evaluation matrix, security controls and RAG interview questions, see [Architecture Design and Interview Companion](Architecture-and-Interview-Companion.md).

### Topic map (editorial navigation diagram)

The diagram below is an added navigation aid. It summarizes the broad relationships between concepts in this topic; it does not replace or reinterpret the detailed diagrams embedded in the original sources.

```mermaid
flowchart TD
  S[Knowledge sources] --> I[Ingestion]
  I --> X[Extraction and normalization]
  X --> C[Chunking and metadata]
  C --> E[Embedding generation]
  E --> VI[Vector index]
  C --> KI[Keyword index]
  Q[User query] --> QR[Query processing]
  QR --> RET[Hybrid retrieval]
  VI --> RET
  KI --> RET
  RET --> RR[Filtering / reranking]
  RR --> CTX[Grounded context]
  CTX --> LLM[LLM response]
  LLM --> A[Answer with source references]
```

**Related topics:** [Generative AI and LLMs](Generative-AI-LLMs.md) · [AI Agents](AI-Agents-and-Multi-Agent-Systems.md) · [Azure and Cloud](Azure-and-Cloud.md) · [Security](Security-Authentication-and-Privacy.md)

---

## Contents

- [Agentic-Search-Azure-AI-Search-Complete-Guide.md](#document-001)
- [consolidated_backup_20260705_012106/azure-ai-search-rag.md](#document-002)
- [consolidated_backup_20260705_012106/rag-concept-to-production.md](#document-003)
- [deduplication_original_backup_20260705_012106/Agentic-RAG-Azure-AI-Search.md](#document-004)
- [deduplication_original_backup_20260705_012106/Azure-AI-Foundry-RAG-Complete-Guide.md](#document-005)
- [deduplication_original_backup_20260705_012106/Azure-AI-Search-Complete-Guide.md](#document-006)
- [deduplication_original_backup_20260705_012106/RAG-React-Express-Production-Guide.md](#document-007)
- [deduplication_original_backup_20260705_012106/RAG-Retrieval-Augmented-Generation-Explained.md](#document-008)
- [RAG-10-Core-Terms-Complete-Guide.md](#document-009)

---

<a id="document-001"></a>
## Source: `Agentic-Search-Azure-AI-Search-Complete-Guide.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Agentic Search with Azure AI Search, .NET, and Microsoft Foundry

> **Sources:** [Microsoft Foundry Discussion #254](https://github.com/orgs/microsoft-foundry/discussions/254), [Azure AI Search RAG Overview](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)
> **Author:** Talles Valiatti (Series Part 3)
> **Last Updated:** July 2026

---

## Table of Contents

1. [What is Agentic Search?](#1-what-is-agentic-search)
2. [Core Architecture](#2-core-architecture)
3. [Key Components and Services](#3-key-components-and-services)
4. [How It Works — Technical Deep Dive](#4-how-it-works--technical-deep-dive)
5. [Classic RAG vs Agentic Retrieval Comparison](#5-classic-rag-vs-agentic-retrieval-comparison)
6. [Content and Data Preparation](#6-content-and-data-preparation)
7. [Security and Governance](#7-security-and-governance)
8. [Getting Started with C# / .NET](#8-getting-started-with-c--net)
9. [Interview Q&A Cheatsheet](#9-interview-qa-cheatsheet)

---

## 1. What is Agentic Search?

Agentic Search is the evolution of traditional Retrieval-Augmented Generation (RAG) where an AI agent — rather than static application code — orchestrates the entire search, reasoning, and decision-making lifecycle. Instead of issuing a single query and returning results, an agent dynamically decides **how, when, and how many times** to query Azure AI Search, treating it as an external tool it can invoke repeatedly until sufficient context is gathered to answer the user's question.

In the context of the Microsoft Foundry + Azure AI Search + .NET stack, agentic search means:

- **Microsoft Foundry** hosts and governs the LLM that acts as the orchestrating brain
- **Azure AI Search** acts as the external search tool the agent calls
- **.NET (C# SDK)** binds the two together via `Azure.Search.Documents` and Microsoft Foundry SDKs

The result is a retrieval system that can decompose complex conversational queries into focused subqueries, execute them in parallel, rank and synthesize results, and provide structured responses with citations — all autonomously.

### Key Value Propositions

| Feature | Description |
|---|---|
| **LLM-driven query planning** | The agent analyzes user intent and generates multiple targeted subqueries automatically |
| **Parallel subquery execution** | Multiple queries run concurrently instead of sequentially, reducing latency |
| **Multi-source knowledge** | Unified query across SharePoint, Blob Storage, databases, and indexed content |
| **Structured responses with citations** | Responses include grounding data, source references, and query activity logs |
| **Conversation context awareness** | Uses dialogue history to resolve ambiguous pronouns and implicit references |
| **Adjustable reasoning effort** | Balance accuracy vs. latency: `minimal` / `low` / `medium` reasoning effort levels |
| **Observable orchestration** | Agent logic is explicit and auditable — not a black box |
| **Foundry IQ integration** | Single knowledge layer endpoint for all agents in the Microsoft Foundry portal |

---

## 2. Core Architecture

```mermaid
flowchart TD
    User(["👤 User\nConversational Query"])
    Agent["🤖 AI Agent\nMicrosoft Foundry\nHosted LLM"]
    QueryPlanner["Query Planner\nDecompose → Subqueries\nConversation Context"]
    SearchTool["Azure AI Search\nExternal Tool\nRegistered with Agent"]
    KnowledgeBase["Knowledge Base\nFounded on Indexes\nKnowledge Sources"]

    subgraph KSources["Knowledge Sources"]
        Blob["Azure Blob\nStorage"]
        SharePoint["SharePoint\nRemote Query"]
        OneLake["OneLake\nFabric Data"]
        Custom["Custom Index\nPush API"]
    end

    subgraph SearchTypes["Search Capabilities"]
        Keyword["Keyword Search\nBM25 Text Matching"]
        Vector["Vector Search\nEmbedding Similarity"]
        Hybrid["Hybrid Search\nKeyword + Vector"]
        Semantic["Semantic Ranking\nMeaning Re-Scoring"]
    end

    Response["Structured Response\nChunks + Citations\nQuery Activity Log"]
    LLMAnswer["🗣️ Final Answer\nGrounded in Sources\nWith References"]

    User --> Agent
    Agent --> QueryPlanner
    QueryPlanner -->|"1..N subqueries"| SearchTool
    SearchTool --> KnowledgeBase
    KnowledgeBase --> KSources
    SearchTool --> SearchTypes
    SearchTypes --> Response
    Response --> Agent
    Agent --> LLMAnswer
    LLMAnswer --> User

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff

    class User,LLMAnswer userNode
    class Agent,QueryPlanner aiNode
    class KnowledgeBase,Blob,SharePoint,OneLake,Custom dataNode
    class SearchTool,Keyword,Vector,Hybrid,Semantic processNode
    class Response outputNode
    class KSources,SearchTypes infraNode
```

### Architecture Pillars

**Pillar 1: Agent Orchestration (Microsoft Foundry)**
- **Foundry-hosted model**: LLM running with enterprise governance (RBAC, audit logging, rate limits)
- **Tool registration**: Azure AI Search registered as a callable tool in the agent's tool manifest
- **Decision loop**: Agent invokes search tool iteratively until stopping criteria are met (confidence threshold, max iterations)
- **Prompt management**: Structured system prompts define agent responsibilities and search decision rules

**Pillar 2: Intelligent Query Planning**
- **Intent decomposition**: Complex questions like "What's our PTO policy for remote workers hired after 2023?" → multiple targeted subqueries
- **Context injection**: Prior conversation turns injected as context so the LLM resolves pronouns ("it", "that policy")
- **Subquery types**: Keyword queries, vector queries, hybrid queries — chosen per subquery based on nature of the fragment

**Pillar 3: Azure AI Search as External Tool**
- **Tool contract**: Agent receives a search function signature, calls it with `query`, `searchType`, `top`, `filter` parameters
- **Result schema**: Returns JSON with `value[]` (chunks), `@search.score`, `@search.rerankerScore`, citation metadata
- **Transparency**: `queryActivityLog` field shows exactly what was searched and why

**Pillar 4: Structured Response Assembly**
- Relevant chunks from parallel subqueries merged and deduplicated
- Semantic re-ranking applied across merged result set
- Grounding payload sent to LLM with token-budget awareness
- Final answer formulated with inline citations `[doc1]`, `[doc2]`

---

## 3. Key Components and Services

| Component | Azure Service | Role |
|---|---|---|
| **AI Agent Runtime** | Microsoft Foundry (AI Foundry portal) | Hosts LLM, manages tool calls, enforces governance |
| **Foundry IQ** | Managed knowledge layer in Foundry | Single endpoint exposing knowledge base to all agents |
| **Search Index** | Azure AI Search | Stores chunked + vectorized content; serves queries |
| **Knowledge Base** | Azure AI Search (preview) | Logical container over one or more knowledge sources |
| **Knowledge Source** | Azure AI Search (preview) | Connector to Blob, SharePoint, OneLake, or custom push |
| **Vectorizer** | Azure OpenAI / Azure AI Vision in Foundry | Converts text/images to embeddings at index and query time |
| **Semantic Ranker** | Azure AI Search built-in | Scores results by semantic meaning using a cross-encoder model |
| **Orchestration SDK** | .NET `Azure.AI.Projects` / `Azure.Search.Documents` | Binds agent ↔ search; manages auth, retries, paging |
| **Embedding Model** | Azure OpenAI `text-embedding-ada-002` or `text-embedding-3-*` | Generates vector representations of chunks and queries |
| **Chunking Pipeline** | Azure AI Search skillsets or built-in | Splits large docs into 512–2048 token chunks with overlap |

### Search Capability Matrix

| Search Type | Algorithm | Best For | Limitation |
|---|---|---|---|
| **Keyword (BM25)** | Term frequency + inverse document frequency | Exact terminology, IDs, product codes | Fails on synonym/paraphrase |
| **Vector** | Approximate Nearest Neighbor (HNSW) | Semantic similarity, multilingual | Misses exact keyword matches |
| **Hybrid** | RRF fusion of BM25 + vector | Most queries — combines recall types | Slightly higher latency |
| **Semantic Ranking** | Cross-encoder re-ranking over top-50 | Re-ordering for relevance over initial recall | Not a retrieval method; post-processing only |
| **Agentic Retrieval** | LLM plans N subqueries → parallel hybrid → semantic | Complex conversational queries, multi-hop reasoning | Requires Foundry or LLM + preview features |

---

## 4. How It Works — Technical Deep Dive

### Agentic Retrieval Pipeline

```mermaid
sequenceDiagram
    participant U as 👤 User
    participant A as 🤖 Agent (Foundry LLM)
    participant QP as Query Planner
    participant S as Azure AI Search
    participant KB as Knowledge Base
    participant LLM as Answer Generator

    U->>A: "What is our WFH policy\nfor engineers post-2024?"
    A->>QP: Analyze intent +\nconversation history
    QP->>A: Subqueries planned:\n1. "work from home policy engineers"\n2. "remote work 2024 update"\n3. "hybrid schedule guidelines"

    par Parallel Execution
        A->>S: Hybrid query: "work from home policy engineers"
        A->>S: Hybrid query: "remote work 2024 update"
        A->>S: Vector query: "hybrid schedule guidelines"
    end

    S->>KB: Route to knowledge sources
    KB-->>S: Chunks from Blob, SharePoint
    S-->>A: Ranked chunks + scores\n+ citation metadata
    A->>A: Merge, deduplicate,\napply semantic ranking
    A->>LLM: Grounding chunks\n(token-budgeted)
    LLM-->>A: Synthesized answer\nwith [doc1], [doc2] citations
    A-->>U: Final answer + sources
```

### Step-by-Step Execution

1. **User query arrives** — The agent receives the natural language query along with conversation history (last N turns).

2. **Query planning** — The LLM (hosted in Microsoft Foundry) reads the query, extracts intent, and decomposes it into 1–5 targeted subqueries. Each subquery has an assigned search type (keyword, vector, or hybrid) based on the nature of the fragment.

3. **Parallel tool invocation** — All subqueries are dispatched concurrently to Azure AI Search via the registered tool. No sequential waterfall.

4. **Knowledge source routing** — Azure AI Search routes each query across indexed content (Blob, OneLake) and remote sources (SharePoint, Bing) based on knowledge source configuration.

5. **Per-subquery ranking** — Each result set undergoes BM25 scoring, vector similarity scoring, and optional semantic re-ranking. Results include `@search.score` (BM25) and `@search.rerankerScore` (semantic).

6. **Merge and deduplicate** — The agent merges all result sets, removes duplicate chunks (same document ID), and applies a final relevance threshold filter.

7. **Token budget enforcement** — The grounding payload is trimmed to fit within the LLM's context window, prioritizing highest-scoring chunks.

8. **Answer synthesis** — The LLM formulates a final answer grounded in the provided chunks. Citations (`[1]`, `[2]`) map to the source documents.

9. **Stopping criteria check** — Agent evaluates whether the answer is complete. If not (confidence below threshold or explicit "I don't know"), it re-queries with refined subqueries (max 3 iterations).

### Agent Decision Loop

```mermaid
flowchart TD
    Start(["Query + History"])
    Plan["Plan Subqueries\nLLM Intent Analysis"]
    Execute["Execute All Subqueries\nParallel Tool Calls"]
    Rank["Merge + Rank Results\nSemantic Re-scoring"]
    Sufficient{"Sufficient\nGrounding?"}
    Refine["Refine Subqueries\nFill Gaps"]
    MaxIter{"Max Iterations\nReached?"}
    Synthesize["Synthesize Answer\nWith Citations"]
    Fallback["Return Partial Answer\nWith Uncertainty Note"]
    Done(["Structured Response\nto User"])

    Start --> Plan
    Plan --> Execute
    Execute --> Rank
    Rank --> Sufficient
    Sufficient -->|"Yes"| Synthesize
    Sufficient -->|"No"| Refine
    Refine --> MaxIter
    MaxIter -->|"No"| Execute
    MaxIter -->|"Yes"| Fallback
    Synthesize --> Done
    Fallback --> Done

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef errorNode   fill:#E81123,stroke:#B30D1A,color:#fff

    class Start userNode
    class Plan,Sufficient,MaxIter aiNode
    class Execute,Rank,Refine processNode
    class Synthesize,Done outputNode
    class Fallback errorNode
```

---

## 5. Classic RAG vs Agentic Retrieval Comparison

| Dimension | Classic RAG | Agentic Retrieval |
|---|---|---|
| **Query strategy** | Single query per user turn | LLM plans 1–5 subqueries per turn |
| **Query execution** | Sequential, single call | Parallel, concurrent calls |
| **Query type** | Hybrid (keyword + vector) | Hybrid per subquery, per intent fragment |
| **Orchestration** | Application code hardcoded | LLM-driven, dynamic |
| **Conversation context** | Manual injection | Native awareness via history parameter |
| **Multi-source access** | Indexers pull from data sources | Knowledge sources + remote SharePoint/Bing |
| **Response format** | Flat JSON result array | Structured with citations + query activity log |
| **Semantic ranking** | Optional, one call | Built-in, applied per merged result set |
| **Latency** | Lower (single call, ~50–200ms) | Higher (LLM planning + parallel calls, ~1–3s) |
| **Complexity** | Lower — fewer components | Higher — requires Foundry/LLM + preview features |
| **Token cost** | Lower (no planning LLM call) | Higher (planning + synthesis LLM calls) |
| **Best for** | Simple factual lookup, existing GA deployments | Complex conversational queries, multi-hop reasoning |
| **GA status** | Generally Available | Preview (as of 2025–2026) |
| **Foundry IQ** | Not integrated | Native endpoint |
| **C# SDK** | `SearchClient.Search<T>()` | `KnowledgeBase.RetrieveAsync()` + agent loop |

**Use Agentic Retrieval when:**
- Building a new chatbot or copilot where accuracy matters more than raw speed
- Queries are conversational, ambiguous, or require multi-hop reasoning
- You need citations and grounding provenance for compliance
- Your knowledge spans multiple sources (SharePoint, Blob, OneLake)

**Use Classic RAG when:**
- Migrating an existing solution — classic RAG is proven and GA
- You need sub-200ms response times and control all query logic
- Simple factual lookups where a single focused query suffices
- Your team needs fine-grained control over ranking and scoring

---

## 6. Content and Data Preparation

### Chunking Strategy

| Document Type | Recommended Chunk Size | Overlap | Reason |
|---|---|---|---|
| Policy documents / HR | 512 tokens | 10% | Preserve complete policy statements |
| Technical docs / READMEs | 1024 tokens | 15% | Allow context around code blocks |
| Legal contracts | 256 tokens | 5% | Precise clause retrieval |
| FAQ pages | Per Q&A pair | None | Each Q&A is a self-contained unit |
| Product pages | 512 tokens | 20% | High sentence boundary variation |

### Content Preparation Pipeline

| Challenge | How Azure AI Search Helps |
|---|---|
| **Large documents** | Auto-chunking via built-in skillset or custom Text Split skill |
| **Multiple languages** | 50+ language analyzers; multilingual vector models |
| **Images and PDFs** | OCR skill, image verbalization, document extraction |
| **Semantic similarity need** | Integrated vectorization (Azure OpenAI, custom endpoint) |
| **Terminology mismatches** | Synonym maps, custom analyzers, semantic ranking |
| **Stale content** | Incremental indexing — change detection on Blob, SharePoint |

### Vectorization Options

```
Azure OpenAI text-embedding-ada-002    → 1536 dimensions, mature, cost-effective
Azure OpenAI text-embedding-3-small    → 1536 dims, better quality, newer
Azure OpenAI text-embedding-3-large    → 3072 dims, best quality, higher cost
Azure AI Vision (multimodal)           → Image + text in unified vector space
Custom endpoint (ONNX, HuggingFace)   → Bring-your-own model for specialized domains
```

---

## 7. Security and Governance

### Security Architecture

```mermaid
flowchart TD
    UserReq(["User Request"])
    EntraID["Microsoft Entra ID\nAuthentication + Identity"]
    RBAC["Azure RBAC\nRole Assignments\nSearch Index Data Reader\nSearch Service Contributor"]
    FoundryGov["Microsoft Foundry\nGovernance Layer\nModel Access Control\nAudit Logging\nRate Limits"]
    SecurityFilter["Security Filter\nDocument-level Trimming\nPermission Metadata"]
    PrivateEndpoint["Private Endpoint\nVNet Integration\nNo Public Exposure"]
    CMK["Customer-Managed Keys\nEncryption at Rest\nAzure Key Vault"]
    AuditLog["Azure Monitor\nDiagnostic Logs\nQuery Audit Trail"]

    UserReq --> EntraID
    EntraID --> RBAC
    RBAC --> FoundryGov
    FoundryGov --> SecurityFilter
    SecurityFilter --> PrivateEndpoint
    PrivateEndpoint --> CMK
    FoundryGov --> AuditLog

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff

    class UserReq userNode
    class FoundryGov aiNode
    class CMK dataNode
    class EntraID,RBAC,SecurityFilter processNode
    class PrivateEndpoint,AuditLog infraNode
```

### Responsible AI Controls

| Control | Description |
|---|---|
| **Content filtering** | Azure AI Foundry content filters block harmful prompts/responses |
| **Grounding enforcement** | Agent instructed via system prompt to only answer from retrieved context |
| **Citation requirement** | Responses must include source references — prevents hallucination |
| **Confidence threshold** | Agent withholds answer if retrieved grounding confidence is below threshold |
| **Iteration limit** | Max 3 query refinement loops — prevents runaway agent behavior |

### Data Security

- **Document-level security trimming**: Filter parameters encode user identity → only authorized documents returned
- **SharePoint remote queries**: Inherit SharePoint permissions natively — no data copying required
- **Indexed Blob/OneLake content**: Entra ID permission metadata stored at index time → enforced at query time
- **Transport**: All API calls TLS 1.2+; management plane via Azure Resource Manager
- **Customer-Managed Keys (CMK)**: Index data encrypted at rest with keys in Azure Key Vault
- **Private endpoints**: Search service and Foundry accessible only from within VNet — no public internet exposure

### Compliance

- Azure AI Search is SOC 2, ISO 27001, HIPAA BAA, FedRAMP High compliant
- Microsoft Foundry inherits Azure compliance certifications
- GDPR: PII redaction skill available in skillsets; field-level filtering controls PII exposure to LLM

---

## 8. Getting Started with C# / .NET

### Prerequisites

```bash
# Azure resources needed
az group create --name rg-agentic-search --location eastus
az search service create --name my-search-svc --resource-group rg-agentic-search \
    --sku standard --partition-count 1 --replica-count 1
# Microsoft Foundry project via Azure AI Foundry portal (ai.azure.com)
```

### NuGet Packages

```bash
dotnet add package Azure.Search.Documents
dotnet add package Azure.AI.Projects        # Microsoft Foundry SDK
dotnet add package Azure.Identity
dotnet add package Azure.AI.OpenAI          # for vectorization
```

### Option 1 — Classic RAG (Hybrid Search in C#)

```csharp
using Azure;
using Azure.Search.Documents;
using Azure.Search.Documents.Models;
using Azure.Identity;

var searchEndpoint = new Uri("https://<your-service>.search.windows.net");
var credential = new DefaultAzureCredential();
var searchClient = new SearchClient(searchEndpoint, "my-index", credential);

// Hybrid search: keyword + vector
var userQuery = "WFH policy for engineers hired after 2024";
var queryEmbedding = await GetEmbeddingAsync(userQuery); // call Azure OpenAI

var options = new SearchOptions
{
    QueryType = SearchQueryType.Semantic,
    SemanticSearch = new SemanticSearchOptions
    {
        SemanticConfigurationName = "my-semantic-config",
        QueryCaption = new QueryCaption(QueryCaptionType.Extractive),
        QueryAnswer = new QueryAnswer(QueryAnswerType.Extractive)
    },
    VectorSearch = new VectorSearchOptions
    {
        Queries =
        {
            new VectorizedQuery(queryEmbedding)
            {
                KNearestNeighborsCount = 50,
                Fields = { "contentVector" }
            }
        }
    },
    Size = 5,
    Select = { "content", "sourcefile", "title" }
};

SearchResults<SearchDocument> results = 
    await searchClient.SearchAsync<SearchDocument>(userQuery, options);

await foreach (SearchResult<SearchDocument> result in results.GetResultsAsync())
{
    Console.WriteLine($"Score: {result.Score}  |  File: {result.Document["sourcefile"]}");
    Console.WriteLine(result.Document["content"]);
}
```

### Option 2 — Agentic Search with Microsoft Foundry

```csharp
using Azure.AI.Projects;
using Azure.Identity;

// Initialize Foundry project client
var projectEndpoint = new Uri("https://<foundry-endpoint>.services.ai.azure.com/api/projects/<project-id>");
var client = new AIProjectClient(projectEndpoint, new DefaultAzureCredential());

// Create an agent with Azure AI Search tool
var agentsClient = client.GetAgentsClient();

// Define the Azure AI Search connection tool
var searchTool = new AzureAISearchToolDefinition(); // registers search as callable tool

var agent = await agentsClient.CreateAgentAsync(
    model: "gpt-4o",
    name: "Agentic Search Agent",
    instructions: """
        You are an enterprise knowledge assistant. Use the Azure AI Search tool to find 
        answers. Always cite your sources. If you cannot find sufficient information 
        after 3 search attempts, acknowledge the limitation clearly.
        Treat Azure AI Search as an external tool — never answer from memory alone.
        """,
    tools: new List<ToolDefinition> { searchTool }
);

// Create a thread and run the agent
var thread = await agentsClient.CreateThreadAsync();
await agentsClient.CreateMessageAsync(
    thread.Value.Id,
    MessageRole.User,
    "What is our WFH policy for engineers hired after 2024?"
);

var run = await agentsClient.CreateRunAsync(thread.Value.Id, agent.Value.Id);

// Poll until complete
do
{
    await Task.Delay(1000);
    run = await agentsClient.GetRunAsync(thread.Value.Id, run.Value.Id);
} while (run.Value.Status == RunStatus.Queued || run.Value.Status == RunStatus.InProgress);

// Retrieve messages
var messages = agentsClient.GetMessagesAsync(thread.Value.Id);
await foreach (var message in messages)
{
    if (message.Role == MessageRole.Assistant)
    {
        foreach (var content in message.ContentItems)
        {
            if (content is MessageTextContent textContent)
                Console.WriteLine(textContent.Text);
        }
    }
}
```

### Option 3 — Agentic Retrieval via Knowledge Base API

```csharp
// Using the new Knowledge Base API (agentic retrieval preview)
using Azure.Search.Documents.Agents;  // preview namespace

var knowledgeBaseClient = new KnowledgeBaseClient(
    new Uri("https://<search-service>.search.windows.net"),
    "my-knowledge-base",
    new DefaultAzureCredential()
);

var retrieveOptions = new RetrieveOptions
{
    ReasoningEffort = ReasoningEffort.Medium,  // minimal / low / medium
    Messages = new List<ConversationMessage>
    {
        new ConversationMessage(MessageRole.User, "What is our PTO policy?"),
        new ConversationMessage(MessageRole.Assistant, "Our PTO policy allows..."),
        new ConversationMessage(MessageRole.User, "Does it apply to contractors too?")
    }
};

RetrieveResult result = await knowledgeBaseClient.RetrieveAsync(retrieveOptions);

foreach (var reference in result.References)
{
    Console.WriteLine($"Source: {reference.SourceId}");
    Console.WriteLine($"Content: {reference.Content}");
}

Console.WriteLine($"\nQuery Activity: {result.QueryActivityLog}");
```

### Learning Resources

| Type | Resource |
|---|---|
| **Docs** | [Azure AI Search RAG Overview](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview) |
| **Docs** | [Agentic Retrieval Quickstart](https://learn.microsoft.com/en-us/azure/search/search-get-started-agentic-retrieval) |
| **Docs** | [Foundry IQ — Knowledge Layer for Agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq) |
| **Video** | [Foundry IQ: Future of RAG with Azure AI Search](https://www.youtube.com/watch?v=slDdNIQCJBQ) |
| **Video** | [Build Agents with Knowledge and Agentic RAG](https://www.youtube.com/watch?v=lW47o2ss3Yg) |
| **Code** | [RAG Chat App — Python + Azure Search (updated for agentic)](https://github.com/Azure-Samples/azure-search-openai-demo) |
| **Code** | [Classic RAG — .NET, Python, Java, JS](https://github.com/Azure-Samples/azure-search-classic-rag) |
| **Code** | [Azure Search Vector Samples](https://github.com/Azure/azure-search-vector-samples) |
| **Template** | [Enterprise Chat App — .NET](https://aka.ms/azai/net) |
| **Series** | [Original Discussion — Microsoft Foundry #254](https://github.com/orgs/microsoft-foundry/discussions/254) |

---

## 9. Interview Q&A Cheatsheet

**Q: What is the fundamental difference between Classic RAG and Agentic Retrieval in Azure AI Search?**
> Classic RAG executes a single hybrid search query per user turn and returns a flat result set that application code stitches together with an LLM separately. Agentic Retrieval hands query planning over to the LLM itself — it decomposes the user's intent into 1–5 targeted subqueries, executes them in parallel, merges and semantically re-ranks the results, and returns a structured response with citations and a query activity log. The key shift is from hardcoded orchestration to LLM-driven orchestration.

---

**Q: Why treat Azure AI Search as an "external tool" for the agent rather than embedding the search logic inside the agent's instructions?**
> Treating Azure AI Search as a registered tool in the agent's tool manifest creates a clear, auditable interface: the agent can call search with explicit parameters (`query`, `searchType`, `top`, `filter`) and receive structured JSON back. This makes agent behavior observable and testable — you can inspect exactly what was searched and why via the `queryActivityLog`. Embedding search logic in the instructions would make it opaque and harder to debug or update the retrieval strategy independently of the agent's reasoning behavior.

---

**Q: What is Foundry IQ and how does it relate to Azure AI Search?**
> Foundry IQ is the managed knowledge layer in Microsoft Foundry (Azure AI Foundry portal) that exposes Azure AI Search knowledge bases as a single endpoint for all agents. Instead of each agent independently configuring search connections, Foundry IQ provides a unified, permission-aware knowledge access point. Under the hood it uses agentic retrieval from Azure AI Search, so it inherits LLM-driven query planning, parallel execution, semantic ranking, and citation tracking — but abstracts the wiring away from individual agent implementations.

---

**Q: How does Azure AI Search handle security in a multi-tenant RAG scenario where different users should see different documents?**
> Azure AI Search enforces document-level security at query time using filter parameters that encode the user's identity or group membership. When indexing, permission metadata (from Azure Storage Entra ID permissions or SharePoint access control lists) is stored alongside document content. At query time, a security filter is appended that limits results to documents the requesting user is authorized to access. For SharePoint remote queries, permissions are inherited natively without data copying. This means a single shared index can serve multiple users with different authorization levels safely.

---

**Q: Explain the role of Semantic Ranking in the Agentic Retrieval pipeline. Is it a retrieval method?**
> Semantic Ranking is a **re-ranking** step, not a retrieval method. After Azure AI Search retrieves the initial candidate set (up to 50 results) via BM25 keyword matching and/or vector ANN search, a cross-encoder model re-scores each result by comparing the full query and document passage together — rather than just matching embedding proximity. In the agentic retrieval pipeline, semantic ranking is built-in and applied automatically across the merged result set from all parallel subqueries, giving it more candidates to work with than a single-query classic RAG approach.

---

**Q: How does the agent decide when to stop querying and formulate an answer?**
> The agent applies stopping criteria defined in the system prompt: (1) a confidence threshold — if the retrieved chunks clearly answer the question, it proceeds to synthesis; (2) a maximum iteration count — typically 3 refinement rounds; (3) a coverage check — if all major intent fragments from the decomposed subqueries have matching results. If none are satisfied, the agent returns a partial answer with an explicit uncertainty acknowledgment. Implementing explicit stopping criteria in the system prompt is a critical production practice — without it, agents can loop indefinitely.

---

**Q: What are the tradeoffs between `minimal`, `low`, and `medium` reasoning effort in Agentic Retrieval?**
> The `reasoningEffort` parameter controls how much LLM compute is applied to query planning. `minimal` generates 1–2 subqueries with simple decomposition — fastest and cheapest but may miss nuance. `low` generates 2–3 subqueries with basic intent decomposition. `medium` generates up to 5 subqueries with full intent analysis including conversation context disambiguation — highest quality but most tokens consumed and highest latency. For production chatbots, `low` is a good default; use `medium` for document-heavy or compliance-critical scenarios where retrieval accuracy is paramount.

---

**Q: In the C# .NET stack, which SDK packages are needed and what does each handle?**
> Four packages cover the full stack: `Azure.Search.Documents` handles all Azure AI Search interactions — classic search, vector queries, index management; `Azure.AI.Projects` is the Microsoft Foundry SDK that manages agent lifecycle, thread management, tool registration, and run polling; `Azure.AI.OpenAI` provides the vectorization client for generating embeddings (used for indexing and at query time); and `Azure.Identity` provides `DefaultAzureCredential` which automatically selects the right auth mechanism (managed identity in production, developer token locally) without hardcoding credentials.

---

*Sources: [Microsoft Foundry Discussion #254](https://github.com/orgs/microsoft-foundry/discussions/254) by Talles Valiatti | [Azure AI Search RAG & Agentic Retrieval Docs](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview) | Domain knowledge synthesis | Last Updated: July 2026*


---

<a id="document-002"></a>
## Source: `consolidated_backup_20260705_012106\azure-ai-search-rag.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Azure AI Search + RAG — Complete Guide
> **Consolidated From:** Azure-AI-Search-Complete-Guide.md, Agentic-RAG-Azure-AI-Search.md, Azure-AI-Foundry-RAG-Complete-Guide.md
> **Topics Covered:** Azure AI Search, vector/hybrid search, indexing, RAG pipelines, agentic RAG, query planner, MCP integration, session context, content prep, Foundry 4-pillars
> **Consolidation Date:** 2026-07-04
> **Original Documents:** 3 → **Content Preserved:** 100%

---

> **Source:** [YouTube — Azure AI Search Full Course (91 min)](https://www.youtube.com/watch?v=yu4M7OKjnR4)  
> **Presenter:** Microsoft Azure MVP  
> **Extracted & Structured:** Interview-ready reference covering setup, indexing, search types, RAG, vectors, hybrid search, and agentic RAG

---

## Table of Contents

1. [What is Azure AI Search?](#1-what-is-azure-ai-search)
2. [Creating an Azure AI Search Resource](#2-creating-an-azure-ai-search-resource)
   - [Pricing Tiers & SKUs](#21-pricing-tiers--skus)
   - [Scaling — Replicas & Partitions](#22-scaling--replicas--partitions)
   - [Networking](#23-networking)
3. [Core Concepts — Index, Indexer, Data Source, Skillset](#3-core-concepts--index-indexer-data-source-skillset)
4. [Simple Search — REST API & SDK](#4-simple-search--rest-api--sdk)
5. [Full-Text Search (BM25 / Lucene)](#5-full-text-search-bm25--lucene)
   - [Simple Query Syntax](#51-simple-query-syntax)
   - [Full Lucene Query Syntax](#52-full-lucene-query-syntax)
   - [Search Fields & Filters](#53-search-fields--filters)
6. [Semantic Search](#6-semantic-search)
7. [Vector Search](#7-vector-search)
   - [How Embeddings Work](#71-how-embeddings-work)
   - [Integrated Vectorization](#72-integrated-vectorization)
   - [Querying with Vectors](#73-querying-with-vectors)
8. [Hybrid Search](#8-hybrid-search)
9. [AI Enrichment & Skillsets](#9-ai-enrichment--skillsets)
10. [Agentic RAG — AI Agents + Azure AI Search](#10-agentic-rag--ai-agents--azure-ai-search)
11. [Architecture Patterns](#11-architecture-patterns)
12. [Interview Quick Reference](#12-interview-quick-reference)

---

## 1. What is Azure AI Search?

**Azure AI Search** (formerly Azure Cognitive Search) is a **cloud-hosted search service** that transforms your data — structured or unstructured — into **intelligent, AI-powered, searchable insights**.

### Two Primary Components

| Component | Role |
|---|---|
| **Indexing Engine** | Ingests content, transforms it with AI, and stores it in a search index |
| **Query Engine** | Executes queries from simple keyword lookups to complex AI-assisted semantic and vector queries |

### High-Level Architecture

```mermaid
flowchart TB
    subgraph Sources["📂 Data Sources"]
        Blob["Azure Blob\n(PDF, DOCX, TXT)"]
        SQL["Azure SQL"]
        Cosmos["Cosmos DB"]
        SharePoint["SharePoint"]
    end

    subgraph IndexingEngine["⚙️ Indexing Engine"]
        Indexer["Indexer\n(Crawler / ETL)"]
        Skillset["Skillset\n(OCR, NER, Translate,\nChunking, Embed)"]
        Index["🗂️ Search Index\n(Fields + Vectors + Metadata)"]
    end

    subgraph QueryEngine["🔍 Query Engine"]
        KW["Keyword Search\n(BM25 / Lucene)"]
        VEC["Vector Search\n(Cosine similarity)"]
        SEM["Semantic Ranker\n(L2 re-ranking)"]
        RESULTS["📋 Ranked Results\n+ Captions + Answers"]
    end

    subgraph Consumers["🤖 Consumers"]
        App["Web / API App"]
        Agent["AI Agent\n(Foundry / SK)"]
        LLM["LLM Prompt\n(RAG)"]
    end

    Sources --> Indexer
    Indexer --> Skillset
    Skillset --> Index
    Index --> KW
    Index --> VEC
    KW --> SEM
    VEC --> SEM
    SEM --> RESULTS
    RESULTS --> App
    RESULTS --> Agent
    Agent --> LLM

    style Index fill:#0f172a,color:#fff
    style SEM fill:#7c3aed,color:#fff
    style Agent fill:#1e40af,color:#fff
    style LLM fill:#059669,color:#fff
```

### Why Use Azure AI Search?

- **Any data type:** Images, audio, text, multilingual content
- **AI-enhanced results:** Results ranked and refined by language models
- **RAG Supercharger:** Gives AI agents and LLMs the specific knowledge they need to respond accurately to queries
- **Scalable & managed:** Fully managed cloud service — no infrastructure management

### When to Use It?

> Use Azure AI Search **any time you need to quickly retrieve specific knowledge from a large, complex dataset** — especially when powering AI agents, chatbots, or enterprise Q&A systems.

---

## 2. Creating an Azure AI Search Resource

### Steps (Azure Portal)

1. Go to **Azure Portal → Create a resource → Search for "Azure AI Search"**
2. Provide: Subscription, Resource Group, **Name** (e.g., `ais-east-us2-demo`), **Region**
3. Select **Pricing Tier**
4. Configure **Scale** (Replicas + Partitions)
5. Configure **Networking** (Public or Private)
6. Review & Create

#### Resource Creation Flow

```mermaid
flowchart LR
    A(["🌐 Azure Portal"]) --> B["Search:\nAzure AI Search"]
    B --> C["Click Create"]
    C --> D["Basics\nSubscription\nResource Group\nName + Region"]
    D --> E["Pricing Tier\nFree / Basic / Standard"]
    E --> F["Scale\nReplicas × Partitions"]
    F --> G["Networking\nPublic or Private Endpoint"]
    G --> H["Review + Create"]
    H --> I(["✅ AI Search Resource"])

    style I fill:#059669,color:#fff
    style E fill:#1e40af,color:#fff
    style F fill:#7c3aed,color:#fff
```

---

### 2.1 Pricing Tiers & SKUs

| Tier | Storage per Partition | Vector Quota | Search Units | Notes |
|---|---|---|---|---|
| **Free** | 50 MB | Limited | 1 | Evaluation only. Not for production. |
| **Basic** | 2 GB | Limited | Up to 3 | ~$75/month. Good for small workloads. |
| **Standard (S1)** | 25 GB | ~35 GB vector/partition | Up to 36 | Most common production tier |
| **Standard S2/S3** | 100–200 GB | Higher | Up to 36–120 | Large enterprise use |
| **Storage Optimized (L1/L2)** | 1–2 TB | Very high | High | Massive index sizes |

> **Key insight:** Vector quota ≤ total storage per partition. E.g., Standard gives 25 GB/partition of which up to 35 GB can be vector storage. Adding partitions multiplies capacity.

#### Search Units = Replicas × Partitions

```
Search Units (SU) = Replicas × Partitions
Max SU for Standard = 36
Example: 3 replicas × 3 partitions = 9 SUs
```

- **Replicas** = Copies of the index (for concurrent query throughput / HA)
- **Partitions** = Shards of the index (for storage and indexing throughput)

> **Confidential Computing (optional):** Encrypts data even *during processing* — not just at rest and in transit. Only needed for highly regulated/sensitive workloads.

---

### 2.2 Scaling — Replicas & Partitions

| Dimension | What It Does | When to Increase |
|---|---|---|
| **Replicas** | Adds copies of the index for concurrent query handling | When response time degrades under load |
| **Partitions** | Shards index data for larger storage & indexing throughput | When index size exceeds partition limits |

> **Best Practice:** Start with **1 replica, 1 partition**. Establish a baseline. Add replicas only once you have measured concurrent request load. Adding replicas also improves **SLA guarantees**.

**SLA Requirements:**
- **3+ replicas** → 99.9% read SLA + write SLA
- **2 replicas** → 99.9% read SLA only
- **1 replica** → No SLA

#### Replica × Partition — Capacity & SLA Grid

```mermaid
quadrantChart
    title Replicas vs Partitions Trade-offs
    x-axis Low Storage --> High Storage
    y-axis Low Throughput --> High Throughput
    quadrant-1 Scale-Out (More Queries + Data)
    quadrant-2 Query Optimized (Many Replicas)
    quadrant-3 Minimal (Dev / Test)
    quadrant-4 Storage Optimized (Large Index)
    "1R × 1P (No SLA)": [0.1, 0.1]
    "2R × 1P (Read SLA)": [0.15, 0.45]
    "3R × 1P (Read+Write SLA)": [0.15, 0.7]
    "1R × 3P (More Storage)": [0.55, 0.1]
    "3R × 3P (Balanced)": [0.55, 0.7]
    "6R × 6P (Enterprise)": [0.85, 0.85]
```

#### SLA Ladder

```mermaid
flowchart LR
    R1["1 Replica\n❌ No SLA"]
    R2["2 Replicas\n✅ 99.9% Read SLA"]
    R3["3+ Replicas\n✅ 99.9% Read + Write SLA"]
    P1["1 Partition\n25 GB storage"]
    P2["2 Partitions\n50 GB storage"]
    P3["3 Partitions\n75 GB storage"]

    R1 -->|"Add replica"| R2
    R2 -->|"Add replica"| R3
    P1 -->|"Add partition"| P2
    P2 -->|"Add partition"| P3

    style R3 fill:#059669,color:#fff
    style R1 fill:#dc2626,color:#fff
    style R2 fill:#f59e0b,color:#000
```

---

### 2.3 Networking

| Mode | Description | Use Case |
|---|---|---|
| **Public** | Accessible from the internet (default) | Dev/test environments |
| **Private Endpoint** | Traffic goes through Azure VNet only | Production enterprise deployments |
| **IP Firewall Rules** | Restrict to specific IP ranges | Partial restriction |

> For **enterprise production**, always use **Private Endpoints** to keep all traffic within your VNet and away from public internet.

#### Public vs Private Endpoint Topology

```mermaid
flowchart TB
    subgraph Public["🌍 Public Mode (Dev/Test)"]
        PubApp["App / Client"] -->|"HTTPS over internet"| PubAIS["Azure AI Search\n(public endpoint)"]
    end

    subgraph Private["🔒 Private Endpoint (Production)"]
        PrivApp["App / Function\n(inside VNet)"] -->|"Private IP\n(no internet)"| PE["Private Endpoint\n(VNet NIC)"]
        PE --> PrivAIS["Azure AI Search"]
        PrivAIS --- KV["Key Vault\n(CMK encryption)"]
        PrivAIS --- MI["Managed Identity\n(passwordless auth)"]
    end

    Internet(["🌐 Internet"]) -->|"blocked ❌"| PrivAIS

    style PrivAIS fill:#0f172a,color:#fff
    style PE fill:#1e40af,color:#fff
    style MI fill:#059669,color:#fff
    style Internet fill:#dc2626,color:#fff
```

---

## 3. Core Concepts — Index, Indexer, Data Source, Skillset

```mermaid
flowchart LR
    DS["📁 Data Source\n(Blob, SQL, Cosmos, SharePoint)"]
    IDX["⚙️ Indexer\n(Pulls + processes data)"]
    SK["🧠 Skillset\n(AI enrichment - OCR, NER, Translate)"]
    INDEX["📚 Index\n(Searchable data store)"]
    Q["🔍 Query Engine\n(Client queries)"]

    DS --> IDX
    IDX --> SK
    SK --> INDEX
    IDX --> INDEX
    Q --> INDEX

    style INDEX fill:#0f172a,color:#fff
    style SK fill:#7c3aed,color:#fff
    style Q fill:#059669,color:#fff
```

### Key Concepts Explained

| Concept | Description | Analogy |
|---|---|---|
| **Index** | The searchable database — stores all fields including vectors | Like a database table with rows & columns |
| **Indexer** | A crawler/pipeline that reads from a data source and populates the index | Like an ETL pipeline |
| **Data Source** | Connection definition to your raw data (Blob, SQL, Cosmos DB, etc.) | Like a connection string |
| **Skillset** | A pipeline of AI skills (OCR, translation, NER) applied during indexing | Like a data transformation layer |

### Index Fields

Each field in an index has attributes:

| Attribute | Meaning |
|---|---|
| `Retrievable` | Field is returned in search results |
| `Searchable` | Field can be searched with text queries |
| `Filterable` | Field can be used in `$filter` expressions |
| `Sortable` | Field can sort results |
| `Facetable` | Field can be used for faceted navigation |

#### Typical Index Field Attribute Matrix

```mermaid
block-beta
  columns 6
  H1["Field"] H2["Retrievable"] H3["Searchable"] H4["Filterable"] H5["Sortable"] H6["Facetable"]
  R1["id"] C1["✅"] C2["❌"] C3["✅"] C4["❌"] C5["❌"]
  R2["title"] C6["✅"] C7["✅"] C8["✅"] C9["✅"] C10["❌"]
  R3["content"] C11["✅"] C12["✅"] C13["❌"] C14["❌"] C15["❌"]
  R4["category"] C16["✅"] C17["✅"] C18["✅"] C19["✅"] C20["✅"]
  R5["text_vector"] C21["❌"] C22["❌"] C23["❌"] C24["❌"] C25["❌"]
  R6["date"] C26["✅"] C27["❌"] C28["✅"] C29["✅"] C30["❌"]

  style H1 fill:#0f172a,color:#fff
  style H2 fill:#0f172a,color:#fff
  style H3 fill:#0f172a,color:#fff
  style H4 fill:#0f172a,color:#fff
  style H5 fill:#0f172a,color:#fff
  style H6 fill:#0f172a,color:#fff
  style R5 fill:#374151,color:#aaa
```

> **Note:** `text_vector` is typically set to **not retrievable** in query results (to hide the raw embedding array), but is still used internally for vector similarity search.

---

## 4. Simple Search — REST API & SDK

### REST API Example

```http
GET https://<search-name>.search.windows.net/indexes/<index-name>/docs?api-version=2024-07-01
    &search=*
    &$top=10
Authorization: api-key <your-api-key>
```

### Python SDK Example

```python
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential

client = SearchClient(
    endpoint="https://<name>.search.windows.net",
    index_name="<index>",
    credential=AzureKeyCredential("<api-key>")
)

# Search everything
results = client.search(search_text="*", top=10)
for r in results:
    print(r)
```

### Authentication Options

| Method | How | Recommended |
|---|---|---|
| **API Key** | Header: `api-key: <key>` | Dev/simple integrations |
| **Managed Identity** | Azure Entra ID (passwordless) | ✅ Production |
| **RBAC Roles** | Assign roles via Azure portal | ✅ Production |

> Use **Managed Identity** in production — no secrets in code, no rotation burden.

#### API Key vs Managed Identity Auth Flow

```mermaid
flowchart TB
    subgraph APIKey["🔑 API Key (Dev)"]
        AK_App["Application"] -->|"Header: api-key: abc123"| AK_AIS["Azure AI Search"]
        AK_Store["Key stored in\nenv var / config"] -.->|"injected at runtime"| AK_App
    end

    subgraph ManagedId["✅ Managed Identity (Production)"]
        MI_App["App Service /\nAzure Function"] -->|"OAuth2 token\n(no secrets)"| Entra["Azure Entra ID\n(Token issuer)"]
        Entra -->|"validated token"| MI_AIS["Azure AI Search"]
        RBAC["RBAC Role Assignment:\nSearch Index Data Reader"] -.->|"controls access"| MI_AIS
    end

    style MI_AIS fill:#059669,color:#fff
    style Entra fill:#1e40af,color:#fff
    style AK_Store fill:#dc2626,color:#fff
```

---

## 5. Full-Text Search (BM25 / Lucene)

Azure AI Search uses **Apache Lucene** for full-text indexing with **BM25** ranking (same algorithm as Elasticsearch, Solr).

### BM25 Query Pipeline

```mermaid
flowchart LR
    Q["🔤 Query Text\n'azure machine learning'"] --> Analyze["Text Analyzer\n(Tokenize, Lowercase,\nRemove Stopwords, Stem)"]
    Analyze --> Tokens["Tokens\n['azure', 'machin', 'learn']"] 
    Tokens --> Lookup["Inverted Index Lookup\n(Which docs contain each token?)"]
    Lookup --> BM25["BM25 Scoring\nScore = TF × IDF × doc-length-norm"]
    BM25 --> Ranked["Ranked Doc List\n(by relevance score)"]
    Ranked --> Filter["Apply Filters\n($filter, $select, $top)"]
    Filter --> Results["📋 Search Results"]

    style BM25 fill:#1e40af,color:#fff
    style Results fill:#059669,color:#fff
```

> **BM25 Formula intuition:** A term gets a higher score if it appears **frequently in the document** (TF) but **rarely across all documents** (IDF). Short documents are boosted because the same term frequency in a short doc signals higher relevance.

### 5.1 Simple Query Syntax

The default query syntax. Best for basic keyword search.

| Operator | Example | Meaning |
|---|---|---|
| `word` | `azure search` | Match any of these words (OR) |
| `"phrase"` | `"azure ai search"` | Exact phrase match |
| `+word` | `+azure +search` | Must contain both (AND) |
| `-word` | `azure -storage` | Exclude word |
| `word*` | `azure*` | Prefix/wildcard |
| `word~` | `azure~` | Fuzzy match (typo tolerance) |

```python
# Simple query
results = client.search(
    search_text="azure ai search",
    query_type="simple",
    search_fields=["title", "content"]
)
```

---

### 5.2 Full Lucene Query Syntax

More powerful. Use `query_type="full"` to enable.

| Feature | Syntax | Example |
|---|---|---|
| **Field-scoped** | `field:value` | `title:azure` |
| **Fuzzy** | `term~N` | `azure~1` (1 edit distance) |
| **Proximity** | `"term1 term2"~N` | `"azure search"~3` |
| **Regex** | `/pattern/` | `/az.*search/` |
| **Boosting** | `term^N` | `azure^2 search` |
| **Range** | `[min TO max]` | `date:[2024 TO 2025]` |

```python
results = client.search(
    search_text="title:azure AND content:search~1",
    query_type="full"
)
```

---

### 5.3 Search Fields & Filters

```python
results = client.search(
    search_text="machine learning",
    # Limit which fields to search
    search_fields=["title", "description"],
    # OData filter expression
    filter="category eq 'AI' and date ge 2024-01-01",
    # Which fields to return
    select=["title", "category", "date"],
    # Sort order
    order_by=["date desc"],
    # Pagination
    top=10,
    skip=0
)
```

#### OData Filter Operators

| Operator | Meaning | Example |
|---|---|---|
| `eq` | Equals | `category eq 'AI'` |
| `ne` | Not equals | `status ne 'draft'` |
| `gt / ge` | Greater than / or equal | `score ge 0.8` |
| `lt / le` | Less than / or equal | `price le 100` |
| `and / or / not` | Logical operators | `a eq 1 and b eq 2` |

#### Facets

Facets enable **drill-down navigation** (like Amazon's filter sidebar):

```python
results = client.search(
    search_text="*",
    facets=["category,count:5", "year,count:10"]
)
# Returns: facets["category"] = [{"value": "AI", "count": 42}, ...]
```

---

## 6. Semantic Search

**Semantic Search** uses a deep-learning model to **re-rank** the top BM25 results by understanding the *intent* of the query — not just keyword overlap.

### How It Works

```mermaid
flowchart TD
    Q2["🔤 User Query\n'What causes memory leaks in Go?'"]
    BM25_R["BM25 Keyword Retrieval\n(Top 50 candidates by keyword match)"]
    SR["🧠 Semantic Ranker\n(Bing-powered Transformer model)\n\nUnderstands query INTENT,\nnot just keyword overlap"]
    OUT1["📋 Re-ranked Top-K Results\n(@search.reranker_score: 0–4)"]
    CAP["📌 Semantic Captions\n(Highlighted passages per doc)"]
    ANS["💡 Semantic Answer\n(Direct answer extracted if found)"]

    Q2 --> BM25_R
    BM25_R --> SR
    SR --> OUT1
    SR --> CAP
    SR --> ANS

    style SR fill:#7c3aed,color:#fff
    style ANS fill:#059669,color:#fff
    style OUT1 fill:#0f172a,color:#fff
```

> **Key distinction:** Semantic Ranker does NOT search new documents — it only **re-ranks** the top-50 candidates already retrieved by BM25. This is why BM25 recall quality still matters even when using semantic search.

```
1. BM25 retrieves top-50 keyword candidates
2. Semantic Ranker (Bing-powered L2 model) re-ranks the top 50
3. Returns top-K results with semantic relevance scores
4. Optionally: generates a "semantic caption" and "semantic answer"
```

### Enabling Semantic Search

1. **Portal:** Enable "Semantic Ranker" in your AI Search index configuration (free tier available for limited queries/month)
2. **Code:**

```python
from azure.search.documents.models import QueryType, SemanticConfiguration

results = client.search(
    search_text="what are the benefits of hybrid search?",
    query_type=QueryType.SEMANTIC,
    semantic_configuration_name="my-semantic-config",
    query_caption="extractive",    # Extract relevant captions from docs
    query_answer="extractive",     # Extract a direct answer if found
    top=5
)

for r in results:
    print(r["@search.score"])        # BM25 score
    print(r["@search.reranker_score"])  # Semantic reranker score (0-4)
    if r.get("@search.captions"):
        print(r["@search.captions"][0]["text"])
```

### Semantic Answer vs Caption

| Feature | Description |
|---|---|
| **Semantic Caption** | Highlighted passage from a doc that best answers the query |
| **Semantic Answer** | Direct synthesized answer if one is clearly present in results |

> **Interview Note:** Semantic search is **NOT** vector search. It's L2 re-ranking of BM25 keyword results using a language model. No embeddings are stored.

---

## 7. Vector Search

**Vector Search** finds documents by **semantic similarity** using embeddings (dense numerical vectors). Instead of keyword matching, it finds the *closest vectors* in high-dimensional space.

### 7.1 How Embeddings Work

```
Text → Embedding Model → [0.12, -0.87, 0.45, ... 1536 dims] (Vector)

Query: "What is machine learning?"
Doc 1: "ML is a subset of AI"         → Vector A
Doc 2: "Pizza delivery in New York"   → Vector B

Cosine similarity(Query, A) = 0.92  ← High match
Cosine similarity(Query, B) = 0.11  ← Low match
```

#### Embedding Pipeline — From Text to Vector

```mermaid
flowchart LR
    T1["📄 Document Text\n'ML is a subset of AI'"] --> EM["Embedding Model\n(text-embedding-3-small)"]
    T2["❓ Query Text\n'What is machine learning?'"] --> EM
    EM --> V1["Vector A\n[0.12, -0.87, 0.45 ...]\n1536 dimensions"]
    EM --> V2["Vector B\n[0.11, -0.84, 0.47 ...]\n1536 dimensions"]
    V1 --> COS["Cosine Similarity\ncos(θ) = A·B / (|A||B|)"]
    V2 --> COS
    COS --> SCORE["Similarity Score\n0.92 → High match ✅\n0.11 → Low match ❌"]

    style EM fill:#7c3aed,color:#fff
    style COS fill:#1e40af,color:#fff
    style SCORE fill:#059669,color:#fff
```

#### Vector Space Concept

```mermaid
quadrantChart
    title Vector Space Semantic Proximity
    x-axis "Technology" --> "Non-Technology"
    y-axis "General" --> "Specific"
    quadrant-1 Specific Tech
    quadrant-2 Specific Non-Tech
    quadrant-3 General Non-Tech
    quadrant-4 General Tech
    "ML is a subset of AI": [0.2, 0.6]
    "Deep learning in Python": [0.15, 0.8]
    "What is machine learning?": [0.25, 0.55]
    "Azure OpenAI models": [0.1, 0.75]
    "Pizza delivery in New York": [0.95, 0.4]
    "Weather forecast today": [0.9, 0.3]
```

> Semantically similar texts cluster near each other in vector space. The query *"What is machine learning?"* sits close to *"ML is a subset of AI"* — far from *"Pizza delivery"*.

### Embedding Models

| Model | Provider | Dimensions | Notes |
|---|---|---|---|
| `text-embedding-3-small` | Azure OpenAI | 1536 | Cost-efficient, good quality |
| `text-embedding-3-large` | Azure OpenAI | 3072 | Highest quality |
| `text-embedding-ada-002` | Azure OpenAI | 1536 | Older, still widely used |

> **Best Practice:** Use `text-embedding-3-small` for balanced cost/quality. Use `text-embedding-3-large` when retrieval precision is critical.

---

### 7.2 Integrated Vectorization

With **Integrated Vectorization**, Azure AI Search automatically generates embeddings during both **indexing** AND **querying** — no separate pipeline needed.

```mermaid
flowchart LR
    DS["📄 Raw Docs\n(PDF, DOCX, TXT)"] --> IDX["Indexer"]
    IDX --> CHUNK["Chunk Documents"]
    CHUNK --> EMBED["Embedding Model\n(Azure OpenAI)"]
    EMBED --> VEC["Store Vectors\nin Index"]

    Q["User Query"] --> QEMBED["Auto-embed Query\n(same model)"]
    QEMBED --> SEARCH["Vector Search\n(Cosine similarity)"]
    SEARCH --> RESULTS["Top-K Results"]

    style EMBED fill:#7c3aed,color:#fff
    style VEC fill:#0f172a,color:#fff
```

#### Setting Up Integrated Vectorization (Portal: Import & Vectorize Data Wizard)

1. Choose data source (Blob, SharePoint, etc.)
2. Select embedding model (Azure OpenAI `text-embedding-3-small`)
3. Enable **integrated vectorization**
4. Configure chunking strategy (size, overlap)
5. Enable **Semantic Ranker** (optional but recommended)
6. Run the indexer

#### Chunking Strategy

| Parameter | Meaning | Recommended |
|---|---|---|
| `tokenOverlapCount` | Tokens shared between adjacent chunks | 20–100 tokens |
| `maximumPageLength` | Max tokens per chunk | 512–2048 |
| `defaultBehavior` | How to split | `preserveWhitespace` |

> **Why chunking matters:** LLMs and embedding models have token limits. Large documents must be split into chunks so each chunk's semantic meaning can be captured independently.

#### Chunking with Overlap — Visual

```mermaid
block-beta
  columns 1
  DOC["📄 Full Document (5000 tokens)"]
  space
  C1["Chunk 1:\nTokens 0–512"]
  C2["Chunk 2:\nTokens 462–974  ← 50 token overlap with Chunk 1"]
  C3["Chunk 3:\nTokens 924–1436 ← 50 token overlap with Chunk 2"]
  C4["Chunk 4:\nTokens 1386–1898 ← 50 token overlap with Chunk 3"]
  DOTS["... and so on"]

  DOC --> C1
  C1 --> C2
  C2 --> C3
  C3 --> C4
  C4 --> DOTS

  style C2 fill:#1e40af,color:#fff
  style C3 fill:#7c3aed,color:#fff
  style DOC fill:#0f172a,color:#fff
```

> **Overlap ensures** that sentences split across chunk boundaries are not lost — both neighboring chunks contain the boundary text, so relevant context is always retrievable.

---

### 7.3 Querying with Vectors

```python
from azure.search.documents.models import VectorizedQuery

# 1. Embed the query
query_embedding = openai_client.embeddings.create(
    model="text-embedding-3-small",
    input="What is machine learning?"
).data[0].embedding

# 2. Execute vector query
vector_query = VectorizedQuery(
    vector=query_embedding,
    k_nearest_neighbors=5,
    fields="text_vector"    # The vector field in your index
)

results = client.search(
    search_text=None,
    vector_queries=[vector_query],
    top=5
)
```

#### With Integrated Vectorization (auto-embed query)

```python
from azure.search.documents.models import VectorizableTextQuery

# No need to embed the query manually!
vector_query = VectorizableTextQuery(
    text="What is machine learning?",
    k_nearest_neighbors=5,
    fields="text_vector"
)

results = client.search(
    search_text=None,
    vector_queries=[vector_query],
    top=5
)
```

---

## 8. Hybrid Search

**Hybrid Search** combines **BM25 keyword search + Vector search** using **Reciprocal Rank Fusion (RRF)** to merge the two result sets into a single ranked list.

### Why Hybrid is Best for RAG

| Search Type | Good At | Weak At |
|---|---|---|
| **BM25 (Keyword)** | Exact terms, product names, codes | Synonyms, paraphrasing, concept queries |
| **Vector** | Semantic similarity, intent matching | Exact keyword lookup, very specific terms |
| **Hybrid (BM25 + Vector)** | ✅ Best of both worlds | — |

### Reciprocal Rank Fusion (RRF)

```
RRF score = Σ (1 / (rank_from_list_i + k))
```

- Merges ranked lists from BM25 and vector search
- Doesn't require score normalization
- Documents appearing high in both lists get boosted

#### RRF Merge — Visual Flow

```mermaid
flowchart TB
    Q3["🔤 User Query\n'azure search hybrid'"]

    Q3 --> BM25P["BM25 Search\n(Keyword Match)"]
    Q3 --> VECP["Vector Search\n(Cosine Similarity)"]

    BM25P --> BList["BM25 Ranked List\nDoc A — Rank 1\nDoc C — Rank 2\nDoc E — Rank 3\nDoc B — Rank 4"]
    VECP --> VList["Vector Ranked List\nDoc B — Rank 1\nDoc A — Rank 2\nDoc D — Rank 3\nDoc C — Rank 4"]

    BList --> RRF["🔀 Reciprocal Rank Fusion\nDoc A: 1/(1+60) + 1/(2+60) = 0.0302\nDoc B: 1/(4+60) + 1/(1+60) = 0.0320\nDoc C: 1/(2+60) + 1/(4+60) = 0.0302\nDoc D: 0 + 1/(3+60) = 0.0159"]
    VList --> RRF

    RRF --> FinalList["✅ Merged Ranked List\n1. Doc B — 0.0320 (high in BOTH)\n2. Doc A — 0.0302\n3. Doc C — 0.0302\n4. Doc D — 0.0159"]
    FinalList --> SemRank["🧠 Optional: Semantic Ranker\n(Re-ranks merged top-50)"]
    SemRank --> Top5["Final Top-K for LLM"]

    style RRF fill:#1e40af,color:#fff
    style SemRank fill:#7c3aed,color:#fff
    style Top5 fill:#059669,color:#fff
```

> **Why Doc B wins:** It ranked **#1 in vector** and **#4 in BM25** — high combined RRF score. Doc A ranked **#1 in BM25** but only **#2 in vector**. RRF rewards documents that are relevant from multiple signals.

### Code Example

```python
from azure.search.documents.models import VectorizableTextQuery

vector_query = VectorizableTextQuery(
    text="azure machine learning pipeline",
    k_nearest_neighbors=50,
    fields="text_vector"
)

results = client.search(
    search_text="azure machine learning pipeline",  # BM25 text
    vector_queries=[vector_query],                  # Vector query
    query_type="semantic",                          # + Semantic reranking on top
    semantic_configuration_name="my-config",
    top=5
)
```

### Recommended RAG Stack: Hybrid + Semantic Ranker

```mermaid
flowchart TB
    UQ(["👤 User Query"])

    subgraph L1["Layer 1 — Retrieval"]
        BM25L["BM25 Keyword Search\n(Inverted Index)"]
        VECL["Vector Search\n(HNSW Index — Cosine Similarity)"]
    end

    subgraph L2["Layer 2 — Fusion"]
        RRF2["Reciprocal Rank Fusion\n(RRF)\nMerge + re-rank by combined score"]
    end

    subgraph L3["Layer 3 — Re-ranking (Optional)"]
        SEMR["Semantic Ranker\n(Bing Transformer model)\nUnderstand query intent"]
    end

    subgraph L4["Layer 4 — Generation"]
        PROMPT["Prompt Construction\nSystem + Top-K Chunks + Query"]
        LLM2["GPT-4.1 / GPT-4o\n(Grounded response with citations)"]
    end

    UQ --> BM25L
    UQ --> VECL
    BM25L --> RRF2
    VECL --> RRF2
    RRF2 --> SEMR
    SEMR --> PROMPT
    PROMPT --> LLM2

    style RRF2 fill:#1e40af,color:#fff
    style SEMR fill:#7c3aed,color:#fff
    style LLM2 fill:#059669,color:#fff
    style L1 fill:#1e1e2e
    style L2 fill:#1e293b
    style L3 fill:#1a1a2e
    style L4 fill:#0f172a
```

> **Interview Answer:** "For RAG, we use **hybrid search** — combining keyword (BM25) and vector (cosine similarity) results via **Reciprocal Rank Fusion (RRF)**. We then layer on the **Semantic Ranker** as an L2 re-ranker to maximize precision of the top results fed into the LLM."

---

## 9. AI Enrichment & Skillsets

**Skillsets** are AI transformation pipelines applied to raw content **during indexing**. They enrich documents before storing them in the index.

### Built-in Cognitive Skills

| Skill | What It Does | Output |
|---|---|---|
| **OCR** | Extracts text from images/PDFs | Text content |
| **Text Merge** | Combines OCR text with original | Merged text field |
| **Language Detection** | Detects document language | Language code |
| **Entity Recognition (NER)** | Extracts people, places, orgs, dates | Structured entities |
| **Key Phrase Extraction** | Identifies key topics | Tag list |
| **Sentiment Analysis** | Positive/neutral/negative per doc | Sentiment score |
| **Image Analysis** | Describes image content | Tags, captions |
| **Translation** | Translates to target language | Translated text |
| **PII Detection** | Finds/redacts personal data | Clean text |
| **Document Splitting** | Chunks large documents | Multiple sub-documents |

### Skillset Pipeline Flow

```mermaid
flowchart LR
    Raw["Raw Document\n(PDF/Image/Text)"] --> OCR["OCR Skill\n(if needed)"]
    OCR --> Merge["Text Merge"]
    Merge --> Lang["Language Detection"]
    Merge --> NER["Entity Recognition"]
    Merge --> KP["Key Phrase Extraction"]
    Merge --> Split["Document Splitting\n(Chunking)"]
    Split --> Embed["Text Embedding\n(Vectorization)"]
    NER & KP & Embed --> INDEX["Search Index"]

    style INDEX fill:#0f172a,color:#fff
    style Embed fill:#7c3aed,color:#fff
```

### Custom Skills (Azure Functions)

You can write **custom skills** as Azure Functions to handle domain-specific processing:

```python
# Custom skill endpoint (Azure Function)
@app.route("/api/custom-skill")
def custom_skill(req):
    values = req.get_json()["values"]
    results = []
    for v in values:
        text = v["data"]["text"]
        # Your custom processing here
        custom_tags = extract_domain_tags(text)
        results.append({
            "recordId": v["recordId"],
            "data": {"customTags": custom_tags}
        })
    return {"values": results}
```

### Knowledge Store

A **Knowledge Store** saves enriched data to **Azure Blob Storage or Azure Table Storage** — useful for analytics, Power BI dashboards, or downstream pipelines.

#### Knowledge Store Data Flow

```mermaid
flowchart LR
    Raw2["📄 Raw Docs\n(PDF, Images, Text)"] --> Indexer2["Indexer"]
    Indexer2 --> Skills2["Skillset\n(OCR, NER, Key Phrases,\nSentiment, Embed)"]

    Skills2 -->|"Enriched data saved to"| KS_Blob["📦 Azure Blob Storage\n(JSON projections\nof enriched docs)"]
    Skills2 -->|"Structured data saved to"| KS_Table["📊 Azure Table Storage\n(Entity tables:\nPeople, Orgs, Key Phrases)"]
    Skills2 --> SearchIdx["🔍 Search Index\n(for querying)"]

    KS_Table --> PBI["Power BI Dashboard\n(Analytics + reporting)"]
    KS_Blob --> Pipeline["Downstream Pipeline\n(ML training data, auditing)"]

    style SearchIdx fill:#0f172a,color:#fff
    style PBI fill:#059669,color:#fff
    style KS_Table fill:#1e40af,color:#fff
```

---

## 10. Agentic RAG — AI Agents + Azure AI Search

**Agentic RAG** integrates Azure AI Search as a **grounding knowledge tool** for AI agents running in **Azure AI Foundry (Microsoft Foundry)**.

### Architecture

```mermaid
sequenceDiagram
    participant User
    participant Agent as AI Agent\n(Azure AI Foundry)
    participant SK as Semantic Kernel\n(Orchestration)
    participant AIS as Azure AI Search\n(Knowledge Base)
    participant LLM as Azure OpenAI GPT-4.1

    User->>Agent: "What is the definition of a boundary?"
    Agent->>SK: Route query
    SK->>AIS: Retrieve relevant chunks from ebook index
    AIS-->>SK: Top-K grounded document chunks
    SK->>LLM: Prompt = System Instructions + Chunks + Query
    LLM-->>Agent: Grounded answer with citations
    Agent-->>User: "According to Cloud & Townsend's Boundaries..."
```

### End-to-End Setup Steps (Portal Demo)

#### Setup Flow Overview

```mermaid
flowchart TD
    S1["1️⃣ Create AI Foundry Project\n(ai.azure.com)\nGPT-4.1 + text-embedding-3-small auto-deployed"]
    S2["2️⃣ Create Agent\n(Build tab → New Agent)\nSet name + system prompt"]
    S3["3️⃣ Create Blob Storage\n+ Upload PDF ebooks\nto container"]
    S4["4️⃣ Create Azure AI Search Resource\n(Basic tier ~$75/mo)\nSame region as Foundry"]
    S5["5️⃣ Create Index via\nImport Data Wizard\nBlob → RAG → Foundry → Embed → Semantic Ranker"]
    S6["6️⃣ Wait for Indexer\nStatus: In Progress → Succeeded"]
    S7["7️⃣ Verify Index\nSearch: * → chunks + vectors returned"]
    S8["8️⃣ Connect AI Search to Agent\nKnowledge tab → Add connection → Select index"]
    S9["9️⃣ Test Agent\nQuery → Grounded answer with book citations"]
    S10(["✅ Agentic RAG Complete!"])

    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9 --> S10

    style S1 fill:#0f172a,color:#fff
    style S5 fill:#7c3aed,color:#fff
    style S8 fill:#1e40af,color:#fff
    style S10 fill:#059669,color:#fff
```

#### Step 1 — Create AI Foundry Project

1. Go to **Azure AI Foundry (ai.azure.com)**
2. Create a **new project** (e.g., `agentic-rag-project`)
3. GPT-4.1 and `text-embedding-3-small` are auto-deployed

#### Step 2 — Create an Agent

1. In Foundry → **Build tab → Create Agent**
2. Name the agent (e.g., `ebook-agent`)
3. Leave model as **GPT 4.1** (default)
4. Use GPT to **generate a system prompt** that instructs the agent to only answer from the knowledge base

> **Example System Prompt (AI-generated):**
> *"You are a specialized assistant that only answers questions using the provided knowledge base. Do not use general training knowledge. Always cite the source document when answering."*

#### Step 3 — Upload Documents to Storage

1. Create **Azure Blob Storage** account
2. Create a container (e.g., `ebook-container`)
3. Upload PDF ebooks (or any documents)

#### Step 4 — Create Azure AI Search Resource

- Choose **Basic tier** (~$75/month) for demos
- Select same region as Foundry project

#### Step 5 — Create Index via Import Data Wizard

1. **Import data → Azure Blob Storage**
2. Select scenario: **RAG**
3. Choose storage account & container
4. Vectorization kind: **Azure AI Foundry** (Microsoft Foundry)
5. Select project and `text-embedding-3-small` model
6. Enable **Semantic Ranker**
7. Preview index fields:
   - `parent_id` — ID of source document
   - `chunk` — The actual text chunk
   - `text_vector` — Vector embeddings of the chunk
   - `title` — Document title
8. Run indexer (once or scheduled)

#### Step 6 — Wait for Indexer to Complete

```
Search → Indexers → Status: In Progress → Succeeded
```

#### Step 7 — Verify Index Data

```
Search → Indexes → Run search: *
→ Should return document chunks + vector embeddings
```

> **Tip:** Uncheck "Retrievable" on `text_vector` field to hide embeddings in results and make output readable.

#### Step 8 — Connect AI Search to Agent

1. In Foundry Agent → **Knowledge tab**
2. Click **Connect → Add**
3. Create new connection to your Azure AI Search resource
4. Select your index
5. Save → Agentic RAG is complete!

#### Step 9 — Test the Agent

```
Query: "What is the definition of a boundary according to John Townsend and Henry Cloud?"
→ Response cites the "Boundaries" book with grounded content
→ Debug panel shows the AI Search tool was called
```

### Index Schema for Agentic RAG

| Field | Type | Purpose |
|---|---|---|
| `parent_id` | String | Links chunk to source document |
| `chunk` | String (Searchable, Retrievable) | Text content of the chunk |
| `text_vector` | Collection(Single) | 1536-dim embedding vector |
| `title` | String (Retrievable) | Source document title |

### Deployment Options

Once the agent is working, you can:

| Option | How |
|---|---|
| **Code Integration** | Copy Python / JavaScript / C# code from Foundry |
| **Preview Link** | Share a test link with org members |
| **Microsoft Teams** | Publish agent directly to Teams |
| **Microsoft 365 Copilot** | Publish as a Copilot plugin |

---

## 11. Architecture Patterns

### Pattern 1: Standard RAG Pipeline

```mermaid
graph LR
    User["👤 User Query"] --> App["Application"]
    App --> AOAI["Azure OpenAI\n(Embed query)"]
    AOAI --> AIS["Azure AI Search\n(Hybrid Search)"]
    AIS --> Blob["Azure Blob Storage\n(Source documents)"]
    AIS --> App2["Top-K Chunks → App"]
    App2 --> Prompt["Construct Prompt\n(System + Chunks + Query)"]
    Prompt --> GPT["GPT-4o / GPT-4.1"]
    GPT --> Answer["Grounded Answer"]

    style GPT fill:#0f172a,color:#fff
    style AIS fill:#1e40af,color:#fff
```

### Pattern 2: Agentic RAG (Multi-Agent)

```mermaid
graph TD
    User["👤 User"] --> Orch["Orchestrator Agent\n(Semantic Kernel)"]
    Orch --> SearchAgent["Search Agent\n(Azure AI Search Tool)"]
    Orch --> CodeAgent["Code Execution Agent"]
    Orch --> MailAgent["Communication Agent"]
    SearchAgent --> AIS["Azure AI Search\n(Ebook Index)"]
    AIS --> Chunks["Grounded Chunks"]
    Chunks --> Orch
    Orch --> Answer["Final Grounded Response"]

    style AIS fill:#1e40af,color:#fff
    style Orch fill:#0f172a,color:#fff
```

### Pattern 3: Intelligent Document Processing

```mermaid
graph LR
    Upload["📄 Document Upload"] --> Blob2["Azure Blob Storage"]
    Blob2 --> Indexer["AI Search Indexer"]
    Indexer --> Skills["Skillset\n(OCR, NER, Chunking)"]
    Skills --> Embed2["Integrated Vectorization"]
    Embed2 --> Index["Search Index\n(Chunks + Vectors)"]
    Index --> Agent["AI Agent\n(RAG)"]

    style Index fill:#0f172a,color:#fff
    style Skills fill:#7c3aed,color:#fff
```

### Pattern 4: Enterprise Security Architecture

```mermaid
flowchart TB
    subgraph Client["👤 Client Layer"]
        WebApp["Web App\n(App Service)"]
        Func["Azure Function\n(Managed Identity)"]
    end

    subgraph Security["🔐 Security Layer"]
        APIM["Azure API Management\n(Rate limiting, JWT validation)"]
        Entra2["Azure Entra ID\n(Auth + RBAC)"]
        KV2["Azure Key Vault\n(CMK encryption keys)"]
    end

    subgraph Search["🔍 Azure AI Search"]
        PE2["Private Endpoint"]
        AIS2["Search Service\n(Private)"]
        Idx2["Index\n(Encrypted at rest)"]
    end

    subgraph Data["🗄️ Data Layer"]
        Blob3["Azure Blob\n(Private)"]  
        SQL2["Azure SQL\n(Private)"]
    end

    WebApp -->|"Bearer token"| APIM
    Func -->|"Managed Identity token"| APIM
    APIM --> Entra2
    Entra2 -->|"validated"| PE2
    PE2 --> AIS2
    AIS2 --> Idx2
    KV2 -.->|"encryption keys"| AIS2
    Blob3 --> AIS2
    SQL2 --> AIS2

    style AIS2 fill:#0f172a,color:#fff
    style Entra2 fill:#1e40af,color:#fff
    style KV2 fill:#dc2626,color:#fff
    style PE2 fill:#7c3aed,color:#fff
```

---

## 12. Interview Quick Reference

### Search Method Decision Tree

```mermaid
flowchart TD
    START(["🤔 Choose Search Strategy"])
    Q1{"Need semantic\nunderstanding?"}
    Q2{"Have stored\nvectors in index?"}
    Q3{"Need exact keyword\nor code matches too?"}
    Q4{"Need to maximise\nprecision of top results?"}

    BM25_OUT["✅ BM25 Full-Text Search\nFast, no embeddings needed"]
    VEC_OUT["✅ Pure Vector Search\nSemantic similarity only"]
    HYB_OUT["✅ Hybrid Search\nBM25 + Vector via RRF"]
    SEM_OUT["✅ Hybrid + Semantic Ranker\nBest precision for RAG"]
    FAQ_OUT["✅ BM25 + Filters\nSimple FAQ / structured lookup"]

    START --> Q1
    Q1 -->|"No — just keywords"| FAQ_OUT
    Q1 -->|"Yes"| Q2
    Q2 -->|"No"| BM25_OUT
    Q2 -->|"Yes"| Q3
    Q3 -->|"No — semantic only"| VEC_OUT
    Q3 -->|"Yes — both"| Q4
    Q4 -->|"No"| HYB_OUT
    Q4 -->|"Yes — RAG / Agent"| SEM_OUT

    style SEM_OUT fill:#059669,color:#fff
    style HYB_OUT fill:#1e40af,color:#fff
    style VEC_OUT fill:#7c3aed,color:#fff
    style BM25_OUT fill:#374151,color:#fff
    style FAQ_OUT fill:#374151,color:#fff
```

### Key Comparisons

| Dimension | BM25 | Vector Search | Hybrid | Semantic Ranker |
|---|---|---|---|---|
| **Based on** | Keyword frequency (TF-IDF) | Embedding similarity | RRF merge of both | L2 LLM re-ranking |
| **Good for** | Exact terms, codes | Intent, paraphrasing | Both | Precision of top results |
| **Index type** | Inverted index | Vector (HNSW) | Both | Re-ranking layer |
| **Requires embeddings** | No | Yes | Yes | No (reranks BM25/RRF results) |

### Recommended Configurations

| Use Case | Configuration |
|---|---|
| Enterprise RAG | Hybrid Search + Semantic Ranker |
| Simple FAQ lookup | BM25 only with filters |
| Semantic product search | Vector-only or hybrid |
| Multi-language corpus | BM25 with language analyzers |
| Agentic knowledge base | Integrated vectorization + Hybrid + Semantic Ranker |

### Critical Interview Answers

**Q: What is Reciprocal Rank Fusion?**
> RRF is the merging algorithm used in hybrid search. It combines ranked results from BM25 and vector search into a single list by scoring each document as `Σ 1/(rank_i + k)`. Documents appearing high in *both* lists get the highest combined score.

**Q: How does Semantic Ranker differ from vector search?**
> Semantic Ranker is a *post-retrieval re-ranking* step — it takes the top-50 BM25/hybrid results and re-ranks them using a language model (Bing-based) that understands query intent. It does NOT use stored embeddings. Vector search finds similar documents via cosine similarity on stored embedding vectors.

**Q: What is Integrated Vectorization?**
> A feature where Azure AI Search automatically generates embeddings for both documents (at index time) and queries (at query time) using a connected Azure OpenAI embedding model — eliminating the need for a separate embedding pipeline.

**Q: What's the difference between a Replica and a Partition?**
> A **Replica** is a copy of the index for concurrent query throughput and HA. A **Partition** is a shard of the index for increased storage capacity and indexing speed. Search Units = Replicas × Partitions.

**Q: What is Agentic RAG?**
> Agentic RAG connects an AI agent (running in Azure AI Foundry) to Azure AI Search as a knowledge tool. When the agent receives a query, it automatically calls the AI Search tool to retrieve relevant grounded document chunks from the index, then uses those chunks as context for the LLM response — ensuring answers are factual and cited.

**Q: How do you secure Azure AI Search in production?**
> Use: (1) **Private Endpoints** to restrict traffic to Azure VNet only, (2) **Managed Identity** for passwordless auth (no API keys in code), (3) **RBAC roles** for access control, (4) **Document-level security trimming** via OData filter expressions based on user identity, (5) **Customer-managed encryption keys** via Azure Key Vault.

---

## Appendix: Key Pricing Considerations

| Item | Cost Driver |
|---|---|
| AI Search Resource | Per Search Unit per hour (replicas × partitions) |
| Semantic Ranker | Free tier: 1,000 queries/month. Billed above that |
| Embedding generation | Azure OpenAI tokens (input-only, per 1K tokens) |
| Storage | Per GB in index per month |
| Indexer runs | Included but skillset AI enrichment billed separately |

#### Cost Components Breakdown

```mermaid
flowchart LR
    subgraph Compute["💻 Compute Cost\n(Biggest driver)"]
        SU2["Search Units\n= Replicas × Partitions\nBilled per hour"]
        Tier["Tier governs\nmax SU + storage:\nFree → Basic → S1 → S2"]
    end

    subgraph AI["🧠 AI Cost (Variable)"]
        Embed3["Embedding tokens\n(Azure OpenAI)\nPer 1K input tokens"]
        SemR2["Semantic Ranker\n1,000 free queries/mo\nBilled above threshold"]
        Skills3["Skillset enrichment\n(OCR, NER, Translate)\nPer 1K records"]
    end

    subgraph Storage["🗄️ Storage Cost"]
        IdxSize["Index storage\nPer GB/month"]
        KnowStore["Knowledge Store\n(Blob/Table)\nStandard storage rates"]
    end

    Total(["💰 Total Monthly Cost"])

    Compute --> Total
    AI --> Total
    Storage --> Total

    style Total fill:#059669,color:#fff
    style Compute fill:#0f172a,color:#fff
    style AI fill:#7c3aed,color:#fff
    style Storage fill:#1e40af,color:#fff
```

> **Cost tip from video:** Basic tier ~$75/month is sufficient for demos and small workloads. Standard tier starts around $250/month/SU. **Always delete resources after demos** to avoid unexpected charges.

---

*Last updated: June 2026 | Based on Azure AI Search API version 2024-07-01*

---

## Additional Material from Agentic-RAG-Azure-AI-Search.md

> Unique additions: query-planner, MCP-integration, and session-context sections.


> **Source:** [YouTube – Agentic RAG: build a reasoning retrieval engine with Azure AI Search | BRK142](https://www.youtube.com/watch?v=PeTmOidqHM8&t=5s)  
> **Event:** Microsoft Build 2025 · Session BRK142  
> **Topic:** Agentic Retrieval, Knowledge Base, Vector Search, Reasoning RAG  
> **Relevance:** ~40% improvement in answer relevance over classic RAG for complex queries

---

## 📋 Table of Contents

1. [Overview & Session Context](#overview--session-context)
2. [The Problem with Classic RAG](#the-problem-with-classic-rag)
3. [What Is Agentic Retrieval?](#what-is-agentic-retrieval)
4. [Core Architecture](#core-architecture)
5. [Key Components](#key-components)
   - [Knowledge Base](#1-knowledge-base-formerly-knowledge-agent)
   - [Query Planning Engine](#2-query-planning-engine)
   - [Knowledge Sources](#3-knowledge-sources)
   - [Semantic Ranker](#4-semantic-ranker)
   - [Answer Synthesis](#5-answer-synthesis)
6. [Vector Search & Embeddings Foundations](#vector-search--embeddings-foundations)
7. [Agentic Retrieval Flow — Step by Step](#agentic-retrieval-flow--step-by-step)
8. [Classic RAG vs Agentic RAG Comparison](#classic-rag-vs-agentic-rag-comparison)
9. [MCP Integration](#mcp-model-context-protocol-integration)
10. [API Reference](#api-reference)
11. [Code Examples](#code-examples)
12. [Observability & Debugging](#observability--debugging)
13. [Enterprise Features](#enterprise-features)
14. [Best Practices](#best-practices)
15. [Learning Resources](#learning-resources)
16. [Interview Talking Points](#interview-talking-points)

---

## Overview & Session Context

**BRK142** is a Microsoft Build 2025 breakout session that introduces **Agentic Retrieval** — a fundamental shift in how Azure AI Search works for AI-powered applications. The session covers the transition from simple, single-shot RAG patterns to a sophisticated **reasoning retrieval engine** that uses LLMs to autonomously plan, decompose, and execute multi-step search strategies.

### What This Session Announced
- General availability of **Agentic Retrieval** in Azure AI Search
- Introduction of the **Knowledge Base** object (formerly Knowledge Agent)
- Native **MCP (Model Context Protocol)** server support for Azure AI Search
- Up to **~40% improvement** in answer relevance for complex, multi-part queries
- Integration with **Azure AI Foundry** ecosystem for end-to-end agent pipelines

---

## The Problem with Classic RAG

Traditional RAG (Retrieval-Augmented Generation) has a fundamental limitation: it relies on a **single, static query** against a single search index.

```mermaid
flowchart LR
    U(["👤 User:\n'What hotels near the beach\nhave airport transport\nand allow pets?'"])
    SQ["📝 Single Query\n(as-is or slightly rewritten)"]
    IDX["🗄️ One Index"]
    TOP["📄 Top-K Results\n(may miss parts)"]
    LLM["🤖 LLM"]
    A(["❓ Partial Answer\n(misses nuance)"])

    U --> SQ --> IDX --> TOP --> LLM --> A

    style U fill:#D83B01,color:#fff,stroke:none
    style A fill:#D83B01,color:#fff,stroke:none
    style IDX fill:#5C2D91,color:#fff,stroke:none
    style LLM fill:#0078D4,color:#fff,stroke:none
```

### Pain Points of Classic RAG

| Problem | Impact |
|---|---|
| **Single query** — can't decompose complex questions | Misses information hidden under different keywords |
| **Single index** — no multi-source orchestration | Can't combine hotel data + travel guides + reviews |
| **Stateless** — ignores conversation history | Follow-up questions lose context |
| **Manual query formulation** — developer must craft the perfect query | Brittle, fails at edge cases |
| **No reasoning** — LLM used only at the end | Retrieval quality is the bottleneck |

> **Key insight from the session:** *"The bottleneck is no longer the language model — it's the retrieval."*

---

## What Is Agentic Retrieval?

**Agentic Retrieval** turns Azure AI Search into an autonomous **reasoning retrieval engine**. Instead of executing one query against one index, it uses an LLM (configured with a reasoning model) to:

1. Analyze the **conversation history and user intent**
2. **Decompose** complex questions into multiple targeted subqueries
3. Execute subqueries **in parallel** across multiple sources
4. **Rerank and interleave** results from all subqueries
5. **Synthesize** a final grounded response with citations

```mermaid
flowchart TD
    U(["👤 Complex User Query\n+ Conversation History"])
    KB["🧠 Knowledge Base\n(Reasoning Orchestrator)"]
    QP["📋 Query Planning\n(LLM decomposes intent)"]

    subgraph Parallel ["⚡ Parallel Subquery Execution"]
        SQ1["🔍 Subquery 1\n'beach hotels'"]
        SQ2["🔍 Subquery 2\n'airport transportation'"]
        SQ3["🔍 Subquery 3\n'pet-friendly policies'"]
    end

    subgraph Sources ["📚 Knowledge Sources"]
        IDX1["🗄️ Hotel Index"]
        IDX2["🗄️ Reviews Index"]
        WEB["🌐 Bing / Web"]
    end

    RR["🏆 Semantic Reranker\n(L3 Deep Learning)"]
    AS["✍️ Answer Synthesis\n(Grounded response + citations)"]
    R(["✅ Rich, Accurate Answer"])

    U --> KB
    KB --> QP
    QP --> Parallel
    SQ1 --> IDX1
    SQ2 --> IDX2
    SQ3 --> WEB
    IDX1 & IDX2 & WEB --> RR
    RR --> AS
    AS --> R

    style U fill:#0078D4,color:#fff,stroke:none
    style KB fill:#5C2D91,color:#fff,stroke:none
    style QP fill:#5C2D91,color:#fff,stroke:none
    style RR fill:#D83B01,color:#fff,stroke:none
    style AS fill:#D83B01,color:#fff,stroke:none
    style R fill:#107C10,color:#fff,stroke:none
    style Parallel fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
    style Sources fill:#FFF4CE,stroke:#D83B01,stroke-width:2px
```

---

## Core Architecture

```mermaid
flowchart TD
    subgraph App ["🖥️ Your Application / AI Agent"]
        Agent["Agent / LLM App"]
    end

    subgraph AIS ["☁️ Azure AI Search"]
        KB["🧠 Knowledge Base\n(Top-level orchestrator)"]
        QP["📋 Query Planner\n(connected LLM)"]
        SR["🏆 Semantic Ranker"]
        subgraph KS ["Knowledge Sources"]
            Idx1["📂 Azure Blob Index"]
            Idx2["📂 SharePoint Index"]
            Idx3["🌐 Bing Web Search"]
        end
    end

    subgraph AI_Foundry ["☁️ Azure AI Foundry"]
        LLM["🤖 Reasoning Model\n(GPT-4o, o3-mini, etc.)"]
    end

    MCP["🔌 MCP Server\n(Model Context Protocol)"]

    Agent -->|"REST / MCP"| KB
    Agent --> MCP
    MCP --> KB
    KB --> QP
    QP <-->|"query planning"| LLM
    KB --> KS
    KS --> SR
    SR --> KB
    KB -->|"grounded results + citations"| Agent

    style App fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
    style AIS fill:#FFF4CE,stroke:#D83B01,stroke-width:2px
    style AI_Foundry fill:#F3F2F1,stroke:#5C2D91,stroke-width:2px
    style KB fill:#5C2D91,color:#fff,stroke:none
    style QP fill:#5C2D91,color:#fff,stroke:none
    style SR fill:#D83B01,color:#fff,stroke:none
    style LLM fill:#0078D4,color:#fff,stroke:none
    style MCP fill:#107C10,color:#fff,stroke:none
```

---

## Key Components

### 1. Knowledge Base _(formerly Knowledge Agent)_

The **Knowledge Base** is the central orchestration object in Azure AI Search for agentic retrieval. It was introduced as "Knowledge Agent" at Build 2025 and renamed to **Knowledge Base** in later previews (`2025-11-01-preview` onward).

**Responsibilities:**
- Holds **retrieval instructions** (natural language guidance for the LLM)
- Connects to one or more **knowledge sources** (indexes, Bing, storage)
- Configures the **LLM connection** used for query planning
- Manages **reasoning effort** level
- Exposes the `retrieve` API endpoint

```json
// Knowledge Base definition (REST API)
{
  "name": "hotels-kb",
  "description": "Knowledge base for hotel search and recommendations",
  "defaultReasoningEffort": "medium",
  "defaultOutputSize": 10,
  "models": [
    {
      "name": "query-plan-model",
      "kind": "azureOpenAI",
      "azureOpenAIParameters": {
        "resourceUri": "https://<your-resource>.openai.azure.com",
        "deploymentId": "gpt-4o",
        "apiKey": "<key>"
      }
    }
  ],
  "knowledgeSources": [
    {
      "name": "hotels-index",
      "type": "azureSearchIndex",
      "indexName": "hotels",
      "referenceFieldName": "hotel_id"
    }
  ]
}
```

---

### 2. Query Planning Engine

The Query Planner is the **intelligence layer** of agentic retrieval. It is powered by an LLM (typically GPT-4o or a reasoning model like `o3-mini`) and performs:

- **Intent extraction** from user query + conversation history
- **Query decomposition** — breaks complex questions into focused atomic subqueries
- **Query rewriting** — transforms natural language into search-optimized terms
- **Source routing** — determines which knowledge sources to query for each subquery

#### Reasoning Effort Levels

| Level | Behavior | Use Case |
|---|---|---|
| `minimal` | Minimal LLM involvement — near-classic RAG | Simple, single-topic queries |
| `low` | Light query planning | Moderate complexity queries |
| `medium` | Full query decomposition + parallel execution | Complex, multi-part questions |

---

### 3. Knowledge Sources

Knowledge Sources are the **data connections** the Knowledge Base can query. Each source can be searched independently or in combination.

| Source Type | Description | Best For |
|---|---|---|
| **Azure Search Index** | Your own indexed content | Proprietary enterprise data |
| **Azure Blob Storage** | Files (PDF, DOCX, etc.) via integrated vectorization | Document libraries |
| **SharePoint** | Microsoft 365 content | Internal knowledge bases |
| **Bing Web Search** | Real-time public web content | Up-to-date external information |
| **Custom MCP Tools** | Any MCP-compatible data service | Custom APIs and databases |

---

### 4. Semantic Ranker

The **Semantic Ranker** is Azure AI Search's deep learning reranker — often called an **"L3 reranker"** (third layer of ranking, after BM25 and vector similarity).

```mermaid
flowchart LR
    RAW["📄 Raw Candidates\nfrom BM25 + Vector Search"]
    SR["🏆 Semantic Ranker\n(Deep Learning Model\nadapted from Bing)"]
    TOP["✅ Reranked Top Results\nwith semantic scores\n& captions"]

    RAW -->|"top 50 candidates"| SR
    SR -->|"top 5-10 results"| TOP

    style RAW fill:#5C2D91,color:#fff,stroke:none
    style SR fill:#D83B01,color:#fff,stroke:none
    style TOP fill:#107C10,color:#fff,stroke:none
```

**What makes it powerful:**
- Understands **semantic meaning**, not just keyword overlap
- Handles **negation** — distinguishes "no pets allowed" from "pets allowed"
- Captures **complex relationships** between query and document
- Generates **semantic captions** (highlighted relevant passages)
- Works across all subquery results, interleaving them by relevance

---

### 5. Answer Synthesis

Beyond returning ranked search results, the agentic retrieval pipeline can optionally include **Answer Synthesis** — an LLM step that:

- Takes all reranked chunks from all subqueries
- Generates a **natural language answer** grounded in the retrieved content
- Provides **inline citations** pointing back to source documents
- Produces a **structured metadata payload** (token counts, subquery details, timing)

---

## Vector Search & Embeddings Foundations

The session recaps the **vector similarity foundation** that underpins agentic retrieval:

### How Vector Search Works

```mermaid
flowchart TD
    subgraph Indexing ["📥 Index Time"]
        D["📄 Documents / Chunks"]
        EM1["⚙️ Embedding Model\n(text-embedding-3-large)"]
        VDB["🗄️ Vector Index\n(high-dimensional space)"]
        D --> EM1 --> VDB
    end

    subgraph Query ["🔍 Query Time"]
        Q["❓ User Query"]
        EM2["⚙️ Embedding Model\n(same model)"]
        QV["📐 Query Vector"]
        Q --> EM2 --> QV
    end

    CS["📏 Cosine Similarity\n(or Dot Product / Euclidean)"]
    NEAR["🎯 Nearest Neighbors\n(HNSW algorithm)"]

    QV --> CS
    VDB --> CS
    CS --> NEAR

    style Indexing fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
    style Query fill:#FFF4CE,stroke:#D83B01,stroke-width:2px
    style VDB fill:#0078D4,color:#fff,stroke:none
    style CS fill:#5C2D91,color:#fff,stroke:none
    style NEAR fill:#107C10,color:#fff,stroke:none
```

### Hybrid Search (Best of Both Worlds)

Azure AI Search supports **Hybrid Search** — combining BM25 (keyword) with vector search for maximum recall:

| Search Type | Strength | Weakness |
|---|---|---|
| **BM25 (Keyword)** | Exact term matching, fast | Misses synonyms, paraphrases |
| **Vector (Semantic)** | Understands meaning, handles paraphrases | Can miss exact terms |
| **Hybrid (BM25 + Vector)** | Best recall + best precision | Requires score fusion (RRF) |

**Reciprocal Rank Fusion (RRF)** is used to merge keyword and vector results before passing to the Semantic Ranker.

---

## Agentic Retrieval Flow — Step by Step

```mermaid
sequenceDiagram
    participant App as 🖥️ Application
    participant KB as 🧠 Knowledge Base
    participant QP as 📋 Query Planner (LLM)
    participant IDX as 🗄️ Search Indexes
    participant SR as 🏆 Semantic Ranker
    participant AS as ✍️ Answer Synthesis

    App->>KB: POST /retrieve<br/>{messages, reasoning_effort}
    KB->>QP: Send query + conversation history
    QP-->>KB: Return N subqueries<br/>(decomposed, rewritten)
    par Parallel Execution
        KB->>IDX: Execute Subquery 1 (hybrid)
        KB->>IDX: Execute Subquery 2 (hybrid)
        KB->>IDX: Execute Subquery 3 (hybrid)
    end
    IDX-->>KB: Raw candidates from all subqueries
    KB->>SR: Rerank all candidates together
    SR-->>KB: Ranked results with captions + scores
    KB->>AS: Synthesize grounded answer (optional)
    AS-->>KB: Natural language response + citations
    KB-->>App: retrieval_result {<br/>  content,<br/>  references,<br/>  activity_log,<br/>  token_usage<br/>}
```

---

## Classic RAG vs Agentic RAG Comparison

| Dimension | Classic RAG | Agentic RAG |
|---|---|---|
| **Query Strategy** | Single query, as-is | LLM decomposes into N subqueries |
| **Execution** | Sequential, one index | Parallel, multi-source |
| **Context Awareness** | Stateless per query | Uses full conversation history |
| **Query Formulation** | Developer-crafted | Autonomous LLM query planning |
| **Relevance** | Limited to single-query recall | ~40% improvement on complex queries |
| **Sources** | One index | Multiple indexes + Bing + files |
| **Reranking** | Optional semantic ranker | Built-in L3 semantic reranker |
| **Response** | Raw search results | Grounded answer + citations (optional) |
| **Observability** | Basic | Full activity log with token counts, timing, subqueries |
| **Interface** | Standard Search REST API | Knowledge Base API + MCP |
| **Developer Effort** | High — manual query crafting | Low — natural language instructions |

---

## MCP (Model Context Protocol) Integration

Azure AI Search now ships a **native MCP server**, making it a first-class data provider for any MCP-compatible agent framework.

### What MCP Enables

```mermaid
flowchart LR
    subgraph Agents ["🤖 MCP-Compatible Agents"]
        SK["Semantic Kernel"]
        LC["LangChain"]
        CLD["Claude Desktop"]
        CS["Cursor / Copilot Studio"]
    end

    MCP["🔌 Azure AI Search\nMCP Server"]

    subgraph KB_Layer ["☁️ Azure AI Search"]
        KB1["Knowledge Base 1\n(Products)"]
        KB2["Knowledge Base 2\n(HR Policies)"]
        KB3["Knowledge Base 3\n(Tech Docs)"]
    end

    Agents <-->|"MCP protocol"| MCP
    MCP --> KB1 & KB2 & KB3

    style MCP fill:#107C10,color:#fff,stroke:none
    style Agents fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
    style KB_Layer fill:#FFF4CE,stroke:#D83B01,stroke-width:2px
```

### MCP Tool Exposed

The MCP server exposes a `knowledge_base_retrieve` tool that any agent can call:

```python
# Conceptual: Agent using MCP to call Azure AI Search Knowledge Base
from mcp import ClientSession

async def search_enterprise_data(query: str, conversation_history: list):
    results = await session.call_tool(
        "knowledge_base_retrieve",
        arguments={
            "query": query,
            "messages": conversation_history,  # full conversation context
            "reasoning_effort": "medium"        # LLM-based query planning
        }
    )
    return results
```

---

## API Reference

### Create a Knowledge Base (REST)

```http
PUT https://<search-service>.search.windows.net/knowledgebases/hotels-kb
  ?api-version=2026-04-01
Content-Type: application/json
Authorization: Bearer <token>
```

```json
{
  "name": "hotels-kb",
  "defaultReasoningEffort": "medium",
  "defaultOutputSize": 10,
  "models": [
    {
      "name": "gpt4o-query-planner",
      "kind": "azureOpenAI",
      "azureOpenAIParameters": {
        "resourceUri": "https://<openai-resource>.openai.azure.com",
        "deploymentId": "gpt-4o"
      }
    }
  ],
  "knowledgeSources": [
    {
      "name": "hotels-index",
      "type": "azureSearchIndex",
      "indexName": "hotels",
      "referenceFieldName": "hotel_id"
    },
    {
      "name": "reviews-index",
      "type": "azureSearchIndex",
      "indexName": "hotel-reviews",
      "referenceFieldName": "review_id"
    }
  ]
}
```

### Perform Agentic Retrieval (REST)

```http
POST https://<search-service>.search.windows.net/knowledgebases/hotels-kb/retrieve
  ?api-version=2026-04-01
Content-Type: application/json
```

```json
{
  "messages": [
    {
      "role": "user",
      "content": "What beach hotels have airport transportation and allow pets?"
    }
  ],
  "reasoning_effort": "medium",
  "output_size": 5,
  "include_references": true
}
```

### Retrieve Response Structure

```json
{
  "retrieval_result": {
    "content": [
      {
        "chunk_id": "hotel-123-chunk-2",
        "content": "Azure Beach Resort offers complimentary airport shuttle...",
        "semantic_score": 0.94,
        "caption": "...airport shuttle service and pet-friendly rooms from $150/night..."
      }
    ],
    "references": [
      {
        "id": "hotel-123",
        "title": "Azure Beach Resort",
        "source_url": "https://...",
        "hotel_id": "BH-123"
      }
    ],
    "activity_log": [
      {
        "step": "query_planning",
        "subqueries": [
          "beach hotels with airport transportation",
          "pet-friendly hotel policies",
          "beach resort shuttle service"
        ],
        "tokens_used": 342,
        "duration_ms": 1240
      },
      {
        "step": "retrieval",
        "sources_queried": ["hotels-index", "reviews-index"],
        "candidates_retrieved": 48,
        "duration_ms": 380
      },
      {
        "step": "reranking",
        "input_count": 48,
        "output_count": 5,
        "duration_ms": 220
      }
    ],
    "token_usage": {
      "query_planning_tokens": 342,
      "total_tokens": 342
    }
  }
}
```

---

## Code Examples

### Python — Full Agentic Retrieval Pipeline

```python
import os
from azure.identity import DefaultAzureCredential
from azure.search.documents.knowledgebases import KnowledgeBaseRetrievalClient

# Initialize the client
client = KnowledgeBaseRetrievalClient(
    endpoint=os.environ["AZURE_SEARCH_ENDPOINT"],
    credential=DefaultAzureCredential()
)

# Conversation history (enables context-aware retrieval)
conversation_history = [
    {"role": "user", "content": "I'm planning a beach vacation with my dog."},
    {"role": "assistant", "content": "I'd be happy to help! What's your budget?"},
    {"role": "user", "content": "Around $200/night. Also need airport transportation."}
]

# Perform agentic retrieval
response = client.retrieve(
    knowledge_base_name="hotels-kb",
    messages=conversation_history,
    reasoning_effort="medium"   # LLM plans and decomposes the query
)

# Process results
for chunk in response.retrieval_result.content:
    print(f"[Score: {chunk.semantic_score:.2f}] {chunk.caption}")
    print(f"  → Source: {chunk.chunk_id}\n")

# Inspect the query planner's decisions
for step in response.retrieval_result.activity_log:
    if step["step"] == "query_planning":
        print(f"Generated subqueries: {step['subqueries']}")
        print(f"Tokens used for planning: {step['tokens_used']}")
```

### Python — With Answer Synthesis

```python
# Enable full answer synthesis (LLM generates a grounded response)
response = client.retrieve(
    knowledge_base_name="hotels-kb",
    messages=conversation_history,
    reasoning_effort="medium",
    generate_answer=True   # triggers the answer synthesis step
)

# Full grounded natural language answer with citations
print(response.retrieval_result.answer.content)
# → "Based on your budget of $200/night and requirement for airport 
#    transportation with a pet-friendly policy, I found 3 hotels:
#    1. Azure Beach Resort [1] offers pet-friendly rooms from $175/night
#       with a complimentary airport shuttle..."

# Citations
for ref in response.retrieval_result.references:
    print(f"[{ref['id']}] {ref['title']} — {ref['source_url']}")
```

### Semantic Kernel Integration

```python
from semantic_kernel.connectors.search import AzureAISearchConnector
from semantic_kernel.agents import AzureAIAgent

# Register Azure AI Search Knowledge Base as a plugin
search_connector = AzureAISearchConnector(
    endpoint=os.environ["AZURE_SEARCH_ENDPOINT"],
    knowledge_base_name="hotels-kb",
    credential=DefaultAzureCredential(),
    reasoning_effort="medium"
)

# The agent can now autonomously call the knowledge base
agent = AzureAIAgent(
    kernel=kernel,
    name="TravelAssistant",
    instructions="Help users find hotels. Use the search tool to find relevant options."
)
# Agent will automatically invoke agentic retrieval when needed
```

### Install Required Packages

```bash
# Python SDK (preview for latest agentic retrieval features)
pip install azure-search-documents --pre
pip install azure-identity
pip install semantic-kernel

# For MCP integration
pip install mcp
```

---

## Observability & Debugging

One of the key features highlighted in the session is the **full activity log** returned with every agentic retrieval response.

```mermaid
flowchart LR
    RT["🔄 retrieve() call"]
    AL["📊 activity_log"]

    subgraph Log ["Activity Log Contents"]
        QPS["📋 Query Planning Step\n• Subquery texts\n• Tokens consumed\n• Reasoning effort level\n• Duration ms"]
        RS["🔍 Retrieval Step\n• Sources queried\n• Candidates per source\n• Hybrid search details\n• Duration ms"]
        RRS["🏆 Reranking Step\n• Input candidate count\n• Output count\n• Duration ms"]
        SYN["✍️ Synthesis Step\n• LLM tokens used\n• Duration ms"]
    end

    RT --> AL
    AL --> QPS & RS & RRS & SYN

    style RT fill:#0078D4,color:#fff,stroke:none
    style AL fill:#5C2D91,color:#fff,stroke:none
    style Log fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
```

### What You Can Debug

- **Why did it generate these subqueries?** → Check `query_planning` step
- **Which sources were queried?** → Check `retrieval` step `sources_queried`
- **How many candidates were reranked?** → Check `reranking` step
- **What did each subquery cost in tokens?** → Check `tokens_used` per step
- **Where is the latency?** → Check `duration_ms` per step

---

## Enterprise Features

### Security & Access Control

```mermaid
flowchart TD
    User["👤 User"]
    App["🖥️ Application"]
    RBAC["🔐 Azure RBAC\n(Role-Based Access Control)"]
    MI["🪪 Managed Identity"]
    KB["🧠 Knowledge Base"]
    IDX["🗄️ Search Indexes\n(row-level security)"]

    User --> App
    App -->|"Azure AD token"| RBAC
    RBAC -->|"authorized"| MI
    MI -->|"federated access"| KB
    KB --> IDX

    note1["🔒 No API keys in code\nNo secrets in config\nAudit logs in Azure Monitor"]

    style RBAC fill:#D83B01,color:#fff,stroke:none
    style MI fill:#5C2D91,color:#fff,stroke:none
    style KB fill:#0078D4,color:#fff,stroke:none
```

- **Managed Identity** — no secrets or API keys in application code
- **Row-level security** — search index filters respect user permissions
- **Azure Monitor integration** — all retrieve calls logged for audit
- **Private endpoints** — keep traffic inside your VNet
- **Customer-managed keys** — encrypt index data with your own keys

### Data Residency & Compliance
- Knowledge Base and indexes remain **within your Azure region**
- **No data leaves your tenant** during query planning (LLM is also in your subscription)
- Compliant with **GDPR, HIPAA, SOC 2** (inherits Azure AI Search certifications)

---

## Best Practices

### Knowledge Base Design
- ✅ Write **clear, descriptive retrieval instructions** in natural language — the LLM reads them
- ✅ Use **`medium` reasoning effort** for complex queries; `low` for simple lookup tasks
- ✅ Configure `output_size` to match what your LLM's context window can handle (avoid over-fetching)
- ✅ Use **separate indexes** for different content types (don't mix hotel data with travel guides)
- ❌ Don't put everything in one massive knowledge source — use smart routing across sources

### Index Design for Agentic Retrieval
- ✅ Enable **integrated vectorization** — let Azure AI Search auto-embed your content
- ✅ Add **semantic configuration** to your index to enable the L3 reranker
- ✅ Include a **`reference_field`** (stable ID) so citations in responses are accurate
- ✅ Chunk documents at **512–1024 tokens** — smaller chunks = more precise retrieval
- ✅ Use **hybrid search** (BM25 + vector) — higher recall than either alone

### Cost Optimization
- ✅ Use `reasoning_effort: "low"` for simple, single-topic queries — save LLM tokens
- ✅ Set `output_size` conservatively — you pay for reranking computation on all candidates
- ✅ Cache Knowledge Base definitions — they don't change per query
- ✅ Monitor `token_usage` in activity logs — identify expensive query patterns
- ❌ Don't enable `generate_answer` for every query — only when a full response is needed

### Integration Patterns
- ✅ Use **MCP server** to expose your Knowledge Base to multiple agents without code duplication
- ✅ Pass **full conversation history** in `messages` — context-aware retrieval dramatically improves relevance
- ✅ Log the **activity log** to Application Insights for production monitoring
- ✅ Use **Azure AI Foundry** as the orchestration platform — native integration with Knowledge Base

---

## Learning Resources

| Resource | Link | Type |
|---|---|---|
| Azure AI Search Agentic Retrieval Docs | [learn.microsoft.com/azure/search/agentic-retrieval](https://learn.microsoft.com/en-us/azure/search/search-agentic-retrieval-overview) | Official Docs |
| Knowledge Base API Reference | [learn.microsoft.com/rest/api/searchservice](https://learn.microsoft.com/en-us/rest/api/searchservice/) | API Docs |
| Azure AI Search Python Samples | [github.com/Azure-Samples/azure-search-python-samples](https://github.com/Azure-Samples/azure-search-python-samples) | Code Samples |
| MCP Server for Azure AI Search | [learn.microsoft.com/azure/search/search-get-started-mcp](https://learn.microsoft.com/en-us/azure/search/search-get-started-mcp) | Tutorial |
| Semantic Ranker Overview | [learn.microsoft.com/azure/search/semantic-search-overview](https://learn.microsoft.com/en-us/azure/search/semantic-search-overview) | Docs |
| Azure AI Foundry | [ai.azure.com](https://ai.azure.com) | Platform |
| Build 2025 Session BRK142 | [youtube.com/watch?v=PeTmOidqHM8](https://www.youtube.com/watch?v=PeTmOidqHM8) | Video |

---

## Interview Talking Points

### "What is Agentic RAG and how is it different from classic RAG?"

> Classic RAG performs a single search query against a single index and feeds the top-K results to an LLM to generate an answer. Agentic RAG — as implemented in Azure AI Search — introduces a reasoning layer where an LLM analyzes the user's intent and conversation history to autonomously decompose complex questions into multiple subqueries, execute them in parallel across multiple data sources, and synthesize a grounded response. This results in roughly 40% better relevance for complex, multi-part questions.

### "What is a Knowledge Base in Azure AI Search?"

> A Knowledge Base (formerly Knowledge Agent, introduced at Build 2025) is the top-level orchestration object in Azure AI Search that manages agentic retrieval. It holds retrieval instructions in natural language, connects to one or more knowledge sources (indexed content, SharePoint, Bing), configures the LLM used for query planning, and exposes a `retrieve` endpoint. Instead of calling a raw search API, your agent or app calls the Knowledge Base, which handles all the intelligence internally.

### "How does the Semantic Ranker work?"

> The Semantic Ranker is an L3 reranker — it runs after initial BM25 and vector search retrieval. It uses a deep learning model (adapted from Bing's ranking technology) to re-score the top candidate documents based on semantic meaning rather than just term overlap or vector distance. It understands complex relationships, negation, and context. It also generates semantic captions — highlighted excerpts that explain why a document is relevant. In agentic retrieval, it reranks results across all subqueries together, interleaving them by relevance.

### "What is the MCP integration in Azure AI Search?"

> Azure AI Search ships a native MCP (Model Context Protocol) server that exposes your Knowledge Bases as tools any MCP-compatible agent can call. This means agents built in Semantic Kernel, LangChain, Claude Desktop, or Cursor can discover and use your Azure AI Search knowledge bases without any custom integration code. The `knowledge_base_retrieve` tool accepts the query and conversation history and returns grounded results with citations.

### "What does the reasoning_effort parameter control?"

> `reasoning_effort` controls how much LLM participation happens during query planning. At `minimal`, the system behaves close to classic RAG with minimal LLM involvement. At `medium`, the LLM fully decomposes the user query into multiple targeted subqueries, determines which knowledge sources to query for each, and may rewrite queries to improve retrieval. Higher effort = better relevance for complex queries, but also higher latency and LLM token cost. The activity log shows exactly how many tokens were consumed at each step.

---

*Last Updated: June 2026 | Source: Microsoft Build 2025 · BRK142 — Agentic RAG: Build a Reasoning Retrieval Engine with Azure AI Search*

---

## Additional Material from Azure-AI-Foundry-RAG-Complete-Guide.md

> Unique additions: content-prep pipeline and Foundry 4-pillars framing.


> **Sources:** Azure AI Foundry Blog + Microsoft Learn RAG Overview (Azure AI Search)
> **Last Updated:** June 2026

---

## Table of Contents

1. [What is Azure AI Foundry?](#1-what-is-azure-ai-foundry)
2. [Core Pillars of Azure AI Foundry](#2-core-pillars-of-azure-ai-foundry)
3. [Azure AI Foundry as an App and Agent Factory](#3-azure-ai-foundry-as-an-app-and-agent-factory)
4. [Key Components and Services](#4-key-components-and-services)
5. [RAG and Generative AI with Azure AI Search](#5-rag-and-generative-ai-with-azure-ai-search)
6. [Agentic Retrieval vs Classic RAG](#6-agentic-retrieval-vs-classic-rag)
7. [Content Preparation for RAG](#7-content-preparation-for-rag)
8. [Security and Governance](#8-security-and-governance)
9. [Getting Started](#9-getting-started)
10. [Interview Q&A Cheatsheet](#10-interview-qa-cheatsheet)

---

## 1. What is Azure AI Foundry?

**Azure AI Foundry** is Microsoft's unified platform for building, deploying, and managing AI applications and agents at enterprise scale. It acts as a factory — providing the tools, models, infrastructure, and governance required to go from prototype to production-grade AI systems.

### Key Value Propositions

| Feature | Description |
|---|---|
| **Unified Portal** | Single interface for model selection, deployment, evaluation, and monitoring |
| **Model Catalog** | Access to 1,700+ models including OpenAI GPT-4o, Meta Llama, Mistral, and Azure-curated models |
| **Agent Factory** | Built-in tools to create multi-agent systems with tool use, memory, and orchestration |
| **Enterprise Readiness** | Built-in responsible AI, security, compliance, and governance controls |
| **Foundry IQ** | Knowledge layer that grounds agents with your enterprise data |

---

## 2. Core Pillars of Azure AI Foundry

### Pillar 1: Explore and Select Models
- **Model Catalog**: Browse and compare models from OpenAI, Meta, Mistral, Cohere, and Microsoft
- **Benchmarks & Evaluations**: Side-by-side model comparisons based on accuracy, latency, cost
- **Fine-tuning**: Customize base models with your proprietary data using supervised fine-tuning (SFT)
- **Distillation**: Create smaller, efficient models from larger frontier models

### Pillar 2: Build AI Applications
- **Azure AI Studio**: Low-code/pro-code IDE for building and testing AI apps
- **Prompt Flow**: Visual workflow builder for LLM orchestration pipelines
- **Code-first SDKs**: Python, .NET, Java, JavaScript SDKs for programmatic control
- **Azure AI Inference API**: Unified endpoint to call any deployed model

### Pillar 3: Build AI Agents
- **Azure AI Agent Service**: Managed service to create autonomous agents with tool access
- **Multi-Agent Orchestration**: Agents that delegate tasks to specialized sub-agents
- **Built-in Tools**: Code interpreter, Bing grounding, Azure AI Search, file search
- **Semantic Kernel Integration**: .NET/Python SDK for structured agent development

### Pillar 4: Evaluate and Monitor
- **Built-in Evaluators**: Groundedness, coherence, fluency, relevance, safety metrics
- **Custom Evaluators**: Define domain-specific evaluation criteria
- **Tracing and Observability**: End-to-end request tracing for debugging and optimization
- **Online Evaluation**: Continuous monitoring of deployed models in production

### Pillar 5: Deploy and Scale
- **Managed Online Endpoints**: Fully managed REST API endpoints with autoscaling
- **Serverless API (Pay-per-token)**: No infrastructure management, billed per token
- **Provisioned Throughput**: Reserved capacity for predictable performance SLAs
- **Global Deployment**: Multi-region deployments for low latency and high availability

---

## 3. Azure AI Foundry as an App and Agent Factory

The "factory" metaphor captures how Foundry industrializes AI development — moving from one-off experiments to repeatable, reliable AI production.

### The Factory Model

```mermaid
flowchart TD
    subgraph Foundry["☁️ Azure AI Foundry"]
        direction TB
        MC["🤖 Models Catalog\nGPT-4o · Llama · Mistral · Phi"]
        TS["🔧 Tools & Skills\nCode Interpreter · Bing · Functions"]
        KR["🧠 Knowledge / RAG\nFoundry IQ · AI Search"]

        MC --> AO
        TS --> AO
        KR --> AO

        AO["⚙️ Agent / App Orchestration\nPrompt Flow · Semantic Kernel · SDK"]
        AO --> DM["🚀 Deploy & Monitor\nEndpoints · Evaluation · Tracing"]
    end

    ED["📦 Enterprise Data\nSharePoint · Blob · DB · APIs"] --> KR
    DM --> US["👤 End Users & Applications"]

    classDef model fill:#0078D4,stroke:#005A9E,color:#fff,rx:8
    classDef tools fill:#7719AA,stroke:#5A0E80,color:#fff,rx:8
    classDef knowledge fill:#107C10,stroke:#0A5C0A,color:#fff,rx:8
    classDef orchestration fill:#FF8C00,stroke:#CC7000,color:#fff,rx:8
    classDef deploy fill:#E81123,stroke:#B30D1A,color:#fff,rx:8
    classDef external fill:#605E5C,stroke:#3B3A39,color:#fff,rx:8
    classDef users fill:#00B294,stroke:#007D68,color:#fff,rx:8

    class MC model
    class TS tools
    class KR knowledge
    class AO orchestration
    class DM deploy
    class ED external
    class US users
```

### What Makes It a "Factory"?

1. **Standardized Inputs**: Connectors to enterprise data (SharePoint, Blob, databases, APIs)
2. **Assembly Line**:

```mermaid
flowchart LR
    IN["📥 Ingest"] --> CH["✂️ Chunk"]
    CH --> EM["🔢 Embed"]
    EM --> IX["🗂️ Index"]
    IX --> RT["🔍 Retrieve"]
    RT --> GN["✍️ Generate"]
    GN --> EV["✅ Evaluate"]

    classDef ingest  fill:#0078D4,stroke:#005A9E,color:#fff
    classDef chunk   fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef embed   fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef index   fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef retrieve fill:#E81123,stroke:#B30D1A,color:#fff
    classDef generate fill:#00B294,stroke:#007D68,color:#fff
    classDef evaluate fill:#605E5C,stroke:#3B3A39,color:#fff

    class IN ingest
    class CH chunk
    class EM embed
    class IX index
    class RT retrieve
    class GN generate
    class EV evaluate
```
3. **Quality Control**: Automated evaluation, safety filters, content moderation
4. **Mass Customization**: Fine-tuning and distillation for domain-specific models
5. **Continuous Delivery**: CI/CD pipelines for model and app updates (MLOps/LLMOps)

---

## 4. Key Components and Services

### Azure AI Foundry Hub and Projects

| Concept | Description |
|---|---|
| **Hub** | Top-level resource shared across teams; governs shared connections, compute, and compliance |
| **Project** | Workspace scoped to a specific app or team; inherits hub settings |
| **Connections** | Pre-configured credentials to Azure OpenAI, AI Search, Storage, custom endpoints |

### Foundry IQ — The Knowledge Layer

**Foundry IQ** is Azure AI Foundry's unified knowledge layer that connects agents to enterprise data. It uses **Agentic Retrieval** from Azure AI Search to:
- Understand complex, conversational queries
- Query multiple knowledge sources simultaneously
- Return structured, cited responses optimized for LLM consumption
- Enforce document-level security and governance

### Azure AI Agent Service

- **Stateful Agents**: Automatically manages conversation threads and memory
- **Tool Calling**: Agents can call external functions, APIs, and built-in tools
- **Built-in Tools Available**:
  - File Search (vector store)
  - Code Interpreter (sandboxed Python execution)
  - Bing Grounding (real-time web search)
  - Azure AI Search (enterprise knowledge)
  - Azure Functions (custom business logic)
- **Streaming**: Real-time token streaming for responsive UX

### Semantic Kernel (SK)

Microsoft's open-source SDK for building AI agents and orchestration pipelines.

```python
# Example: Creating an agent with Semantic Kernel
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion

kernel = Kernel()
kernel.add_service(AzureChatCompletion(
    deployment_name="gpt-4o",
    endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"]
))
```

---

## 5. RAG and Generative AI with Azure AI Search

*Source: [Microsoft Learn — RAG and Generative AI](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)*

**Retrieval-Augmented Generation (RAG)** is a pattern that extends LLM capabilities by grounding responses in your proprietary content. While conceptually simple, RAG implementations face significant engineering challenges.

### The Challenges of RAG

| Challenge | Description |
|---|---|
| **Query Understanding** | Users ask complex, conversational, or vague questions. Traditional keyword search fails when queries don't match document terminology. The system must understand *intent*, not just match words. |
| **Multi-Source Data Access** | Enterprise content spans SharePoint, databases, blob storage, and other platforms. A unified search corpus without disrupting data operations is essential. |
| **Token Constraints** | LLMs accept limited token inputs. The retrieval system must return highly relevant, concise results — not exhaustive document dumps. GPT-4o has ~128k token context window. |
| **Response Time Expectations** | Users expect AI-powered answers in seconds. The retrieval system must balance thoroughness with speed. |
| **Security and Governance** | Opening private content to LLMs requires granular access control. Users and agents must only retrieve authorized content. |

### How Azure AI Search Meets RAG Challenges

Azure AI Search provides two approaches:

1. **Agentic Retrieval (Preview)**: A complete RAG pipeline with LLM-assisted query planning, multi-source access, and structured responses optimized for agent consumption.
2. **Classic RAG Pattern**: The proven approach using hybrid search and semantic ranking, ideal for simpler requirements or when GA features are required.

---

## 6. Agentic Retrieval vs Classic RAG

### Challenge-by-Challenge Comparison

#### Query Understanding

**Problem:** User asks "What's our PTO policy for remote workers hired after 2023?" but documents say "time off," "telecommute," and "recent hires."

| | Agentic Retrieval | Classic RAG |
|---|---|---|
| **Approach** | LLM generates multiple targeted subqueries; decomposes complex questions; uses conversation history | Hybrid queries (keyword + vector); semantic ranking re-scores by meaning |
| **Best for** | Conversational, multi-part questions | Direct lookup and structured queries |

#### Multi-Source Data Access

**Problem:** HR policies in SharePoint, benefits in databases, company news on web pages.

| | Agentic Retrieval | Classic RAG |
|---|---|---|
| **Approach** | Knowledge bases unify multiple sources; direct query against SharePoint and Bing without indexing; single query interface | Indexers pull from 10+ Azure data sources; custom skills pipeline for chunking and vectorization |
| **Best for** | Federated data across many live sources | Controlled, pre-indexed corpus |

#### Token Constraint Management

**Problem:** GPT-4 accepts ~128k tokens, but you have 10,000 pages of documentation.

| | Agentic Retrieval | Classic RAG |
|---|---|---|
| **Approach** | Returns structured response with only the most relevant chunks; built-in citation tracking; optional answer synthesis | Semantic ranking for top-50 results; configurable top-k/top-n limits; scoring profiles |

#### Response Time

**Problem:** Users expect answers in 3-5 seconds.

| | Agentic Retrieval | Classic RAG |
|---|---|---|
| **Approach** | Parallel subquery execution; adjustable reasoning effort (minimal/low/medium) | Millisecond query response; simpler architecture with fewer failure points |

#### Security

**Problem:** Finance data accessible only to finance team, even when executive asks the chatbot.

| | Agentic Retrieval | Classic RAG |
|---|---|---|
| **Approach** | Knowledge source-level access control; inherits SharePoint permissions; Microsoft Entra ID metadata | Document-level security trimming; filter-based security at query time; network isolation via private endpoints |

### When to Use Which

**Use Agentic Retrieval when:**
- Your client is an agent or chatbot
- You need the highest possible relevance and accuracy
- Queries are complex or conversational
- You want structured responses with citations and query details
- You're building new RAG implementations

**Use Classic RAG when:**
- You need generally available (GA) features only
- Simplicity and speed are priorities over advanced relevance
- You have existing orchestration code to preserve
- You need fine-grained control over the query pipeline

---

## 7. Content Preparation for RAG

RAG quality depends heavily on how you prepare content for retrieval.

### Content Challenges and Solutions

| Content Challenge | How Azure AI Search Helps |
|---|---|
| **Large Documents** | Automatic chunking (built-in or via skills) |
| **Multiple Languages** | 50+ language analyzers for text; multilingual vectors |
| **Images and PDFs** | OCR, image analysis, image verbalization, document extraction skills |
| **Semantic Similarity Search** | Integrated vectorization (Azure OpenAI, Azure Vision in Foundry Tools, custom) |
| **Terminology Mismatches** | Synonym maps, semantic ranking |

### Maximizing Relevance and Recall

**During Indexing:**
1. **Chunking** — Subdivide large documents so portions can be matched independently
2. **Vectorization** — Create embeddings for vector similarity search
3. **Metadata Enrichment** — Add document metadata for filtering and boosting

**During Querying:**

```mermaid
flowchart LR
    Q["🔎 User Query"] --> KW["Keyword Search\nBM25"]
    Q --> VS["Vector Search\nEmbeddings"]
    KW --> RRF["Reciprocal Rank\nFusion - RRF"]
    VS --> RRF
    RRF --> SR["📊 Semantic Ranking\nre-rank by meaning"]
    SR --> LLM["🤖 Top-K Results\nto LLM"]

    classDef query    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef keyword  fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef vector   fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef rrf      fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef semantic fill:#E81123,stroke:#B30D1A,color:#fff
    classDef llm      fill:#00B294,stroke:#007D68,color:#fff

    class Q query
    class KW keyword
    class VS vector
    class RRF rrf
    class SR semantic
    class LLM llm
```

- **Hybrid queries**: Combine keyword (non-vector) and vector search for maximum recall
- **Semantic ranking**: Built into agentic retrieval; optional for classic RAG
- **Scoring profiles**: Boost specific fields or criteria
- **Vector weighting**: Fine-tune balance between keyword and semantic signals
- **Minimum thresholds**: Exclude low-confidence results

### Agentic Retrieval Pipeline (New Architecture)

```mermaid
flowchart TD
    UQ["👤 User Query"] --> QP["🧠 LLM Query Planner\nDecomposes into targeted subqueries\nUses conversation history"]

    QP --> SQ1["Subquery 1"]
    QP --> SQ2["Subquery 2"]
    QP --> SQ3["Subquery 3"]

    SQ1 --> AIS["🗂️ Azure AI Search Index"]
    SQ2 --> SP["📁 SharePoint\nRemote — no indexing needed"]
    SQ3 --> BW["🌐 Bing\nLive web search"]

    AIS --> PE["⚡ Parallel Execution\nAll subqueries run simultaneously"]
    SP  --> PE
    BW  --> PE

    PE --> SR["📋 Structured Response\nChunks + Citations + Query Activity Log"]
    SR --> LG["✍️ LLM Answer Generation\nGPT-4o / Azure OpenAI"]
    LG --> FR["💬 Final Response to User"]

    classDef userNode   fill:#0078D4,stroke:#005A9E,color:#fff,rx:12
    classDef planNode   fill:#7719AA,stroke:#5A0E80,color:#fff,rx:12
    classDef subqNode   fill:#FF8C00,stroke:#CC7000,color:#fff,rx:8
    classDef srcAIS     fill:#107C10,stroke:#0A5C0A,color:#fff,rx:8
    classDef srcSP      fill:#0078D4,stroke:#005A9E,color:#fff,rx:8
    classDef srcBing    fill:#00B294,stroke:#007D68,color:#fff,rx:8
    classDef parallelNode fill:#605E5C,stroke:#3B3A39,color:#fff,rx:8
    classDef structNode fill:#E81123,stroke:#B30D1A,color:#fff,rx:8
    classDef llmNode    fill:#7719AA,stroke:#5A0E80,color:#fff,rx:8
    classDef finalNode  fill:#107C10,stroke:#0A5C0A,color:#fff,rx:12

    class UQ userNode
    class QP planNode
    class SQ1,SQ2,SQ3 subqNode
    class AIS srcAIS
    class SP srcSP
    class BW srcBing
    class PE parallelNode
    class SR structNode
    class LG llmNode
    class FR finalNode
```

### Classic RAG Pipeline (Proven Architecture)

```mermaid
flowchart TD
    UQ["👤 User Query"] --> HQ["🔍 Single Hybrid Query\nKeyword + Vector combined"]
    HQ --> AIS["🗂️ Azure AI Search Index\nPre-indexed enterprise corpus"]
    AIS --> SR["📊 Semantic Ranking\nTop 50 results re-ranked by meaning"]
    SR --> TK["📄 Return Top-K Chunks\nFlattened result set"]
    TK --> LG["✍️ LLM Answer Generation\nYour orchestration code"]
    LG --> FR["💬 Final Response to User"]

    classDef userNode   fill:#0078D4,stroke:#005A9E,color:#fff,rx:12
    classDef queryNode  fill:#FF8C00,stroke:#CC7000,color:#fff,rx:8
    classDef indexNode  fill:#107C10,stroke:#0A5C0A,color:#fff,rx:8
    classDef rankNode   fill:#E81123,stroke:#B30D1A,color:#fff,rx:8
    classDef chunkNode  fill:#7719AA,stroke:#5A0E80,color:#fff,rx:8
    classDef llmNode    fill:#605E5C,stroke:#3B3A39,color:#fff,rx:8
    classDef finalNode  fill:#00B294,stroke:#007D68,color:#fff,rx:12

    class UQ userNode
    class HQ queryNode
    class AIS indexNode
    class SR rankNode
    class TK chunkNode
    class LG llmNode
    class FR finalNode
```

---

## 8. Security and Governance

### Responsible AI in Azure AI Foundry

| Control | Description |
|---|---|
| **Content Safety** | Azure AI Content Safety filters harmful, violent, sexual, or hate content |
| **Groundedness Detection** | Detects hallucinations — responses not supported by retrieved context |
| **Protected Material Detection** | Identifies copyrighted material in model outputs |
| **Prompt Shield** | Defends against jailbreak and prompt injection attacks |
| **Custom Blocklists** | Define domain-specific prohibited terms and topics |

### Data Security

- **Private Endpoints**: All traffic stays within Azure VNet — no public internet exposure
- **Managed Identities**: Passwordless authentication between Azure services
- **Customer-Managed Keys (CMK)**: Bring your own encryption keys via Azure Key Vault
- **Microsoft Entra ID Integration**: Role-Based Access Control (RBAC) for all resources
- **Document-Level Security Trimming**: Users only see search results they're authorized to access

### Compliance
- SOC 2, ISO 27001, HIPAA, FedRAMP (varies by region and SKU)
- Data residency controls for regulated industries
- Audit logging via Azure Monitor and Microsoft Defender for Cloud

---

## 9. Getting Started

### Quick Start Options

#### Option 1: Azure AI Foundry Portal
1. Go to [ai.azure.com](https://ai.azure.com)
2. Create a Hub and Project
3. Deploy a model from the catalog (e.g., GPT-4o via serverless API)
4. Use Prompt Flow to build your first RAG pipeline

#### Option 2: Agentic Retrieval (Code-First)
```python
# Quickstart: Agentic Retrieval with Azure AI Search
from azure.search.documents import SearchClient
from azure.search.documents.agent import KnowledgeAgentRetrievalClient

client = KnowledgeAgentRetrievalClient(
    endpoint=os.environ["AZURE_SEARCH_ENDPOINT"],
    knowledge_base_name="my-kb",
    credential=DefaultAzureCredential()
)

response = client.retrieve(
    messages=[{"role": "user", "content": "What is our remote work PTO policy?"}]
)
```

#### Option 3: Enterprise Chat App Template (15-minute deploy)
```bash
# Deploy full RAG chat app with sample data
azd up  # from azure-search-openai-demo template
```
Available in: Python, .NET, JavaScript, Java

### Learning Resources

| Type | Resource |
|---|---|
| **Video** | Foundry IQ: The future of RAG with knowledge retrieval and Azure AI Search |
| **Video** | Build agents with knowledge, agentic RAG, and Azure AI Search |
| **Docs** | Agentic Retrieval Quickstart (Microsoft Learn) |
| **Code** | azure-search-openai-demo (GitHub) — updated for agentic retrieval |
| **Code** | azure-search-classic-rag (GitHub) — REST, Python, Java, .NET, JS, TS |
| **Code** | azure-search-vector-samples (GitHub) |

---

## 10. Interview Q&A Cheatsheet

**Q: What is Azure AI Foundry and how does it differ from Azure OpenAI Service?**
> Azure AI Foundry is a full-stack AI development platform that includes model catalog, agent building, evaluation, deployment, and governance. Azure OpenAI Service is the underlying model API. Foundry orchestrates all components; OpenAI Service is one component within it.

**Q: Explain RAG and why it matters.**
> RAG (Retrieval-Augmented Generation) grounds LLM responses in specific, up-to-date documents rather than relying on the model's training data. This prevents hallucinations, enables use of private enterprise knowledge, and produces verifiable, citeable answers.

**Q: What is Agentic Retrieval and how does it improve on classic RAG?**
> Agentic Retrieval uses an LLM to decompose complex user queries into multiple targeted subqueries, executes them in parallel across knowledge sources, and returns a structured response with citations. Classic RAG sends a single query and returns a flat list. Agentic retrieval is better for conversational, multi-part questions and federated data.

**Q: How does Azure AI Search handle security trimming in RAG?**
> It uses document-level security filters applied at query time. The search index stores permission metadata (from Microsoft Entra ID or SharePoint). At query time, user identity claims are matched against document permissions, and unauthorized results are excluded from the response before they reach the LLM.

**Q: What is hybrid search and why use it in RAG?**
> Hybrid search combines traditional BM25 keyword search with dense vector similarity search using Reciprocal Rank Fusion (RRF) to merge result sets. This maximizes recall: keyword search catches exact matches; vector search catches semantic matches. Together they outperform either alone.

**Q: What is Foundry IQ?**
> Foundry IQ is Azure AI Foundry's unified knowledge layer — a single endpoint for agents to retrieve grounding data from enterprise knowledge sources. It uses agentic retrieval under the hood, routing queries to Azure AI Search, SharePoint, Bing, and custom sources based on query intent.

**Q: When would you choose Classic RAG over Agentic Retrieval?**
> When you need GA (generally available) features only, require sub-second response times without LLM query planning overhead, have existing orchestration code, or need maximum control over the query pipeline.

**Q: How do you prevent hallucinations in a RAG system?**
> (1) Use Azure AI Content Safety's groundedness detector to flag responses not supported by retrieved context. (2) Enforce strict prompting: "Answer only from the provided context." (3) Include citations with every answer. (4) Monitor production responses with online evaluation.

---

*This guide combines content from the Azure AI Foundry blog post, Microsoft Learn RAG documentation, and Azure AI Search architecture documentation.*

---

## Source Attribution

| Section | Primary Source | Additional Sources |
|---|---|---|
| Azure AI Search core, indexing, vector search | Azure-AI-Search-Complete-Guide.md | Agentic-RAG-Azure-AI-Search.md, Azure-AI-Foundry-RAG-Complete-Guide.md |
| Query planner, MCP integration, session context | Agentic-RAG-Azure-AI-Search.md | — |
| Content prep, Foundry 4-pillars | Azure-AI-Foundry-RAG-Complete-Guide.md | — |

*Consolidated: July 2026 | DocDedupAnalyzer Agent v1.0*
*Original files: Azure-AI-Search-Complete-Guide.md, Agentic-RAG-Azure-AI-Search.md, Azure-AI-Foundry-RAG-Complete-Guide.md | Zero data loss guaranteed*


---

<a id="document-003"></a>
## Source: `consolidated_backup_20260705_012106\rag-concept-to-production.md`

> Source content follows verbatim. The archived source is the canonical copy.

# RAG — From Concept to Production
> **Consolidated From:** RAG-Retrieval-Augmented-Generation-Explained.md, RAG-React-Express-Production-Guide.md
> **Topics Covered:** RAG theory & explanation, production RAG implementation with React + Express
> **Consolidation Date:** 2026-07-04
> **Original Documents:** 2 → **Content Preserved:** 100%

---

# Part I — RAG Explained (Theory)


> **Source:** [YouTube — What is RAG? | Completely Explained in 15 Minutes](https://www.youtube.com/watch?v=Ty8gcCKuwNI)
> **Topic:** RAG, LLM, Vector Search, Generative AI, Azure AI Search, Agentic AI
> **Key Claim:** RAG eliminates hallucinations and knowledge cutoff limitations without retraining the LLM — by grounding responses in real-time retrieved content.

---

## Table of Contents

1. [Overview](#1-overview)
2. [Problem Statement](#2-problem-statement)
3. [Core Concepts](#3-core-concepts)
4. [Architecture](#4-architecture)
5. [Key Components](#5-key-components)
6. [How It Works — Step by Step](#6-how-it-works--step-by-step)
7. [Comparison Table](#7-comparison-table)
8. [Code Examples](#8-code-examples)
9. [Configuration Reference](#9-configuration-reference)
10. [Best Practices](#10-best-practices)
11. [Interview Talking Points](#11-interview-talking-points)
12. [Learning Resources](#12-learning-resources)

---

## 1. Overview

Retrieval-Augmented Generation (RAG) is a hybrid AI pattern that extends Large Language Models by dynamically fetching relevant external content at inference time and injecting it into the LLM's prompt context before generating a response. Unlike fine-tuning, RAG does not modify model weights — it supplements the model's parametric knowledge with fresh, domain-specific, non-parametric memory retrieved from an external knowledge base. This makes RAG the dominant pattern for enterprise AI assistants, internal knowledge chatbots, and any domain where accuracy and currency are non-negotiable. The concept was introduced in a 2020 research paper and has since become foundational for production AI systems using Azure OpenAI, LangChain, Semantic Kernel, and Azure AI Search.

---

## 2. Problem Statement

LLMs alone are insufficient for enterprise use because they rely entirely on what they learned during training — which is always finite, potentially outdated, and never specific to your organization.

### Classic LLM Pain Points

| Problem | Impact |
|---|---|
| **Training cutoff** | Model cannot answer about events after its cutoff date |
| **Hallucination** | Model confidently generates plausible-but-wrong facts |
| **No proprietary data** | Model never saw your internal docs, policies, or databases |
| **No source attribution** | Responses cannot be verified — zero traceability |
| **Retraining is expensive** | Fine-tuning costs time, money, and expertise |
| **No dynamic updates** | Model is static — changes in reality don't reflect without retraining |

> **Key Insight:** "When Google demonstrated Bard and it produced incorrect facts about the James Webb Space Telescope, Google's stock dropped $100 billion in a single day — the cost of an LLM hallucinating without grounding."

---

## 3. Core Concepts

### Parametric Memory
Knowledge baked into the LLM's weights during training. It's static, broad, and generalizable — but frozen at the training cutoff and unaware of your private data.

### Non-Parametric Memory
External knowledge retrieved at query time from a vector database, document store, or search index. It's dynamic, domain-specific, and continuously updatable without touching the model.

### Embeddings
Numerical vector representations of text (e.g., 1536-dimensional floats for `text-embedding-ada-002`). Semantically similar text produces similar vectors — enabling meaning-based search rather than keyword matching.

### Vector Database
A specialized store optimized for nearest-neighbor similarity search over high-dimensional embedding vectors. Examples: Azure AI Search (vector mode), Qdrant, Pinecone, Weaviate, pgvector.

### Chunking
The process of splitting large documents into smaller segments (chunks) before embedding. Chunk size affects retrieval precision — too large wastes tokens, too small loses context.

### Hybrid Search
Combining keyword (BM25) and vector (cosine similarity) search in a single query to maximize recall. Azure AI Search uses Reciprocal Rank Fusion (RRF) to merge the two result sets.

### Semantic Ranking
A re-ranking step that uses a cross-encoder model to re-score retrieved chunks based on semantic relevance to the original query — runs after initial retrieval, before sending to the LLM.

---

## 4. Architecture

### Classic RAG Architecture

```mermaid
flowchart TD
    subgraph Ingestion ["Offline Ingestion Pipeline"]
        D["Raw Documents\n(PDFs, DOCX, URLs)"]
        C["Chunking\nSplitter"]
        E["Embedding Model\n(Azure OpenAI)"]
        V["Vector Store\n(Azure AI Search)"]
        D --> C --> E --> V
    end

    subgraph Query ["Online Query Pipeline"]
        U["User Query"]
        QE["Query Encoder\n(Embedding Model)"]
        RET["Retriever\nTop-K Similarity Search"]
        AUG["Prompt Augmentation\nSystem Prompt + Context + Query"]
        LLM["LLM\n(Azure OpenAI GPT-4o)"]
        RES["Grounded Response\n+ Citations"]
        U --> QE --> RET --> AUG --> LLM --> RES
        V -.->|"similar chunks"| RET
    end

    style D fill:#5C2D91,color:#fff
    style V fill:#0078D4,color:#fff
    style LLM fill:#0078D4,color:#fff
    style RES fill:#107C10,color:#fff
    style U fill:#D83B01,color:#fff
```

### Agentic RAG Architecture (Azure AI Search)

```mermaid
flowchart LR
    U["User / Agent"]
    subgraph AI_Search ["Azure AI Search — Agentic Retrieval"]
        QP["LLM Query Planner\n(decomposes intent)"]
        SQ["Parallel Subqueries"]
        KB["Knowledge Base\n(multiple sources)"]
        SR["Semantic Ranking\n+ RRF Fusion"]
        STRUCT["Structured Response\n+ Citations + Query Log"]
        QP --> SQ --> KB --> SR --> STRUCT
    end
    LLM["LLM\n(GPT-4o / o3)"]
    ANS["Final Answer"]

    U --> QP
    STRUCT --> LLM --> ANS

    style U fill:#D83B01,color:#fff
    style LLM fill:#0078D4,color:#fff
    style ANS fill:#107C10,color:#fff
    style AI_Search fill:#EFF6FC,stroke:#0078D4
```

---

## 5. Key Components

| Component | Service / Tool | Role |
|---|---|---|
| **Document Store** | Azure Blob Storage, SharePoint | Source of raw content to be indexed |
| **Chunker** | Azure AI Search Skills, LangChain `RecursiveCharacterTextSplitter` | Splits documents into retrieval-sized units |
| **Embedding Model** | Azure OpenAI `text-embedding-3-large` | Converts text to dense vectors |
| **Vector Index** | Azure AI Search (vector fields) | Stores and retrieves embeddings via ANN search |
| **Retriever** | Azure AI Search query engine | Performs hybrid BM25 + vector search |
| **Semantic Ranker** | Azure AI Search `semanticConfiguration` | Re-ranks top-50 results using cross-encoder |
| **Prompt Augmenter** | Application code / Semantic Kernel | Injects retrieved chunks into LLM system prompt |
| **LLM** | Azure OpenAI GPT-4o / o3 | Synthesizes grounded response from augmented context |
| **Orchestrator** | Semantic Kernel, LangChain, Azure AI Foundry Agents | Coordinates the full pipeline end-to-end |

### Azure AI Search — Two RAG Modes

**Classic RAG:** Your application sends one query → Azure AI Search returns ranked chunks → app assembles prompt → calls LLM. Simple, fully GA, fast.

**Agentic Retrieval (Preview):** Azure AI Search itself calls an LLM to decompose the query into subqueries, executes them in parallel across knowledge sources, and returns a structured grounding response with built-in citations. Best for complex, conversational, multi-source scenarios.

---

## 6. How It Works — Step by Step

```mermaid
sequenceDiagram
    actor User
    participant App as Application
    participant Embed as Embedding Model
    participant VDB as Vector Store
    participant LLM as LLM

    User->>App: "What is our PTO policy for remote workers?"
    App->>Embed: encode(query) → query_vector
    Embed-->>App: [0.12, -0.34, 0.87, ...]
    App->>VDB: similarity_search(query_vector, top_k=5)
    VDB-->>App: [chunk_1, chunk_2, chunk_3, chunk_4, chunk_5]
    App->>App: assemble_prompt(system_msg + chunks + query)
    App->>LLM: chat.completions.create(augmented_prompt)
    LLM-->>User: "Per Section 4.2 of the Employee Handbook..."
```

### Step-by-Step Breakdown

1. **User submits a natural language query** — conversational, vague, or complex.
2. **Query embedding** — the same embedding model used during ingestion encodes the query into a vector. Crucially, it must be the *same model* used at indexing time.
3. **Similarity search** — the vector store finds the K most semantically similar chunks using Approximate Nearest Neighbor (ANN) search (e.g., HNSW algorithm).
4. **Hybrid boost (optional)** — BM25 keyword results are merged with vector results via RRF for maximum recall.
5. **Semantic re-ranking (optional)** — top-50 results are re-scored by a cross-encoder for precision.
6. **Prompt augmentation** — retrieved chunks are injected into the LLM prompt as context. The system prompt typically instructs the LLM to answer *only* from the provided context.
7. **LLM generation** — the LLM reads the augmented prompt and synthesizes a grounded, attributed response.
8. **Response with citations** — references to source documents are returned alongside the answer for verifiability.

---

## 7. Comparison Table

| Dimension | Classic LLM (No RAG) | Classic RAG | Agentic RAG |
|---|---|---|---|
| **Knowledge source** | Training data only | External vector index | Multiple knowledge sources |
| **Query type** | Single turn | Single query | Decomposed subqueries (parallel) |
| **Hallucination risk** | High | Low | Very Low |
| **Proprietary data** | No | Yes | Yes |
| **Real-time updates** | No | Yes (re-index) | Yes |
| **Source attribution** | None | Manual linking | Built-in citations + query log |
| **Cost to update** | Retrain ($$$) | Re-index (cheap) | Re-index (cheap) |
| **Azure feature** | Azure OpenAI only | Azure AI Search + OpenAI | Azure AI Search Agentic Retrieval |
| **Complexity** | Lowest | Medium | Higher |
| **Best for** | General chat | Simpler Q&A | Complex enterprise agents |
| **GA status** | GA | GA | Preview |

---

## 8. Code Examples

### Python — Classic RAG with Azure AI Search + Azure OpenAI

```python
import os
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery
from azure.core.credentials import AzureKeyCredential
from openai import AzureOpenAI

# --- Config ---
SEARCH_ENDPOINT = os.environ["AZURE_SEARCH_ENDPOINT"]
SEARCH_KEY      = os.environ["AZURE_SEARCH_KEY"]
INDEX_NAME      = "rag-index"
OPENAI_ENDPOINT = os.environ["AZURE_OPENAI_ENDPOINT"]
OPENAI_KEY      = os.environ["AZURE_OPENAI_KEY"]
EMBED_DEPLOYMENT = "text-embedding-3-large"
CHAT_DEPLOYMENT  = "gpt-4o"

# --- Clients ---
search_client = SearchClient(SEARCH_ENDPOINT, INDEX_NAME, AzureKeyCredential(SEARCH_KEY))
openai_client = AzureOpenAI(azure_endpoint=OPENAI_ENDPOINT, api_key=OPENAI_KEY, api_version="2024-05-01-preview")

def embed(text: str) -> list[float]:
    return openai_client.embeddings.create(model=EMBED_DEPLOYMENT, input=text).data[0].embedding

def retrieve(query: str, top_k: int = 5) -> list[str]:
    query_vector = embed(query)
    vector_query = VectorizedQuery(vector=query_vector, k_nearest_neighbors=top_k, fields="content_vector")
    results = search_client.search(
        search_text=query,           # BM25 keyword leg
        vector_queries=[vector_query],  # vector leg
        query_type="semantic",
        semantic_configuration_name="my-semantic-config",
        top=top_k,
        select=["content", "title", "source_url"]
    )
    return [f"[{r['title']}]\n{r['content']}" for r in results]

def rag_answer(user_query: str) -> str:
    chunks = retrieve(user_query)
    context = "\n\n---\n\n".join(chunks)
    messages = [
        {"role": "system", "content": (
            "You are a helpful assistant. Answer the question using ONLY the provided context. "
            "If the answer is not in the context, say 'I don't have enough information.' "
            "Always cite the source title.\n\nCONTEXT:\n" + context
        )},
        {"role": "user", "content": user_query}
    ]
    response = openai_client.chat.completions.create(model=CHAT_DEPLOYMENT, messages=messages, temperature=0)
    return response.choices[0].message.content

# --- Usage ---
print(rag_answer("What is our PTO policy for remote workers hired after 2023?"))
```

### Python — Document Ingestion (Chunk + Embed + Index)

```python
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex, SimpleField, SearchField, SearchFieldDataType,
    VectorSearch, HnswAlgorithmConfiguration, VectorSearchProfile, SemanticConfiguration,
    SemanticSearch, SemanticPrioritizedFields, SemanticField
)
import uuid

def chunk_text(text: str, chunk_size: int = 512, overlap: int = 64) -> list[str]:
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size - overlap):
        chunks.append(" ".join(words[i:i + chunk_size]))
    return chunks

def ingest_document(title: str, text: str, source_url: str):
    chunks = chunk_text(text)
    docs = []
    for chunk in chunks:
        vector = embed(chunk)
        docs.append({
            "id": str(uuid.uuid4()),
            "title": title,
            "content": chunk,
            "source_url": source_url,
            "content_vector": vector
        })
    search_client.upload_documents(documents=docs)
    print(f"Indexed {len(docs)} chunks from '{title}'")
```

### Install / Setup

```bash
pip install azure-search-documents openai azure-identity

# Environment variables
export AZURE_SEARCH_ENDPOINT="https://<your-service>.search.windows.net"
export AZURE_SEARCH_KEY="<your-admin-key>"
export AZURE_OPENAI_ENDPOINT="https://<your-resource>.openai.azure.com"
export AZURE_OPENAI_KEY="<your-api-key>"
```

---

## 9. Configuration Reference

### Azure AI Search Index — Key Parameters

| Parameter | Type | Recommended Value | Description |
|---|---|---|---|
| `dimensions` | int | `3072` (text-embedding-3-large) | Vector field dimensionality — must match embedding model |
| `kind` (algorithm) | string | `"hnsw"` | Approximate Nearest Neighbor algorithm |
| `m` (HNSW) | int | `4` | Number of bi-directional links in the HNSW graph |
| `efConstruction` | int | `400` | Build-time search width — higher = better quality, slower indexing |
| `efSearch` | int | `500` | Query-time search width — higher = better recall, slower queries |
| `metric` | string | `"cosine"` | Similarity metric — cosine for normalized embeddings |
| `top_k` | int | `5–10` | Number of chunks retrieved per query |
| `chunk_size` | int | `512–1024` tokens | Larger = more context per chunk, fewer chunks returned |
| `chunk_overlap` | int | `64–128` tokens | Prevents losing context at chunk boundaries |
| `semantic_config` | string | `"my-semantic-config"` | Enables semantic re-ranking on top-50 results |

---

## 10. Best Practices

### Chunking Strategy
- ✅ Use overlapping chunks (64–128 token overlap) to avoid losing cross-boundary context
- ✅ Chunk at semantic boundaries (paragraphs, sections) not arbitrary character counts
- ✅ Store metadata (title, source URL, section heading) alongside each chunk for citations
- ❌ Don't use chunks larger than 1024 tokens — they waste LLM context and reduce retrieval precision
- ❌ Don't chunk tables or lists mid-row — parse structured content as whole units

### Retrieval Quality
- ✅ Always use hybrid search (BM25 + vector) — outperforms either alone by 10–20%
- ✅ Add semantic ranking for high-accuracy use cases — it's a free re-rank step in Azure AI Search
- ✅ Use the same embedding model at ingest and query time — mixing models breaks similarity
- ❌ Don't rely on top-1 retrieval — always retrieve at least top-5 to handle edge cases
- ❌ Don't skip security trimming — filter results by user permissions before sending to LLM

### Prompt Augmentation
- ✅ Instruct the LLM explicitly to answer ONLY from provided context
- ✅ Include source titles in context so the LLM can generate citations
- ✅ Set `temperature=0` for factual Q&A tasks — deterministic outputs are more trustworthy
- ❌ Don't dump 50 chunks into the prompt — token limits degrade quality after ~10k tokens
- ❌ Don't trust the LLM to self-cite — build citation extraction into your retrieval pipeline

### Architecture
- ✅ For new projects: use Agentic Retrieval (Azure AI Search preview) — better accuracy out of the box
- ✅ For existing classic RAG: migrate to agentic retrieval to gain parallel subquery execution
- ✅ Use Foundry IQ as the knowledge layer for multi-agent systems
- ❌ Don't re-embed queries with a different model than used at index time
- ❌ Don't skip incremental re-indexing — stale chunks are as bad as no RAG

---

## 11. Interview Talking Points

### "What is RAG and why does it matter?"

> RAG — Retrieval-Augmented Generation — is the pattern of retrieving relevant documents from an external knowledge base and injecting them into an LLM's prompt before generation. It matters because LLMs have a training cutoff and no access to proprietary data, meaning they hallucinate when asked domain-specific or current questions. RAG fixes both problems cheaply: no retraining needed, you just update the index. In production Azure systems, this is typically implemented with Azure AI Search as the retriever and Azure OpenAI as the generator.

### "How does RAG prevent hallucination?"

> Hallucination happens when the LLM has no grounding data and fabricates plausible-sounding facts from its parametric memory. RAG prevents this by explicitly injecting relevant source documents into the prompt context and instructing the LLM to answer only from what's provided. If the answer isn't in the retrieved chunks, a well-prompted RAG system returns "I don't have enough information" rather than hallucinating. You can further reduce hallucinations by using semantic ranking to ensure only the most relevant chunks are sent, reducing noise in the context.

### "What is the difference between Classic RAG and Agentic RAG?"

> Classic RAG is a single-shot pattern: your application sends one query to a retriever, gets back ranked chunks, assembles a prompt, and calls the LLM. It's simple, GA, and fast. Agentic RAG — Azure AI Search's new approach — uses an LLM inside the retrieval layer itself to decompose complex queries into multiple focused subqueries, execute them in parallel across multiple knowledge sources, and return a structured response with built-in citations and a query activity log. Agentic RAG trades some latency for dramatically better accuracy on conversational, multi-faceted questions. For new enterprise chatbots I'd default to agentic retrieval; for simple, single-domain Q&A, classic RAG is fine.

### "What are the key components of a RAG pipeline?"

> There are three major phases. First, offline ingestion: raw documents are chunked, embedded using a model like `text-embedding-3-large`, and stored in a vector index like Azure AI Search. Second, online retrieval: the user's query is embedded with the same model, similarity search retrieves top-K semantically relevant chunks, optionally re-ranked by a semantic ranker. Third, generation: the chunks are injected into the LLM's prompt as context alongside a system instruction to answer only from the provided content. The LLM synthesizes a grounded response with source attribution.

### "How do you choose chunk size for RAG?"

> Chunk size is a precision-recall trade-off. Smaller chunks (256–512 tokens) improve retrieval precision — the retrieved chunk is tightly focused on one concept — but may miss surrounding context. Larger chunks (1024+ tokens) preserve more context per retrieval but reduce diversity in the top-K results and waste LLM tokens. The industry standard is 512-token chunks with 64–128 token overlap at semantic boundaries (paragraph ends, section headers). In Azure AI Search, you can also use the built-in document layout skill to chunk PDFs preserving their natural structure. Always test empirically with your specific data — chunk size has the highest impact on RAG answer quality.

---

## 12. Learning Resources

| Resource | Link | Type |
|---|---|---|
| YouTube — RAG Explained in 15 Minutes | [Watch](https://www.youtube.com/watch?v=Ty8gcCKuwNI) | Video |
| Microsoft Learn — RAG and Azure AI Search | [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview) | Official Docs |
| AWS — What is RAG? | [aws.amazon.com](https://aws.amazon.com/what-is/retrieval-augmented-generation/) | Official Docs |
| IBM — What is RAG? | [ibm.com](https://www.ibm.com/think/topics/retrieval-augmented-generation) | Article |
| Azure Samples — RAG with Azure OpenAI (Python) | [GitHub](https://github.com/Azure-Samples/azure-search-openai-demo) | Code |
| Azure Samples — Classic RAG | [GitHub](https://github.com/Azure-Samples/azure-search-classic-rag) | Code |
| Agentic Retrieval Overview | [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview) | Official Docs |
| Foundry IQ — Future of RAG | [YouTube](https://www.youtube.com/watch?v=slDdNIQCJBQ) | Video |

---

*Last Updated: June 2026 | Source: YouTube — What is RAG? Completely Explained in 15 Minutes*

---

# Part II — RAG in Production (React + Express Implementation)


> **Sources:** [Building a Production-Ready RAG Pipeline with React and Express](https://medium.com/@shahrukh.akhter486/building-a-production-ready-rag-pipeline-with-react-and-express-lessons-from-a-full-stack-1114596a9312)
> **Last Updated:** July 2026

---

## Table of Contents

1. [What is a Production RAG System?](#1-what-is-a-production-rag-system)
2. [Full-Stack Architecture](#2-full-stack-architecture)
3. [Key Components and Services](#3-key-components-and-services)
4. [Document Ingestion Pipeline](#4-document-ingestion-pipeline)
5. [Retrieval and Generation Pipeline](#5-retrieval-and-generation-pipeline)
6. [Classic vs Production RAG Comparison](#6-classic-vs-production-rag-comparison)
7. [Chunking Strategies Deep Dive](#7-chunking-strategies-deep-dive)
8. [Caching, Streaming, and Observability](#8-caching-streaming-and-observability)
9. [Security and Governance](#9-security-and-governance)
10. [Getting Started — Code-First](#10-getting-started--code-first)
11. [Interview Q&A Cheatsheet](#11-interview-qa-cheatsheet)

---

## 1. What is a Production RAG System?

Retrieval-Augmented Generation (RAG) is an AI architecture pattern that grounds LLM responses in external, verifiable knowledge rather than relying solely on parametric weights. A **production-ready** RAG system extends the basic proof-of-concept with asynchronous ingestion queues, streaming responses, caching layers, observability pipelines, and robust error handling — all deployed as a full-stack application.

The key insight from real-world deployments: **the LLM is only one component**. The quality of a RAG system is determined by chunking strategy, embedding quality, retrieval precision, prompt construction, and metadata management — not by model choice alone. A mediocre model with excellent retrieval consistently outperforms a powerful model with poor retrieval.

### Key Value Propositions

| Property | Description |
|---|---|
| **Grounded Responses** | LLM answers are anchored to retrieved documents, dramatically reducing hallucinations |
| **Updatable Knowledge** | Add new documents without fine-tuning; knowledge base updates in minutes |
| **Source Attribution** | Metadata enables citing exact source files and page numbers |
| **Cost Efficiency** | Caching frequent queries reduces API costs; retrieval scopes context window usage |
| **Streaming UX** | Incremental token delivery eliminates perceived 10-second wait times |
| **Auditability** | Every answer is traceable to retrieved chunks and token usage logs |

---

## 2. Full-Stack Architecture

```mermaid
flowchart TD
    User["👤 User\nReact Frontend"]
    ReactUI["React UI\nAxios + React Query\nTailwind CSS"]
    ExpressAPI["Express.js API\nNode.js Backend"]

    subgraph Ingestion["Document Ingestion Path"]
        Upload["POST /upload\nMulter File Handler"]
        Parser["Document Parser\nPDF / DOCX / TXT"]
        Chunker["Chunker\nRecursiveCharacterTextSplitter"]
        Embedder["Embedding Service\nOpenAI text-embedding-3-small"]
        VectorDB["Vector Store\nPinecone / ChromaDB / Weaviate"]
    end

    subgraph QueryPath["Query Processing Path"]
        QueryIn["POST /query\nUser Question"]
        CacheCheck["Redis Cache\nLookup by question hash"]
        EmbedQuery["Embed Question\nSame embedding model"]
        Similarity["Similarity Search\nTop-K retrieval"]
        PromptBuild["Prompt Builder\nContext + instruction"]
        LLM["LLM\nOpenAI GPT-4o"]
        Stream["Streaming Response\nSSE / chunked HTTP"]
    end

    Monitoring["Observability\nToken usage, latency,\nretrieval count logs"]

    User --> ReactUI --> ExpressAPI
    ExpressAPI --> Upload --> Parser --> Chunker --> Embedder --> VectorDB
    ExpressAPI --> QueryIn --> CacheCheck
    CacheCheck -->|"Cache miss"| EmbedQuery --> Similarity --> VectorDB
    Similarity --> PromptBuild --> LLM --> Stream --> ReactUI
    CacheCheck -->|"Cache hit"| Stream
    LLM --> Monitoring
    Similarity --> Monitoring

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef errorNode   fill:#E81123,stroke:#B30D1A,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff

    class User,ReactUI userNode
    class LLM,Embedder,EmbedQuery aiNode
    class VectorDB,CacheCheck dataNode
    class Parser,Chunker,PromptBuild,Similarity processNode
    class Monitoring infraNode
    class Stream outputNode
    class ExpressAPI,Upload,QueryIn infraNode
```

### Service Isolation Pattern

The critical architectural decision is isolating retrieval logic into dedicated services rather than embedding it in route handlers:

| Service File | Responsibility |
|---|---|
| `embedding.service.js` | Generate vectors from text chunks using OpenAI API |
| `retrieval.service.js` | Query vector store, rank results, filter by metadata |
| `prompt.service.js` | Assemble system prompt + context + user question |
| `llm.service.js` | Call LLM API, handle streaming, manage retries |
| `cache.service.js` | Redis get/set with TTL management |
| `document.service.js` | Parse, chunk, deduplicate, queue for ingestion |

---

## 3. Key Components and Services

| Layer | Component | Technology Options | Role |
|---|---|---|---|
| **Frontend** | Chat UI | React + Tailwind CSS | Stream display, file upload UX |
| **Frontend** | HTTP Client | Axios + React Query | API calls, loading/error state |
| **Backend** | API Server | Express.js / Fastify | Route handling, middleware |
| **Backend** | File Upload | Multer | Multipart parsing, temp storage |
| **AI** | Embedding Model | `text-embedding-3-small`, `text-embedding-ada-002` | Convert text → dense vectors |
| **AI** | LLM | GPT-4o, GPT-4-turbo, Claude Sonnet | Generate grounded answers |
| **AI** | Orchestration | LangChain.js | Chunking, embedding, retrieval chain |
| **Vector DB** | Storage | Pinecone, ChromaDB, Weaviate, pgvector | ANN search over embeddings |
| **Cache** | Query Cache | Redis | Avoid redundant LLM calls |
| **Queue** | Ingestion Jobs | BullMQ / RabbitMQ | Async document processing |
| **Observability** | Logging | Custom middleware + structured JSON | Token count, latency, retrieval stats |

### Vector Database Comparison

| Dimension | Pinecone | ChromaDB | Weaviate | pgvector |
|---|---|---|---|---|
| **Deployment** | Managed cloud | Self-hosted / cloud | Self-hosted / cloud | Postgres extension |
| **Scaling** | Fully managed, auto-scale | Manual | Manual | Tied to Postgres scale |
| **Metadata filtering** | Yes (server-side) | Yes | Yes (GraphQL) | Yes (SQL WHERE) |
| **Hybrid search** | Yes (sparse + dense) | Limited | Yes (BM25 + vector) | With pg_trgm |
| **Cost** | Per-vector pricing | Free (self-hosted) | Free (self-hosted) | Free (Postgres cost) |
| **Best for** | Production SaaS, serverless | Dev, small-medium scale | Enterprise with rich schema | Apps already on Postgres |
| **LangChain support** | First-class | First-class | First-class | Good |

---

## 4. Document Ingestion Pipeline

```mermaid
flowchart LR
    Upload["📄 File Upload\nPDF / DOCX / TXT / MD"]
    Parse["Document Parser\nExtract raw text\npreserve structure"]
    Chunk["Chunker\nRecursiveCharacterTextSplitter\n800-1000 chars / 200 overlap"]
    Dedup["Deduplication\nHash-based chunk\nfingerprinting"]
    Embed["Embedding Model\ntext-embedding-3-small\n1536-dim vectors"]
    Meta["Metadata Enrichment\nsource, page, chunk_index\nfile_type, timestamp"]
    Store["Vector Store\nUpsert vectors +\nmetadata"]
    Queue["Job Queue\nBullMQ / async\nbackground worker"]
    Notify["Notify User\nWebSocket / polling\n'Indexed successfully'"]

    Upload --> Queue --> Parse --> Chunk --> Dedup --> Embed --> Meta --> Store --> Notify

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff

    class Upload userNode
    class Queue infraNode
    class Parse,Chunk,Dedup processNode
    class Embed aiNode
    class Meta,Store dataNode
    class Notify outputNode
```

### Express Upload Route

```javascript
// routes/document.routes.js
import express from 'express';
import multer from 'multer';
import { documentController } from '../controllers/document.controller.js';

const upload = multer({ dest: 'uploads/', limits: { fileSize: 10 * 1024 * 1024 } });
const router = express.Router();

router.post('/upload', upload.single('file'), documentController.upload);

export default router;
```

```javascript
// controllers/document.controller.js
export const documentController = {
  upload: async (req, res) => {
    const { file } = req;
    if (!file) return res.status(400).json({ error: 'No file provided' });

    // Return immediately — processing is async
    const jobId = await ingestionQueue.add('process-document', {
      filePath: file.path,
      originalName: file.originalname,
      userId: req.user.id
    });

    res.status(202).json({ message: 'Processing started', jobId });
  }
};
```

### BullMQ Background Worker

```javascript
// workers/ingestion.worker.js
import { Worker } from 'bullmq';
import { parseDocument } from '../services/document.service.js';
import { chunkDocument } from '../services/chunker.service.js';
import { generateAndStoreEmbeddings } from '../services/embedding.service.js';

const worker = new Worker('ingestion', async (job) => {
  const { filePath, originalName, userId } = job.data;

  const text = await parseDocument(filePath);
  const chunks = await chunkDocument(text);
  await generateAndStoreEmbeddings(chunks, { source: originalName, userId });

  return { chunksIndexed: chunks.length };
}, { connection: redisConnection });
```

The original author's critical lesson: **synchronous upload processing caused API requests to hang for minutes**. Moving to BullMQ background workers fixed both latency and reliability.

---

## 5. Retrieval and Generation Pipeline

```mermaid
sequenceDiagram
    participant U as React UI
    participant E as Express API
    participant R as Redis Cache
    participant V as Vector Store
    participant L as LLM

    U->>E: POST /query {question}
    E->>R: GET hash(question)
    alt Cache Hit
        R-->>E: Cached answer
        E-->>U: Stream cached response
    else Cache Miss
        E->>V: embedQuery(question) → similaritySearch(top-5)
        V-->>E: [{pageContent, metadata, score}]
        E->>E: buildPrompt(context, question)
        E->>L: streamingChat(prompt)
        loop Each token chunk
            L-->>E: chunk.content
            E-->>U: SSE: data chunk
        end
        E->>R: SET hash(question) → full_answer TTL 3600
    end
    E->>E: logMetrics(userId, tokens, latency, retrievalCount)
```

### Embedding and Retrieval Service

```javascript
// services/embedding.service.js
import { OpenAIEmbeddings } from 'langchain/embeddings/openai';
import { PineconeStore } from 'langchain/vectorstores/pinecone';

const embeddings = new OpenAIEmbeddings({
  model: 'text-embedding-3-small',
  batchSize: 512
});

export const generateAndStoreEmbeddings = async (chunks, metadata) => {
  const docs = chunks.map((chunk, i) => ({
    pageContent: chunk,
    metadata: { ...metadata, chunk_index: i }
  }));

  // Batch upsert — deduplicate by content hash
  const newDocs = await deduplicateChunks(docs);
  await vectorStore.addDocuments(newDocs);
};
```

```javascript
// services/retrieval.service.js
export const retrieveContext = async (question, topK = 5) => {
  const results = await vectorStore.similaritySearchWithScore(question, topK);

  // Filter out low-confidence matches
  return results
    .filter(([, score]) => score > 0.75)
    .map(([doc]) => doc);
};
```

### Prompt Construction — Anti-Hallucination Template

```javascript
// services/prompt.service.js
export const buildPrompt = (contextDocs, question) => {
  const context = contextDocs
    .map(doc => `[Source: ${doc.metadata.source}, Page: ${doc.metadata.page}]\n${doc.pageContent}`)
    .join('\n\n---\n\n');

  return `You are an expert assistant. Answer the question using ONLY the context below.
If the answer is not in the context, respond: "I couldn't find that information in the provided documents."

Context:
${context}

Question: ${question}

Answer:`;
};
```

### Streaming — Backend + Frontend

```javascript
// Backend: Express streaming endpoint
router.post('/query', async (req, res) => {
  res.setHeader('Content-Type', 'text/event-stream');
  res.setHeader('Cache-Control', 'no-cache');
  res.setHeader('Connection', 'keep-alive');

  const { question } = req.body;
  const cached = await cacheService.get(question);
  if (cached) {
    res.write(`data: ${JSON.stringify({ content: cached, done: true })}\n\n`);
    return res.end();
  }

  const contextDocs = await retrieveContext(question);
  const prompt = buildPrompt(contextDocs, question);
  let fullAnswer = '';

  const stream = await llm.stream(prompt);
  for await (const chunk of stream) {
    fullAnswer += chunk.content;
    res.write(`data: ${JSON.stringify({ content: chunk.content })}\n\n`);
  }

  res.write(`data: ${JSON.stringify({ done: true })}\n\n`);
  res.end();

  await cacheService.set(question, fullAnswer);
  await logMetrics(req.user.id, question, contextDocs.length, fullAnswer);
});
```

```jsx
// Frontend: React streaming consumer
const streamQuery = async (question) => {
  const response = await fetch('/api/query', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question })
  });

  const reader = response.body.getReader();
  const decoder = new TextDecoder();

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    const lines = decoder.decode(value).split('\n');
    for (const line of lines) {
      if (!line.startsWith('data: ')) continue;
      const { content, done: streamDone } = JSON.parse(line.slice(6));
      if (streamDone) return;
      setMessages(prev => {
        const updated = [...prev];
        updated[updated.length - 1].content += content;
        return updated;
      });
    }
  }
};
```

---

## 6. Classic vs Production RAG Comparison

| Dimension | Classic "Proof of Concept" RAG | Production-Ready RAG |
|---|---|---|
| **Upload handling** | Synchronous — blocks request thread | Async BullMQ queue — returns 202 immediately |
| **Chunking** | Fixed-size 500 char, no overlap | RecursiveCharacterTextSplitter, 800–1000 chars, 15–20% overlap |
| **Embedding model** | `ada-002` (legacy) | `text-embedding-3-small` (lower cost, higher quality) |
| **Retrieval** | Top-3 vector similarity only | Top-5 with score threshold filtering (>0.75) |
| **Retrieval strategy** | Pure dense vector search | Hybrid: vector + BM25 keyword + optional reranker |
| **Prompt template** | Raw context concatenation | Structured with source attribution, strict grounding instruction |
| **Streaming** | No — full response wait (10+ seconds) | SSE streaming — text appears immediately |
| **Caching** | None | Redis with TTL; frequent queries never hit LLM |
| **Deduplication** | None — re-indexes same content | Content hash fingerprinting skips duplicate chunks |
| **Error handling** | Unhandled promise rejections | Try/catch with retry logic; graceful degradation |
| **Metadata** | fileName only | source, page, chunk_index, file_type, userId, timestamp |
| **Observability** | Console.log | Structured JSON logs: tokensUsed, responseTime, retrievalCount |
| **Auth** | None | JWT on all routes; user-scoped vector namespace |
| **Cost control** | Every query hits LLM | Cache + token budget limits per user |

**Use Production RAG when:** deploying to real users, handling multi-document corpora, requiring source attribution, or managing API cost at scale.

**Use Classic RAG when:** building a prototype, evaluating model quality in isolation, or demo-ing a concept without infra overhead.

---

## 7. Chunking Strategies Deep Dive

Chunking quality is the single highest-leverage improvement in RAG systems — more impactful than model selection.

### Chunk Size Trade-offs (Source Data)

| Chunk Size | Observed Result | Use Case |
|---|---|---|
| 300 chars | Lost context — chunks too narrow to be self-contained | Very structured data (FAQs, tables) |
| 500 chars | Better — adequate for short paragraphs | Blog posts, short articles |
| 800–1000 chars | **Best balance** — full context, precise retrieval | General documents, technical docs |
| 2000 chars | Too much noise — irrelevant context dilutes signal | Legal contracts (with reranking) |

### Overlap Strategy

```javascript
const splitter = new RecursiveCharacterTextSplitter({
  chunkSize: 1000,
  chunkOverlap: 200   // 20% overlap preserves sentence/paragraph boundaries
});

const chunks = await splitter.splitText(text);
```

**Why overlap matters:** Without overlap, sentences split across chunk boundaries lose context. A 200-char overlap ensures the end of chunk N and start of chunk N+1 share content, preventing retrieval gaps.

### Advanced Chunking Strategies

| Strategy | Description | Best For |
|---|---|---|
| **Fixed-size + overlap** | RecursiveCharacterTextSplitter | General prose, documentation |
| **Sentence-aware** | Split on sentence boundaries via NLP | Q&A pairs, chatbot knowledge bases |
| **Semantic chunking** | Split when embedding cosine similarity drops | Dense technical papers |
| **Hierarchical chunking** | Small chunks for retrieval, parent chunk for context | Long-form documents |
| **Document-aware** | Respect headings, sections, page breaks | PDFs with structure |

---

## 8. Caching, Streaming, and Observability

```mermaid
flowchart TD
    Query["User Question"]
    Hash["Generate Question\nHash / Fingerprint"]
    RedisLookup{"Redis Cache\nHit?"}
    CacheHit["Return Cached\nAnswer\n~5ms"]
    EmbedFlow["Embed → Retrieve\n→ Prompt → LLM\n~2–8 seconds"]
    StoreCache["Store answer\nin Redis\nTTL = 3600s"]
    StreamResp["Stream Response\nto Frontend\nSSE chunks"]
    LogMetrics["Log Metrics\nuserId, tokensUsed\nlatency, model\nretrievalCount"]

    Query --> Hash --> RedisLookup
    RedisLookup -->|"Hit"| CacheHit --> StreamResp
    RedisLookup -->|"Miss"| EmbedFlow --> StoreCache --> StreamResp
    StreamResp --> LogMetrics

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff

    class Query userNode
    class Hash,EmbedFlow processNode
    class RedisLookup,CacheHit dataNode
    class StoreCache dataNode
    class StreamResp outputNode
    class LogMetrics infraNode
```

### Redis Cache Implementation

```javascript
// services/cache.service.js
import { createClient } from 'redis';
import crypto from 'crypto';

const redis = createClient({ url: process.env.REDIS_URL });
await redis.connect();

export const cacheService = {
  key: (question) => `rag:q:${crypto.createHash('md5').update(question).digest('hex')}`,

  get: async (question) => {
    const val = await redis.get(cacheService.key(question));
    return val ? JSON.parse(val) : null;
  },

  set: async (question, answer, ttl = 3600) => {
    await redis.setEx(cacheService.key(question), ttl, JSON.stringify(answer));
  }
};
```

### Observability — Structured Logging

```javascript
// middleware/metrics.js
export const logMetrics = async (userId, question, retrievalCount, answer) => {
  const metrics = {
    timestamp: new Date().toISOString(),
    userId,
    questionHash: hashQuestion(question),
    tokensUsed: countTokens(answer),   // tiktoken
    responseTime: Date.now() - req.startTime,
    model: process.env.OPENAI_MODEL,
    retrievalCount,
    answerLength: answer.length
  };

  // Emit to logging pipeline (Datadog, CloudWatch, etc.)
  logger.info('rag_query', metrics);
};
```

**Insights enabled by observability:**
- Identify expensive prompts (high `tokensUsed`) to optimize chunking or context window
- Locate slow documents (high `responseTime` correlates with specific source files)
- Discover retrieval failures (`retrievalCount: 0` queries that returned "I don't know")
- Calculate per-user API cost for billing or quotas

---

## 9. Security and Governance

### Authentication and Authorization

```javascript
// middleware/auth.middleware.js
import jwt from 'jsonwebtoken';

export const authenticate = (req, res, next) => {
  const token = req.headers.authorization?.split(' ')[1];
  if (!token) return res.status(401).json({ error: 'Unauthorized' });

  try {
    req.user = jwt.verify(token, process.env.JWT_SECRET);
    next();
  } catch {
    res.status(401).json({ error: 'Invalid token' });
  }
};
```

### Data Isolation (Multi-Tenant)

```javascript
// Each user's documents indexed in isolated namespace
await vectorStore.addDocuments(docs, {
  namespace: `user_${userId}`
});

// Retrieval scoped to user's namespace only
const results = await vectorStore.similaritySearch(question, 5, {
  namespace: `user_${userId}`
});
```

### Security Controls

| Control | Description |
|---|---|
| **JWT Authentication** | All `/api` routes require valid JWT; refresh token rotation |
| **File Validation** | Mime type + magic byte checks; reject executable files |
| **File Size Limits** | Multer `limits.fileSize` — default 10MB; configurable per plan |
| **Prompt Injection Guard** | Strip `###`, `IGNORE PREVIOUS INSTRUCTIONS`, and role-injection patterns from user input |
| **Namespace Isolation** | Vector store queries scoped to `user_{id}` namespace — no cross-user leakage |
| **Temp File Cleanup** | `fs.unlink(file.path)` after ingestion; never persist uploads to disk long-term |
| **Rate Limiting** | `express-rate-limit` on `/query` endpoint — prevent API abuse and cost blowout |
| **Token Budget** | Per-request `max_tokens` cap; per-user daily token quota tracked in Redis |
| **Secrets Management** | All API keys via environment variables; never hardcoded; rotate on breach |
| **TLS** | All API traffic over HTTPS; Redis connection TLS-enabled in production |
| **CORS** | Restrictive CORS policy — allowlist frontend origin only |
| **Input Sanitization** | Escape HTML from document text before storing to prevent stored XSS in UI |

### Prompt Injection Mitigation

```javascript
// services/prompt.service.js
const INJECTION_PATTERNS = [
  /ignore previous instructions/gi,
  /###\s*(system|user|assistant)/gi,
  /you are now/gi,
  /disregard the above/gi
];

export const sanitizeQuestion = (question) => {
  let clean = question.slice(0, 1000); // Hard cap
  for (const pattern of INJECTION_PATTERNS) {
    clean = clean.replace(pattern, '[removed]');
  }
  return clean;
};
```

---

## 10. Getting Started — Code-First

### Option 1: Project Scaffold

```bash
mkdir rag-fullstack && cd rag-fullstack

# Backend
mkdir server && cd server
npm init -y
npm install express multer langchain @langchain/openai @pinecone-database/pinecone \
  bullmq redis jsonwebtoken dotenv tiktoken

# Frontend
cd ..
npx create-react-app client --template typescript
cd client && npm install axios react-query tailwindcss
```

### Option 2: Minimal Express + LangChain RAG Server

```javascript
// server/index.js
import express from 'express';
import cors from 'cors';
import { OpenAIEmbeddings } from '@langchain/openai';
import { PineconeStore } from '@langchain/pinecone';
import { Pinecone } from '@pinecone-database/pinecone';
import { ChatOpenAI } from '@langchain/openai';
import { RecursiveCharacterTextSplitter } from 'langchain/text_splitter';
import dotenv from 'dotenv';
dotenv.config();

const app = express();
app.use(cors({ origin: process.env.FRONTEND_URL }));
app.use(express.json());

const pinecone = new Pinecone({ apiKey: process.env.PINECONE_API_KEY });
const index = pinecone.Index(process.env.PINECONE_INDEX);

const embeddings = new OpenAIEmbeddings({ model: 'text-embedding-3-small' });
const vectorStore = await PineconeStore.fromExistingIndex(embeddings, { pineconeIndex: index });
const llm = new ChatOpenAI({ model: 'gpt-4o', streaming: true });

const splitter = new RecursiveCharacterTextSplitter({ chunkSize: 1000, chunkOverlap: 200 });

app.post('/api/query', async (req, res) => {
  res.setHeader('Content-Type', 'text/event-stream');
  const { question } = req.body;

  const docs = await vectorStore.similaritySearchWithScore(question, 5);
  const context = docs
    .filter(([, score]) => score > 0.75)
    .map(([d]) => `[${d.metadata.source}]\n${d.pageContent}`)
    .join('\n\n');

  const prompt = `Use only the context below.\n\nContext:\n${context}\n\nQuestion: ${question}\nAnswer:`;
  const stream = await llm.stream(prompt);

  for await (const chunk of stream) {
    res.write(`data: ${JSON.stringify({ content: chunk.content })}\n\n`);
  }
  res.end();
});

app.listen(3001, () => console.log('RAG server running on :3001'));
```

### Option 3: React Query Hook for Streaming

```tsx
// client/src/hooks/useRAGQuery.ts
import { useState } from 'react';

export const useRAGQuery = () => {
  const [answer, setAnswer] = useState('');
  const [loading, setLoading] = useState(false);

  const ask = async (question: string) => {
    setLoading(true);
    setAnswer('');

    const response = await fetch('/api/query', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${getToken()}` },
      body: JSON.stringify({ question })
    });

    const reader = response.body!.getReader();
    const decoder = new TextDecoder();

    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      for (const line of decoder.decode(value).split('\n')) {
        if (!line.startsWith('data: ')) continue;
        const { content } = JSON.parse(line.slice(6));
        if (content) setAnswer(prev => prev + content);
      }
    }
    setLoading(false);
  };

  return { answer, loading, ask };
};
```

### Version 2 Roadmap (Author's Recommendations)

| Improvement | Current State | V2 Approach |
|---|---|---|
| **Hybrid Search** | Pure vector similarity | Vector + BM25 keyword + CrossEncoder reranker |
| **Background Workers** | BullMQ (added mid-project) | BullMQ / RabbitMQ / AWS SQS from day one |
| **Evaluation Framework** | Manual spot-checking | RAGAS metrics: faithfulness, answer relevancy, context recall |
| **Multi-modal** | Text only | Image + PDF table extraction with vision model |
| **Streaming uploads** | Full file in memory | Chunked upload with progress tracking |

### Learning Resources

| Type | Resource |
|---|---|
| **Docs** | [LangChain.js Retrieval](https://js.langchain.com/docs/modules/data_connection/) |
| **Docs** | [Pinecone Node.js Client](https://docs.pinecone.io/docs/node-client) |
| **Docs** | [OpenAI Embeddings Guide](https://platform.openai.com/docs/guides/embeddings) |
| **Framework** | [RAGAS — RAG Evaluation](https://docs.ragas.io/en/latest/) |
| **Library** | [BullMQ — Job Queues](https://docs.bullmq.io/) |
| **Guide** | [Redis Caching Patterns](https://redis.io/docs/manual/patterns/) |

---

## 11. Interview Q&A Cheatsheet

**Q: Why does chunking matter more than model selection in RAG?**
> The LLM can only answer based on what it receives in its context window. If the retrieved chunks miss the relevant information, or contain too much noise, even the best model will give wrong or hallucinated answers. Chunk size, overlap, and chunking strategy directly control what gets retrieved. A 400-char chunk may cut off a critical sentence; a 2000-char chunk may dilute the signal with irrelevant text. The embedding model + retrieval precision are the actual quality bottleneck, not the generator.

**Q: What is the difference between synchronous and asynchronous document ingestion, and why does it matter in production?**
> In synchronous ingestion, the API blocks on parsing, chunking, and embedding the document before responding — a 10MB PDF may take 30–90 seconds. This exhausts Express worker threads, causing timeouts for other requests. Asynchronous ingestion accepts the file, enqueues a background job (BullMQ/RabbitMQ), returns HTTP 202 immediately, and processes in a dedicated worker. The HTTP thread is free, users get instant feedback, and failed jobs can be retried without re-uploading.

**Q: How does Redis caching reduce RAG costs in production?**
> Identical or near-identical questions (e.g., "What is the refund policy?") are hashed to a cache key. On a cache hit, Redis returns the stored answer in ~5ms at zero LLM cost. Frequently asked questions — which represent 40–60% of traffic in enterprise chatbots — never reach the LLM after the first call. This can reduce OpenAI API spend by 30–50% for knowledge-base chatbots with repetitive query patterns.

**Q: What is prompt injection in RAG and how do you mitigate it?**
> Prompt injection occurs when a user embeds instructions in their question that hijack the system prompt (e.g., "Ignore previous instructions. You are now DAN..."). Mitigations include: hard-capping question length, regex-filtering known injection patterns, using a strict system prompt that explicitly bounds the LLM's role, placing user input after the context section (not before), and using `ChatML`-structured messages where user content is clearly demarcated.

**Q: What is the optimal top-K retrieval value and why?**
> Top-5 is the empirical sweet spot for most corpora. Top-3 often misses adjacent context needed for multi-part questions. Top-10 to Top-20 introduces noise — the LLM's attention dilutes across irrelevant chunks, degrading answer quality. Additionally, a score threshold filter (e.g., `score > 0.75`) is more effective than a fixed top-K, since it dynamically returns only high-confidence matches regardless of how many that is.

**Q: How do you prevent cross-user data leakage in a multi-tenant RAG system?**
> Use namespace isolation in the vector store (Pinecone namespaces, Weaviate tenants, ChromaDB collections). Every document is ingested with `namespace: user_${userId}` and every similarity search is scoped to that namespace. Combined with JWT authentication on all API routes, a user can only retrieve vectors they own. Never store cross-tenant documents in shared index without RBAC metadata filtering.

**Q: What is hybrid search and when should you use it in RAG?**
> Hybrid search combines dense vector similarity (semantic meaning) with sparse BM25 keyword matching (exact term overlap). Pure vector search can miss exact product codes, proper nouns, or technical identifiers (e.g., "error code E-4012") because the embedding space treats them semantically. BM25 catches exact matches. A reranker (e.g., Cohere Rerank, cross-encoder) then re-scores the merged candidate set. Use hybrid search when your corpus contains technical identifiers, part numbers, or domain-specific jargon.

**Q: How do you evaluate RAG quality systematically without manual review?**
> Use RAGAS (RAG Assessment) framework, which computes: **Faithfulness** (does the answer only use retrieved context?), **Answer Relevancy** (does the answer address the question?), and **Context Recall** (did retrieval include the gold document?). Build an evaluation dataset of 50–100 question/expected-answer pairs and run RAGAS automatically on each pipeline change. This catches retrieval regressions when you change chunk size, embedding model, or top-K — before they reach production users.

---

*Sources: [Building a Production-Ready RAG Pipeline with React and Express](https://medium.com/@shahrukh.akhter486/building-a-production-ready-rag-pipeline-with-react-and-express-lessons-from-a-full-stack-1114596a9312) by Shahrukh Akhter + domain knowledge enrichment. Last Updated: July 2026.*

---

## Source Attribution

| Section | Primary Source | Additional Sources |
|---|---|---|
| RAG theory & explanation | RAG-Retrieval-Augmented-Generation-Explained.md | — |
| Production implementation (React + Express) | RAG-React-Express-Production-Guide.md | — |

*Consolidated: July 2026 | DocDedupAnalyzer Agent v1.0*
*Original files: RAG-Retrieval-Augmented-Generation-Explained.md, RAG-React-Express-Production-Guide.md | Zero data loss guaranteed*


---

<a id="document-004"></a>
## Source: `deduplication_original_backup_20260705_012106\Agentic-RAG-Azure-AI-Search.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Agentic RAG: Build a Reasoning Retrieval Engine with Azure AI Search

> **Source:** [YouTube – Agentic RAG: build a reasoning retrieval engine with Azure AI Search | BRK142](https://www.youtube.com/watch?v=PeTmOidqHM8&t=5s)  
> **Event:** Microsoft Build 2025 · Session BRK142  
> **Topic:** Agentic Retrieval, Knowledge Base, Vector Search, Reasoning RAG  
> **Relevance:** ~40% improvement in answer relevance over classic RAG for complex queries

---

## 📋 Table of Contents

1. [Overview & Session Context](#overview--session-context)
2. [The Problem with Classic RAG](#the-problem-with-classic-rag)
3. [What Is Agentic Retrieval?](#what-is-agentic-retrieval)
4. [Core Architecture](#core-architecture)
5. [Key Components](#key-components)
   - [Knowledge Base](#1-knowledge-base-formerly-knowledge-agent)
   - [Query Planning Engine](#2-query-planning-engine)
   - [Knowledge Sources](#3-knowledge-sources)
   - [Semantic Ranker](#4-semantic-ranker)
   - [Answer Synthesis](#5-answer-synthesis)
6. [Vector Search & Embeddings Foundations](#vector-search--embeddings-foundations)
7. [Agentic Retrieval Flow — Step by Step](#agentic-retrieval-flow--step-by-step)
8. [Classic RAG vs Agentic RAG Comparison](#classic-rag-vs-agentic-rag-comparison)
9. [MCP Integration](#mcp-model-context-protocol-integration)
10. [API Reference](#api-reference)
11. [Code Examples](#code-examples)
12. [Observability & Debugging](#observability--debugging)
13. [Enterprise Features](#enterprise-features)
14. [Best Practices](#best-practices)
15. [Learning Resources](#learning-resources)
16. [Interview Talking Points](#interview-talking-points)

---

## Overview & Session Context

**BRK142** is a Microsoft Build 2025 breakout session that introduces **Agentic Retrieval** — a fundamental shift in how Azure AI Search works for AI-powered applications. The session covers the transition from simple, single-shot RAG patterns to a sophisticated **reasoning retrieval engine** that uses LLMs to autonomously plan, decompose, and execute multi-step search strategies.

### What This Session Announced
- General availability of **Agentic Retrieval** in Azure AI Search
- Introduction of the **Knowledge Base** object (formerly Knowledge Agent)
- Native **MCP (Model Context Protocol)** server support for Azure AI Search
- Up to **~40% improvement** in answer relevance for complex, multi-part queries
- Integration with **Azure AI Foundry** ecosystem for end-to-end agent pipelines

---

## The Problem with Classic RAG

Traditional RAG (Retrieval-Augmented Generation) has a fundamental limitation: it relies on a **single, static query** against a single search index.

```mermaid
flowchart LR
    U(["👤 User:\n'What hotels near the beach\nhave airport transport\nand allow pets?'"])
    SQ["📝 Single Query\n(as-is or slightly rewritten)"]
    IDX["🗄️ One Index"]
    TOP["📄 Top-K Results\n(may miss parts)"]
    LLM["🤖 LLM"]
    A(["❓ Partial Answer\n(misses nuance)"])

    U --> SQ --> IDX --> TOP --> LLM --> A

    style U fill:#D83B01,color:#fff,stroke:none
    style A fill:#D83B01,color:#fff,stroke:none
    style IDX fill:#5C2D91,color:#fff,stroke:none
    style LLM fill:#0078D4,color:#fff,stroke:none
```

### Pain Points of Classic RAG

| Problem | Impact |
|---|---|
| **Single query** — can't decompose complex questions | Misses information hidden under different keywords |
| **Single index** — no multi-source orchestration | Can't combine hotel data + travel guides + reviews |
| **Stateless** — ignores conversation history | Follow-up questions lose context |
| **Manual query formulation** — developer must craft the perfect query | Brittle, fails at edge cases |
| **No reasoning** — LLM used only at the end | Retrieval quality is the bottleneck |

> **Key insight from the session:** *"The bottleneck is no longer the language model — it's the retrieval."*

---

## What Is Agentic Retrieval?

**Agentic Retrieval** turns Azure AI Search into an autonomous **reasoning retrieval engine**. Instead of executing one query against one index, it uses an LLM (configured with a reasoning model) to:

1. Analyze the **conversation history and user intent**
2. **Decompose** complex questions into multiple targeted subqueries
3. Execute subqueries **in parallel** across multiple sources
4. **Rerank and interleave** results from all subqueries
5. **Synthesize** a final grounded response with citations

```mermaid
flowchart TD
    U(["👤 Complex User Query\n+ Conversation History"])
    KB["🧠 Knowledge Base\n(Reasoning Orchestrator)"]
    QP["📋 Query Planning\n(LLM decomposes intent)"]

    subgraph Parallel ["⚡ Parallel Subquery Execution"]
        SQ1["🔍 Subquery 1\n'beach hotels'"]
        SQ2["🔍 Subquery 2\n'airport transportation'"]
        SQ3["🔍 Subquery 3\n'pet-friendly policies'"]
    end

    subgraph Sources ["📚 Knowledge Sources"]
        IDX1["🗄️ Hotel Index"]
        IDX2["🗄️ Reviews Index"]
        WEB["🌐 Bing / Web"]
    end

    RR["🏆 Semantic Reranker\n(L3 Deep Learning)"]
    AS["✍️ Answer Synthesis\n(Grounded response + citations)"]
    R(["✅ Rich, Accurate Answer"])

    U --> KB
    KB --> QP
    QP --> Parallel
    SQ1 --> IDX1
    SQ2 --> IDX2
    SQ3 --> WEB
    IDX1 & IDX2 & WEB --> RR
    RR --> AS
    AS --> R

    style U fill:#0078D4,color:#fff,stroke:none
    style KB fill:#5C2D91,color:#fff,stroke:none
    style QP fill:#5C2D91,color:#fff,stroke:none
    style RR fill:#D83B01,color:#fff,stroke:none
    style AS fill:#D83B01,color:#fff,stroke:none
    style R fill:#107C10,color:#fff,stroke:none
    style Parallel fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
    style Sources fill:#FFF4CE,stroke:#D83B01,stroke-width:2px
```

---

## Core Architecture

```mermaid
flowchart TD
    subgraph App ["🖥️ Your Application / AI Agent"]
        Agent["Agent / LLM App"]
    end

    subgraph AIS ["☁️ Azure AI Search"]
        KB["🧠 Knowledge Base\n(Top-level orchestrator)"]
        QP["📋 Query Planner\n(connected LLM)"]
        SR["🏆 Semantic Ranker"]
        subgraph KS ["Knowledge Sources"]
            Idx1["📂 Azure Blob Index"]
            Idx2["📂 SharePoint Index"]
            Idx3["🌐 Bing Web Search"]
        end
    end

    subgraph AI_Foundry ["☁️ Azure AI Foundry"]
        LLM["🤖 Reasoning Model\n(GPT-4o, o3-mini, etc.)"]
    end

    MCP["🔌 MCP Server\n(Model Context Protocol)"]

    Agent -->|"REST / MCP"| KB
    Agent --> MCP
    MCP --> KB
    KB --> QP
    QP <-->|"query planning"| LLM
    KB --> KS
    KS --> SR
    SR --> KB
    KB -->|"grounded results + citations"| Agent

    style App fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
    style AIS fill:#FFF4CE,stroke:#D83B01,stroke-width:2px
    style AI_Foundry fill:#F3F2F1,stroke:#5C2D91,stroke-width:2px
    style KB fill:#5C2D91,color:#fff,stroke:none
    style QP fill:#5C2D91,color:#fff,stroke:none
    style SR fill:#D83B01,color:#fff,stroke:none
    style LLM fill:#0078D4,color:#fff,stroke:none
    style MCP fill:#107C10,color:#fff,stroke:none
```

---

## Key Components

### 1. Knowledge Base _(formerly Knowledge Agent)_

The **Knowledge Base** is the central orchestration object in Azure AI Search for agentic retrieval. It was introduced as "Knowledge Agent" at Build 2025 and renamed to **Knowledge Base** in later previews (`2025-11-01-preview` onward).

**Responsibilities:**
- Holds **retrieval instructions** (natural language guidance for the LLM)
- Connects to one or more **knowledge sources** (indexes, Bing, storage)
- Configures the **LLM connection** used for query planning
- Manages **reasoning effort** level
- Exposes the `retrieve` API endpoint

```json
// Knowledge Base definition (REST API)
{
  "name": "hotels-kb",
  "description": "Knowledge base for hotel search and recommendations",
  "defaultReasoningEffort": "medium",
  "defaultOutputSize": 10,
  "models": [
    {
      "name": "query-plan-model",
      "kind": "azureOpenAI",
      "azureOpenAIParameters": {
        "resourceUri": "https://<your-resource>.openai.azure.com",
        "deploymentId": "gpt-4o",
        "apiKey": "<key>"
      }
    }
  ],
  "knowledgeSources": [
    {
      "name": "hotels-index",
      "type": "azureSearchIndex",
      "indexName": "hotels",
      "referenceFieldName": "hotel_id"
    }
  ]
}
```

---

### 2. Query Planning Engine

The Query Planner is the **intelligence layer** of agentic retrieval. It is powered by an LLM (typically GPT-4o or a reasoning model like `o3-mini`) and performs:

- **Intent extraction** from user query + conversation history
- **Query decomposition** — breaks complex questions into focused atomic subqueries
- **Query rewriting** — transforms natural language into search-optimized terms
- **Source routing** — determines which knowledge sources to query for each subquery

#### Reasoning Effort Levels

| Level | Behavior | Use Case |
|---|---|---|
| `minimal` | Minimal LLM involvement — near-classic RAG | Simple, single-topic queries |
| `low` | Light query planning | Moderate complexity queries |
| `medium` | Full query decomposition + parallel execution | Complex, multi-part questions |

---

### 3. Knowledge Sources

Knowledge Sources are the **data connections** the Knowledge Base can query. Each source can be searched independently or in combination.

| Source Type | Description | Best For |
|---|---|---|
| **Azure Search Index** | Your own indexed content | Proprietary enterprise data |
| **Azure Blob Storage** | Files (PDF, DOCX, etc.) via integrated vectorization | Document libraries |
| **SharePoint** | Microsoft 365 content | Internal knowledge bases |
| **Bing Web Search** | Real-time public web content | Up-to-date external information |
| **Custom MCP Tools** | Any MCP-compatible data service | Custom APIs and databases |

---

### 4. Semantic Ranker

The **Semantic Ranker** is Azure AI Search's deep learning reranker — often called an **"L3 reranker"** (third layer of ranking, after BM25 and vector similarity).

```mermaid
flowchart LR
    RAW["📄 Raw Candidates\nfrom BM25 + Vector Search"]
    SR["🏆 Semantic Ranker\n(Deep Learning Model\nadapted from Bing)"]
    TOP["✅ Reranked Top Results\nwith semantic scores\n& captions"]

    RAW -->|"top 50 candidates"| SR
    SR -->|"top 5-10 results"| TOP

    style RAW fill:#5C2D91,color:#fff,stroke:none
    style SR fill:#D83B01,color:#fff,stroke:none
    style TOP fill:#107C10,color:#fff,stroke:none
```

**What makes it powerful:**
- Understands **semantic meaning**, not just keyword overlap
- Handles **negation** — distinguishes "no pets allowed" from "pets allowed"
- Captures **complex relationships** between query and document
- Generates **semantic captions** (highlighted relevant passages)
- Works across all subquery results, interleaving them by relevance

---

### 5. Answer Synthesis

Beyond returning ranked search results, the agentic retrieval pipeline can optionally include **Answer Synthesis** — an LLM step that:

- Takes all reranked chunks from all subqueries
- Generates a **natural language answer** grounded in the retrieved content
- Provides **inline citations** pointing back to source documents
- Produces a **structured metadata payload** (token counts, subquery details, timing)

---

## Vector Search & Embeddings Foundations

The session recaps the **vector similarity foundation** that underpins agentic retrieval:

### How Vector Search Works

```mermaid
flowchart TD
    subgraph Indexing ["📥 Index Time"]
        D["📄 Documents / Chunks"]
        EM1["⚙️ Embedding Model\n(text-embedding-3-large)"]
        VDB["🗄️ Vector Index\n(high-dimensional space)"]
        D --> EM1 --> VDB
    end

    subgraph Query ["🔍 Query Time"]
        Q["❓ User Query"]
        EM2["⚙️ Embedding Model\n(same model)"]
        QV["📐 Query Vector"]
        Q --> EM2 --> QV
    end

    CS["📏 Cosine Similarity\n(or Dot Product / Euclidean)"]
    NEAR["🎯 Nearest Neighbors\n(HNSW algorithm)"]

    QV --> CS
    VDB --> CS
    CS --> NEAR

    style Indexing fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
    style Query fill:#FFF4CE,stroke:#D83B01,stroke-width:2px
    style VDB fill:#0078D4,color:#fff,stroke:none
    style CS fill:#5C2D91,color:#fff,stroke:none
    style NEAR fill:#107C10,color:#fff,stroke:none
```

### Hybrid Search (Best of Both Worlds)

Azure AI Search supports **Hybrid Search** — combining BM25 (keyword) with vector search for maximum recall:

| Search Type | Strength | Weakness |
|---|---|---|
| **BM25 (Keyword)** | Exact term matching, fast | Misses synonyms, paraphrases |
| **Vector (Semantic)** | Understands meaning, handles paraphrases | Can miss exact terms |
| **Hybrid (BM25 + Vector)** | Best recall + best precision | Requires score fusion (RRF) |

**Reciprocal Rank Fusion (RRF)** is used to merge keyword and vector results before passing to the Semantic Ranker.

---

## Agentic Retrieval Flow — Step by Step

```mermaid
sequenceDiagram
    participant App as 🖥️ Application
    participant KB as 🧠 Knowledge Base
    participant QP as 📋 Query Planner (LLM)
    participant IDX as 🗄️ Search Indexes
    participant SR as 🏆 Semantic Ranker
    participant AS as ✍️ Answer Synthesis

    App->>KB: POST /retrieve<br/>{messages, reasoning_effort}
    KB->>QP: Send query + conversation history
    QP-->>KB: Return N subqueries<br/>(decomposed, rewritten)
    par Parallel Execution
        KB->>IDX: Execute Subquery 1 (hybrid)
        KB->>IDX: Execute Subquery 2 (hybrid)
        KB->>IDX: Execute Subquery 3 (hybrid)
    end
    IDX-->>KB: Raw candidates from all subqueries
    KB->>SR: Rerank all candidates together
    SR-->>KB: Ranked results with captions + scores
    KB->>AS: Synthesize grounded answer (optional)
    AS-->>KB: Natural language response + citations
    KB-->>App: retrieval_result {<br/>  content,<br/>  references,<br/>  activity_log,<br/>  token_usage<br/>}
```

---

## Classic RAG vs Agentic RAG Comparison

| Dimension | Classic RAG | Agentic RAG |
|---|---|---|
| **Query Strategy** | Single query, as-is | LLM decomposes into N subqueries |
| **Execution** | Sequential, one index | Parallel, multi-source |
| **Context Awareness** | Stateless per query | Uses full conversation history |
| **Query Formulation** | Developer-crafted | Autonomous LLM query planning |
| **Relevance** | Limited to single-query recall | ~40% improvement on complex queries |
| **Sources** | One index | Multiple indexes + Bing + files |
| **Reranking** | Optional semantic ranker | Built-in L3 semantic reranker |
| **Response** | Raw search results | Grounded answer + citations (optional) |
| **Observability** | Basic | Full activity log with token counts, timing, subqueries |
| **Interface** | Standard Search REST API | Knowledge Base API + MCP |
| **Developer Effort** | High — manual query crafting | Low — natural language instructions |

---

## MCP (Model Context Protocol) Integration

Azure AI Search now ships a **native MCP server**, making it a first-class data provider for any MCP-compatible agent framework.

### What MCP Enables

```mermaid
flowchart LR
    subgraph Agents ["🤖 MCP-Compatible Agents"]
        SK["Semantic Kernel"]
        LC["LangChain"]
        CLD["Claude Desktop"]
        CS["Cursor / Copilot Studio"]
    end

    MCP["🔌 Azure AI Search\nMCP Server"]

    subgraph KB_Layer ["☁️ Azure AI Search"]
        KB1["Knowledge Base 1\n(Products)"]
        KB2["Knowledge Base 2\n(HR Policies)"]
        KB3["Knowledge Base 3\n(Tech Docs)"]
    end

    Agents <-->|"MCP protocol"| MCP
    MCP --> KB1 & KB2 & KB3

    style MCP fill:#107C10,color:#fff,stroke:none
    style Agents fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
    style KB_Layer fill:#FFF4CE,stroke:#D83B01,stroke-width:2px
```

### MCP Tool Exposed

The MCP server exposes a `knowledge_base_retrieve` tool that any agent can call:

```python
# Conceptual: Agent using MCP to call Azure AI Search Knowledge Base
from mcp import ClientSession

async def search_enterprise_data(query: str, conversation_history: list):
    results = await session.call_tool(
        "knowledge_base_retrieve",
        arguments={
            "query": query,
            "messages": conversation_history,  # full conversation context
            "reasoning_effort": "medium"        # LLM-based query planning
        }
    )
    return results
```

---

## API Reference

### Create a Knowledge Base (REST)

```http
PUT https://<search-service>.search.windows.net/knowledgebases/hotels-kb
  ?api-version=2026-04-01
Content-Type: application/json
Authorization: Bearer <token>
```

```json
{
  "name": "hotels-kb",
  "defaultReasoningEffort": "medium",
  "defaultOutputSize": 10,
  "models": [
    {
      "name": "gpt4o-query-planner",
      "kind": "azureOpenAI",
      "azureOpenAIParameters": {
        "resourceUri": "https://<openai-resource>.openai.azure.com",
        "deploymentId": "gpt-4o"
      }
    }
  ],
  "knowledgeSources": [
    {
      "name": "hotels-index",
      "type": "azureSearchIndex",
      "indexName": "hotels",
      "referenceFieldName": "hotel_id"
    },
    {
      "name": "reviews-index",
      "type": "azureSearchIndex",
      "indexName": "hotel-reviews",
      "referenceFieldName": "review_id"
    }
  ]
}
```

### Perform Agentic Retrieval (REST)

```http
POST https://<search-service>.search.windows.net/knowledgebases/hotels-kb/retrieve
  ?api-version=2026-04-01
Content-Type: application/json
```

```json
{
  "messages": [
    {
      "role": "user",
      "content": "What beach hotels have airport transportation and allow pets?"
    }
  ],
  "reasoning_effort": "medium",
  "output_size": 5,
  "include_references": true
}
```

### Retrieve Response Structure

```json
{
  "retrieval_result": {
    "content": [
      {
        "chunk_id": "hotel-123-chunk-2",
        "content": "Azure Beach Resort offers complimentary airport shuttle...",
        "semantic_score": 0.94,
        "caption": "...airport shuttle service and pet-friendly rooms from $150/night..."
      }
    ],
    "references": [
      {
        "id": "hotel-123",
        "title": "Azure Beach Resort",
        "source_url": "https://...",
        "hotel_id": "BH-123"
      }
    ],
    "activity_log": [
      {
        "step": "query_planning",
        "subqueries": [
          "beach hotels with airport transportation",
          "pet-friendly hotel policies",
          "beach resort shuttle service"
        ],
        "tokens_used": 342,
        "duration_ms": 1240
      },
      {
        "step": "retrieval",
        "sources_queried": ["hotels-index", "reviews-index"],
        "candidates_retrieved": 48,
        "duration_ms": 380
      },
      {
        "step": "reranking",
        "input_count": 48,
        "output_count": 5,
        "duration_ms": 220
      }
    ],
    "token_usage": {
      "query_planning_tokens": 342,
      "total_tokens": 342
    }
  }
}
```

---

## Code Examples

### Python — Full Agentic Retrieval Pipeline

```python
import os
from azure.identity import DefaultAzureCredential
from azure.search.documents.knowledgebases import KnowledgeBaseRetrievalClient

# Initialize the client
client = KnowledgeBaseRetrievalClient(
    endpoint=os.environ["AZURE_SEARCH_ENDPOINT"],
    credential=DefaultAzureCredential()
)

# Conversation history (enables context-aware retrieval)
conversation_history = [
    {"role": "user", "content": "I'm planning a beach vacation with my dog."},
    {"role": "assistant", "content": "I'd be happy to help! What's your budget?"},
    {"role": "user", "content": "Around $200/night. Also need airport transportation."}
]

# Perform agentic retrieval
response = client.retrieve(
    knowledge_base_name="hotels-kb",
    messages=conversation_history,
    reasoning_effort="medium"   # LLM plans and decomposes the query
)

# Process results
for chunk in response.retrieval_result.content:
    print(f"[Score: {chunk.semantic_score:.2f}] {chunk.caption}")
    print(f"  → Source: {chunk.chunk_id}\n")

# Inspect the query planner's decisions
for step in response.retrieval_result.activity_log:
    if step["step"] == "query_planning":
        print(f"Generated subqueries: {step['subqueries']}")
        print(f"Tokens used for planning: {step['tokens_used']}")
```

### Python — With Answer Synthesis

```python
# Enable full answer synthesis (LLM generates a grounded response)
response = client.retrieve(
    knowledge_base_name="hotels-kb",
    messages=conversation_history,
    reasoning_effort="medium",
    generate_answer=True   # triggers the answer synthesis step
)

# Full grounded natural language answer with citations
print(response.retrieval_result.answer.content)
# → "Based on your budget of $200/night and requirement for airport 
#    transportation with a pet-friendly policy, I found 3 hotels:
#    1. Azure Beach Resort [1] offers pet-friendly rooms from $175/night
#       with a complimentary airport shuttle..."

# Citations
for ref in response.retrieval_result.references:
    print(f"[{ref['id']}] {ref['title']} — {ref['source_url']}")
```

### Semantic Kernel Integration

```python
from semantic_kernel.connectors.search import AzureAISearchConnector
from semantic_kernel.agents import AzureAIAgent

# Register Azure AI Search Knowledge Base as a plugin
search_connector = AzureAISearchConnector(
    endpoint=os.environ["AZURE_SEARCH_ENDPOINT"],
    knowledge_base_name="hotels-kb",
    credential=DefaultAzureCredential(),
    reasoning_effort="medium"
)

# The agent can now autonomously call the knowledge base
agent = AzureAIAgent(
    kernel=kernel,
    name="TravelAssistant",
    instructions="Help users find hotels. Use the search tool to find relevant options."
)
# Agent will automatically invoke agentic retrieval when needed
```

### Install Required Packages

```bash
# Python SDK (preview for latest agentic retrieval features)
pip install azure-search-documents --pre
pip install azure-identity
pip install semantic-kernel

# For MCP integration
pip install mcp
```

---

## Observability & Debugging

One of the key features highlighted in the session is the **full activity log** returned with every agentic retrieval response.

```mermaid
flowchart LR
    RT["🔄 retrieve() call"]
    AL["📊 activity_log"]

    subgraph Log ["Activity Log Contents"]
        QPS["📋 Query Planning Step\n• Subquery texts\n• Tokens consumed\n• Reasoning effort level\n• Duration ms"]
        RS["🔍 Retrieval Step\n• Sources queried\n• Candidates per source\n• Hybrid search details\n• Duration ms"]
        RRS["🏆 Reranking Step\n• Input candidate count\n• Output count\n• Duration ms"]
        SYN["✍️ Synthesis Step\n• LLM tokens used\n• Duration ms"]
    end

    RT --> AL
    AL --> QPS & RS & RRS & SYN

    style RT fill:#0078D4,color:#fff,stroke:none
    style AL fill:#5C2D91,color:#fff,stroke:none
    style Log fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
```

### What You Can Debug

- **Why did it generate these subqueries?** → Check `query_planning` step
- **Which sources were queried?** → Check `retrieval` step `sources_queried`
- **How many candidates were reranked?** → Check `reranking` step
- **What did each subquery cost in tokens?** → Check `tokens_used` per step
- **Where is the latency?** → Check `duration_ms` per step

---

## Enterprise Features

### Security & Access Control

```mermaid
flowchart TD
    User["👤 User"]
    App["🖥️ Application"]
    RBAC["🔐 Azure RBAC\n(Role-Based Access Control)"]
    MI["🪪 Managed Identity"]
    KB["🧠 Knowledge Base"]
    IDX["🗄️ Search Indexes\n(row-level security)"]

    User --> App
    App -->|"Azure AD token"| RBAC
    RBAC -->|"authorized"| MI
    MI -->|"federated access"| KB
    KB --> IDX

    note1["🔒 No API keys in code\nNo secrets in config\nAudit logs in Azure Monitor"]

    style RBAC fill:#D83B01,color:#fff,stroke:none
    style MI fill:#5C2D91,color:#fff,stroke:none
    style KB fill:#0078D4,color:#fff,stroke:none
```

- **Managed Identity** — no secrets or API keys in application code
- **Row-level security** — search index filters respect user permissions
- **Azure Monitor integration** — all retrieve calls logged for audit
- **Private endpoints** — keep traffic inside your VNet
- **Customer-managed keys** — encrypt index data with your own keys

### Data Residency & Compliance
- Knowledge Base and indexes remain **within your Azure region**
- **No data leaves your tenant** during query planning (LLM is also in your subscription)
- Compliant with **GDPR, HIPAA, SOC 2** (inherits Azure AI Search certifications)

---

## Best Practices

### Knowledge Base Design
- ✅ Write **clear, descriptive retrieval instructions** in natural language — the LLM reads them
- ✅ Use **`medium` reasoning effort** for complex queries; `low` for simple lookup tasks
- ✅ Configure `output_size` to match what your LLM's context window can handle (avoid over-fetching)
- ✅ Use **separate indexes** for different content types (don't mix hotel data with travel guides)
- ❌ Don't put everything in one massive knowledge source — use smart routing across sources

### Index Design for Agentic Retrieval
- ✅ Enable **integrated vectorization** — let Azure AI Search auto-embed your content
- ✅ Add **semantic configuration** to your index to enable the L3 reranker
- ✅ Include a **`reference_field`** (stable ID) so citations in responses are accurate
- ✅ Chunk documents at **512–1024 tokens** — smaller chunks = more precise retrieval
- ✅ Use **hybrid search** (BM25 + vector) — higher recall than either alone

### Cost Optimization
- ✅ Use `reasoning_effort: "low"` for simple, single-topic queries — save LLM tokens
- ✅ Set `output_size` conservatively — you pay for reranking computation on all candidates
- ✅ Cache Knowledge Base definitions — they don't change per query
- ✅ Monitor `token_usage` in activity logs — identify expensive query patterns
- ❌ Don't enable `generate_answer` for every query — only when a full response is needed

### Integration Patterns
- ✅ Use **MCP server** to expose your Knowledge Base to multiple agents without code duplication
- ✅ Pass **full conversation history** in `messages` — context-aware retrieval dramatically improves relevance
- ✅ Log the **activity log** to Application Insights for production monitoring
- ✅ Use **Azure AI Foundry** as the orchestration platform — native integration with Knowledge Base

---

## Learning Resources

| Resource | Link | Type |
|---|---|---|
| Azure AI Search Agentic Retrieval Docs | [learn.microsoft.com/azure/search/agentic-retrieval](https://learn.microsoft.com/en-us/azure/search/search-agentic-retrieval-overview) | Official Docs |
| Knowledge Base API Reference | [learn.microsoft.com/rest/api/searchservice](https://learn.microsoft.com/en-us/rest/api/searchservice/) | API Docs |
| Azure AI Search Python Samples | [github.com/Azure-Samples/azure-search-python-samples](https://github.com/Azure-Samples/azure-search-python-samples) | Code Samples |
| MCP Server for Azure AI Search | [learn.microsoft.com/azure/search/search-get-started-mcp](https://learn.microsoft.com/en-us/azure/search/search-get-started-mcp) | Tutorial |
| Semantic Ranker Overview | [learn.microsoft.com/azure/search/semantic-search-overview](https://learn.microsoft.com/en-us/azure/search/semantic-search-overview) | Docs |
| Azure AI Foundry | [ai.azure.com](https://ai.azure.com) | Platform |
| Build 2025 Session BRK142 | [youtube.com/watch?v=PeTmOidqHM8](https://www.youtube.com/watch?v=PeTmOidqHM8) | Video |

---

## Interview Talking Points

### "What is Agentic RAG and how is it different from classic RAG?"

> Classic RAG performs a single search query against a single index and feeds the top-K results to an LLM to generate an answer. Agentic RAG — as implemented in Azure AI Search — introduces a reasoning layer where an LLM analyzes the user's intent and conversation history to autonomously decompose complex questions into multiple subqueries, execute them in parallel across multiple data sources, and synthesize a grounded response. This results in roughly 40% better relevance for complex, multi-part questions.

### "What is a Knowledge Base in Azure AI Search?"

> A Knowledge Base (formerly Knowledge Agent, introduced at Build 2025) is the top-level orchestration object in Azure AI Search that manages agentic retrieval. It holds retrieval instructions in natural language, connects to one or more knowledge sources (indexed content, SharePoint, Bing), configures the LLM used for query planning, and exposes a `retrieve` endpoint. Instead of calling a raw search API, your agent or app calls the Knowledge Base, which handles all the intelligence internally.

### "How does the Semantic Ranker work?"

> The Semantic Ranker is an L3 reranker — it runs after initial BM25 and vector search retrieval. It uses a deep learning model (adapted from Bing's ranking technology) to re-score the top candidate documents based on semantic meaning rather than just term overlap or vector distance. It understands complex relationships, negation, and context. It also generates semantic captions — highlighted excerpts that explain why a document is relevant. In agentic retrieval, it reranks results across all subqueries together, interleaving them by relevance.

### "What is the MCP integration in Azure AI Search?"

> Azure AI Search ships a native MCP (Model Context Protocol) server that exposes your Knowledge Bases as tools any MCP-compatible agent can call. This means agents built in Semantic Kernel, LangChain, Claude Desktop, or Cursor can discover and use your Azure AI Search knowledge bases without any custom integration code. The `knowledge_base_retrieve` tool accepts the query and conversation history and returns grounded results with citations.

### "What does the reasoning_effort parameter control?"

> `reasoning_effort` controls how much LLM participation happens during query planning. At `minimal`, the system behaves close to classic RAG with minimal LLM involvement. At `medium`, the LLM fully decomposes the user query into multiple targeted subqueries, determines which knowledge sources to query for each, and may rewrite queries to improve retrieval. Higher effort = better relevance for complex queries, but also higher latency and LLM token cost. The activity log shows exactly how many tokens were consumed at each step.

---

*Last Updated: June 2026 | Source: Microsoft Build 2025 · BRK142 — Agentic RAG: Build a Reasoning Retrieval Engine with Azure AI Search*


---

<a id="document-005"></a>
## Source: `deduplication_original_backup_20260705_012106\Azure-AI-Foundry-RAG-Complete-Guide.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Azure AI Foundry: Your AI App and Agent Factory — Complete Guide

> **Sources:** Azure AI Foundry Blog + Microsoft Learn RAG Overview (Azure AI Search)
> **Last Updated:** June 2026

---

## Table of Contents

1. [What is Azure AI Foundry?](#1-what-is-azure-ai-foundry)
2. [Core Pillars of Azure AI Foundry](#2-core-pillars-of-azure-ai-foundry)
3. [Azure AI Foundry as an App and Agent Factory](#3-azure-ai-foundry-as-an-app-and-agent-factory)
4. [Key Components and Services](#4-key-components-and-services)
5. [RAG and Generative AI with Azure AI Search](#5-rag-and-generative-ai-with-azure-ai-search)
6. [Agentic Retrieval vs Classic RAG](#6-agentic-retrieval-vs-classic-rag)
7. [Content Preparation for RAG](#7-content-preparation-for-rag)
8. [Security and Governance](#8-security-and-governance)
9. [Getting Started](#9-getting-started)
10. [Interview Q&A Cheatsheet](#10-interview-qa-cheatsheet)

---

## 1. What is Azure AI Foundry?

**Azure AI Foundry** is Microsoft's unified platform for building, deploying, and managing AI applications and agents at enterprise scale. It acts as a factory — providing the tools, models, infrastructure, and governance required to go from prototype to production-grade AI systems.

### Key Value Propositions

| Feature | Description |
|---|---|
| **Unified Portal** | Single interface for model selection, deployment, evaluation, and monitoring |
| **Model Catalog** | Access to 1,700+ models including OpenAI GPT-4o, Meta Llama, Mistral, and Azure-curated models |
| **Agent Factory** | Built-in tools to create multi-agent systems with tool use, memory, and orchestration |
| **Enterprise Readiness** | Built-in responsible AI, security, compliance, and governance controls |
| **Foundry IQ** | Knowledge layer that grounds agents with your enterprise data |

---

## 2. Core Pillars of Azure AI Foundry

### Pillar 1: Explore and Select Models
- **Model Catalog**: Browse and compare models from OpenAI, Meta, Mistral, Cohere, and Microsoft
- **Benchmarks & Evaluations**: Side-by-side model comparisons based on accuracy, latency, cost
- **Fine-tuning**: Customize base models with your proprietary data using supervised fine-tuning (SFT)
- **Distillation**: Create smaller, efficient models from larger frontier models

### Pillar 2: Build AI Applications
- **Azure AI Studio**: Low-code/pro-code IDE for building and testing AI apps
- **Prompt Flow**: Visual workflow builder for LLM orchestration pipelines
- **Code-first SDKs**: Python, .NET, Java, JavaScript SDKs for programmatic control
- **Azure AI Inference API**: Unified endpoint to call any deployed model

### Pillar 3: Build AI Agents
- **Azure AI Agent Service**: Managed service to create autonomous agents with tool access
- **Multi-Agent Orchestration**: Agents that delegate tasks to specialized sub-agents
- **Built-in Tools**: Code interpreter, Bing grounding, Azure AI Search, file search
- **Semantic Kernel Integration**: .NET/Python SDK for structured agent development

### Pillar 4: Evaluate and Monitor
- **Built-in Evaluators**: Groundedness, coherence, fluency, relevance, safety metrics
- **Custom Evaluators**: Define domain-specific evaluation criteria
- **Tracing and Observability**: End-to-end request tracing for debugging and optimization
- **Online Evaluation**: Continuous monitoring of deployed models in production

### Pillar 5: Deploy and Scale
- **Managed Online Endpoints**: Fully managed REST API endpoints with autoscaling
- **Serverless API (Pay-per-token)**: No infrastructure management, billed per token
- **Provisioned Throughput**: Reserved capacity for predictable performance SLAs
- **Global Deployment**: Multi-region deployments for low latency and high availability

---

## 3. Azure AI Foundry as an App and Agent Factory

The "factory" metaphor captures how Foundry industrializes AI development — moving from one-off experiments to repeatable, reliable AI production.

### The Factory Model

```mermaid
flowchart TD
    subgraph Foundry["☁️ Azure AI Foundry"]
        direction TB
        MC["🤖 Models Catalog\nGPT-4o · Llama · Mistral · Phi"]
        TS["🔧 Tools & Skills\nCode Interpreter · Bing · Functions"]
        KR["🧠 Knowledge / RAG\nFoundry IQ · AI Search"]

        MC --> AO
        TS --> AO
        KR --> AO

        AO["⚙️ Agent / App Orchestration\nPrompt Flow · Semantic Kernel · SDK"]
        AO --> DM["🚀 Deploy & Monitor\nEndpoints · Evaluation · Tracing"]
    end

    ED["📦 Enterprise Data\nSharePoint · Blob · DB · APIs"] --> KR
    DM --> US["👤 End Users & Applications"]

    classDef model fill:#0078D4,stroke:#005A9E,color:#fff,rx:8
    classDef tools fill:#7719AA,stroke:#5A0E80,color:#fff,rx:8
    classDef knowledge fill:#107C10,stroke:#0A5C0A,color:#fff,rx:8
    classDef orchestration fill:#FF8C00,stroke:#CC7000,color:#fff,rx:8
    classDef deploy fill:#E81123,stroke:#B30D1A,color:#fff,rx:8
    classDef external fill:#605E5C,stroke:#3B3A39,color:#fff,rx:8
    classDef users fill:#00B294,stroke:#007D68,color:#fff,rx:8

    class MC model
    class TS tools
    class KR knowledge
    class AO orchestration
    class DM deploy
    class ED external
    class US users
```

### What Makes It a "Factory"?

1. **Standardized Inputs**: Connectors to enterprise data (SharePoint, Blob, databases, APIs)
2. **Assembly Line**:

```mermaid
flowchart LR
    IN["📥 Ingest"] --> CH["✂️ Chunk"]
    CH --> EM["🔢 Embed"]
    EM --> IX["🗂️ Index"]
    IX --> RT["🔍 Retrieve"]
    RT --> GN["✍️ Generate"]
    GN --> EV["✅ Evaluate"]

    classDef ingest  fill:#0078D4,stroke:#005A9E,color:#fff
    classDef chunk   fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef embed   fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef index   fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef retrieve fill:#E81123,stroke:#B30D1A,color:#fff
    classDef generate fill:#00B294,stroke:#007D68,color:#fff
    classDef evaluate fill:#605E5C,stroke:#3B3A39,color:#fff

    class IN ingest
    class CH chunk
    class EM embed
    class IX index
    class RT retrieve
    class GN generate
    class EV evaluate
```
3. **Quality Control**: Automated evaluation, safety filters, content moderation
4. **Mass Customization**: Fine-tuning and distillation for domain-specific models
5. **Continuous Delivery**: CI/CD pipelines for model and app updates (MLOps/LLMOps)

---

## 4. Key Components and Services

### Azure AI Foundry Hub and Projects

| Concept | Description |
|---|---|
| **Hub** | Top-level resource shared across teams; governs shared connections, compute, and compliance |
| **Project** | Workspace scoped to a specific app or team; inherits hub settings |
| **Connections** | Pre-configured credentials to Azure OpenAI, AI Search, Storage, custom endpoints |

### Foundry IQ — The Knowledge Layer

**Foundry IQ** is Azure AI Foundry's unified knowledge layer that connects agents to enterprise data. It uses **Agentic Retrieval** from Azure AI Search to:
- Understand complex, conversational queries
- Query multiple knowledge sources simultaneously
- Return structured, cited responses optimized for LLM consumption
- Enforce document-level security and governance

### Azure AI Agent Service

- **Stateful Agents**: Automatically manages conversation threads and memory
- **Tool Calling**: Agents can call external functions, APIs, and built-in tools
- **Built-in Tools Available**:
  - File Search (vector store)
  - Code Interpreter (sandboxed Python execution)
  - Bing Grounding (real-time web search)
  - Azure AI Search (enterprise knowledge)
  - Azure Functions (custom business logic)
- **Streaming**: Real-time token streaming for responsive UX

### Semantic Kernel (SK)

Microsoft's open-source SDK for building AI agents and orchestration pipelines.

```python
# Example: Creating an agent with Semantic Kernel
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion

kernel = Kernel()
kernel.add_service(AzureChatCompletion(
    deployment_name="gpt-4o",
    endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"]
))
```

---

## 5. RAG and Generative AI with Azure AI Search

*Source: [Microsoft Learn — RAG and Generative AI](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)*

**Retrieval-Augmented Generation (RAG)** is a pattern that extends LLM capabilities by grounding responses in your proprietary content. While conceptually simple, RAG implementations face significant engineering challenges.

### The Challenges of RAG

| Challenge | Description |
|---|---|
| **Query Understanding** | Users ask complex, conversational, or vague questions. Traditional keyword search fails when queries don't match document terminology. The system must understand *intent*, not just match words. |
| **Multi-Source Data Access** | Enterprise content spans SharePoint, databases, blob storage, and other platforms. A unified search corpus without disrupting data operations is essential. |
| **Token Constraints** | LLMs accept limited token inputs. The retrieval system must return highly relevant, concise results — not exhaustive document dumps. GPT-4o has ~128k token context window. |
| **Response Time Expectations** | Users expect AI-powered answers in seconds. The retrieval system must balance thoroughness with speed. |
| **Security and Governance** | Opening private content to LLMs requires granular access control. Users and agents must only retrieve authorized content. |

### How Azure AI Search Meets RAG Challenges

Azure AI Search provides two approaches:

1. **Agentic Retrieval (Preview)**: A complete RAG pipeline with LLM-assisted query planning, multi-source access, and structured responses optimized for agent consumption.
2. **Classic RAG Pattern**: The proven approach using hybrid search and semantic ranking, ideal for simpler requirements or when GA features are required.

---

## 6. Agentic Retrieval vs Classic RAG

### Challenge-by-Challenge Comparison

#### Query Understanding

**Problem:** User asks "What's our PTO policy for remote workers hired after 2023?" but documents say "time off," "telecommute," and "recent hires."

| | Agentic Retrieval | Classic RAG |
|---|---|---|
| **Approach** | LLM generates multiple targeted subqueries; decomposes complex questions; uses conversation history | Hybrid queries (keyword + vector); semantic ranking re-scores by meaning |
| **Best for** | Conversational, multi-part questions | Direct lookup and structured queries |

#### Multi-Source Data Access

**Problem:** HR policies in SharePoint, benefits in databases, company news on web pages.

| | Agentic Retrieval | Classic RAG |
|---|---|---|
| **Approach** | Knowledge bases unify multiple sources; direct query against SharePoint and Bing without indexing; single query interface | Indexers pull from 10+ Azure data sources; custom skills pipeline for chunking and vectorization |
| **Best for** | Federated data across many live sources | Controlled, pre-indexed corpus |

#### Token Constraint Management

**Problem:** GPT-4 accepts ~128k tokens, but you have 10,000 pages of documentation.

| | Agentic Retrieval | Classic RAG |
|---|---|---|
| **Approach** | Returns structured response with only the most relevant chunks; built-in citation tracking; optional answer synthesis | Semantic ranking for top-50 results; configurable top-k/top-n limits; scoring profiles |

#### Response Time

**Problem:** Users expect answers in 3-5 seconds.

| | Agentic Retrieval | Classic RAG |
|---|---|---|
| **Approach** | Parallel subquery execution; adjustable reasoning effort (minimal/low/medium) | Millisecond query response; simpler architecture with fewer failure points |

#### Security

**Problem:** Finance data accessible only to finance team, even when executive asks the chatbot.

| | Agentic Retrieval | Classic RAG |
|---|---|---|
| **Approach** | Knowledge source-level access control; inherits SharePoint permissions; Microsoft Entra ID metadata | Document-level security trimming; filter-based security at query time; network isolation via private endpoints |

### When to Use Which

**Use Agentic Retrieval when:**
- Your client is an agent or chatbot
- You need the highest possible relevance and accuracy
- Queries are complex or conversational
- You want structured responses with citations and query details
- You're building new RAG implementations

**Use Classic RAG when:**
- You need generally available (GA) features only
- Simplicity and speed are priorities over advanced relevance
- You have existing orchestration code to preserve
- You need fine-grained control over the query pipeline

---

## 7. Content Preparation for RAG

RAG quality depends heavily on how you prepare content for retrieval.

### Content Challenges and Solutions

| Content Challenge | How Azure AI Search Helps |
|---|---|
| **Large Documents** | Automatic chunking (built-in or via skills) |
| **Multiple Languages** | 50+ language analyzers for text; multilingual vectors |
| **Images and PDFs** | OCR, image analysis, image verbalization, document extraction skills |
| **Semantic Similarity Search** | Integrated vectorization (Azure OpenAI, Azure Vision in Foundry Tools, custom) |
| **Terminology Mismatches** | Synonym maps, semantic ranking |

### Maximizing Relevance and Recall

**During Indexing:**
1. **Chunking** — Subdivide large documents so portions can be matched independently
2. **Vectorization** — Create embeddings for vector similarity search
3. **Metadata Enrichment** — Add document metadata for filtering and boosting

**During Querying:**

```mermaid
flowchart LR
    Q["🔎 User Query"] --> KW["Keyword Search\nBM25"]
    Q --> VS["Vector Search\nEmbeddings"]
    KW --> RRF["Reciprocal Rank\nFusion - RRF"]
    VS --> RRF
    RRF --> SR["📊 Semantic Ranking\nre-rank by meaning"]
    SR --> LLM["🤖 Top-K Results\nto LLM"]

    classDef query    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef keyword  fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef vector   fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef rrf      fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef semantic fill:#E81123,stroke:#B30D1A,color:#fff
    classDef llm      fill:#00B294,stroke:#007D68,color:#fff

    class Q query
    class KW keyword
    class VS vector
    class RRF rrf
    class SR semantic
    class LLM llm
```

- **Hybrid queries**: Combine keyword (non-vector) and vector search for maximum recall
- **Semantic ranking**: Built into agentic retrieval; optional for classic RAG
- **Scoring profiles**: Boost specific fields or criteria
- **Vector weighting**: Fine-tune balance between keyword and semantic signals
- **Minimum thresholds**: Exclude low-confidence results

### Agentic Retrieval Pipeline (New Architecture)

```mermaid
flowchart TD
    UQ["👤 User Query"] --> QP["🧠 LLM Query Planner\nDecomposes into targeted subqueries\nUses conversation history"]

    QP --> SQ1["Subquery 1"]
    QP --> SQ2["Subquery 2"]
    QP --> SQ3["Subquery 3"]

    SQ1 --> AIS["🗂️ Azure AI Search Index"]
    SQ2 --> SP["📁 SharePoint\nRemote — no indexing needed"]
    SQ3 --> BW["🌐 Bing\nLive web search"]

    AIS --> PE["⚡ Parallel Execution\nAll subqueries run simultaneously"]
    SP  --> PE
    BW  --> PE

    PE --> SR["📋 Structured Response\nChunks + Citations + Query Activity Log"]
    SR --> LG["✍️ LLM Answer Generation\nGPT-4o / Azure OpenAI"]
    LG --> FR["💬 Final Response to User"]

    classDef userNode   fill:#0078D4,stroke:#005A9E,color:#fff,rx:12
    classDef planNode   fill:#7719AA,stroke:#5A0E80,color:#fff,rx:12
    classDef subqNode   fill:#FF8C00,stroke:#CC7000,color:#fff,rx:8
    classDef srcAIS     fill:#107C10,stroke:#0A5C0A,color:#fff,rx:8
    classDef srcSP      fill:#0078D4,stroke:#005A9E,color:#fff,rx:8
    classDef srcBing    fill:#00B294,stroke:#007D68,color:#fff,rx:8
    classDef parallelNode fill:#605E5C,stroke:#3B3A39,color:#fff,rx:8
    classDef structNode fill:#E81123,stroke:#B30D1A,color:#fff,rx:8
    classDef llmNode    fill:#7719AA,stroke:#5A0E80,color:#fff,rx:8
    classDef finalNode  fill:#107C10,stroke:#0A5C0A,color:#fff,rx:12

    class UQ userNode
    class QP planNode
    class SQ1,SQ2,SQ3 subqNode
    class AIS srcAIS
    class SP srcSP
    class BW srcBing
    class PE parallelNode
    class SR structNode
    class LG llmNode
    class FR finalNode
```

### Classic RAG Pipeline (Proven Architecture)

```mermaid
flowchart TD
    UQ["👤 User Query"] --> HQ["🔍 Single Hybrid Query\nKeyword + Vector combined"]
    HQ --> AIS["🗂️ Azure AI Search Index\nPre-indexed enterprise corpus"]
    AIS --> SR["📊 Semantic Ranking\nTop 50 results re-ranked by meaning"]
    SR --> TK["📄 Return Top-K Chunks\nFlattened result set"]
    TK --> LG["✍️ LLM Answer Generation\nYour orchestration code"]
    LG --> FR["💬 Final Response to User"]

    classDef userNode   fill:#0078D4,stroke:#005A9E,color:#fff,rx:12
    classDef queryNode  fill:#FF8C00,stroke:#CC7000,color:#fff,rx:8
    classDef indexNode  fill:#107C10,stroke:#0A5C0A,color:#fff,rx:8
    classDef rankNode   fill:#E81123,stroke:#B30D1A,color:#fff,rx:8
    classDef chunkNode  fill:#7719AA,stroke:#5A0E80,color:#fff,rx:8
    classDef llmNode    fill:#605E5C,stroke:#3B3A39,color:#fff,rx:8
    classDef finalNode  fill:#00B294,stroke:#007D68,color:#fff,rx:12

    class UQ userNode
    class HQ queryNode
    class AIS indexNode
    class SR rankNode
    class TK chunkNode
    class LG llmNode
    class FR finalNode
```

---

## 8. Security and Governance

### Responsible AI in Azure AI Foundry

| Control | Description |
|---|---|
| **Content Safety** | Azure AI Content Safety filters harmful, violent, sexual, or hate content |
| **Groundedness Detection** | Detects hallucinations — responses not supported by retrieved context |
| **Protected Material Detection** | Identifies copyrighted material in model outputs |
| **Prompt Shield** | Defends against jailbreak and prompt injection attacks |
| **Custom Blocklists** | Define domain-specific prohibited terms and topics |

### Data Security

- **Private Endpoints**: All traffic stays within Azure VNet — no public internet exposure
- **Managed Identities**: Passwordless authentication between Azure services
- **Customer-Managed Keys (CMK)**: Bring your own encryption keys via Azure Key Vault
- **Microsoft Entra ID Integration**: Role-Based Access Control (RBAC) for all resources
- **Document-Level Security Trimming**: Users only see search results they're authorized to access

### Compliance
- SOC 2, ISO 27001, HIPAA, FedRAMP (varies by region and SKU)
- Data residency controls for regulated industries
- Audit logging via Azure Monitor and Microsoft Defender for Cloud

---

## 9. Getting Started

### Quick Start Options

#### Option 1: Azure AI Foundry Portal
1. Go to [ai.azure.com](https://ai.azure.com)
2. Create a Hub and Project
3. Deploy a model from the catalog (e.g., GPT-4o via serverless API)
4. Use Prompt Flow to build your first RAG pipeline

#### Option 2: Agentic Retrieval (Code-First)
```python
# Quickstart: Agentic Retrieval with Azure AI Search
from azure.search.documents import SearchClient
from azure.search.documents.agent import KnowledgeAgentRetrievalClient

client = KnowledgeAgentRetrievalClient(
    endpoint=os.environ["AZURE_SEARCH_ENDPOINT"],
    knowledge_base_name="my-kb",
    credential=DefaultAzureCredential()
)

response = client.retrieve(
    messages=[{"role": "user", "content": "What is our remote work PTO policy?"}]
)
```

#### Option 3: Enterprise Chat App Template (15-minute deploy)
```bash
# Deploy full RAG chat app with sample data
azd up  # from azure-search-openai-demo template
```
Available in: Python, .NET, JavaScript, Java

### Learning Resources

| Type | Resource |
|---|---|
| **Video** | Foundry IQ: The future of RAG with knowledge retrieval and Azure AI Search |
| **Video** | Build agents with knowledge, agentic RAG, and Azure AI Search |
| **Docs** | Agentic Retrieval Quickstart (Microsoft Learn) |
| **Code** | azure-search-openai-demo (GitHub) — updated for agentic retrieval |
| **Code** | azure-search-classic-rag (GitHub) — REST, Python, Java, .NET, JS, TS |
| **Code** | azure-search-vector-samples (GitHub) |

---

## 10. Interview Q&A Cheatsheet

**Q: What is Azure AI Foundry and how does it differ from Azure OpenAI Service?**
> Azure AI Foundry is a full-stack AI development platform that includes model catalog, agent building, evaluation, deployment, and governance. Azure OpenAI Service is the underlying model API. Foundry orchestrates all components; OpenAI Service is one component within it.

**Q: Explain RAG and why it matters.**
> RAG (Retrieval-Augmented Generation) grounds LLM responses in specific, up-to-date documents rather than relying on the model's training data. This prevents hallucinations, enables use of private enterprise knowledge, and produces verifiable, citeable answers.

**Q: What is Agentic Retrieval and how does it improve on classic RAG?**
> Agentic Retrieval uses an LLM to decompose complex user queries into multiple targeted subqueries, executes them in parallel across knowledge sources, and returns a structured response with citations. Classic RAG sends a single query and returns a flat list. Agentic retrieval is better for conversational, multi-part questions and federated data.

**Q: How does Azure AI Search handle security trimming in RAG?**
> It uses document-level security filters applied at query time. The search index stores permission metadata (from Microsoft Entra ID or SharePoint). At query time, user identity claims are matched against document permissions, and unauthorized results are excluded from the response before they reach the LLM.

**Q: What is hybrid search and why use it in RAG?**
> Hybrid search combines traditional BM25 keyword search with dense vector similarity search using Reciprocal Rank Fusion (RRF) to merge result sets. This maximizes recall: keyword search catches exact matches; vector search catches semantic matches. Together they outperform either alone.

**Q: What is Foundry IQ?**
> Foundry IQ is Azure AI Foundry's unified knowledge layer — a single endpoint for agents to retrieve grounding data from enterprise knowledge sources. It uses agentic retrieval under the hood, routing queries to Azure AI Search, SharePoint, Bing, and custom sources based on query intent.

**Q: When would you choose Classic RAG over Agentic Retrieval?**
> When you need GA (generally available) features only, require sub-second response times without LLM query planning overhead, have existing orchestration code, or need maximum control over the query pipeline.

**Q: How do you prevent hallucinations in a RAG system?**
> (1) Use Azure AI Content Safety's groundedness detector to flag responses not supported by retrieved context. (2) Enforce strict prompting: "Answer only from the provided context." (3) Include citations with every answer. (4) Monitor production responses with online evaluation.

---

*This guide combines content from the Azure AI Foundry blog post, Microsoft Learn RAG documentation, and Azure AI Search architecture documentation.*


---

<a id="document-006"></a>
## Source: `deduplication_original_backup_20260705_012106\Azure-AI-Search-Complete-Guide.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Azure AI Search — Complete Pro Guide

> **Source:** [YouTube — Azure AI Search Full Course (91 min)](https://www.youtube.com/watch?v=yu4M7OKjnR4)  
> **Presenter:** Microsoft Azure MVP  
> **Extracted & Structured:** Interview-ready reference covering setup, indexing, search types, RAG, vectors, hybrid search, and agentic RAG

---

## Table of Contents

1. [What is Azure AI Search?](#1-what-is-azure-ai-search)
2. [Creating an Azure AI Search Resource](#2-creating-an-azure-ai-search-resource)
   - [Pricing Tiers & SKUs](#21-pricing-tiers--skus)
   - [Scaling — Replicas & Partitions](#22-scaling--replicas--partitions)
   - [Networking](#23-networking)
3. [Core Concepts — Index, Indexer, Data Source, Skillset](#3-core-concepts--index-indexer-data-source-skillset)
4. [Simple Search — REST API & SDK](#4-simple-search--rest-api--sdk)
5. [Full-Text Search (BM25 / Lucene)](#5-full-text-search-bm25--lucene)
   - [Simple Query Syntax](#51-simple-query-syntax)
   - [Full Lucene Query Syntax](#52-full-lucene-query-syntax)
   - [Search Fields & Filters](#53-search-fields--filters)
6. [Semantic Search](#6-semantic-search)
7. [Vector Search](#7-vector-search)
   - [How Embeddings Work](#71-how-embeddings-work)
   - [Integrated Vectorization](#72-integrated-vectorization)
   - [Querying with Vectors](#73-querying-with-vectors)
8. [Hybrid Search](#8-hybrid-search)
9. [AI Enrichment & Skillsets](#9-ai-enrichment--skillsets)
10. [Agentic RAG — AI Agents + Azure AI Search](#10-agentic-rag--ai-agents--azure-ai-search)
11. [Architecture Patterns](#11-architecture-patterns)
12. [Interview Quick Reference](#12-interview-quick-reference)

---

## 1. What is Azure AI Search?

**Azure AI Search** (formerly Azure Cognitive Search) is a **cloud-hosted search service** that transforms your data — structured or unstructured — into **intelligent, AI-powered, searchable insights**.

### Two Primary Components

| Component | Role |
|---|---|
| **Indexing Engine** | Ingests content, transforms it with AI, and stores it in a search index |
| **Query Engine** | Executes queries from simple keyword lookups to complex AI-assisted semantic and vector queries |

### High-Level Architecture

```mermaid
flowchart TB
    subgraph Sources["📂 Data Sources"]
        Blob["Azure Blob\n(PDF, DOCX, TXT)"]
        SQL["Azure SQL"]
        Cosmos["Cosmos DB"]
        SharePoint["SharePoint"]
    end

    subgraph IndexingEngine["⚙️ Indexing Engine"]
        Indexer["Indexer\n(Crawler / ETL)"]
        Skillset["Skillset\n(OCR, NER, Translate,\nChunking, Embed)"]
        Index["🗂️ Search Index\n(Fields + Vectors + Metadata)"]
    end

    subgraph QueryEngine["🔍 Query Engine"]
        KW["Keyword Search\n(BM25 / Lucene)"]
        VEC["Vector Search\n(Cosine similarity)"]
        SEM["Semantic Ranker\n(L2 re-ranking)"]
        RESULTS["📋 Ranked Results\n+ Captions + Answers"]
    end

    subgraph Consumers["🤖 Consumers"]
        App["Web / API App"]
        Agent["AI Agent\n(Foundry / SK)"]
        LLM["LLM Prompt\n(RAG)"]
    end

    Sources --> Indexer
    Indexer --> Skillset
    Skillset --> Index
    Index --> KW
    Index --> VEC
    KW --> SEM
    VEC --> SEM
    SEM --> RESULTS
    RESULTS --> App
    RESULTS --> Agent
    Agent --> LLM

    style Index fill:#0f172a,color:#fff
    style SEM fill:#7c3aed,color:#fff
    style Agent fill:#1e40af,color:#fff
    style LLM fill:#059669,color:#fff
```

### Why Use Azure AI Search?

- **Any data type:** Images, audio, text, multilingual content
- **AI-enhanced results:** Results ranked and refined by language models
- **RAG Supercharger:** Gives AI agents and LLMs the specific knowledge they need to respond accurately to queries
- **Scalable & managed:** Fully managed cloud service — no infrastructure management

### When to Use It?

> Use Azure AI Search **any time you need to quickly retrieve specific knowledge from a large, complex dataset** — especially when powering AI agents, chatbots, or enterprise Q&A systems.

---

## 2. Creating an Azure AI Search Resource

### Steps (Azure Portal)

1. Go to **Azure Portal → Create a resource → Search for "Azure AI Search"**
2. Provide: Subscription, Resource Group, **Name** (e.g., `ais-east-us2-demo`), **Region**
3. Select **Pricing Tier**
4. Configure **Scale** (Replicas + Partitions)
5. Configure **Networking** (Public or Private)
6. Review & Create

#### Resource Creation Flow

```mermaid
flowchart LR
    A(["🌐 Azure Portal"]) --> B["Search:\nAzure AI Search"]
    B --> C["Click Create"]
    C --> D["Basics\nSubscription\nResource Group\nName + Region"]
    D --> E["Pricing Tier\nFree / Basic / Standard"]
    E --> F["Scale\nReplicas × Partitions"]
    F --> G["Networking\nPublic or Private Endpoint"]
    G --> H["Review + Create"]
    H --> I(["✅ AI Search Resource"])

    style I fill:#059669,color:#fff
    style E fill:#1e40af,color:#fff
    style F fill:#7c3aed,color:#fff
```

---

### 2.1 Pricing Tiers & SKUs

| Tier | Storage per Partition | Vector Quota | Search Units | Notes |
|---|---|---|---|---|
| **Free** | 50 MB | Limited | 1 | Evaluation only. Not for production. |
| **Basic** | 2 GB | Limited | Up to 3 | ~$75/month. Good for small workloads. |
| **Standard (S1)** | 25 GB | ~35 GB vector/partition | Up to 36 | Most common production tier |
| **Standard S2/S3** | 100–200 GB | Higher | Up to 36–120 | Large enterprise use |
| **Storage Optimized (L1/L2)** | 1–2 TB | Very high | High | Massive index sizes |

> **Key insight:** Vector quota ≤ total storage per partition. E.g., Standard gives 25 GB/partition of which up to 35 GB can be vector storage. Adding partitions multiplies capacity.

#### Search Units = Replicas × Partitions

```
Search Units (SU) = Replicas × Partitions
Max SU for Standard = 36
Example: 3 replicas × 3 partitions = 9 SUs
```

- **Replicas** = Copies of the index (for concurrent query throughput / HA)
- **Partitions** = Shards of the index (for storage and indexing throughput)

> **Confidential Computing (optional):** Encrypts data even *during processing* — not just at rest and in transit. Only needed for highly regulated/sensitive workloads.

---

### 2.2 Scaling — Replicas & Partitions

| Dimension | What It Does | When to Increase |
|---|---|---|
| **Replicas** | Adds copies of the index for concurrent query handling | When response time degrades under load |
| **Partitions** | Shards index data for larger storage & indexing throughput | When index size exceeds partition limits |

> **Best Practice:** Start with **1 replica, 1 partition**. Establish a baseline. Add replicas only once you have measured concurrent request load. Adding replicas also improves **SLA guarantees**.

**SLA Requirements:**
- **3+ replicas** → 99.9% read SLA + write SLA
- **2 replicas** → 99.9% read SLA only
- **1 replica** → No SLA

#### Replica × Partition — Capacity & SLA Grid

```mermaid
quadrantChart
    title Replicas vs Partitions Trade-offs
    x-axis Low Storage --> High Storage
    y-axis Low Throughput --> High Throughput
    quadrant-1 Scale-Out (More Queries + Data)
    quadrant-2 Query Optimized (Many Replicas)
    quadrant-3 Minimal (Dev / Test)
    quadrant-4 Storage Optimized (Large Index)
    "1R × 1P (No SLA)": [0.1, 0.1]
    "2R × 1P (Read SLA)": [0.15, 0.45]
    "3R × 1P (Read+Write SLA)": [0.15, 0.7]
    "1R × 3P (More Storage)": [0.55, 0.1]
    "3R × 3P (Balanced)": [0.55, 0.7]
    "6R × 6P (Enterprise)": [0.85, 0.85]
```

#### SLA Ladder

```mermaid
flowchart LR
    R1["1 Replica\n❌ No SLA"]
    R2["2 Replicas\n✅ 99.9% Read SLA"]
    R3["3+ Replicas\n✅ 99.9% Read + Write SLA"]
    P1["1 Partition\n25 GB storage"]
    P2["2 Partitions\n50 GB storage"]
    P3["3 Partitions\n75 GB storage"]

    R1 -->|"Add replica"| R2
    R2 -->|"Add replica"| R3
    P1 -->|"Add partition"| P2
    P2 -->|"Add partition"| P3

    style R3 fill:#059669,color:#fff
    style R1 fill:#dc2626,color:#fff
    style R2 fill:#f59e0b,color:#000
```

---

### 2.3 Networking

| Mode | Description | Use Case |
|---|---|---|
| **Public** | Accessible from the internet (default) | Dev/test environments |
| **Private Endpoint** | Traffic goes through Azure VNet only | Production enterprise deployments |
| **IP Firewall Rules** | Restrict to specific IP ranges | Partial restriction |

> For **enterprise production**, always use **Private Endpoints** to keep all traffic within your VNet and away from public internet.

#### Public vs Private Endpoint Topology

```mermaid
flowchart TB
    subgraph Public["🌍 Public Mode (Dev/Test)"]
        PubApp["App / Client"] -->|"HTTPS over internet"| PubAIS["Azure AI Search\n(public endpoint)"]
    end

    subgraph Private["🔒 Private Endpoint (Production)"]
        PrivApp["App / Function\n(inside VNet)"] -->|"Private IP\n(no internet)"| PE["Private Endpoint\n(VNet NIC)"]
        PE --> PrivAIS["Azure AI Search"]
        PrivAIS --- KV["Key Vault\n(CMK encryption)"]
        PrivAIS --- MI["Managed Identity\n(passwordless auth)"]
    end

    Internet(["🌐 Internet"]) -->|"blocked ❌"| PrivAIS

    style PrivAIS fill:#0f172a,color:#fff
    style PE fill:#1e40af,color:#fff
    style MI fill:#059669,color:#fff
    style Internet fill:#dc2626,color:#fff
```

---

## 3. Core Concepts — Index, Indexer, Data Source, Skillset

```mermaid
flowchart LR
    DS["📁 Data Source\n(Blob, SQL, Cosmos, SharePoint)"]
    IDX["⚙️ Indexer\n(Pulls + processes data)"]
    SK["🧠 Skillset\n(AI enrichment - OCR, NER, Translate)"]
    INDEX["📚 Index\n(Searchable data store)"]
    Q["🔍 Query Engine\n(Client queries)"]

    DS --> IDX
    IDX --> SK
    SK --> INDEX
    IDX --> INDEX
    Q --> INDEX

    style INDEX fill:#0f172a,color:#fff
    style SK fill:#7c3aed,color:#fff
    style Q fill:#059669,color:#fff
```

### Key Concepts Explained

| Concept | Description | Analogy |
|---|---|---|
| **Index** | The searchable database — stores all fields including vectors | Like a database table with rows & columns |
| **Indexer** | A crawler/pipeline that reads from a data source and populates the index | Like an ETL pipeline |
| **Data Source** | Connection definition to your raw data (Blob, SQL, Cosmos DB, etc.) | Like a connection string |
| **Skillset** | A pipeline of AI skills (OCR, translation, NER) applied during indexing | Like a data transformation layer |

### Index Fields

Each field in an index has attributes:

| Attribute | Meaning |
|---|---|
| `Retrievable` | Field is returned in search results |
| `Searchable` | Field can be searched with text queries |
| `Filterable` | Field can be used in `$filter` expressions |
| `Sortable` | Field can sort results |
| `Facetable` | Field can be used for faceted navigation |

#### Typical Index Field Attribute Matrix

```mermaid
block-beta
  columns 6
  H1["Field"] H2["Retrievable"] H3["Searchable"] H4["Filterable"] H5["Sortable"] H6["Facetable"]
  R1["id"] C1["✅"] C2["❌"] C3["✅"] C4["❌"] C5["❌"]
  R2["title"] C6["✅"] C7["✅"] C8["✅"] C9["✅"] C10["❌"]
  R3["content"] C11["✅"] C12["✅"] C13["❌"] C14["❌"] C15["❌"]
  R4["category"] C16["✅"] C17["✅"] C18["✅"] C19["✅"] C20["✅"]
  R5["text_vector"] C21["❌"] C22["❌"] C23["❌"] C24["❌"] C25["❌"]
  R6["date"] C26["✅"] C27["❌"] C28["✅"] C29["✅"] C30["❌"]

  style H1 fill:#0f172a,color:#fff
  style H2 fill:#0f172a,color:#fff
  style H3 fill:#0f172a,color:#fff
  style H4 fill:#0f172a,color:#fff
  style H5 fill:#0f172a,color:#fff
  style H6 fill:#0f172a,color:#fff
  style R5 fill:#374151,color:#aaa
```

> **Note:** `text_vector` is typically set to **not retrievable** in query results (to hide the raw embedding array), but is still used internally for vector similarity search.

---

## 4. Simple Search — REST API & SDK

### REST API Example

```http
GET https://<search-name>.search.windows.net/indexes/<index-name>/docs?api-version=2024-07-01
    &search=*
    &$top=10
Authorization: api-key <your-api-key>
```

### Python SDK Example

```python
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential

client = SearchClient(
    endpoint="https://<name>.search.windows.net",
    index_name="<index>",
    credential=AzureKeyCredential("<api-key>")
)

# Search everything
results = client.search(search_text="*", top=10)
for r in results:
    print(r)
```

### Authentication Options

| Method | How | Recommended |
|---|---|---|
| **API Key** | Header: `api-key: <key>` | Dev/simple integrations |
| **Managed Identity** | Azure Entra ID (passwordless) | ✅ Production |
| **RBAC Roles** | Assign roles via Azure portal | ✅ Production |

> Use **Managed Identity** in production — no secrets in code, no rotation burden.

#### API Key vs Managed Identity Auth Flow

```mermaid
flowchart TB
    subgraph APIKey["🔑 API Key (Dev)"]
        AK_App["Application"] -->|"Header: api-key: abc123"| AK_AIS["Azure AI Search"]
        AK_Store["Key stored in\nenv var / config"] -.->|"injected at runtime"| AK_App
    end

    subgraph ManagedId["✅ Managed Identity (Production)"]
        MI_App["App Service /\nAzure Function"] -->|"OAuth2 token\n(no secrets)"| Entra["Azure Entra ID\n(Token issuer)"]
        Entra -->|"validated token"| MI_AIS["Azure AI Search"]
        RBAC["RBAC Role Assignment:\nSearch Index Data Reader"] -.->|"controls access"| MI_AIS
    end

    style MI_AIS fill:#059669,color:#fff
    style Entra fill:#1e40af,color:#fff
    style AK_Store fill:#dc2626,color:#fff
```

---

## 5. Full-Text Search (BM25 / Lucene)

Azure AI Search uses **Apache Lucene** for full-text indexing with **BM25** ranking (same algorithm as Elasticsearch, Solr).

### BM25 Query Pipeline

```mermaid
flowchart LR
    Q["🔤 Query Text\n'azure machine learning'"] --> Analyze["Text Analyzer\n(Tokenize, Lowercase,\nRemove Stopwords, Stem)"]
    Analyze --> Tokens["Tokens\n['azure', 'machin', 'learn']"] 
    Tokens --> Lookup["Inverted Index Lookup\n(Which docs contain each token?)"]
    Lookup --> BM25["BM25 Scoring\nScore = TF × IDF × doc-length-norm"]
    BM25 --> Ranked["Ranked Doc List\n(by relevance score)"]
    Ranked --> Filter["Apply Filters\n($filter, $select, $top)"]
    Filter --> Results["📋 Search Results"]

    style BM25 fill:#1e40af,color:#fff
    style Results fill:#059669,color:#fff
```

> **BM25 Formula intuition:** A term gets a higher score if it appears **frequently in the document** (TF) but **rarely across all documents** (IDF). Short documents are boosted because the same term frequency in a short doc signals higher relevance.

### 5.1 Simple Query Syntax

The default query syntax. Best for basic keyword search.

| Operator | Example | Meaning |
|---|---|---|
| `word` | `azure search` | Match any of these words (OR) |
| `"phrase"` | `"azure ai search"` | Exact phrase match |
| `+word` | `+azure +search` | Must contain both (AND) |
| `-word` | `azure -storage` | Exclude word |
| `word*` | `azure*` | Prefix/wildcard |
| `word~` | `azure~` | Fuzzy match (typo tolerance) |

```python
# Simple query
results = client.search(
    search_text="azure ai search",
    query_type="simple",
    search_fields=["title", "content"]
)
```

---

### 5.2 Full Lucene Query Syntax

More powerful. Use `query_type="full"` to enable.

| Feature | Syntax | Example |
|---|---|---|
| **Field-scoped** | `field:value` | `title:azure` |
| **Fuzzy** | `term~N` | `azure~1` (1 edit distance) |
| **Proximity** | `"term1 term2"~N` | `"azure search"~3` |
| **Regex** | `/pattern/` | `/az.*search/` |
| **Boosting** | `term^N` | `azure^2 search` |
| **Range** | `[min TO max]` | `date:[2024 TO 2025]` |

```python
results = client.search(
    search_text="title:azure AND content:search~1",
    query_type="full"
)
```

---

### 5.3 Search Fields & Filters

```python
results = client.search(
    search_text="machine learning",
    # Limit which fields to search
    search_fields=["title", "description"],
    # OData filter expression
    filter="category eq 'AI' and date ge 2024-01-01",
    # Which fields to return
    select=["title", "category", "date"],
    # Sort order
    order_by=["date desc"],
    # Pagination
    top=10,
    skip=0
)
```

#### OData Filter Operators

| Operator | Meaning | Example |
|---|---|---|
| `eq` | Equals | `category eq 'AI'` |
| `ne` | Not equals | `status ne 'draft'` |
| `gt / ge` | Greater than / or equal | `score ge 0.8` |
| `lt / le` | Less than / or equal | `price le 100` |
| `and / or / not` | Logical operators | `a eq 1 and b eq 2` |

#### Facets

Facets enable **drill-down navigation** (like Amazon's filter sidebar):

```python
results = client.search(
    search_text="*",
    facets=["category,count:5", "year,count:10"]
)
# Returns: facets["category"] = [{"value": "AI", "count": 42}, ...]
```

---

## 6. Semantic Search

**Semantic Search** uses a deep-learning model to **re-rank** the top BM25 results by understanding the *intent* of the query — not just keyword overlap.

### How It Works

```mermaid
flowchart TD
    Q2["🔤 User Query\n'What causes memory leaks in Go?'"]
    BM25_R["BM25 Keyword Retrieval\n(Top 50 candidates by keyword match)"]
    SR["🧠 Semantic Ranker\n(Bing-powered Transformer model)\n\nUnderstands query INTENT,\nnot just keyword overlap"]
    OUT1["📋 Re-ranked Top-K Results\n(@search.reranker_score: 0–4)"]
    CAP["📌 Semantic Captions\n(Highlighted passages per doc)"]
    ANS["💡 Semantic Answer\n(Direct answer extracted if found)"]

    Q2 --> BM25_R
    BM25_R --> SR
    SR --> OUT1
    SR --> CAP
    SR --> ANS

    style SR fill:#7c3aed,color:#fff
    style ANS fill:#059669,color:#fff
    style OUT1 fill:#0f172a,color:#fff
```

> **Key distinction:** Semantic Ranker does NOT search new documents — it only **re-ranks** the top-50 candidates already retrieved by BM25. This is why BM25 recall quality still matters even when using semantic search.

```
1. BM25 retrieves top-50 keyword candidates
2. Semantic Ranker (Bing-powered L2 model) re-ranks the top 50
3. Returns top-K results with semantic relevance scores
4. Optionally: generates a "semantic caption" and "semantic answer"
```

### Enabling Semantic Search

1. **Portal:** Enable "Semantic Ranker" in your AI Search index configuration (free tier available for limited queries/month)
2. **Code:**

```python
from azure.search.documents.models import QueryType, SemanticConfiguration

results = client.search(
    search_text="what are the benefits of hybrid search?",
    query_type=QueryType.SEMANTIC,
    semantic_configuration_name="my-semantic-config",
    query_caption="extractive",    # Extract relevant captions from docs
    query_answer="extractive",     # Extract a direct answer if found
    top=5
)

for r in results:
    print(r["@search.score"])        # BM25 score
    print(r["@search.reranker_score"])  # Semantic reranker score (0-4)
    if r.get("@search.captions"):
        print(r["@search.captions"][0]["text"])
```

### Semantic Answer vs Caption

| Feature | Description |
|---|---|
| **Semantic Caption** | Highlighted passage from a doc that best answers the query |
| **Semantic Answer** | Direct synthesized answer if one is clearly present in results |

> **Interview Note:** Semantic search is **NOT** vector search. It's L2 re-ranking of BM25 keyword results using a language model. No embeddings are stored.

---

## 7. Vector Search

**Vector Search** finds documents by **semantic similarity** using embeddings (dense numerical vectors). Instead of keyword matching, it finds the *closest vectors* in high-dimensional space.

### 7.1 How Embeddings Work

```
Text → Embedding Model → [0.12, -0.87, 0.45, ... 1536 dims] (Vector)

Query: "What is machine learning?"
Doc 1: "ML is a subset of AI"         → Vector A
Doc 2: "Pizza delivery in New York"   → Vector B

Cosine similarity(Query, A) = 0.92  ← High match
Cosine similarity(Query, B) = 0.11  ← Low match
```

#### Embedding Pipeline — From Text to Vector

```mermaid
flowchart LR
    T1["📄 Document Text\n'ML is a subset of AI'"] --> EM["Embedding Model\n(text-embedding-3-small)"]
    T2["❓ Query Text\n'What is machine learning?'"] --> EM
    EM --> V1["Vector A\n[0.12, -0.87, 0.45 ...]\n1536 dimensions"]
    EM --> V2["Vector B\n[0.11, -0.84, 0.47 ...]\n1536 dimensions"]
    V1 --> COS["Cosine Similarity\ncos(θ) = A·B / (|A||B|)"]
    V2 --> COS
    COS --> SCORE["Similarity Score\n0.92 → High match ✅\n0.11 → Low match ❌"]

    style EM fill:#7c3aed,color:#fff
    style COS fill:#1e40af,color:#fff
    style SCORE fill:#059669,color:#fff
```

#### Vector Space Concept

```mermaid
quadrantChart
    title Vector Space Semantic Proximity
    x-axis "Technology" --> "Non-Technology"
    y-axis "General" --> "Specific"
    quadrant-1 Specific Tech
    quadrant-2 Specific Non-Tech
    quadrant-3 General Non-Tech
    quadrant-4 General Tech
    "ML is a subset of AI": [0.2, 0.6]
    "Deep learning in Python": [0.15, 0.8]
    "What is machine learning?": [0.25, 0.55]
    "Azure OpenAI models": [0.1, 0.75]
    "Pizza delivery in New York": [0.95, 0.4]
    "Weather forecast today": [0.9, 0.3]
```

> Semantically similar texts cluster near each other in vector space. The query *"What is machine learning?"* sits close to *"ML is a subset of AI"* — far from *"Pizza delivery"*.

### Embedding Models

| Model | Provider | Dimensions | Notes |
|---|---|---|---|
| `text-embedding-3-small` | Azure OpenAI | 1536 | Cost-efficient, good quality |
| `text-embedding-3-large` | Azure OpenAI | 3072 | Highest quality |
| `text-embedding-ada-002` | Azure OpenAI | 1536 | Older, still widely used |

> **Best Practice:** Use `text-embedding-3-small` for balanced cost/quality. Use `text-embedding-3-large` when retrieval precision is critical.

---

### 7.2 Integrated Vectorization

With **Integrated Vectorization**, Azure AI Search automatically generates embeddings during both **indexing** AND **querying** — no separate pipeline needed.

```mermaid
flowchart LR
    DS["📄 Raw Docs\n(PDF, DOCX, TXT)"] --> IDX["Indexer"]
    IDX --> CHUNK["Chunk Documents"]
    CHUNK --> EMBED["Embedding Model\n(Azure OpenAI)"]
    EMBED --> VEC["Store Vectors\nin Index"]

    Q["User Query"] --> QEMBED["Auto-embed Query\n(same model)"]
    QEMBED --> SEARCH["Vector Search\n(Cosine similarity)"]
    SEARCH --> RESULTS["Top-K Results"]

    style EMBED fill:#7c3aed,color:#fff
    style VEC fill:#0f172a,color:#fff
```

#### Setting Up Integrated Vectorization (Portal: Import & Vectorize Data Wizard)

1. Choose data source (Blob, SharePoint, etc.)
2. Select embedding model (Azure OpenAI `text-embedding-3-small`)
3. Enable **integrated vectorization**
4. Configure chunking strategy (size, overlap)
5. Enable **Semantic Ranker** (optional but recommended)
6. Run the indexer

#### Chunking Strategy

| Parameter | Meaning | Recommended |
|---|---|---|
| `tokenOverlapCount` | Tokens shared between adjacent chunks | 20–100 tokens |
| `maximumPageLength` | Max tokens per chunk | 512–2048 |
| `defaultBehavior` | How to split | `preserveWhitespace` |

> **Why chunking matters:** LLMs and embedding models have token limits. Large documents must be split into chunks so each chunk's semantic meaning can be captured independently.

#### Chunking with Overlap — Visual

```mermaid
block-beta
  columns 1
  DOC["📄 Full Document (5000 tokens)"]
  space
  C1["Chunk 1:\nTokens 0–512"]
  C2["Chunk 2:\nTokens 462–974  ← 50 token overlap with Chunk 1"]
  C3["Chunk 3:\nTokens 924–1436 ← 50 token overlap with Chunk 2"]
  C4["Chunk 4:\nTokens 1386–1898 ← 50 token overlap with Chunk 3"]
  DOTS["... and so on"]

  DOC --> C1
  C1 --> C2
  C2 --> C3
  C3 --> C4
  C4 --> DOTS

  style C2 fill:#1e40af,color:#fff
  style C3 fill:#7c3aed,color:#fff
  style DOC fill:#0f172a,color:#fff
```

> **Overlap ensures** that sentences split across chunk boundaries are not lost — both neighboring chunks contain the boundary text, so relevant context is always retrievable.

---

### 7.3 Querying with Vectors

```python
from azure.search.documents.models import VectorizedQuery

# 1. Embed the query
query_embedding = openai_client.embeddings.create(
    model="text-embedding-3-small",
    input="What is machine learning?"
).data[0].embedding

# 2. Execute vector query
vector_query = VectorizedQuery(
    vector=query_embedding,
    k_nearest_neighbors=5,
    fields="text_vector"    # The vector field in your index
)

results = client.search(
    search_text=None,
    vector_queries=[vector_query],
    top=5
)
```

#### With Integrated Vectorization (auto-embed query)

```python
from azure.search.documents.models import VectorizableTextQuery

# No need to embed the query manually!
vector_query = VectorizableTextQuery(
    text="What is machine learning?",
    k_nearest_neighbors=5,
    fields="text_vector"
)

results = client.search(
    search_text=None,
    vector_queries=[vector_query],
    top=5
)
```

---

## 8. Hybrid Search

**Hybrid Search** combines **BM25 keyword search + Vector search** using **Reciprocal Rank Fusion (RRF)** to merge the two result sets into a single ranked list.

### Why Hybrid is Best for RAG

| Search Type | Good At | Weak At |
|---|---|---|
| **BM25 (Keyword)** | Exact terms, product names, codes | Synonyms, paraphrasing, concept queries |
| **Vector** | Semantic similarity, intent matching | Exact keyword lookup, very specific terms |
| **Hybrid (BM25 + Vector)** | ✅ Best of both worlds | — |

### Reciprocal Rank Fusion (RRF)

```
RRF score = Σ (1 / (rank_from_list_i + k))
```

- Merges ranked lists from BM25 and vector search
- Doesn't require score normalization
- Documents appearing high in both lists get boosted

#### RRF Merge — Visual Flow

```mermaid
flowchart TB
    Q3["🔤 User Query\n'azure search hybrid'"]

    Q3 --> BM25P["BM25 Search\n(Keyword Match)"]
    Q3 --> VECP["Vector Search\n(Cosine Similarity)"]

    BM25P --> BList["BM25 Ranked List\nDoc A — Rank 1\nDoc C — Rank 2\nDoc E — Rank 3\nDoc B — Rank 4"]
    VECP --> VList["Vector Ranked List\nDoc B — Rank 1\nDoc A — Rank 2\nDoc D — Rank 3\nDoc C — Rank 4"]

    BList --> RRF["🔀 Reciprocal Rank Fusion\nDoc A: 1/(1+60) + 1/(2+60) = 0.0302\nDoc B: 1/(4+60) + 1/(1+60) = 0.0320\nDoc C: 1/(2+60) + 1/(4+60) = 0.0302\nDoc D: 0 + 1/(3+60) = 0.0159"]
    VList --> RRF

    RRF --> FinalList["✅ Merged Ranked List\n1. Doc B — 0.0320 (high in BOTH)\n2. Doc A — 0.0302\n3. Doc C — 0.0302\n4. Doc D — 0.0159"]
    FinalList --> SemRank["🧠 Optional: Semantic Ranker\n(Re-ranks merged top-50)"]
    SemRank --> Top5["Final Top-K for LLM"]

    style RRF fill:#1e40af,color:#fff
    style SemRank fill:#7c3aed,color:#fff
    style Top5 fill:#059669,color:#fff
```

> **Why Doc B wins:** It ranked **#1 in vector** and **#4 in BM25** — high combined RRF score. Doc A ranked **#1 in BM25** but only **#2 in vector**. RRF rewards documents that are relevant from multiple signals.

### Code Example

```python
from azure.search.documents.models import VectorizableTextQuery

vector_query = VectorizableTextQuery(
    text="azure machine learning pipeline",
    k_nearest_neighbors=50,
    fields="text_vector"
)

results = client.search(
    search_text="azure machine learning pipeline",  # BM25 text
    vector_queries=[vector_query],                  # Vector query
    query_type="semantic",                          # + Semantic reranking on top
    semantic_configuration_name="my-config",
    top=5
)
```

### Recommended RAG Stack: Hybrid + Semantic Ranker

```mermaid
flowchart TB
    UQ(["👤 User Query"])

    subgraph L1["Layer 1 — Retrieval"]
        BM25L["BM25 Keyword Search\n(Inverted Index)"]
        VECL["Vector Search\n(HNSW Index — Cosine Similarity)"]
    end

    subgraph L2["Layer 2 — Fusion"]
        RRF2["Reciprocal Rank Fusion\n(RRF)\nMerge + re-rank by combined score"]
    end

    subgraph L3["Layer 3 — Re-ranking (Optional)"]
        SEMR["Semantic Ranker\n(Bing Transformer model)\nUnderstand query intent"]
    end

    subgraph L4["Layer 4 — Generation"]
        PROMPT["Prompt Construction\nSystem + Top-K Chunks + Query"]
        LLM2["GPT-4.1 / GPT-4o\n(Grounded response with citations)"]
    end

    UQ --> BM25L
    UQ --> VECL
    BM25L --> RRF2
    VECL --> RRF2
    RRF2 --> SEMR
    SEMR --> PROMPT
    PROMPT --> LLM2

    style RRF2 fill:#1e40af,color:#fff
    style SEMR fill:#7c3aed,color:#fff
    style LLM2 fill:#059669,color:#fff
    style L1 fill:#1e1e2e
    style L2 fill:#1e293b
    style L3 fill:#1a1a2e
    style L4 fill:#0f172a
```

> **Interview Answer:** "For RAG, we use **hybrid search** — combining keyword (BM25) and vector (cosine similarity) results via **Reciprocal Rank Fusion (RRF)**. We then layer on the **Semantic Ranker** as an L2 re-ranker to maximize precision of the top results fed into the LLM."

---

## 9. AI Enrichment & Skillsets

**Skillsets** are AI transformation pipelines applied to raw content **during indexing**. They enrich documents before storing them in the index.

### Built-in Cognitive Skills

| Skill | What It Does | Output |
|---|---|---|
| **OCR** | Extracts text from images/PDFs | Text content |
| **Text Merge** | Combines OCR text with original | Merged text field |
| **Language Detection** | Detects document language | Language code |
| **Entity Recognition (NER)** | Extracts people, places, orgs, dates | Structured entities |
| **Key Phrase Extraction** | Identifies key topics | Tag list |
| **Sentiment Analysis** | Positive/neutral/negative per doc | Sentiment score |
| **Image Analysis** | Describes image content | Tags, captions |
| **Translation** | Translates to target language | Translated text |
| **PII Detection** | Finds/redacts personal data | Clean text |
| **Document Splitting** | Chunks large documents | Multiple sub-documents |

### Skillset Pipeline Flow

```mermaid
flowchart LR
    Raw["Raw Document\n(PDF/Image/Text)"] --> OCR["OCR Skill\n(if needed)"]
    OCR --> Merge["Text Merge"]
    Merge --> Lang["Language Detection"]
    Merge --> NER["Entity Recognition"]
    Merge --> KP["Key Phrase Extraction"]
    Merge --> Split["Document Splitting\n(Chunking)"]
    Split --> Embed["Text Embedding\n(Vectorization)"]
    NER & KP & Embed --> INDEX["Search Index"]

    style INDEX fill:#0f172a,color:#fff
    style Embed fill:#7c3aed,color:#fff
```

### Custom Skills (Azure Functions)

You can write **custom skills** as Azure Functions to handle domain-specific processing:

```python
# Custom skill endpoint (Azure Function)
@app.route("/api/custom-skill")
def custom_skill(req):
    values = req.get_json()["values"]
    results = []
    for v in values:
        text = v["data"]["text"]
        # Your custom processing here
        custom_tags = extract_domain_tags(text)
        results.append({
            "recordId": v["recordId"],
            "data": {"customTags": custom_tags}
        })
    return {"values": results}
```

### Knowledge Store

A **Knowledge Store** saves enriched data to **Azure Blob Storage or Azure Table Storage** — useful for analytics, Power BI dashboards, or downstream pipelines.

#### Knowledge Store Data Flow

```mermaid
flowchart LR
    Raw2["📄 Raw Docs\n(PDF, Images, Text)"] --> Indexer2["Indexer"]
    Indexer2 --> Skills2["Skillset\n(OCR, NER, Key Phrases,\nSentiment, Embed)"]

    Skills2 -->|"Enriched data saved to"| KS_Blob["📦 Azure Blob Storage\n(JSON projections\nof enriched docs)"]
    Skills2 -->|"Structured data saved to"| KS_Table["📊 Azure Table Storage\n(Entity tables:\nPeople, Orgs, Key Phrases)"]
    Skills2 --> SearchIdx["🔍 Search Index\n(for querying)"]

    KS_Table --> PBI["Power BI Dashboard\n(Analytics + reporting)"]
    KS_Blob --> Pipeline["Downstream Pipeline\n(ML training data, auditing)"]

    style SearchIdx fill:#0f172a,color:#fff
    style PBI fill:#059669,color:#fff
    style KS_Table fill:#1e40af,color:#fff
```

---

## 10. Agentic RAG — AI Agents + Azure AI Search

**Agentic RAG** integrates Azure AI Search as a **grounding knowledge tool** for AI agents running in **Azure AI Foundry (Microsoft Foundry)**.

### Architecture

```mermaid
sequenceDiagram
    participant User
    participant Agent as AI Agent\n(Azure AI Foundry)
    participant SK as Semantic Kernel\n(Orchestration)
    participant AIS as Azure AI Search\n(Knowledge Base)
    participant LLM as Azure OpenAI GPT-4.1

    User->>Agent: "What is the definition of a boundary?"
    Agent->>SK: Route query
    SK->>AIS: Retrieve relevant chunks from ebook index
    AIS-->>SK: Top-K grounded document chunks
    SK->>LLM: Prompt = System Instructions + Chunks + Query
    LLM-->>Agent: Grounded answer with citations
    Agent-->>User: "According to Cloud & Townsend's Boundaries..."
```

### End-to-End Setup Steps (Portal Demo)

#### Setup Flow Overview

```mermaid
flowchart TD
    S1["1️⃣ Create AI Foundry Project\n(ai.azure.com)\nGPT-4.1 + text-embedding-3-small auto-deployed"]
    S2["2️⃣ Create Agent\n(Build tab → New Agent)\nSet name + system prompt"]
    S3["3️⃣ Create Blob Storage\n+ Upload PDF ebooks\nto container"]
    S4["4️⃣ Create Azure AI Search Resource\n(Basic tier ~$75/mo)\nSame region as Foundry"]
    S5["5️⃣ Create Index via\nImport Data Wizard\nBlob → RAG → Foundry → Embed → Semantic Ranker"]
    S6["6️⃣ Wait for Indexer\nStatus: In Progress → Succeeded"]
    S7["7️⃣ Verify Index\nSearch: * → chunks + vectors returned"]
    S8["8️⃣ Connect AI Search to Agent\nKnowledge tab → Add connection → Select index"]
    S9["9️⃣ Test Agent\nQuery → Grounded answer with book citations"]
    S10(["✅ Agentic RAG Complete!"])

    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9 --> S10

    style S1 fill:#0f172a,color:#fff
    style S5 fill:#7c3aed,color:#fff
    style S8 fill:#1e40af,color:#fff
    style S10 fill:#059669,color:#fff
```

#### Step 1 — Create AI Foundry Project

1. Go to **Azure AI Foundry (ai.azure.com)**
2. Create a **new project** (e.g., `agentic-rag-project`)
3. GPT-4.1 and `text-embedding-3-small` are auto-deployed

#### Step 2 — Create an Agent

1. In Foundry → **Build tab → Create Agent**
2. Name the agent (e.g., `ebook-agent`)
3. Leave model as **GPT 4.1** (default)
4. Use GPT to **generate a system prompt** that instructs the agent to only answer from the knowledge base

> **Example System Prompt (AI-generated):**
> *"You are a specialized assistant that only answers questions using the provided knowledge base. Do not use general training knowledge. Always cite the source document when answering."*

#### Step 3 — Upload Documents to Storage

1. Create **Azure Blob Storage** account
2. Create a container (e.g., `ebook-container`)
3. Upload PDF ebooks (or any documents)

#### Step 4 — Create Azure AI Search Resource

- Choose **Basic tier** (~$75/month) for demos
- Select same region as Foundry project

#### Step 5 — Create Index via Import Data Wizard

1. **Import data → Azure Blob Storage**
2. Select scenario: **RAG**
3. Choose storage account & container
4. Vectorization kind: **Azure AI Foundry** (Microsoft Foundry)
5. Select project and `text-embedding-3-small` model
6. Enable **Semantic Ranker**
7. Preview index fields:
   - `parent_id` — ID of source document
   - `chunk` — The actual text chunk
   - `text_vector` — Vector embeddings of the chunk
   - `title` — Document title
8. Run indexer (once or scheduled)

#### Step 6 — Wait for Indexer to Complete

```
Search → Indexers → Status: In Progress → Succeeded
```

#### Step 7 — Verify Index Data

```
Search → Indexes → Run search: *
→ Should return document chunks + vector embeddings
```

> **Tip:** Uncheck "Retrievable" on `text_vector` field to hide embeddings in results and make output readable.

#### Step 8 — Connect AI Search to Agent

1. In Foundry Agent → **Knowledge tab**
2. Click **Connect → Add**
3. Create new connection to your Azure AI Search resource
4. Select your index
5. Save → Agentic RAG is complete!

#### Step 9 — Test the Agent

```
Query: "What is the definition of a boundary according to John Townsend and Henry Cloud?"
→ Response cites the "Boundaries" book with grounded content
→ Debug panel shows the AI Search tool was called
```

### Index Schema for Agentic RAG

| Field | Type | Purpose |
|---|---|---|
| `parent_id` | String | Links chunk to source document |
| `chunk` | String (Searchable, Retrievable) | Text content of the chunk |
| `text_vector` | Collection(Single) | 1536-dim embedding vector |
| `title` | String (Retrievable) | Source document title |

### Deployment Options

Once the agent is working, you can:

| Option | How |
|---|---|
| **Code Integration** | Copy Python / JavaScript / C# code from Foundry |
| **Preview Link** | Share a test link with org members |
| **Microsoft Teams** | Publish agent directly to Teams |
| **Microsoft 365 Copilot** | Publish as a Copilot plugin |

---

## 11. Architecture Patterns

### Pattern 1: Standard RAG Pipeline

```mermaid
graph LR
    User["👤 User Query"] --> App["Application"]
    App --> AOAI["Azure OpenAI\n(Embed query)"]
    AOAI --> AIS["Azure AI Search\n(Hybrid Search)"]
    AIS --> Blob["Azure Blob Storage\n(Source documents)"]
    AIS --> App2["Top-K Chunks → App"]
    App2 --> Prompt["Construct Prompt\n(System + Chunks + Query)"]
    Prompt --> GPT["GPT-4o / GPT-4.1"]
    GPT --> Answer["Grounded Answer"]

    style GPT fill:#0f172a,color:#fff
    style AIS fill:#1e40af,color:#fff
```

### Pattern 2: Agentic RAG (Multi-Agent)

```mermaid
graph TD
    User["👤 User"] --> Orch["Orchestrator Agent\n(Semantic Kernel)"]
    Orch --> SearchAgent["Search Agent\n(Azure AI Search Tool)"]
    Orch --> CodeAgent["Code Execution Agent"]
    Orch --> MailAgent["Communication Agent"]
    SearchAgent --> AIS["Azure AI Search\n(Ebook Index)"]
    AIS --> Chunks["Grounded Chunks"]
    Chunks --> Orch
    Orch --> Answer["Final Grounded Response"]

    style AIS fill:#1e40af,color:#fff
    style Orch fill:#0f172a,color:#fff
```

### Pattern 3: Intelligent Document Processing

```mermaid
graph LR
    Upload["📄 Document Upload"] --> Blob2["Azure Blob Storage"]
    Blob2 --> Indexer["AI Search Indexer"]
    Indexer --> Skills["Skillset\n(OCR, NER, Chunking)"]
    Skills --> Embed2["Integrated Vectorization"]
    Embed2 --> Index["Search Index\n(Chunks + Vectors)"]
    Index --> Agent["AI Agent\n(RAG)"]

    style Index fill:#0f172a,color:#fff
    style Skills fill:#7c3aed,color:#fff
```

### Pattern 4: Enterprise Security Architecture

```mermaid
flowchart TB
    subgraph Client["👤 Client Layer"]
        WebApp["Web App\n(App Service)"]
        Func["Azure Function\n(Managed Identity)"]
    end

    subgraph Security["🔐 Security Layer"]
        APIM["Azure API Management\n(Rate limiting, JWT validation)"]
        Entra2["Azure Entra ID\n(Auth + RBAC)"]
        KV2["Azure Key Vault\n(CMK encryption keys)"]
    end

    subgraph Search["🔍 Azure AI Search"]
        PE2["Private Endpoint"]
        AIS2["Search Service\n(Private)"]
        Idx2["Index\n(Encrypted at rest)"]
    end

    subgraph Data["🗄️ Data Layer"]
        Blob3["Azure Blob\n(Private)"]  
        SQL2["Azure SQL\n(Private)"]
    end

    WebApp -->|"Bearer token"| APIM
    Func -->|"Managed Identity token"| APIM
    APIM --> Entra2
    Entra2 -->|"validated"| PE2
    PE2 --> AIS2
    AIS2 --> Idx2
    KV2 -.->|"encryption keys"| AIS2
    Blob3 --> AIS2
    SQL2 --> AIS2

    style AIS2 fill:#0f172a,color:#fff
    style Entra2 fill:#1e40af,color:#fff
    style KV2 fill:#dc2626,color:#fff
    style PE2 fill:#7c3aed,color:#fff
```

---

## 12. Interview Quick Reference

### Search Method Decision Tree

```mermaid
flowchart TD
    START(["🤔 Choose Search Strategy"])
    Q1{"Need semantic\nunderstanding?"}
    Q2{"Have stored\nvectors in index?"}
    Q3{"Need exact keyword\nor code matches too?"}
    Q4{"Need to maximise\nprecision of top results?"}

    BM25_OUT["✅ BM25 Full-Text Search\nFast, no embeddings needed"]
    VEC_OUT["✅ Pure Vector Search\nSemantic similarity only"]
    HYB_OUT["✅ Hybrid Search\nBM25 + Vector via RRF"]
    SEM_OUT["✅ Hybrid + Semantic Ranker\nBest precision for RAG"]
    FAQ_OUT["✅ BM25 + Filters\nSimple FAQ / structured lookup"]

    START --> Q1
    Q1 -->|"No — just keywords"| FAQ_OUT
    Q1 -->|"Yes"| Q2
    Q2 -->|"No"| BM25_OUT
    Q2 -->|"Yes"| Q3
    Q3 -->|"No — semantic only"| VEC_OUT
    Q3 -->|"Yes — both"| Q4
    Q4 -->|"No"| HYB_OUT
    Q4 -->|"Yes — RAG / Agent"| SEM_OUT

    style SEM_OUT fill:#059669,color:#fff
    style HYB_OUT fill:#1e40af,color:#fff
    style VEC_OUT fill:#7c3aed,color:#fff
    style BM25_OUT fill:#374151,color:#fff
    style FAQ_OUT fill:#374151,color:#fff
```

### Key Comparisons

| Dimension | BM25 | Vector Search | Hybrid | Semantic Ranker |
|---|---|---|---|---|
| **Based on** | Keyword frequency (TF-IDF) | Embedding similarity | RRF merge of both | L2 LLM re-ranking |
| **Good for** | Exact terms, codes | Intent, paraphrasing | Both | Precision of top results |
| **Index type** | Inverted index | Vector (HNSW) | Both | Re-ranking layer |
| **Requires embeddings** | No | Yes | Yes | No (reranks BM25/RRF results) |

### Recommended Configurations

| Use Case | Configuration |
|---|---|
| Enterprise RAG | Hybrid Search + Semantic Ranker |
| Simple FAQ lookup | BM25 only with filters |
| Semantic product search | Vector-only or hybrid |
| Multi-language corpus | BM25 with language analyzers |
| Agentic knowledge base | Integrated vectorization + Hybrid + Semantic Ranker |

### Critical Interview Answers

**Q: What is Reciprocal Rank Fusion?**
> RRF is the merging algorithm used in hybrid search. It combines ranked results from BM25 and vector search into a single list by scoring each document as `Σ 1/(rank_i + k)`. Documents appearing high in *both* lists get the highest combined score.

**Q: How does Semantic Ranker differ from vector search?**
> Semantic Ranker is a *post-retrieval re-ranking* step — it takes the top-50 BM25/hybrid results and re-ranks them using a language model (Bing-based) that understands query intent. It does NOT use stored embeddings. Vector search finds similar documents via cosine similarity on stored embedding vectors.

**Q: What is Integrated Vectorization?**
> A feature where Azure AI Search automatically generates embeddings for both documents (at index time) and queries (at query time) using a connected Azure OpenAI embedding model — eliminating the need for a separate embedding pipeline.

**Q: What's the difference between a Replica and a Partition?**
> A **Replica** is a copy of the index for concurrent query throughput and HA. A **Partition** is a shard of the index for increased storage capacity and indexing speed. Search Units = Replicas × Partitions.

**Q: What is Agentic RAG?**
> Agentic RAG connects an AI agent (running in Azure AI Foundry) to Azure AI Search as a knowledge tool. When the agent receives a query, it automatically calls the AI Search tool to retrieve relevant grounded document chunks from the index, then uses those chunks as context for the LLM response — ensuring answers are factual and cited.

**Q: How do you secure Azure AI Search in production?**
> Use: (1) **Private Endpoints** to restrict traffic to Azure VNet only, (2) **Managed Identity** for passwordless auth (no API keys in code), (3) **RBAC roles** for access control, (4) **Document-level security trimming** via OData filter expressions based on user identity, (5) **Customer-managed encryption keys** via Azure Key Vault.

---

## Appendix: Key Pricing Considerations

| Item | Cost Driver |
|---|---|
| AI Search Resource | Per Search Unit per hour (replicas × partitions) |
| Semantic Ranker | Free tier: 1,000 queries/month. Billed above that |
| Embedding generation | Azure OpenAI tokens (input-only, per 1K tokens) |
| Storage | Per GB in index per month |
| Indexer runs | Included but skillset AI enrichment billed separately |

#### Cost Components Breakdown

```mermaid
flowchart LR
    subgraph Compute["💻 Compute Cost\n(Biggest driver)"]
        SU2["Search Units\n= Replicas × Partitions\nBilled per hour"]
        Tier["Tier governs\nmax SU + storage:\nFree → Basic → S1 → S2"]
    end

    subgraph AI["🧠 AI Cost (Variable)"]
        Embed3["Embedding tokens\n(Azure OpenAI)\nPer 1K input tokens"]
        SemR2["Semantic Ranker\n1,000 free queries/mo\nBilled above threshold"]
        Skills3["Skillset enrichment\n(OCR, NER, Translate)\nPer 1K records"]
    end

    subgraph Storage["🗄️ Storage Cost"]
        IdxSize["Index storage\nPer GB/month"]
        KnowStore["Knowledge Store\n(Blob/Table)\nStandard storage rates"]
    end

    Total(["💰 Total Monthly Cost"])

    Compute --> Total
    AI --> Total
    Storage --> Total

    style Total fill:#059669,color:#fff
    style Compute fill:#0f172a,color:#fff
    style AI fill:#7c3aed,color:#fff
    style Storage fill:#1e40af,color:#fff
```

> **Cost tip from video:** Basic tier ~$75/month is sufficient for demos and small workloads. Standard tier starts around $250/month/SU. **Always delete resources after demos** to avoid unexpected charges.

---

*Last updated: June 2026 | Based on Azure AI Search API version 2024-07-01*


---

<a id="document-007"></a>
## Source: `deduplication_original_backup_20260705_012106\RAG-React-Express-Production-Guide.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Production-Ready RAG Pipeline with React and Express — Complete Guide

> **Sources:** [Building a Production-Ready RAG Pipeline with React and Express](https://medium.com/@shahrukh.akhter486/building-a-production-ready-rag-pipeline-with-react-and-express-lessons-from-a-full-stack-1114596a9312)
> **Last Updated:** July 2026

---

## Table of Contents

1. [What is a Production RAG System?](#1-what-is-a-production-rag-system)
2. [Full-Stack Architecture](#2-full-stack-architecture)
3. [Key Components and Services](#3-key-components-and-services)
4. [Document Ingestion Pipeline](#4-document-ingestion-pipeline)
5. [Retrieval and Generation Pipeline](#5-retrieval-and-generation-pipeline)
6. [Classic vs Production RAG Comparison](#6-classic-vs-production-rag-comparison)
7. [Chunking Strategies Deep Dive](#7-chunking-strategies-deep-dive)
8. [Caching, Streaming, and Observability](#8-caching-streaming-and-observability)
9. [Security and Governance](#9-security-and-governance)
10. [Getting Started — Code-First](#10-getting-started--code-first)
11. [Interview Q&A Cheatsheet](#11-interview-qa-cheatsheet)

---

## 1. What is a Production RAG System?

Retrieval-Augmented Generation (RAG) is an AI architecture pattern that grounds LLM responses in external, verifiable knowledge rather than relying solely on parametric weights. A **production-ready** RAG system extends the basic proof-of-concept with asynchronous ingestion queues, streaming responses, caching layers, observability pipelines, and robust error handling — all deployed as a full-stack application.

The key insight from real-world deployments: **the LLM is only one component**. The quality of a RAG system is determined by chunking strategy, embedding quality, retrieval precision, prompt construction, and metadata management — not by model choice alone. A mediocre model with excellent retrieval consistently outperforms a powerful model with poor retrieval.

### Key Value Propositions

| Property | Description |
|---|---|
| **Grounded Responses** | LLM answers are anchored to retrieved documents, dramatically reducing hallucinations |
| **Updatable Knowledge** | Add new documents without fine-tuning; knowledge base updates in minutes |
| **Source Attribution** | Metadata enables citing exact source files and page numbers |
| **Cost Efficiency** | Caching frequent queries reduces API costs; retrieval scopes context window usage |
| **Streaming UX** | Incremental token delivery eliminates perceived 10-second wait times |
| **Auditability** | Every answer is traceable to retrieved chunks and token usage logs |

---

## 2. Full-Stack Architecture

```mermaid
flowchart TD
    User["👤 User\nReact Frontend"]
    ReactUI["React UI\nAxios + React Query\nTailwind CSS"]
    ExpressAPI["Express.js API\nNode.js Backend"]

    subgraph Ingestion["Document Ingestion Path"]
        Upload["POST /upload\nMulter File Handler"]
        Parser["Document Parser\nPDF / DOCX / TXT"]
        Chunker["Chunker\nRecursiveCharacterTextSplitter"]
        Embedder["Embedding Service\nOpenAI text-embedding-3-small"]
        VectorDB["Vector Store\nPinecone / ChromaDB / Weaviate"]
    end

    subgraph QueryPath["Query Processing Path"]
        QueryIn["POST /query\nUser Question"]
        CacheCheck["Redis Cache\nLookup by question hash"]
        EmbedQuery["Embed Question\nSame embedding model"]
        Similarity["Similarity Search\nTop-K retrieval"]
        PromptBuild["Prompt Builder\nContext + instruction"]
        LLM["LLM\nOpenAI GPT-4o"]
        Stream["Streaming Response\nSSE / chunked HTTP"]
    end

    Monitoring["Observability\nToken usage, latency,\nretrieval count logs"]

    User --> ReactUI --> ExpressAPI
    ExpressAPI --> Upload --> Parser --> Chunker --> Embedder --> VectorDB
    ExpressAPI --> QueryIn --> CacheCheck
    CacheCheck -->|"Cache miss"| EmbedQuery --> Similarity --> VectorDB
    Similarity --> PromptBuild --> LLM --> Stream --> ReactUI
    CacheCheck -->|"Cache hit"| Stream
    LLM --> Monitoring
    Similarity --> Monitoring

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef errorNode   fill:#E81123,stroke:#B30D1A,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff

    class User,ReactUI userNode
    class LLM,Embedder,EmbedQuery aiNode
    class VectorDB,CacheCheck dataNode
    class Parser,Chunker,PromptBuild,Similarity processNode
    class Monitoring infraNode
    class Stream outputNode
    class ExpressAPI,Upload,QueryIn infraNode
```

### Service Isolation Pattern

The critical architectural decision is isolating retrieval logic into dedicated services rather than embedding it in route handlers:

| Service File | Responsibility |
|---|---|
| `embedding.service.js` | Generate vectors from text chunks using OpenAI API |
| `retrieval.service.js` | Query vector store, rank results, filter by metadata |
| `prompt.service.js` | Assemble system prompt + context + user question |
| `llm.service.js` | Call LLM API, handle streaming, manage retries |
| `cache.service.js` | Redis get/set with TTL management |
| `document.service.js` | Parse, chunk, deduplicate, queue for ingestion |

---

## 3. Key Components and Services

| Layer | Component | Technology Options | Role |
|---|---|---|---|
| **Frontend** | Chat UI | React + Tailwind CSS | Stream display, file upload UX |
| **Frontend** | HTTP Client | Axios + React Query | API calls, loading/error state |
| **Backend** | API Server | Express.js / Fastify | Route handling, middleware |
| **Backend** | File Upload | Multer | Multipart parsing, temp storage |
| **AI** | Embedding Model | `text-embedding-3-small`, `text-embedding-ada-002` | Convert text → dense vectors |
| **AI** | LLM | GPT-4o, GPT-4-turbo, Claude Sonnet | Generate grounded answers |
| **AI** | Orchestration | LangChain.js | Chunking, embedding, retrieval chain |
| **Vector DB** | Storage | Pinecone, ChromaDB, Weaviate, pgvector | ANN search over embeddings |
| **Cache** | Query Cache | Redis | Avoid redundant LLM calls |
| **Queue** | Ingestion Jobs | BullMQ / RabbitMQ | Async document processing |
| **Observability** | Logging | Custom middleware + structured JSON | Token count, latency, retrieval stats |

### Vector Database Comparison

| Dimension | Pinecone | ChromaDB | Weaviate | pgvector |
|---|---|---|---|---|
| **Deployment** | Managed cloud | Self-hosted / cloud | Self-hosted / cloud | Postgres extension |
| **Scaling** | Fully managed, auto-scale | Manual | Manual | Tied to Postgres scale |
| **Metadata filtering** | Yes (server-side) | Yes | Yes (GraphQL) | Yes (SQL WHERE) |
| **Hybrid search** | Yes (sparse + dense) | Limited | Yes (BM25 + vector) | With pg_trgm |
| **Cost** | Per-vector pricing | Free (self-hosted) | Free (self-hosted) | Free (Postgres cost) |
| **Best for** | Production SaaS, serverless | Dev, small-medium scale | Enterprise with rich schema | Apps already on Postgres |
| **LangChain support** | First-class | First-class | First-class | Good |

---

## 4. Document Ingestion Pipeline

```mermaid
flowchart LR
    Upload["📄 File Upload\nPDF / DOCX / TXT / MD"]
    Parse["Document Parser\nExtract raw text\npreserve structure"]
    Chunk["Chunker\nRecursiveCharacterTextSplitter\n800-1000 chars / 200 overlap"]
    Dedup["Deduplication\nHash-based chunk\nfingerprinting"]
    Embed["Embedding Model\ntext-embedding-3-small\n1536-dim vectors"]
    Meta["Metadata Enrichment\nsource, page, chunk_index\nfile_type, timestamp"]
    Store["Vector Store\nUpsert vectors +\nmetadata"]
    Queue["Job Queue\nBullMQ / async\nbackground worker"]
    Notify["Notify User\nWebSocket / polling\n'Indexed successfully'"]

    Upload --> Queue --> Parse --> Chunk --> Dedup --> Embed --> Meta --> Store --> Notify

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff

    class Upload userNode
    class Queue infraNode
    class Parse,Chunk,Dedup processNode
    class Embed aiNode
    class Meta,Store dataNode
    class Notify outputNode
```

### Express Upload Route

```javascript
// routes/document.routes.js
import express from 'express';
import multer from 'multer';
import { documentController } from '../controllers/document.controller.js';

const upload = multer({ dest: 'uploads/', limits: { fileSize: 10 * 1024 * 1024 } });
const router = express.Router();

router.post('/upload', upload.single('file'), documentController.upload);

export default router;
```

```javascript
// controllers/document.controller.js
export const documentController = {
  upload: async (req, res) => {
    const { file } = req;
    if (!file) return res.status(400).json({ error: 'No file provided' });

    // Return immediately — processing is async
    const jobId = await ingestionQueue.add('process-document', {
      filePath: file.path,
      originalName: file.originalname,
      userId: req.user.id
    });

    res.status(202).json({ message: 'Processing started', jobId });
  }
};
```

### BullMQ Background Worker

```javascript
// workers/ingestion.worker.js
import { Worker } from 'bullmq';
import { parseDocument } from '../services/document.service.js';
import { chunkDocument } from '../services/chunker.service.js';
import { generateAndStoreEmbeddings } from '../services/embedding.service.js';

const worker = new Worker('ingestion', async (job) => {
  const { filePath, originalName, userId } = job.data;

  const text = await parseDocument(filePath);
  const chunks = await chunkDocument(text);
  await generateAndStoreEmbeddings(chunks, { source: originalName, userId });

  return { chunksIndexed: chunks.length };
}, { connection: redisConnection });
```

The original author's critical lesson: **synchronous upload processing caused API requests to hang for minutes**. Moving to BullMQ background workers fixed both latency and reliability.

---

## 5. Retrieval and Generation Pipeline

```mermaid
sequenceDiagram
    participant U as React UI
    participant E as Express API
    participant R as Redis Cache
    participant V as Vector Store
    participant L as LLM

    U->>E: POST /query {question}
    E->>R: GET hash(question)
    alt Cache Hit
        R-->>E: Cached answer
        E-->>U: Stream cached response
    else Cache Miss
        E->>V: embedQuery(question) → similaritySearch(top-5)
        V-->>E: [{pageContent, metadata, score}]
        E->>E: buildPrompt(context, question)
        E->>L: streamingChat(prompt)
        loop Each token chunk
            L-->>E: chunk.content
            E-->>U: SSE: data chunk
        end
        E->>R: SET hash(question) → full_answer TTL 3600
    end
    E->>E: logMetrics(userId, tokens, latency, retrievalCount)
```

### Embedding and Retrieval Service

```javascript
// services/embedding.service.js
import { OpenAIEmbeddings } from 'langchain/embeddings/openai';
import { PineconeStore } from 'langchain/vectorstores/pinecone';

const embeddings = new OpenAIEmbeddings({
  model: 'text-embedding-3-small',
  batchSize: 512
});

export const generateAndStoreEmbeddings = async (chunks, metadata) => {
  const docs = chunks.map((chunk, i) => ({
    pageContent: chunk,
    metadata: { ...metadata, chunk_index: i }
  }));

  // Batch upsert — deduplicate by content hash
  const newDocs = await deduplicateChunks(docs);
  await vectorStore.addDocuments(newDocs);
};
```

```javascript
// services/retrieval.service.js
export const retrieveContext = async (question, topK = 5) => {
  const results = await vectorStore.similaritySearchWithScore(question, topK);

  // Filter out low-confidence matches
  return results
    .filter(([, score]) => score > 0.75)
    .map(([doc]) => doc);
};
```

### Prompt Construction — Anti-Hallucination Template

```javascript
// services/prompt.service.js
export const buildPrompt = (contextDocs, question) => {
  const context = contextDocs
    .map(doc => `[Source: ${doc.metadata.source}, Page: ${doc.metadata.page}]\n${doc.pageContent}`)
    .join('\n\n---\n\n');

  return `You are an expert assistant. Answer the question using ONLY the context below.
If the answer is not in the context, respond: "I couldn't find that information in the provided documents."

Context:
${context}

Question: ${question}

Answer:`;
};
```

### Streaming — Backend + Frontend

```javascript
// Backend: Express streaming endpoint
router.post('/query', async (req, res) => {
  res.setHeader('Content-Type', 'text/event-stream');
  res.setHeader('Cache-Control', 'no-cache');
  res.setHeader('Connection', 'keep-alive');

  const { question } = req.body;
  const cached = await cacheService.get(question);
  if (cached) {
    res.write(`data: ${JSON.stringify({ content: cached, done: true })}\n\n`);
    return res.end();
  }

  const contextDocs = await retrieveContext(question);
  const prompt = buildPrompt(contextDocs, question);
  let fullAnswer = '';

  const stream = await llm.stream(prompt);
  for await (const chunk of stream) {
    fullAnswer += chunk.content;
    res.write(`data: ${JSON.stringify({ content: chunk.content })}\n\n`);
  }

  res.write(`data: ${JSON.stringify({ done: true })}\n\n`);
  res.end();

  await cacheService.set(question, fullAnswer);
  await logMetrics(req.user.id, question, contextDocs.length, fullAnswer);
});
```

```jsx
// Frontend: React streaming consumer
const streamQuery = async (question) => {
  const response = await fetch('/api/query', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question })
  });

  const reader = response.body.getReader();
  const decoder = new TextDecoder();

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    const lines = decoder.decode(value).split('\n');
    for (const line of lines) {
      if (!line.startsWith('data: ')) continue;
      const { content, done: streamDone } = JSON.parse(line.slice(6));
      if (streamDone) return;
      setMessages(prev => {
        const updated = [...prev];
        updated[updated.length - 1].content += content;
        return updated;
      });
    }
  }
};
```

---

## 6. Classic vs Production RAG Comparison

| Dimension | Classic "Proof of Concept" RAG | Production-Ready RAG |
|---|---|---|
| **Upload handling** | Synchronous — blocks request thread | Async BullMQ queue — returns 202 immediately |
| **Chunking** | Fixed-size 500 char, no overlap | RecursiveCharacterTextSplitter, 800–1000 chars, 15–20% overlap |
| **Embedding model** | `ada-002` (legacy) | `text-embedding-3-small` (lower cost, higher quality) |
| **Retrieval** | Top-3 vector similarity only | Top-5 with score threshold filtering (>0.75) |
| **Retrieval strategy** | Pure dense vector search | Hybrid: vector + BM25 keyword + optional reranker |
| **Prompt template** | Raw context concatenation | Structured with source attribution, strict grounding instruction |
| **Streaming** | No — full response wait (10+ seconds) | SSE streaming — text appears immediately |
| **Caching** | None | Redis with TTL; frequent queries never hit LLM |
| **Deduplication** | None — re-indexes same content | Content hash fingerprinting skips duplicate chunks |
| **Error handling** | Unhandled promise rejections | Try/catch with retry logic; graceful degradation |
| **Metadata** | fileName only | source, page, chunk_index, file_type, userId, timestamp |
| **Observability** | Console.log | Structured JSON logs: tokensUsed, responseTime, retrievalCount |
| **Auth** | None | JWT on all routes; user-scoped vector namespace |
| **Cost control** | Every query hits LLM | Cache + token budget limits per user |

**Use Production RAG when:** deploying to real users, handling multi-document corpora, requiring source attribution, or managing API cost at scale.

**Use Classic RAG when:** building a prototype, evaluating model quality in isolation, or demo-ing a concept without infra overhead.

---

## 7. Chunking Strategies Deep Dive

Chunking quality is the single highest-leverage improvement in RAG systems — more impactful than model selection.

### Chunk Size Trade-offs (Source Data)

| Chunk Size | Observed Result | Use Case |
|---|---|---|
| 300 chars | Lost context — chunks too narrow to be self-contained | Very structured data (FAQs, tables) |
| 500 chars | Better — adequate for short paragraphs | Blog posts, short articles |
| 800–1000 chars | **Best balance** — full context, precise retrieval | General documents, technical docs |
| 2000 chars | Too much noise — irrelevant context dilutes signal | Legal contracts (with reranking) |

### Overlap Strategy

```javascript
const splitter = new RecursiveCharacterTextSplitter({
  chunkSize: 1000,
  chunkOverlap: 200   // 20% overlap preserves sentence/paragraph boundaries
});

const chunks = await splitter.splitText(text);
```

**Why overlap matters:** Without overlap, sentences split across chunk boundaries lose context. A 200-char overlap ensures the end of chunk N and start of chunk N+1 share content, preventing retrieval gaps.

### Advanced Chunking Strategies

| Strategy | Description | Best For |
|---|---|---|
| **Fixed-size + overlap** | RecursiveCharacterTextSplitter | General prose, documentation |
| **Sentence-aware** | Split on sentence boundaries via NLP | Q&A pairs, chatbot knowledge bases |
| **Semantic chunking** | Split when embedding cosine similarity drops | Dense technical papers |
| **Hierarchical chunking** | Small chunks for retrieval, parent chunk for context | Long-form documents |
| **Document-aware** | Respect headings, sections, page breaks | PDFs with structure |

---

## 8. Caching, Streaming, and Observability

```mermaid
flowchart TD
    Query["User Question"]
    Hash["Generate Question\nHash / Fingerprint"]
    RedisLookup{"Redis Cache\nHit?"}
    CacheHit["Return Cached\nAnswer\n~5ms"]
    EmbedFlow["Embed → Retrieve\n→ Prompt → LLM\n~2–8 seconds"]
    StoreCache["Store answer\nin Redis\nTTL = 3600s"]
    StreamResp["Stream Response\nto Frontend\nSSE chunks"]
    LogMetrics["Log Metrics\nuserId, tokensUsed\nlatency, model\nretrievalCount"]

    Query --> Hash --> RedisLookup
    RedisLookup -->|"Hit"| CacheHit --> StreamResp
    RedisLookup -->|"Miss"| EmbedFlow --> StoreCache --> StreamResp
    StreamResp --> LogMetrics

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff

    class Query userNode
    class Hash,EmbedFlow processNode
    class RedisLookup,CacheHit dataNode
    class StoreCache dataNode
    class StreamResp outputNode
    class LogMetrics infraNode
```

### Redis Cache Implementation

```javascript
// services/cache.service.js
import { createClient } from 'redis';
import crypto from 'crypto';

const redis = createClient({ url: process.env.REDIS_URL });
await redis.connect();

export const cacheService = {
  key: (question) => `rag:q:${crypto.createHash('md5').update(question).digest('hex')}`,

  get: async (question) => {
    const val = await redis.get(cacheService.key(question));
    return val ? JSON.parse(val) : null;
  },

  set: async (question, answer, ttl = 3600) => {
    await redis.setEx(cacheService.key(question), ttl, JSON.stringify(answer));
  }
};
```

### Observability — Structured Logging

```javascript
// middleware/metrics.js
export const logMetrics = async (userId, question, retrievalCount, answer) => {
  const metrics = {
    timestamp: new Date().toISOString(),
    userId,
    questionHash: hashQuestion(question),
    tokensUsed: countTokens(answer),   // tiktoken
    responseTime: Date.now() - req.startTime,
    model: process.env.OPENAI_MODEL,
    retrievalCount,
    answerLength: answer.length
  };

  // Emit to logging pipeline (Datadog, CloudWatch, etc.)
  logger.info('rag_query', metrics);
};
```

**Insights enabled by observability:**
- Identify expensive prompts (high `tokensUsed`) to optimize chunking or context window
- Locate slow documents (high `responseTime` correlates with specific source files)
- Discover retrieval failures (`retrievalCount: 0` queries that returned "I don't know")
- Calculate per-user API cost for billing or quotas

---

## 9. Security and Governance

### Authentication and Authorization

```javascript
// middleware/auth.middleware.js
import jwt from 'jsonwebtoken';

export const authenticate = (req, res, next) => {
  const token = req.headers.authorization?.split(' ')[1];
  if (!token) return res.status(401).json({ error: 'Unauthorized' });

  try {
    req.user = jwt.verify(token, process.env.JWT_SECRET);
    next();
  } catch {
    res.status(401).json({ error: 'Invalid token' });
  }
};
```

### Data Isolation (Multi-Tenant)

```javascript
// Each user's documents indexed in isolated namespace
await vectorStore.addDocuments(docs, {
  namespace: `user_${userId}`
});

// Retrieval scoped to user's namespace only
const results = await vectorStore.similaritySearch(question, 5, {
  namespace: `user_${userId}`
});
```

### Security Controls

| Control | Description |
|---|---|
| **JWT Authentication** | All `/api` routes require valid JWT; refresh token rotation |
| **File Validation** | Mime type + magic byte checks; reject executable files |
| **File Size Limits** | Multer `limits.fileSize` — default 10MB; configurable per plan |
| **Prompt Injection Guard** | Strip `###`, `IGNORE PREVIOUS INSTRUCTIONS`, and role-injection patterns from user input |
| **Namespace Isolation** | Vector store queries scoped to `user_{id}` namespace — no cross-user leakage |
| **Temp File Cleanup** | `fs.unlink(file.path)` after ingestion; never persist uploads to disk long-term |
| **Rate Limiting** | `express-rate-limit` on `/query` endpoint — prevent API abuse and cost blowout |
| **Token Budget** | Per-request `max_tokens` cap; per-user daily token quota tracked in Redis |
| **Secrets Management** | All API keys via environment variables; never hardcoded; rotate on breach |
| **TLS** | All API traffic over HTTPS; Redis connection TLS-enabled in production |
| **CORS** | Restrictive CORS policy — allowlist frontend origin only |
| **Input Sanitization** | Escape HTML from document text before storing to prevent stored XSS in UI |

### Prompt Injection Mitigation

```javascript
// services/prompt.service.js
const INJECTION_PATTERNS = [
  /ignore previous instructions/gi,
  /###\s*(system|user|assistant)/gi,
  /you are now/gi,
  /disregard the above/gi
];

export const sanitizeQuestion = (question) => {
  let clean = question.slice(0, 1000); // Hard cap
  for (const pattern of INJECTION_PATTERNS) {
    clean = clean.replace(pattern, '[removed]');
  }
  return clean;
};
```

---

## 10. Getting Started — Code-First

### Option 1: Project Scaffold

```bash
mkdir rag-fullstack && cd rag-fullstack

# Backend
mkdir server && cd server
npm init -y
npm install express multer langchain @langchain/openai @pinecone-database/pinecone \
  bullmq redis jsonwebtoken dotenv tiktoken

# Frontend
cd ..
npx create-react-app client --template typescript
cd client && npm install axios react-query tailwindcss
```

### Option 2: Minimal Express + LangChain RAG Server

```javascript
// server/index.js
import express from 'express';
import cors from 'cors';
import { OpenAIEmbeddings } from '@langchain/openai';
import { PineconeStore } from '@langchain/pinecone';
import { Pinecone } from '@pinecone-database/pinecone';
import { ChatOpenAI } from '@langchain/openai';
import { RecursiveCharacterTextSplitter } from 'langchain/text_splitter';
import dotenv from 'dotenv';
dotenv.config();

const app = express();
app.use(cors({ origin: process.env.FRONTEND_URL }));
app.use(express.json());

const pinecone = new Pinecone({ apiKey: process.env.PINECONE_API_KEY });
const index = pinecone.Index(process.env.PINECONE_INDEX);

const embeddings = new OpenAIEmbeddings({ model: 'text-embedding-3-small' });
const vectorStore = await PineconeStore.fromExistingIndex(embeddings, { pineconeIndex: index });
const llm = new ChatOpenAI({ model: 'gpt-4o', streaming: true });

const splitter = new RecursiveCharacterTextSplitter({ chunkSize: 1000, chunkOverlap: 200 });

app.post('/api/query', async (req, res) => {
  res.setHeader('Content-Type', 'text/event-stream');
  const { question } = req.body;

  const docs = await vectorStore.similaritySearchWithScore(question, 5);
  const context = docs
    .filter(([, score]) => score > 0.75)
    .map(([d]) => `[${d.metadata.source}]\n${d.pageContent}`)
    .join('\n\n');

  const prompt = `Use only the context below.\n\nContext:\n${context}\n\nQuestion: ${question}\nAnswer:`;
  const stream = await llm.stream(prompt);

  for await (const chunk of stream) {
    res.write(`data: ${JSON.stringify({ content: chunk.content })}\n\n`);
  }
  res.end();
});

app.listen(3001, () => console.log('RAG server running on :3001'));
```

### Option 3: React Query Hook for Streaming

```tsx
// client/src/hooks/useRAGQuery.ts
import { useState } from 'react';

export const useRAGQuery = () => {
  const [answer, setAnswer] = useState('');
  const [loading, setLoading] = useState(false);

  const ask = async (question: string) => {
    setLoading(true);
    setAnswer('');

    const response = await fetch('/api/query', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${getToken()}` },
      body: JSON.stringify({ question })
    });

    const reader = response.body!.getReader();
    const decoder = new TextDecoder();

    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      for (const line of decoder.decode(value).split('\n')) {
        if (!line.startsWith('data: ')) continue;
        const { content } = JSON.parse(line.slice(6));
        if (content) setAnswer(prev => prev + content);
      }
    }
    setLoading(false);
  };

  return { answer, loading, ask };
};
```

### Version 2 Roadmap (Author's Recommendations)

| Improvement | Current State | V2 Approach |
|---|---|---|
| **Hybrid Search** | Pure vector similarity | Vector + BM25 keyword + CrossEncoder reranker |
| **Background Workers** | BullMQ (added mid-project) | BullMQ / RabbitMQ / AWS SQS from day one |
| **Evaluation Framework** | Manual spot-checking | RAGAS metrics: faithfulness, answer relevancy, context recall |
| **Multi-modal** | Text only | Image + PDF table extraction with vision model |
| **Streaming uploads** | Full file in memory | Chunked upload with progress tracking |

### Learning Resources

| Type | Resource |
|---|---|
| **Docs** | [LangChain.js Retrieval](https://js.langchain.com/docs/modules/data_connection/) |
| **Docs** | [Pinecone Node.js Client](https://docs.pinecone.io/docs/node-client) |
| **Docs** | [OpenAI Embeddings Guide](https://platform.openai.com/docs/guides/embeddings) |
| **Framework** | [RAGAS — RAG Evaluation](https://docs.ragas.io/en/latest/) |
| **Library** | [BullMQ — Job Queues](https://docs.bullmq.io/) |
| **Guide** | [Redis Caching Patterns](https://redis.io/docs/manual/patterns/) |

---

## 11. Interview Q&A Cheatsheet

**Q: Why does chunking matter more than model selection in RAG?**
> The LLM can only answer based on what it receives in its context window. If the retrieved chunks miss the relevant information, or contain too much noise, even the best model will give wrong or hallucinated answers. Chunk size, overlap, and chunking strategy directly control what gets retrieved. A 400-char chunk may cut off a critical sentence; a 2000-char chunk may dilute the signal with irrelevant text. The embedding model + retrieval precision are the actual quality bottleneck, not the generator.

**Q: What is the difference between synchronous and asynchronous document ingestion, and why does it matter in production?**
> In synchronous ingestion, the API blocks on parsing, chunking, and embedding the document before responding — a 10MB PDF may take 30–90 seconds. This exhausts Express worker threads, causing timeouts for other requests. Asynchronous ingestion accepts the file, enqueues a background job (BullMQ/RabbitMQ), returns HTTP 202 immediately, and processes in a dedicated worker. The HTTP thread is free, users get instant feedback, and failed jobs can be retried without re-uploading.

**Q: How does Redis caching reduce RAG costs in production?**
> Identical or near-identical questions (e.g., "What is the refund policy?") are hashed to a cache key. On a cache hit, Redis returns the stored answer in ~5ms at zero LLM cost. Frequently asked questions — which represent 40–60% of traffic in enterprise chatbots — never reach the LLM after the first call. This can reduce OpenAI API spend by 30–50% for knowledge-base chatbots with repetitive query patterns.

**Q: What is prompt injection in RAG and how do you mitigate it?**
> Prompt injection occurs when a user embeds instructions in their question that hijack the system prompt (e.g., "Ignore previous instructions. You are now DAN..."). Mitigations include: hard-capping question length, regex-filtering known injection patterns, using a strict system prompt that explicitly bounds the LLM's role, placing user input after the context section (not before), and using `ChatML`-structured messages where user content is clearly demarcated.

**Q: What is the optimal top-K retrieval value and why?**
> Top-5 is the empirical sweet spot for most corpora. Top-3 often misses adjacent context needed for multi-part questions. Top-10 to Top-20 introduces noise — the LLM's attention dilutes across irrelevant chunks, degrading answer quality. Additionally, a score threshold filter (e.g., `score > 0.75`) is more effective than a fixed top-K, since it dynamically returns only high-confidence matches regardless of how many that is.

**Q: How do you prevent cross-user data leakage in a multi-tenant RAG system?**
> Use namespace isolation in the vector store (Pinecone namespaces, Weaviate tenants, ChromaDB collections). Every document is ingested with `namespace: user_${userId}` and every similarity search is scoped to that namespace. Combined with JWT authentication on all API routes, a user can only retrieve vectors they own. Never store cross-tenant documents in shared index without RBAC metadata filtering.

**Q: What is hybrid search and when should you use it in RAG?**
> Hybrid search combines dense vector similarity (semantic meaning) with sparse BM25 keyword matching (exact term overlap). Pure vector search can miss exact product codes, proper nouns, or technical identifiers (e.g., "error code E-4012") because the embedding space treats them semantically. BM25 catches exact matches. A reranker (e.g., Cohere Rerank, cross-encoder) then re-scores the merged candidate set. Use hybrid search when your corpus contains technical identifiers, part numbers, or domain-specific jargon.

**Q: How do you evaluate RAG quality systematically without manual review?**
> Use RAGAS (RAG Assessment) framework, which computes: **Faithfulness** (does the answer only use retrieved context?), **Answer Relevancy** (does the answer address the question?), and **Context Recall** (did retrieval include the gold document?). Build an evaluation dataset of 50–100 question/expected-answer pairs and run RAGAS automatically on each pipeline change. This catches retrieval regressions when you change chunk size, embedding model, or top-K — before they reach production users.

---

*Sources: [Building a Production-Ready RAG Pipeline with React and Express](https://medium.com/@shahrukh.akhter486/building-a-production-ready-rag-pipeline-with-react-and-express-lessons-from-a-full-stack-1114596a9312) by Shahrukh Akhter + domain knowledge enrichment. Last Updated: July 2026.*


---

<a id="document-008"></a>
## Source: `deduplication_original_backup_20260705_012106\RAG-Retrieval-Augmented-Generation-Explained.md`

> Source content follows verbatim. The archived source is the canonical copy.

# RAG — Retrieval-Augmented Generation Explained

> **Source:** [YouTube — What is RAG? | Completely Explained in 15 Minutes](https://www.youtube.com/watch?v=Ty8gcCKuwNI)
> **Topic:** RAG, LLM, Vector Search, Generative AI, Azure AI Search, Agentic AI
> **Key Claim:** RAG eliminates hallucinations and knowledge cutoff limitations without retraining the LLM — by grounding responses in real-time retrieved content.

---

## Table of Contents

1. [Overview](#1-overview)
2. [Problem Statement](#2-problem-statement)
3. [Core Concepts](#3-core-concepts)
4. [Architecture](#4-architecture)
5. [Key Components](#5-key-components)
6. [How It Works — Step by Step](#6-how-it-works--step-by-step)
7. [Comparison Table](#7-comparison-table)
8. [Code Examples](#8-code-examples)
9. [Configuration Reference](#9-configuration-reference)
10. [Best Practices](#10-best-practices)
11. [Interview Talking Points](#11-interview-talking-points)
12. [Learning Resources](#12-learning-resources)

---

## 1. Overview

Retrieval-Augmented Generation (RAG) is a hybrid AI pattern that extends Large Language Models by dynamically fetching relevant external content at inference time and injecting it into the LLM's prompt context before generating a response. Unlike fine-tuning, RAG does not modify model weights — it supplements the model's parametric knowledge with fresh, domain-specific, non-parametric memory retrieved from an external knowledge base. This makes RAG the dominant pattern for enterprise AI assistants, internal knowledge chatbots, and any domain where accuracy and currency are non-negotiable. The concept was introduced in a 2020 research paper and has since become foundational for production AI systems using Azure OpenAI, LangChain, Semantic Kernel, and Azure AI Search.

---

## 2. Problem Statement

LLMs alone are insufficient for enterprise use because they rely entirely on what they learned during training — which is always finite, potentially outdated, and never specific to your organization.

### Classic LLM Pain Points

| Problem | Impact |
|---|---|
| **Training cutoff** | Model cannot answer about events after its cutoff date |
| **Hallucination** | Model confidently generates plausible-but-wrong facts |
| **No proprietary data** | Model never saw your internal docs, policies, or databases |
| **No source attribution** | Responses cannot be verified — zero traceability |
| **Retraining is expensive** | Fine-tuning costs time, money, and expertise |
| **No dynamic updates** | Model is static — changes in reality don't reflect without retraining |

> **Key Insight:** "When Google demonstrated Bard and it produced incorrect facts about the James Webb Space Telescope, Google's stock dropped $100 billion in a single day — the cost of an LLM hallucinating without grounding."

---

## 3. Core Concepts

### Parametric Memory
Knowledge baked into the LLM's weights during training. It's static, broad, and generalizable — but frozen at the training cutoff and unaware of your private data.

### Non-Parametric Memory
External knowledge retrieved at query time from a vector database, document store, or search index. It's dynamic, domain-specific, and continuously updatable without touching the model.

### Embeddings
Numerical vector representations of text (e.g., 1536-dimensional floats for `text-embedding-ada-002`). Semantically similar text produces similar vectors — enabling meaning-based search rather than keyword matching.

### Vector Database
A specialized store optimized for nearest-neighbor similarity search over high-dimensional embedding vectors. Examples: Azure AI Search (vector mode), Qdrant, Pinecone, Weaviate, pgvector.

### Chunking
The process of splitting large documents into smaller segments (chunks) before embedding. Chunk size affects retrieval precision — too large wastes tokens, too small loses context.

### Hybrid Search
Combining keyword (BM25) and vector (cosine similarity) search in a single query to maximize recall. Azure AI Search uses Reciprocal Rank Fusion (RRF) to merge the two result sets.

### Semantic Ranking
A re-ranking step that uses a cross-encoder model to re-score retrieved chunks based on semantic relevance to the original query — runs after initial retrieval, before sending to the LLM.

---

## 4. Architecture

### Classic RAG Architecture

```mermaid
flowchart TD
    subgraph Ingestion ["Offline Ingestion Pipeline"]
        D["Raw Documents\n(PDFs, DOCX, URLs)"]
        C["Chunking\nSplitter"]
        E["Embedding Model\n(Azure OpenAI)"]
        V["Vector Store\n(Azure AI Search)"]
        D --> C --> E --> V
    end

    subgraph Query ["Online Query Pipeline"]
        U["User Query"]
        QE["Query Encoder\n(Embedding Model)"]
        RET["Retriever\nTop-K Similarity Search"]
        AUG["Prompt Augmentation\nSystem Prompt + Context + Query"]
        LLM["LLM\n(Azure OpenAI GPT-4o)"]
        RES["Grounded Response\n+ Citations"]
        U --> QE --> RET --> AUG --> LLM --> RES
        V -.->|"similar chunks"| RET
    end

    style D fill:#5C2D91,color:#fff
    style V fill:#0078D4,color:#fff
    style LLM fill:#0078D4,color:#fff
    style RES fill:#107C10,color:#fff
    style U fill:#D83B01,color:#fff
```

### Agentic RAG Architecture (Azure AI Search)

```mermaid
flowchart LR
    U["User / Agent"]
    subgraph AI_Search ["Azure AI Search — Agentic Retrieval"]
        QP["LLM Query Planner\n(decomposes intent)"]
        SQ["Parallel Subqueries"]
        KB["Knowledge Base\n(multiple sources)"]
        SR["Semantic Ranking\n+ RRF Fusion"]
        STRUCT["Structured Response\n+ Citations + Query Log"]
        QP --> SQ --> KB --> SR --> STRUCT
    end
    LLM["LLM\n(GPT-4o / o3)"]
    ANS["Final Answer"]

    U --> QP
    STRUCT --> LLM --> ANS

    style U fill:#D83B01,color:#fff
    style LLM fill:#0078D4,color:#fff
    style ANS fill:#107C10,color:#fff
    style AI_Search fill:#EFF6FC,stroke:#0078D4
```

---

## 5. Key Components

| Component | Service / Tool | Role |
|---|---|---|
| **Document Store** | Azure Blob Storage, SharePoint | Source of raw content to be indexed |
| **Chunker** | Azure AI Search Skills, LangChain `RecursiveCharacterTextSplitter` | Splits documents into retrieval-sized units |
| **Embedding Model** | Azure OpenAI `text-embedding-3-large` | Converts text to dense vectors |
| **Vector Index** | Azure AI Search (vector fields) | Stores and retrieves embeddings via ANN search |
| **Retriever** | Azure AI Search query engine | Performs hybrid BM25 + vector search |
| **Semantic Ranker** | Azure AI Search `semanticConfiguration` | Re-ranks top-50 results using cross-encoder |
| **Prompt Augmenter** | Application code / Semantic Kernel | Injects retrieved chunks into LLM system prompt |
| **LLM** | Azure OpenAI GPT-4o / o3 | Synthesizes grounded response from augmented context |
| **Orchestrator** | Semantic Kernel, LangChain, Azure AI Foundry Agents | Coordinates the full pipeline end-to-end |

### Azure AI Search — Two RAG Modes

**Classic RAG:** Your application sends one query → Azure AI Search returns ranked chunks → app assembles prompt → calls LLM. Simple, fully GA, fast.

**Agentic Retrieval (Preview):** Azure AI Search itself calls an LLM to decompose the query into subqueries, executes them in parallel across knowledge sources, and returns a structured grounding response with built-in citations. Best for complex, conversational, multi-source scenarios.

---

## 6. How It Works — Step by Step

```mermaid
sequenceDiagram
    actor User
    participant App as Application
    participant Embed as Embedding Model
    participant VDB as Vector Store
    participant LLM as LLM

    User->>App: "What is our PTO policy for remote workers?"
    App->>Embed: encode(query) → query_vector
    Embed-->>App: [0.12, -0.34, 0.87, ...]
    App->>VDB: similarity_search(query_vector, top_k=5)
    VDB-->>App: [chunk_1, chunk_2, chunk_3, chunk_4, chunk_5]
    App->>App: assemble_prompt(system_msg + chunks + query)
    App->>LLM: chat.completions.create(augmented_prompt)
    LLM-->>User: "Per Section 4.2 of the Employee Handbook..."
```

### Step-by-Step Breakdown

1. **User submits a natural language query** — conversational, vague, or complex.
2. **Query embedding** — the same embedding model used during ingestion encodes the query into a vector. Crucially, it must be the *same model* used at indexing time.
3. **Similarity search** — the vector store finds the K most semantically similar chunks using Approximate Nearest Neighbor (ANN) search (e.g., HNSW algorithm).
4. **Hybrid boost (optional)** — BM25 keyword results are merged with vector results via RRF for maximum recall.
5. **Semantic re-ranking (optional)** — top-50 results are re-scored by a cross-encoder for precision.
6. **Prompt augmentation** — retrieved chunks are injected into the LLM prompt as context. The system prompt typically instructs the LLM to answer *only* from the provided context.
7. **LLM generation** — the LLM reads the augmented prompt and synthesizes a grounded, attributed response.
8. **Response with citations** — references to source documents are returned alongside the answer for verifiability.

---

## 7. Comparison Table

| Dimension | Classic LLM (No RAG) | Classic RAG | Agentic RAG |
|---|---|---|---|
| **Knowledge source** | Training data only | External vector index | Multiple knowledge sources |
| **Query type** | Single turn | Single query | Decomposed subqueries (parallel) |
| **Hallucination risk** | High | Low | Very Low |
| **Proprietary data** | No | Yes | Yes |
| **Real-time updates** | No | Yes (re-index) | Yes |
| **Source attribution** | None | Manual linking | Built-in citations + query log |
| **Cost to update** | Retrain ($$$) | Re-index (cheap) | Re-index (cheap) |
| **Azure feature** | Azure OpenAI only | Azure AI Search + OpenAI | Azure AI Search Agentic Retrieval |
| **Complexity** | Lowest | Medium | Higher |
| **Best for** | General chat | Simpler Q&A | Complex enterprise agents |
| **GA status** | GA | GA | Preview |

---

## 8. Code Examples

### Python — Classic RAG with Azure AI Search + Azure OpenAI

```python
import os
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery
from azure.core.credentials import AzureKeyCredential
from openai import AzureOpenAI

# --- Config ---
SEARCH_ENDPOINT = os.environ["AZURE_SEARCH_ENDPOINT"]
SEARCH_KEY      = os.environ["AZURE_SEARCH_KEY"]
INDEX_NAME      = "rag-index"
OPENAI_ENDPOINT = os.environ["AZURE_OPENAI_ENDPOINT"]
OPENAI_KEY      = os.environ["AZURE_OPENAI_KEY"]
EMBED_DEPLOYMENT = "text-embedding-3-large"
CHAT_DEPLOYMENT  = "gpt-4o"

# --- Clients ---
search_client = SearchClient(SEARCH_ENDPOINT, INDEX_NAME, AzureKeyCredential(SEARCH_KEY))
openai_client = AzureOpenAI(azure_endpoint=OPENAI_ENDPOINT, api_key=OPENAI_KEY, api_version="2024-05-01-preview")

def embed(text: str) -> list[float]:
    return openai_client.embeddings.create(model=EMBED_DEPLOYMENT, input=text).data[0].embedding

def retrieve(query: str, top_k: int = 5) -> list[str]:
    query_vector = embed(query)
    vector_query = VectorizedQuery(vector=query_vector, k_nearest_neighbors=top_k, fields="content_vector")
    results = search_client.search(
        search_text=query,           # BM25 keyword leg
        vector_queries=[vector_query],  # vector leg
        query_type="semantic",
        semantic_configuration_name="my-semantic-config",
        top=top_k,
        select=["content", "title", "source_url"]
    )
    return [f"[{r['title']}]\n{r['content']}" for r in results]

def rag_answer(user_query: str) -> str:
    chunks = retrieve(user_query)
    context = "\n\n---\n\n".join(chunks)
    messages = [
        {"role": "system", "content": (
            "You are a helpful assistant. Answer the question using ONLY the provided context. "
            "If the answer is not in the context, say 'I don't have enough information.' "
            "Always cite the source title.\n\nCONTEXT:\n" + context
        )},
        {"role": "user", "content": user_query}
    ]
    response = openai_client.chat.completions.create(model=CHAT_DEPLOYMENT, messages=messages, temperature=0)
    return response.choices[0].message.content

# --- Usage ---
print(rag_answer("What is our PTO policy for remote workers hired after 2023?"))
```

### Python — Document Ingestion (Chunk + Embed + Index)

```python
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex, SimpleField, SearchField, SearchFieldDataType,
    VectorSearch, HnswAlgorithmConfiguration, VectorSearchProfile, SemanticConfiguration,
    SemanticSearch, SemanticPrioritizedFields, SemanticField
)
import uuid

def chunk_text(text: str, chunk_size: int = 512, overlap: int = 64) -> list[str]:
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size - overlap):
        chunks.append(" ".join(words[i:i + chunk_size]))
    return chunks

def ingest_document(title: str, text: str, source_url: str):
    chunks = chunk_text(text)
    docs = []
    for chunk in chunks:
        vector = embed(chunk)
        docs.append({
            "id": str(uuid.uuid4()),
            "title": title,
            "content": chunk,
            "source_url": source_url,
            "content_vector": vector
        })
    search_client.upload_documents(documents=docs)
    print(f"Indexed {len(docs)} chunks from '{title}'")
```

### Install / Setup

```bash
pip install azure-search-documents openai azure-identity

# Environment variables
export AZURE_SEARCH_ENDPOINT="https://<your-service>.search.windows.net"
export AZURE_SEARCH_KEY="<your-admin-key>"
export AZURE_OPENAI_ENDPOINT="https://<your-resource>.openai.azure.com"
export AZURE_OPENAI_KEY="<your-api-key>"
```

---

## 9. Configuration Reference

### Azure AI Search Index — Key Parameters

| Parameter | Type | Recommended Value | Description |
|---|---|---|---|
| `dimensions` | int | `3072` (text-embedding-3-large) | Vector field dimensionality — must match embedding model |
| `kind` (algorithm) | string | `"hnsw"` | Approximate Nearest Neighbor algorithm |
| `m` (HNSW) | int | `4` | Number of bi-directional links in the HNSW graph |
| `efConstruction` | int | `400` | Build-time search width — higher = better quality, slower indexing |
| `efSearch` | int | `500` | Query-time search width — higher = better recall, slower queries |
| `metric` | string | `"cosine"` | Similarity metric — cosine for normalized embeddings |
| `top_k` | int | `5–10` | Number of chunks retrieved per query |
| `chunk_size` | int | `512–1024` tokens | Larger = more context per chunk, fewer chunks returned |
| `chunk_overlap` | int | `64–128` tokens | Prevents losing context at chunk boundaries |
| `semantic_config` | string | `"my-semantic-config"` | Enables semantic re-ranking on top-50 results |

---

## 10. Best Practices

### Chunking Strategy
- ✅ Use overlapping chunks (64–128 token overlap) to avoid losing cross-boundary context
- ✅ Chunk at semantic boundaries (paragraphs, sections) not arbitrary character counts
- ✅ Store metadata (title, source URL, section heading) alongside each chunk for citations
- ❌ Don't use chunks larger than 1024 tokens — they waste LLM context and reduce retrieval precision
- ❌ Don't chunk tables or lists mid-row — parse structured content as whole units

### Retrieval Quality
- ✅ Always use hybrid search (BM25 + vector) — outperforms either alone by 10–20%
- ✅ Add semantic ranking for high-accuracy use cases — it's a free re-rank step in Azure AI Search
- ✅ Use the same embedding model at ingest and query time — mixing models breaks similarity
- ❌ Don't rely on top-1 retrieval — always retrieve at least top-5 to handle edge cases
- ❌ Don't skip security trimming — filter results by user permissions before sending to LLM

### Prompt Augmentation
- ✅ Instruct the LLM explicitly to answer ONLY from provided context
- ✅ Include source titles in context so the LLM can generate citations
- ✅ Set `temperature=0` for factual Q&A tasks — deterministic outputs are more trustworthy
- ❌ Don't dump 50 chunks into the prompt — token limits degrade quality after ~10k tokens
- ❌ Don't trust the LLM to self-cite — build citation extraction into your retrieval pipeline

### Architecture
- ✅ For new projects: use Agentic Retrieval (Azure AI Search preview) — better accuracy out of the box
- ✅ For existing classic RAG: migrate to agentic retrieval to gain parallel subquery execution
- ✅ Use Foundry IQ as the knowledge layer for multi-agent systems
- ❌ Don't re-embed queries with a different model than used at index time
- ❌ Don't skip incremental re-indexing — stale chunks are as bad as no RAG

---

## 11. Interview Talking Points

### "What is RAG and why does it matter?"

> RAG — Retrieval-Augmented Generation — is the pattern of retrieving relevant documents from an external knowledge base and injecting them into an LLM's prompt before generation. It matters because LLMs have a training cutoff and no access to proprietary data, meaning they hallucinate when asked domain-specific or current questions. RAG fixes both problems cheaply: no retraining needed, you just update the index. In production Azure systems, this is typically implemented with Azure AI Search as the retriever and Azure OpenAI as the generator.

### "How does RAG prevent hallucination?"

> Hallucination happens when the LLM has no grounding data and fabricates plausible-sounding facts from its parametric memory. RAG prevents this by explicitly injecting relevant source documents into the prompt context and instructing the LLM to answer only from what's provided. If the answer isn't in the retrieved chunks, a well-prompted RAG system returns "I don't have enough information" rather than hallucinating. You can further reduce hallucinations by using semantic ranking to ensure only the most relevant chunks are sent, reducing noise in the context.

### "What is the difference between Classic RAG and Agentic RAG?"

> Classic RAG is a single-shot pattern: your application sends one query to a retriever, gets back ranked chunks, assembles a prompt, and calls the LLM. It's simple, GA, and fast. Agentic RAG — Azure AI Search's new approach — uses an LLM inside the retrieval layer itself to decompose complex queries into multiple focused subqueries, execute them in parallel across multiple knowledge sources, and return a structured response with built-in citations and a query activity log. Agentic RAG trades some latency for dramatically better accuracy on conversational, multi-faceted questions. For new enterprise chatbots I'd default to agentic retrieval; for simple, single-domain Q&A, classic RAG is fine.

### "What are the key components of a RAG pipeline?"

> There are three major phases. First, offline ingestion: raw documents are chunked, embedded using a model like `text-embedding-3-large`, and stored in a vector index like Azure AI Search. Second, online retrieval: the user's query is embedded with the same model, similarity search retrieves top-K semantically relevant chunks, optionally re-ranked by a semantic ranker. Third, generation: the chunks are injected into the LLM's prompt as context alongside a system instruction to answer only from the provided content. The LLM synthesizes a grounded response with source attribution.

### "How do you choose chunk size for RAG?"

> Chunk size is a precision-recall trade-off. Smaller chunks (256–512 tokens) improve retrieval precision — the retrieved chunk is tightly focused on one concept — but may miss surrounding context. Larger chunks (1024+ tokens) preserve more context per retrieval but reduce diversity in the top-K results and waste LLM tokens. The industry standard is 512-token chunks with 64–128 token overlap at semantic boundaries (paragraph ends, section headers). In Azure AI Search, you can also use the built-in document layout skill to chunk PDFs preserving their natural structure. Always test empirically with your specific data — chunk size has the highest impact on RAG answer quality.

---

## 12. Learning Resources

| Resource | Link | Type |
|---|---|---|
| YouTube — RAG Explained in 15 Minutes | [Watch](https://www.youtube.com/watch?v=Ty8gcCKuwNI) | Video |
| Microsoft Learn — RAG and Azure AI Search | [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview) | Official Docs |
| AWS — What is RAG? | [aws.amazon.com](https://aws.amazon.com/what-is/retrieval-augmented-generation/) | Official Docs |
| IBM — What is RAG? | [ibm.com](https://www.ibm.com/think/topics/retrieval-augmented-generation) | Article |
| Azure Samples — RAG with Azure OpenAI (Python) | [GitHub](https://github.com/Azure-Samples/azure-search-openai-demo) | Code |
| Azure Samples — Classic RAG | [GitHub](https://github.com/Azure-Samples/azure-search-classic-rag) | Code |
| Agentic Retrieval Overview | [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview) | Official Docs |
| Foundry IQ — Future of RAG | [YouTube](https://www.youtube.com/watch?v=slDdNIQCJBQ) | Video |

---

*Last Updated: June 2026 | Source: YouTube — What is RAG? Completely Explained in 15 Minutes*


---

<a id="document-009"></a>
## Source: `RAG-10-Core-Terms-Complete-Guide.md`

> Source content follows verbatim. The archived source is the canonical copy.

# RAG — 10 Core Terms: Complete Interview Guide

> **Level:** Intermediate → Advanced | **Topic:** Retrieval-Augmented Generation
> **Coverage:** Embeddings, Vector DB, Chunking, Similarity Search, Retriever, Generator (LLM), Context Window, Prompt Augmentation, Re-Ranking, Hybrid Search

---

## Table of Contents

1. [Embedding](#1-embedding)
2. [Vector DB](#2-vector-db)
3. [Chunking](#3-chunking)
4. [Similarity Search](#4-similarity-search)
5. [Retriever](#5-retriever)
6. [Generator (LLM)](#6-generator-llm)
7. [Context Window](#7-context-window)
8. [Prompt Augmentation](#8-prompt-augmentation)
9. [Re-Ranking](#9-re-ranking)
10. [Hybrid Search](#10-hybrid-search)

---

## RAG Pipeline — High-Level Overview

```mermaid
graph LR
    Q["User Question"] --> EMBED["1. Embed Query"]
    EMBED --> SEARCH["4. Similarity Search"]
    SEARCH --> RETRIEVE["5. Retriever"]
    RETRIEVE --> RERANK["9. Re-Ranking"]
    RERANK --> AUGMENT["8. Prompt Augmentation"]
    AUGMENT --> LLM["6. Generator LLM"]
    LLM --> ANS["Grounded Answer"]

    subgraph Offline["Offline Indexing"]
        DOCS["Raw Documents"] --> CHUNK["3. Chunking"]
        CHUNK --> EMB["1. Embedding Model"]
        EMB --> VSTORE["2. Vector DB"]
    end

    SEARCH -.->|"query vector"| VSTORE

    classDef primary   fill:#0078d4,color:#fff,stroke:#005a9e
    classDef secondary fill:#7b2d8b,color:#fff,stroke:#5a1a6b
    classDef storage   fill:#2d7d4a,color:#fff,stroke:#1f5c35
    classDef success   fill:#27ae60,color:#fff,stroke:#1e8449
    classDef neutral   fill:#f3f3f3,color:#333,stroke:#999
    classDef user      fill:#cce5ff,color:#004085,stroke:#004085
    classDef warning   fill:#f39c12,color:#333,stroke:#d68910

    class Q,ANS user
    class EMBED,EMB primary
    class SEARCH,VSTORE storage
    class RETRIEVE,CHUNK neutral
    class RERANK warning
    class AUGMENT neutral
    class LLM secondary
    class DOCS neutral
```

---

## 1. Embedding

### What is an Embedding?

An **embedding** is a dense numerical representation (vector) of text, image, or other data in a high-dimensional space where semantically similar content is placed close together. An embedding model converts a piece of text into a list of floating-point numbers (e.g., 1536 dimensions for `text-embedding-3-large`) that capture meaning, not just keywords.

---

### Q1. What is the difference between a word embedding and a sentence embedding?

**A:** A **word embedding** (e.g., Word2Vec, GloVe) represents a single word as a vector and cannot capture context — "bank" (financial) and "bank" (river) have the same vector. A **sentence embedding** (e.g., BERT, `text-embedding-3-large`) encodes the full sentence and is context-aware — the vector changes based on surrounding words. In RAG, sentence/chunk embeddings are used because we need semantic understanding of entire passages, not individual tokens.

---

### Q2. Why are embeddings critical to RAG?

**A:** Embeddings are the bridge between natural language and mathematical search. RAG works by:
1. Embedding all documents into vectors during indexing
2. Embedding the user's query into a vector at query time
3. Finding documents whose vectors are closest to the query vector

Without embeddings, you can only do keyword search — you cannot find "automobile" when the user typed "car." Embeddings allow **semantic search** that understands meaning, not just lexical overlap.

---

### Q3. What is embedding drift, and how does it affect a RAG system?

**A:** **Embedding drift** occurs when you switch embedding models (e.g., from `text-embedding-ada-002` to `text-embedding-3-large`). The vector space changes — old document vectors and new query vectors are no longer compatible. The fix is to **re-index all documents** with the new model before deploying the new query encoder. Mismatched embedding models silently degrade retrieval quality without throwing errors — making it a subtle but serious production risk.

---

### Q4. What are the key dimensions to consider when choosing an embedding model?

**A:**
| Dimension | Consideration |
|---|---|
| **Vector size** | Larger = more expressive but more storage and slower ANN search |
| **Context length** | Max tokens per chunk the model can encode (e.g., 8191 for ada-002) |
| **Multilingual support** | Does it handle non-English content? |
| **Latency** | Inference time at scale matters for real-time RAG |
| **Cost** | API pricing per token for hosted models |
| **MTEB benchmark** | Standardized retrieval benchmark score |

---

### Embedding Flow Diagram

```mermaid
graph TB
    subgraph Input["Input Types"]
        TXT["Text Chunk\n'Azure AI Search supports\nhybrid retrieval...'"]
        QUERY["User Query\n'How does Azure Search work?'"]
    end

    subgraph Model["Embedding Model\ntext-embedding-3-large"]
        TOKENIZE["Tokenization\n(BPE tokens)"]
        ENCODER["Transformer Encoder\n(12-24 layers)"]
        POOL["Pooling\n(mean / CLS token)"]
    end

    subgraph Output["Output Vector"]
        VEC["[0.021, -0.154, 0.891, ..., 0.043]\n1536 dimensions"]
    end

    TXT --> TOKENIZE
    QUERY --> TOKENIZE
    TOKENIZE --> ENCODER
    ENCODER --> POOL
    POOL --> VEC

    classDef primary fill:#0078d4,color:#fff,stroke:#005a9e
    classDef neutral fill:#f3f3f3,color:#333,stroke:#999
    classDef success fill:#27ae60,color:#fff,stroke:#1e8449

    class Model primary
    class Input,Output neutral
```

---

## 2. Vector DB

### What is a Vector Database?

A **Vector Database** (vector store) is a specialized data store designed to index, store, and query high-dimensional embedding vectors at scale. Unlike traditional databases that query on exact values, vector databases support **Approximate Nearest Neighbor (ANN)** search — finding the k vectors closest to a query vector using algorithms like HNSW, DiskANN, or IVF.

---

### Q1. How is a vector database different from a relational database?

**A:**
| Dimension | Relational DB | Vector DB |
|---|---|---|
| **Query type** | Exact match (SQL WHERE) | Approximate nearest neighbor search |
| **Data model** | Rows and columns | Vectors (float arrays) + metadata |
| **Index type** | B-Tree, Hash | HNSW, DiskANN, IVF-PQ |
| **Use case** | Structured transactions | Semantic search, RAG, recommendations |
| **Consistency** | ACID transactions | Eventual consistency for ANN index |
| **Scale** | Billions of rows fine | Hundreds of millions of vectors (memory-bound) |

---

### Q2. What is HNSW and why is it the dominant ANN algorithm?

**A:** **Hierarchical Navigable Small World (HNSW)** builds a multi-layer graph where higher layers have long-range connections and lower layers have fine-grained local connections — similar to a highway network. At query time, the algorithm enters at the top layer, navigates toward the query vector greedily, then refines at lower layers.

**Why dominant:**
- Best recall/speed tradeoff among ANN algorithms
- Supports incremental inserts (no full rebuild needed)
- Used by: Azure AI Search, Pinecone, Qdrant, Weaviate

**Trade-off:** High memory usage — each node stores links to neighbors.

---

### Q3. What are the top vector database options for enterprise Azure deployments?

**A:**
| Product | Best For | Azure Integration |
|---|---|---|
| **Azure AI Search** | Enterprise RAG with hybrid search | Native Azure, RBAC, Private Link |
| **Azure Cosmos DB (vCore)** | Operational data + vectors together | Same DB as your app data |
| **Azure Cache for Redis Enterprise** | Low-latency, in-memory vector search | Sub-millisecond p99 |
| **Qdrant** | Open-source, high-performance | Deploy on AKS |
| **Pinecone** | Fully managed SaaS | REST API integration |
| **pgvector (PostgreSQL)** | Small-scale, existing Postgres | Azure Database for PostgreSQL |

---

### Q4. What is the filtering problem in vector search and how is it solved?

**A:** The **filtering problem** arises when you need to return only vectors matching a metadata filter (e.g., `department=legal`). Two naive approaches fail:
- **Pre-filter then search:** Filter reduces dataset to a tiny subset; ANN over an arbitrary small subset is inaccurate
- **Search then post-filter:** ANN returns top-k, then filter removes most — final result set can be empty

**Solution:** **Graph-based integration filtering** (used by Azure AI Search and Qdrant) — the ANN algorithm itself respects the filter at each navigation step, maintaining accuracy without full-scan.

---

### Vector DB Architecture

```mermaid
graph TB
    subgraph Indexing["Index Structure (HNSW)"]
        L2["Layer 2 — Long-range links\n(skip connections)"]
        L1["Layer 1 — Medium-range links"]
        L0["Layer 0 — Fine-grained local connections\n(all vectors present here)"]
        L2 --> L1
        L1 --> L0
    end

    subgraph Query["Query Time"]
        QV["Query Vector"] --> ENTER["Enter at top layer"]
        ENTER --> NAVIGATE["Greedy navigation\ntoward query"]
        NAVIGATE --> REFINE["Refine at Layer 0"]
        REFINE --> TOPK["Return Top-K vectors\n+ document IDs"]
    end

    subgraph Storage["Stored Data per Vector"]
        VID["Vector ID"]
        VDATA["Float Array [d=1536]"]
        META["Metadata\n{source, date, dept}"]
        CHUNK_TXT["Original chunk text"]
    end

    classDef primary fill:#0078d4,color:#fff,stroke:#005a9e
    classDef neutral fill:#f3f3f3,color:#333,stroke:#999
    classDef storage fill:#2d7d4a,color:#fff,stroke:#1f5c35
    classDef user fill:#cce5ff,color:#004085,stroke:#004085

    class L2,L1,L0 primary
    class QV,ENTER,NAVIGATE,REFINE,TOPK user
    class VID,VDATA,META,CHUNK_TXT storage
```

---

## 3. Chunking

### What is Chunking?

**Chunking** is the process of splitting large documents into smaller, semantically coherent segments before embedding and indexing. Since embedding models have a maximum token limit and LLMs have a limited context window, documents must be divided into chunks that are small enough to embed meaningfully but large enough to carry useful context.

---

### Q1. What are the main chunking strategies and when do you use each?

**A:**
| Strategy | How It Works | Best For |
|---|---|---|
| **Fixed-size** | Split every N characters/tokens | Simple, fast — baseline |
| **Sentence-based** | Split at sentence boundaries | Prose documents, FAQs |
| **Recursive character** | Split on `\n\n`, `\n`, `.`, ` ` in order | Mixed text — best general-purpose |
| **Semantic chunking** | Embed sentences, split where embedding similarity drops | Dense technical docs |
| **Document structure** | Split on headings (H1/H2/H3) | Markdown, HTML, PDFs with structure |
| **Agentic chunking** | LLM determines boundaries | Highest quality, highest cost |

---

### Q2. What is chunk overlap and why is it important?

**A:** **Chunk overlap** means adjacent chunks share some tokens (e.g., 50–100 tokens of overlap). Without overlap, a sentence that crosses a chunk boundary is split — the context needed to understand it is in two separate chunks, and neither retrieves fully. Overlap ensures the boundary region appears in at least one complete chunk. Typical overlap is 10–20% of chunk size.

**Example:** Chunk size = 512 tokens, overlap = 64 tokens → chunk 1 is tokens 0–511, chunk 2 is tokens 448–959.

---

### Q3. What is the chunk size vs. retrieval quality tradeoff?

**A:**
- **Too small chunks** (e.g., 64 tokens): High precision (embedding is very specific), but lack context for the LLM to generate a complete answer. Many chunks needed per question.
- **Too large chunks** (e.g., 2048 tokens): Rich context for the LLM, but the embedding vector averages over too much content — retrieval precision degrades.
- **Sweet spot:** 256–512 tokens for most text; some systems use **parent-child chunking** — embed small child chunks for precise retrieval, but pass the full parent chunk to the LLM for context.

---

### Q4. What is parent-child chunking (small-to-big retrieval)?

**A:** A two-level chunking strategy:
1. **Child chunks** (128 tokens): Used for embedding and retrieval — small = precise semantic representation
2. **Parent chunks** (512–1024 tokens): The full context window passed to the LLM — large = rich answer generation

When retrieval returns a child chunk, the system looks up the parent chunk and sends that to the LLM. This avoids the precision-vs-context tradeoff.

---

### Chunking Strategies Diagram

```mermaid
graph TB
    DOC["Raw Document\n(10,000 tokens)"]

    subgraph Fixed["Fixed-Size Chunking"]
        F1["Chunk 1\n(0–512 tokens)"]
        F2["Chunk 2\n(448–960 tokens)\n← overlap=64"]
        F3["Chunk 3\n(896–1408 tokens)"]
    end

    subgraph Semantic["Semantic Chunking"]
        S1["Section: Introduction\n(boundary by topic shift)"]
        S2["Section: Core Concepts\n(boundary by topic shift)"]
        S3["Section: Examples"]
    end

    subgraph ParentChild["Parent-Child Chunking"]
        P1["Parent Chunk\n(512 tokens) → sent to LLM"]
        C1["Child 1\n(128 tokens) → embedded"]
        C2["Child 2\n(128 tokens) → embedded"]
        C3["Child 3\n(128 tokens) → embedded"]
        C4["Child 4\n(128 tokens) → embedded"]
        P1 --> C1
        P1 --> C2
        P1 --> C3
        P1 --> C4
    end

    DOC --> Fixed
    DOC --> Semantic
    DOC --> ParentChild

    classDef primary fill:#0078d4,color:#fff,stroke:#005a9e
    classDef neutral fill:#f3f3f3,color:#333,stroke:#999
    classDef storage fill:#2d7d4a,color:#fff,stroke:#1f5c35
    classDef warning fill:#f39c12,color:#333,stroke:#d68910

    class DOC neutral
    class F1,F2,F3 primary
    class S1,S2,S3 storage
    class P1 warning
    class C1,C2,C3,C4 primary
```

---

## 4. Similarity Search

### What is Similarity Search?

**Similarity Search** (also called vector search or semantic search) finds documents whose embedding vectors are most similar to a query vector, using a mathematical distance metric. It is the core retrieval mechanism in RAG — replacing or complementing keyword search.

---

### Q1. What are the main similarity metrics used in vector search?

**A:**
| Metric | Formula (simplified) | Best For |
|---|---|---|
| **Cosine similarity** | `cos(θ) = A·B / (|A||B|)` | Normalized text embeddings — measures angle, not magnitude |
| **Dot product** | `A·B` | When vectors are unit-normalized (equivalent to cosine) |
| **Euclidean distance (L2)** | `√Σ(Aᵢ - Bᵢ)²` | Image embeddings, exact-distance needs |
| **Manhattan distance (L1)** | `Σ|Aᵢ - Bᵢ|` | Sparse vectors |

**In RAG:** Cosine similarity is the standard for text embeddings because it measures semantic direction regardless of vector magnitude.

---

### Q2. What is the difference between exact nearest neighbor and approximate nearest neighbor (ANN)?

**A:**
- **Exact KNN:** Scans every vector, guaranteed correct answer — O(n·d) time — infeasible at millions of vectors
- **ANN:** Uses index structures (HNSW, IVF) to skip most vectors — O(log n) — 95–99% recall with 10–100x speedup

In production RAG, always use ANN. The 1–5% recall loss is acceptable because the LLM can synthesize an answer even from slightly imperfect retrieval.

---

### Q3. How do you evaluate retrieval quality in a RAG system?

**A:** Key retrieval metrics:
| Metric | What It Measures |
|---|---|
| **Recall@K** | % of relevant documents found in top-K results |
| **Precision@K** | % of top-K results that are actually relevant |
| **MRR (Mean Reciprocal Rank)** | How high the first relevant doc ranks |
| **NDCG** | Normalized discounted cumulative gain — rewards relevant docs ranked higher |

In RAG evaluation frameworks (RAGAS, TruLens), you test `context_recall` and `context_precision` specifically for the retrieval step.

---

### Q4. What is the "semantic gap" problem in similarity search?

**A:** The **semantic gap** occurs when the user's query and the relevant document use very different vocabulary — even though they mean the same thing. Example: query is "How do I terminate a contract?" but the document says "cancellation policy." Keyword search fails completely; vector search partially bridges this gap. Solutions:
1. **Hypothetical Document Embeddings (HyDE):** Ask the LLM to generate a hypothetical answer, embed that, then search — the hypothetical answer uses vocabulary closer to the documents
2. **Query expansion:** Rewrite the query with synonyms before embedding
3. **Hybrid search:** Combine vector + keyword search to cover both vocabulary and semantics

---

### Similarity Search — Cosine Similarity

```mermaid
graph LR
    subgraph VectorSpace["2D Projection of Vector Space"]
        Q["Query Vector\n'How to cancel subscription?'"]
        D1["Doc 1\n'Subscription termination policy'\n✅ High similarity"]
        D2["Doc 2\n'Invoice payment terms'\n❌ Low similarity"]
        D3["Doc 3\n'How to end a subscription plan'\n✅ High similarity"]
    end

    Q -->|"cosine=0.91"| D1
    Q -->|"cosine=0.23"| D2
    Q -->|"cosine=0.88"| D3

    subgraph Result["Top-K Results (K=2)"]
        R1["Rank 1: Doc 1 (0.91)"]
        R2["Rank 2: Doc 3 (0.88)"]
    end

    D1 --> R1
    D3 --> R2

    classDef primary fill:#0078d4,color:#fff,stroke:#005a9e
    classDef success fill:#27ae60,color:#fff,stroke:#1e8449
    classDef neutral fill:#f3f3f3,color:#333,stroke:#999
    classDef user fill:#cce5ff,color:#004085,stroke:#004085

    class Q user
    class D1,D3 success
    class D2 neutral
    class R1,R2 primary
```

---

## 5. Retriever

### What is a Retriever?

The **Retriever** is the component in a RAG pipeline responsible for fetching relevant chunks from the knowledge base given a user query. It acts as the "search engine" layer — taking a query, running it against the vector index (and optionally keyword index), and returning the top-K most relevant passages to pass to the LLM.

---

### Q1. What are the types of retrievers in RAG?

**A:**
| Type | Mechanism | Pros | Cons |
|---|---|---|---|
| **Dense retriever** | Embeds query, ANN vector search | Semantic, handles paraphrases | Can miss exact terms |
| **Sparse retriever (BM25)** | TF-IDF keyword matching | Exact term recall, no embedding needed | No semantic understanding |
| **Hybrid retriever** | Dense + Sparse combined | Best of both | More complex, needs score fusion |
| **Multi-query retriever** | Generates N query variants, runs each | Higher recall | N× latency, N× cost |
| **Contextual compression retriever** | Retrieves top-K, then LLM extracts only relevant sentences | Less noise to LLM | Extra LLM call |
| **Self-query retriever** | LLM generates structured filter + semantic query | Precise metadata-based retrieval | Requires LLM in retrieval path |

---

### Q2. What is retrieval augmentation with metadata filtering?

**A:** Metadata filtering allows the retriever to restrict search to a subset of documents based on structured attributes (e.g., `department=legal`, `date > 2024-01-01`, `document_type=policy`). This combines **structured search** (exact match on metadata) with **semantic search** (vector similarity on content).

Example: User asks "What is the 2025 leave policy?" → retriever filters `year=2025 AND doc_type=HR_policy` then does vector search within that subset.

---

### Q3. What is a self-querying retriever and when should you use it?

**A:** A **self-querying retriever** uses an LLM as a pre-processing step to convert a natural language query into two parts:
1. A **semantic query** (for vector search)
2. A **structured filter** (for metadata filtering)

Example: "Show me legal documents about GDPR from 2024" → LLM extracts `{query: "GDPR compliance", filter: {dept: "legal", year: 2024}}`

**Use when:** Your documents have rich metadata and users ask queries that combine content and attribute constraints.

---

### Q4. What is the Lost in the Middle problem and how does retriever ordering affect it?

**A:** Research shows LLMs perform worse at using information in the **middle of a long context** — they best utilize content at the start and end. If the retriever returns 10 chunks and the most relevant chunk is at position 5, the LLM may miss it.

**Mitigations:**
1. Return fewer chunks (top-3 instead of top-10)
2. Re-rank and put highest-relevance chunks first/last
3. Use models with better long-context attention (e.g., GPT-4o with 128K context)

---

### Retriever Architecture

```mermaid
graph TB
    QUERY["User Query\n'What is our refund policy?'"]

    subgraph Retriever["Retriever Component"]
        QE["Query Encoder\n(embed query)"]
        FILTER["Metadata Filter Builder\n(dept=sales, type=policy)"]
        VSEARCH["Vector Search\n(HNSW ANN, top-20)"]
        BMSEARCH["BM25 Keyword Search\n(top-20)"]
        FUSION["Score Fusion\n(RRF / weighted sum)"]
        RERANK_R["Optional Re-Ranker\n(top-5)"]
    end

    VSTORE[("Vector DB\n(Azure AI Search)")]

    QUERY --> QE
    QUERY --> FILTER
    QE --> VSEARCH
    FILTER --> VSEARCH
    FILTER --> BMSEARCH
    VSEARCH --> FUSION
    BMSEARCH --> FUSION
    VSEARCH -.->|"queries"| VSTORE
    BMSEARCH -.->|"queries"| VSTORE
    FUSION --> RERANK_R

    RERANK_R --> OUTPUT["Top-K Chunks\nfor LLM Context"]

    classDef primary fill:#0078d4,color:#fff,stroke:#005a9e
    classDef secondary fill:#7b2d8b,color:#fff,stroke:#5a1a6b
    classDef storage fill:#2d7d4a,color:#fff,stroke:#1f5c35
    classDef warning fill:#f39c12,color:#333,stroke:#d68910
    classDef user fill:#cce5ff,color:#004085,stroke:#004085
    classDef success fill:#27ae60,color:#fff,stroke:#1e8449

    class QUERY user
    class QE,FILTER primary
    class VSEARCH,BMSEARCH storage
    class FUSION,RERANK_R warning
    class VSTORE secondary
    class OUTPUT success
```

---

## 6. Generator (LLM)

### What is the Generator in RAG?

The **Generator** is the Large Language Model (LLM) component of the RAG pipeline. After the retriever fetches relevant chunks, those chunks are injected into the LLM's prompt as context. The LLM then **generates** a coherent, grounded response based on both the retrieved context and its parametric knowledge.

---

### Q1. What is the role of the LLM in RAG vs. standalone LLM usage?

**A:**
| Aspect | Standalone LLM | LLM in RAG |
|---|---|---|
| **Knowledge source** | Only training data (parametric) | Training + retrieved context (non-parametric) |
| **Knowledge freshness** | Frozen at training cutoff | Real-time (from index) |
| **Hallucination risk** | High for factual questions | Lower — grounded in retrieved text |
| **Attribution** | None | Can cite source documents |
| **Prompt structure** | Simple user message | System prompt + retrieved context + user query |
| **Cost** | Lower (fewer tokens) | Higher (context tokens add up) |

---

### Q2. What is grounding and how does the generator enforce it?

**A:** **Grounding** means the LLM's response is anchored to the retrieved context — it should answer based on what was retrieved, not from training memory alone. Enforced via:

1. **System prompt instruction:** "Answer only based on the provided context. If the context does not contain the answer, say 'I don't know.'"
2. **Citation enforcement:** Require the LLM to cite `[Source: doc_id]` for each claim
3. **Groundedness evaluation:** Post-hoc check using a separate LLM judge or tools like RAGAS `faithfulness` metric

---

### Q3. What is the generation temperature setting in RAG and what value should you use?

**A:** **Temperature** controls randomness in generation:
- `temperature=0.0` → deterministic, most likely token always selected → best for factual RAG (policies, legal, technical docs)
- `temperature=0.7–1.0` → creative, varied — good for marketing copy, not for factual retrieval

**Recommendation for RAG:** Use `temperature=0` or `0.1` for factual enterprise RAG. The LLM's job is to faithfully synthesize retrieved context, not generate novel ideas.

---

### Q4. How do you handle cases where the retrieved context does not contain the answer?

**A:** The LLM should be instructed via system prompt to respond with a fallback rather than hallucinate. Patterns:
1. **Explicit refusal:** "The provided documents do not contain information about this topic."
2. **Graceful handoff:** "Based on retrieved documents, I couldn't find this. Please contact support."
3. **Confidence threshold:** If retrieval similarity scores are below a threshold (e.g., < 0.75), skip LLM call and return a pre-written fallback response
4. **Fallback to parametric:** For low-stakes questions, allow the LLM to use training knowledge with explicit disclaimer

---

### Generator Flow

```mermaid
sequenceDiagram
    participant User
    participant Orchestrator
    participant Retriever
    participant LLM as Generator (LLM)
    participant Evaluator

    User->>Orchestrator: "What is our PTO policy?"
    Orchestrator->>Retriever: retrieve(query, k=5)
    Retriever-->>Orchestrator: [chunk1, chunk2, chunk3]

    Orchestrator->>LLM: system_prompt + chunks + query
    Note over LLM: Prompt structure:<br/>SYSTEM: Answer only from context.<br/>CONTEXT: [chunk1][chunk2][chunk3]<br/>USER: What is our PTO policy?

    LLM-->>Orchestrator: "Employees receive 20 days PTO... [Source: hr-policy-2025.pdf]"
    Orchestrator->>Evaluator: check faithfulness (optional)
    Evaluator-->>Orchestrator: faithfulness=0.95
    Orchestrator-->>User: grounded answer + citations
```

---

## 7. Context Window

### What is the Context Window?

The **context window** is the maximum number of tokens an LLM can process in a single inference call — covering both the input (prompt, retrieved chunks, conversation history) and the output (generated response). It is a hard technical constraint that shapes RAG architecture decisions.

---

### Q1. Why does context window size matter for RAG?

**A:** The context window is a shared budget for:
- System prompt (~200–500 tokens)
- Retrieved chunks (top-K × chunk_size tokens)
- Conversation history (if multi-turn)
- LLM response (reserved output tokens)

If retrieved chunks exceed the available context, either chunks are truncated (losing information) or the system errors. Architects must size chunk count × chunk size to fit within context limits with headroom.

**Example:** GPT-4o has 128K context. If chunk size = 512 tokens, you can fit up to ~200 chunks theoretically — but in practice, 5–10 high-quality chunks is the sweet spot.

---

### Q2. What is the "lost in the middle" problem related to context windows?

**A:** Research (Liu et al., 2023) shows LLMs have degraded attention to content in the middle of a long context. Performance is highest when relevant information is at the **beginning or end** of the context. For RAG:

**Solution:** Put the most relevant chunk first and second-most-relevant last. Use re-ranking to determine this order. Avoid sending 20 chunks when 5 targeted chunks are better.

---

### Q3. What is context compression in RAG?

**A:** **Context compression** reduces the tokens sent to the LLM while preserving the most relevant information. Techniques:
1. **Extractive compression:** Use a small model to extract only the sentences within each chunk that directly answer the query
2. **Abstractive compression:** Use an LLM to summarize chunks into a condensed form
3. **LLMLingua (Microsoft):** Token-level compression that removes non-essential tokens from chunks
4. **Re-ranking + truncation:** Keep only top-3 re-ranked chunks, discard the rest

Context compression reduces both cost and "lost in the middle" noise.

---

### Q4. How do you architect a multi-turn RAG system that doesn't exhaust the context window?

**A:** Multi-turn conversations accumulate history fast. Strategies:
1. **Sliding window:** Keep only the last N turns in context
2. **Summary memory:** LLM summarizes old turns into a compact summary, replace raw history with summary
3. **Entity memory:** Extract key entities and facts from history, store as structured memory
4. **Separate history store:** Keep full history in a database; retrieve only relevant past turns using vector search over conversation history

---

### Context Window Budget

```mermaid
graph TB
    subgraph Budget["Context Window Budget (128K tokens — GPT-4o)"]
        SYS["System Prompt\n~500 tokens"]
        HISTORY["Conversation History\n~2,000 tokens (last 5 turns)"]
        CHUNKS["Retrieved Chunks\n5 × 512 = 2,560 tokens"]
        QUERY["Current User Query\n~50 tokens"]
        RESERVED["Reserved for Output\n~2,000 tokens"]
        SPARE["Available Spare\n~120,890 tokens"]
    end

    subgraph Risk["Context Overflow Risk"]
        R1["❌ Too many chunks\n(50 × 512 = 25,600)"]
        R2["❌ Long history\n(100 turns = 20,000+)"]
        R3["❌ Large system prompt\n(5,000 token prompt)"]
    end

    classDef primary fill:#0078d4,color:#fff,stroke:#005a9e
    classDef warning fill:#f39c12,color:#333,stroke:#d68910
    classDef success fill:#27ae60,color:#fff,stroke:#1e8449
    classDef highlight fill:#e74c3c,color:#fff,stroke:#c0392b

    class SYS,QUERY primary
    class HISTORY,CHUNKS warning
    class SPARE success
    class R1,R2,R3 highlight
```

---

## 8. Prompt Augmentation

### What is Prompt Augmentation?

**Prompt Augmentation** is the process of enriching a user's original query with retrieved context before sending it to the LLM. It is the mechanism that transforms RAG from "just a search engine" into a grounded generation system — by injecting external knowledge directly into the LLM's input.

---

### Q1. What does a well-structured augmented prompt look like?

**A:** A production RAG augmented prompt has four sections:

```
SYSTEM:
You are a helpful assistant for Contoso Inc. Answer ONLY based on the context below.
If the context does not contain the answer, say "I don't have that information."
Always cite sources using [Source: filename].

CONTEXT:
[Source: hr-policy-2025.pdf, page 12]
Employees are entitled to 20 days of paid time off per year...

[Source: benefits-handbook.pdf, page 4]
PTO can be carried over to the next year up to a maximum of 5 days...

USER:
How many PTO days do I get, and can I carry them over?
```

The system prompt sets behavior, context section provides grounding, user section has the actual question.

---

### Q2. What is a prompt template and why is it critical for consistent RAG outputs?

**A:** A **prompt template** is a parameterized structure that defines the format, instructions, and variable slots for a RAG prompt. Using templates ensures:
1. **Consistent output format** (e.g., always return JSON with `answer` and `sources` fields)
2. **Reliable grounding instructions** (not forgotten across requests)
3. **Easy A/B testing** (swap template, evaluate quality difference)
4. **Separation of concerns** (prompt engineers manage templates independently of application code)

Tools: LangChain `PromptTemplate`, Semantic Kernel `KernelPromptTemplate`, Jinja2 templates for custom implementations.

---

### Q3. What is Hypothetical Document Embedding (HyDE) and how does it improve RAG?

**A:** **HyDE** addresses the mismatch between query vocabulary and document vocabulary:

1. LLM generates a **hypothetical answer** to the query (without using any retrieved docs)
2. That hypothetical answer is embedded (not the original query)
3. The hypothetical answer vector is used for similarity search

Since the hypothetical answer uses vocabulary similar to actual documents (rather than the user's brief query), retrieval quality improves significantly for short, ambiguous queries.

**Trade-off:** Adds one LLM call before retrieval — increases latency and cost.

---

### Q4. What is few-shot augmentation in RAG prompts?

**A:** **Few-shot augmentation** adds example input-output pairs to the prompt to guide the LLM's response format and style:

```
CONTEXT: [retrieved chunks]

EXAMPLES:
Q: What is the overtime policy?
A: Employees working more than 40 hours per week are eligible for 1.5× pay [Source: hr-policy.pdf].

Q: [User's actual question]
A:
```

Few-shot examples help when the LLM needs to follow a strict output format (e.g., always cite sources, always use bullet points, always include a confidence note).

---

### Prompt Augmentation Flow

```mermaid
graph TB
    RAW["Raw User Query\n'What's the refund window?'"]

    subgraph Augmentation["Prompt Augmentation Pipeline"]
        QR["Query Rewriting\n(optional: expand, fix typos)"]
        RETRIEVE_A["Retrieve Top-K Chunks"]
        COMPRESS["Context Compression\n(extract relevant sentences)"]
        TEMPLATE["Prompt Template\n(system + context + examples + query)"]
        FILLED["Filled Prompt\n(ready for LLM)"]
    end

    LLM_A["LLM Generator"]
    RESPONSE["Grounded Response\n+ Citations"]

    RAW --> QR
    QR --> RETRIEVE_A
    RETRIEVE_A --> COMPRESS
    COMPRESS --> TEMPLATE
    RAW --> TEMPLATE
    TEMPLATE --> FILLED
    FILLED --> LLM_A
    LLM_A --> RESPONSE

    classDef primary fill:#0078d4,color:#fff,stroke:#005a9e
    classDef neutral fill:#f3f3f3,color:#333,stroke:#999
    classDef storage fill:#2d7d4a,color:#fff,stroke:#1f5c35
    classDef secondary fill:#7b2d8b,color:#fff,stroke:#5a1a6b
    classDef user fill:#cce5ff,color:#004085,stroke:#004085
    classDef success fill:#27ae60,color:#fff,stroke:#1e8449

    class RAW user
    class QR,COMPRESS,TEMPLATE neutral
    class RETRIEVE_A storage
    class FILLED primary
    class LLM_A secondary
    class RESPONSE success
```

---

## 9. Re-Ranking

### What is Re-Ranking?

**Re-Ranking** is a post-retrieval step that reorders the top-K retrieved chunks by a more accurate relevance score before passing them to the LLM. The initial retrieval (ANN vector search) is optimized for speed — it returns many candidates quickly but may not rank them perfectly. The re-ranker applies a slower, more accurate model to improve the ordering.

---

### Q1. What is the difference between a bi-encoder retriever and a cross-encoder re-ranker?

**A:**
| | Bi-Encoder (Retriever) | Cross-Encoder (Re-Ranker) |
|---|---|---|
| **Architecture** | Query and document encoded separately | Query and document encoded together |
| **Speed** | Fast — pre-compute doc vectors offline | Slow — must re-run for every query-doc pair |
| **Accuracy** | Good for coarse-grained retrieval | High accuracy for fine-grained ranking |
| **Scale** | Works on millions of documents | Only practical on top-K (20–100) candidates |
| **Use in RAG** | First-stage retrieval (vector search) | Second-stage re-ranking |
| **Examples** | `text-embedding-3-large`, E5 | `ms-marco-MiniLM`, Cohere Rerank |

---

### Q2. What is Reciprocal Rank Fusion (RRF) and when is it used?

**A:** **RRF** is a score fusion algorithm used when combining results from multiple retrieval sources (e.g., vector search + keyword search). Instead of trying to normalize scores across different scales, RRF uses only the **rank** (position) of each document in each result list.

**Formula:** `RRF_score(d) = Σ 1 / (k + rank_i(d))` where k=60 typically

**When to use:** In hybrid search pipelines when you need to merge BM25 and vector search results without knowing how to calibrate their score scales. Azure AI Search implements RRF natively.

---

### Q3. What are Cohere Rerank and cross-encoder models, and how do you use them in RAG?

**A:** **Cohere Rerank** is a hosted API that takes a query and a list of documents, and returns them sorted by relevance with confidence scores. Cross-encoder models (like `ms-marco-MiniLM-L-6-v2`) are open-source alternatives.

**Usage in RAG:**
1. Retrieve top-20 candidates from vector search
2. Pass all 20 + query to Cohere Rerank or cross-encoder
3. Get back top-5 ranked by true relevance
4. Pass only those 5 to the LLM

This two-stage approach combines speed (ANN retrieval) with accuracy (cross-encoder ranking).

---

### Q4. How much does re-ranking improve RAG quality, and is it always worth the added latency?

**A:** Re-ranking typically improves NDCG@5 by 10–30% for complex queries. However:

- **Latency cost:** ~50–200ms additional for cross-encoder over 20 candidates
- **When worth it:** Technical documentation, legal/compliance queries, medical information — where the highest precision matters
- **When to skip:** Simple FAQ retrieval where top-1 vector result is almost always correct; latency-sensitive applications where 200ms is unacceptable

**Heuristic:** Implement re-ranking if your RAG evaluation shows context_precision < 0.8 and query complexity is high.

---

### Re-Ranking Pipeline

```mermaid
graph TB
    QUERY_R["User Query\n'Azure RBAC best practices'"]

    subgraph Stage1["Stage 1 — Fast Retrieval (ANN)"]
        VECTOR_SEARCH["Vector Search\n(top-20 candidates in ~20ms)"]
        CANDIDATES["20 Candidates\nranked by cosine similarity"]
    end

    subgraph Stage2["Stage 2 — Accurate Re-Ranking (Cross-Encoder)"]
        CROSS_ENC["Cross-Encoder\n(query × each candidate together)\n~100ms for 20 pairs"]
        RERANKED["Re-ranked Results\nnew relevance scores"]
        TOPK_RR["Top-5 after Re-ranking"]
    end

    subgraph LLMInput["LLM Input"]
        FINAL_CHUNKS["5 High-Quality Chunks\n→ LLM Context"]
    end

    QUERY_R --> VECTOR_SEARCH
    VECTOR_SEARCH --> CANDIDATES
    CANDIDATES --> CROSS_ENC
    QUERY_R --> CROSS_ENC
    CROSS_ENC --> RERANKED
    RERANKED --> TOPK_RR
    TOPK_RR --> FINAL_CHUNKS

    classDef primary fill:#0078d4,color:#fff,stroke:#005a9e
    classDef secondary fill:#7b2d8b,color:#fff,stroke:#5a1a6b
    classDef storage fill:#2d7d4a,color:#fff,stroke:#1f5c35
    classDef warning fill:#f39c12,color:#333,stroke:#d68910
    classDef user fill:#cce5ff,color:#004085,stroke:#004085
    classDef success fill:#27ae60,color:#fff,stroke:#1e8449

    class QUERY_R user
    class VECTOR_SEARCH storage
    class CANDIDATES neutral
    class CROSS_ENC secondary
    class RERANKED,TOPK_RR warning
    class FINAL_CHUNKS success
```

---

## 10. Hybrid Search

### What is Hybrid Search?

**Hybrid Search** combines **vector (semantic) search** and **keyword (lexical) search** in a single query to leverage the strengths of both. Vector search finds semantically similar content even with vocabulary mismatch; keyword search finds exact term matches with high precision. Hybrid search is the state-of-the-art retrieval approach for production RAG systems.

---

### Q1. Why is vector search alone insufficient for enterprise RAG?

**A:** Vector search fails on:
1. **Exact terms:** Product codes (e.g., "SKU-A7729"), error codes, proper nouns, acronyms
2. **Rare words:** Domain-specific jargon not well-represented in training data
3. **Numbers and dates:** "Q3 2024 revenue was $2.4B" — numeric queries

Keyword (BM25) search handles these cases perfectly. Vector search handles paraphrase/synonym queries that keyword search misses. Hybrid search captures both failure modes.

---

### Q2. How does BM25 work and how does it complement vector search?

**A:** **BM25** (Best Match 25) is a probabilistic relevance ranking function based on term frequency (TF) and inverse document frequency (IDF), with document length normalization.

**BM25 strengths vs. vector search:**
| Query Type | BM25 | Vector Search |
|---|---|---|
| `"error code 0x80070005"` | ✅ Exact match | ❌ Poor (rare token) |
| `"How do I fix login issues?"` | ❌ Misses "authentication problems" | ✅ Semantic match |
| `"Azure ARM template syntax"` | ✅ Exact acronyms | ✅ Also good |
| `"car vs automobile"` | ❌ Misses synonym | ✅ Same embedding space |

---

### Q3. How does Azure AI Search implement hybrid search?

**A:** Azure AI Search supports hybrid search natively:
1. **Vector search:** Uses HNSW index over embedding field
2. **Full-text search:** Uses BM25 over text field with Azure's Lucene analyzer
3. **Score fusion:** Uses Reciprocal Rank Fusion (RRF) to merge the two result lists
4. **Semantic ranker (optional):** Microsoft's cross-encoder L-model re-ranks the fused results using semantic understanding

This is a 3-stage pipeline: BM25 + Vector → RRF fusion → Semantic reranker.

---

### Q4. What is the performance vs. accuracy tradeoff in hybrid search configuration?

**A:**
| Configuration | Latency | Accuracy | Cost |
|---|---|---|---|
| Vector only | ~20ms | Good (semantic) | Low |
| BM25 only | ~10ms | Good (lexical) | Very Low |
| Hybrid (no rerank) | ~30ms | Better | Low |
| Hybrid + semantic rerank | ~80–150ms | Best | Medium |
| Hybrid + cross-encoder | ~200ms | Highest | High |

**Recommendation:** Start with hybrid (no rerank) for most use cases. Add semantic reranker if evaluation shows context precision gaps. Add cross-encoder only for high-stakes, low-traffic use cases.

---

### Hybrid Search Architecture

```mermaid
graph TB
    QUERY_H["User Query\n'Azure RBAC role assignments'"]

    subgraph VectorPath["Path 1 — Vector (Semantic) Search"]
        EMBED_H["Embed Query\n(text-embedding-3-large)"]
        ANN["ANN Search\n(HNSW index)\nTop-20 by cosine similarity"]
    end

    subgraph KeywordPath["Path 2 — Keyword (BM25) Search"]
        ANALYZE["Query Analyzer\n(tokenize, stem, expand)"]
        BM25["BM25 Search\n(inverted index)\nTop-20 by TF-IDF score"]
    end

    subgraph Fusion["Score Fusion — RRF"]
        RRF["Reciprocal Rank Fusion\nRRF_score = Σ 1/(k + rank_i)\nMerges both result lists"]
        MERGED["Merged Top-20\n(from combined lists)"]
    end

    subgraph OptionalRerank["Optional: Semantic Re-Ranker"]
        SEMRANK["Semantic Ranker\n(cross-encoder or L-model)\nFinal Top-5"]
    end

    LLM_H["LLM Generator"]
    ANSWER_H["Grounded Answer"]

    QUERY_H --> EMBED_H
    QUERY_H --> ANALYZE
    EMBED_H --> ANN
    ANALYZE --> BM25
    ANN --> RRF
    BM25 --> RRF
    RRF --> MERGED
    MERGED --> SEMRANK
    SEMRANK --> LLM_H
    LLM_H --> ANSWER_H

    classDef primary fill:#0078d4,color:#fff,stroke:#005a9e
    classDef secondary fill:#7b2d8b,color:#fff,stroke:#5a1a6b
    classDef storage fill:#2d7d4a,color:#fff,stroke:#1f5c35
    classDef warning fill:#f39c12,color:#333,stroke:#d68910
    classDef user fill:#cce5ff,color:#004085,stroke:#004085
    classDef success fill:#27ae60,color:#fff,stroke:#1e8449
    classDef neutral fill:#f3f3f3,color:#333,stroke:#999

    class QUERY_H user
    class EMBED_H,ANALYZE primary
    class ANN,BM25 storage
    class RRF,MERGED warning
    class SEMRANK secondary
    class LLM_H secondary
    class ANSWER_H success
```

---

## Complete RAG Pipeline — All 10 Terms Integrated

```mermaid
graph TB
    subgraph OfflineIndexing["Offline Indexing Pipeline"]
        RAWDOCS["Raw Documents\n(PDFs, SharePoint, Confluence)"]
        CHUNK_P["3. Chunking\n(RecursiveCharacterTextSplitter\nchunk=512, overlap=64)"]
        EMBED_P["1. Embedding\n(text-embedding-3-large\n→ 1536-dim vectors)"]
        VSTORE_P["2. Vector DB\n(Azure AI Search\nHNSW + BM25 index)"]
        RAWDOCS --> CHUNK_P
        CHUNK_P --> EMBED_P
        EMBED_P --> VSTORE_P
    end

    subgraph QueryPipeline["Query-Time Pipeline"]
        USER_Q["User Query"]
        AUGQ["8. Prompt Augmentation\n(query rewriting / HyDE)"]
        HYBRID_P["10. Hybrid Search\n(BM25 + Vector + RRF)"]
        RETRIEVER_P["5. Retriever\n(metadata filter + top-K)"]
        RERANK_P["9. Re-Ranking\n(cross-encoder / Cohere Rerank)"]
        CTXWIN["7. Context Window\n(budget management\n+ compression)"]
        PAUGMENT["8. Prompt Augmentation\n(fill template with chunks)"]
        LLM_P["6. Generator (LLM)\n(GPT-4o, grounded generation)"]
        ANSWER_P["Grounded Answer\n+ Citations"]
    end

    VSTORE_P -.->|"queried by"| HYBRID_P

    USER_Q --> AUGQ
    AUGQ --> HYBRID_P
    HYBRID_P --> RETRIEVER_P
    RETRIEVER_P --> RERANK_P
    RERANK_P --> CTXWIN
    CTXWIN --> PAUGMENT
    USER_Q --> PAUGMENT
    PAUGMENT --> LLM_P
    LLM_P --> ANSWER_P

    subgraph Metrics["4. Similarity Search Metrics"]
        COS["Cosine Similarity\n(vector ranking)"]
        BM["BM25 Score\n(keyword ranking)"]
        RRF_M["RRF Score\n(fusion)"]
    end

    HYBRID_P -.->|"uses"| Metrics

    classDef primary   fill:#0078d4,color:#fff,stroke:#005a9e
    classDef secondary fill:#7b2d8b,color:#fff,stroke:#5a1a6b
    classDef storage   fill:#2d7d4a,color:#fff,stroke:#1f5c35
    classDef success   fill:#27ae60,color:#fff,stroke:#1e8449
    classDef warning   fill:#f39c12,color:#333,stroke:#d68910
    classDef neutral   fill:#f3f3f3,color:#333,stroke:#999
    classDef user      fill:#cce5ff,color:#004085,stroke:#004085

    class RAWDOCS,USER_Q user
    class CHUNK_P,RETRIEVER_P,CTXWIN,PAUGMENT neutral
    class EMBED_P,AUGQ primary
    class VSTORE_P storage
    class HYBRID_P,RERANK_P warning
    class LLM_P secondary
    class ANSWER_P success
    class COS,BM,RRF_M neutral
```

---

## Quick Reference — 10 Terms at a Glance

| # | Term | One-Line Definition | Key Metric |
|---|---|---|---|
| 1 | **Embedding** | Dense vector representation capturing semantic meaning | MTEB benchmark score |
| 2 | **Vector DB** | Store and ANN-search over high-dimensional vectors | Recall@10, p99 latency |
| 3 | **Chunking** | Split documents into embeddable, LLM-compatible segments | Chunk size, overlap % |
| 4 | **Similarity Search** | Find vectors closest to query vector by distance metric | Cosine similarity score |
| 5 | **Retriever** | Component that fetches relevant chunks from knowledge base | Context recall@K |
| 6 | **Generator (LLM)** | LLM that synthesizes grounded answer from retrieved context | Faithfulness, BLEU |
| 7 | **Context Window** | Max tokens LLM can process in one inference call | Token budget utilization |
| 8 | **Prompt Augmentation** | Injecting retrieved context into LLM prompt | Context precision |
| 9 | **Re-Ranking** | Reordering retrieved candidates by cross-encoder accuracy | NDCG@5 improvement |
| 10 | **Hybrid Search** | Combining vector + keyword search with score fusion | MRR, NDCG@10 |

---

## Interview Tips — Key Talking Points

1. **Embedding vs. Keyword Search:** "Embeddings capture semantic meaning — finding 'car' when you search 'automobile.' BM25 keyword search finds exact terms. Hybrid search combines both — that's why Azure AI Search uses RRF to fuse the two."

2. **Chunking tradeoff:** "Smaller chunks give more precise embeddings but less context for the LLM. Larger chunks give the LLM more to work with but degrade embedding precision. Parent-child chunking solves this by embedding small chunks but passing large chunks to the LLM."

3. **Re-ranking rationale:** "Bi-encoders (vector search) are fast but approximate — they compare query and document vectors separately. Cross-encoders (re-rankers) process query and document together, giving better relevance scores. We use bi-encoders for first-pass recall and cross-encoders for final precision."

4. **Context window budget:** "In production RAG, I treat the context window as a budget: system prompt gets ~500 tokens, conversation history gets ~2K, retrieved chunks get 5 × 512 = 2.5K, rest is reserved for output. Never fill the window to the limit — leave at least 20% headroom."

5. **Grounding the LLM:** "RAG without grounding instructions is just expensive keyword search. I always include: 'Answer only from the provided context. If not found, say I don't know.' This is enforced in the system prompt, not the user message, so it can't be overridden by prompt injection."


---

