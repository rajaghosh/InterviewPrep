# AI agents and multi-agent systems

> Consolidated from 21 source document(s). Each source is retained in full below, including repeated material and diagrams. Exact duplicates and likely topic overlap are recorded in `Duplicate-Context-Register.md`.

## Topic orientation

Agent fundamentals, orchestration, tools and protocols, multi-agent patterns, frameworks, memory and safeguards.

**How to use this file:** Start with the overview diagram, then use the contents list to navigate the source documents. Original source sections are retained below; where a source required recovery, it is included in a clearly labelled verbatim preservation supplement. Repeated material is intentionally retained rather than silently discarded.

## Architecture and interview companion

For expanded diagrams, detailed sequences, end-to-end case studies and architect-level interview practice, see [Advanced Architecture Deep Dives and Case Studies](Advanced-Architecture-Deep-Dives-and-Case-Studies.md).

For bounded agent autonomy, tool contracts, MCP integration, multi-agent trade-offs, governance and agent interview questions, see [Architecture Design and Interview Companion](Architecture-and-Interview-Companion.md).

### Topic map (editorial navigation diagram)

The diagram below is an added navigation aid. It summarizes the broad relationships between concepts in this topic; it does not replace or reinterpret the detailed diagrams embedded in the original sources.

```mermaid
flowchart TD
  U[User goal] --> O[Agent / workflow orchestrator]
  O --> P[Plan and select next step]
  P --> POL[Policy, identity and authorization]
  POL --> T[Tool or service execution]
  T --> OBS[Observe result]
  OBS --> D{Goal complete?}
  D -- No --> P
  D -- Yes --> R[Final response]
  O -. optional delegation .-> A[Specialist agent]
  A --> OBS
```

**Related topics:** [Generative AI and LLMs](Generative-AI-LLMs.md) · [RAG and AI Search](RAG-and-AI-Search.md) · [Azure and Cloud](Azure-and-Cloud.md) · [Security](Security-Authentication-and-Privacy.md)

---

## Contents

- [AI-Agent-Protocols-Overview.md](#document-001)
- [consolidated/LangChain-Ollama-Investment-Agent.md](#document-002)
- [consolidated/Redis-for-AI-Agents.md](#document-003)
- [consolidated_backup_20260705_012106/Agentic-AI-Complete-Course.md](#document-004)
- [consolidated_backup_20260705_012106/azure-agent-orchestration.md](#document-005)
- [consolidated_backup_20260705_012106/azure-ai-foundry-agents.md](#document-006)
- [consolidated_txt/Description-NewConcepts.txt](#document-007)
- [deduplication_original/LangChain-Ollama-Investment-Agent.md](#document-008)
- [deduplication_original/Redis-for-AI-Agents.md](#document-009)
- [deduplication_original_backup_20260705_012106/Agentic-AI-Complete-Course-2.md](#document-010)
- [deduplication_original_backup_20260705_012106/Agentic-AI-Complete-Course.md](#document-011)
- [deduplication_original_backup_20260705_012106/Azure-AI-Agent-Service-AutoGen-Semantic-Kernel-Multi-Agent.md](#document-012)
- [deduplication_original_backup_20260705_012106/Azure-AI-Foundry-Agents-Hands-On.md](#document-013)
- [deduplication_original_backup_20260705_012106/Microsoft-Agent-Framework-Complete-Guide.md](#document-014)
- [deduplication_original_backup_20260705_012106/Microsoft-Foundry-Agent-Guide.md](#document-015)
- [deduplication_original_backup_20260705_012106/Semantic-Kernel-AI-Agent-Development.md](#document-016)
- [Defense-in-Depth-AI-Agents-Guardrails.md](#document-017)
- [Description-NewConcepts2.txt](#document-018)
- [DOC_1.1.txt](#document-019)
- [Syllabus - AI Core/Syllabus - AI Agent Development Guide.md](#document-020)
- [Top-AI-Multi-Agent-Patterns.md](#document-021)

---

## Source: `AI-Agent-Protocols-Overview.md`

> Source content follows verbatim. The archived source is the canonical copy.

# AI Agent Protocols Overview

A comparison of 10 major AI agent communication and execution protocols across industry providers.

---

## FCP — Function Call Protocol (OpenAI)

**Purpose:** Standard format enabling LLMs to call external functions safely.

**Core Idea:** LLMs move from text generation → structured action execution.

### Key Capabilities

- Typed function outputs
- Argument validation
- Nested tool calls
- Safe execution boundaries

### Where It's Used

- ChatGPT tools
- AI assistants
- Agent frameworks

### Workflow

```
Function exposed → Schema defined → Intent detected → Arguments validated
↑                                                                        ↓
Response returned ← Result structured ← Tool executed ← Function invoked
```

---

## TDF — Task Definition Format (Stanford)

**Purpose:** Declarative structure defining tasks, constraints, and optimization goals.

**Core Idea:** Agents perform better when tasks are formally structured.

### Key Capabilities

- Modular prompt graphs
- Task constraints modeling
- Optimization objectives
- Multi-agent coordination

### Where It's Used

- Advanced planning agents
- Research-driven AI orchestration

### Workflow

```
Task defined → Inputs structured → Constraints applied → Goals optimized
↑                                                                       ↓
Task finalized ← Results evaluated ← Execution coordinated ← Plan generated
```

---

## AgentOS (Enterprise Runtime)

**Purpose:** Runtime protocol managing long-lived enterprise AI agents.

**Core Idea:** Agents behave like operating-system processes with memory and lifecycle control.

### Key Capabilities

- Dependency management
- Execution orchestration
- Persistent agent state
- Meta-agent supervision

### Where It's Used

- Enterprise AI platforms
- Long-running automation agents

### Workflow

```
Agent deployed → Environment initialized → Dependencies loaded → Task scheduled
↑                                                                              ↓
Runtime maintained ← Output validated ← State persisted ← Execution monitored
```

---

## RDF-Agent (Semantic Web)

**Purpose:** Enables agents to communicate using semantic web and linked data standards.

**Core Idea:** Agents reason using structured knowledge graphs instead of plain text.

### Key Capabilities

- Semantic reasoning
- Linked data discovery
- Knowledge graph querying
- Context-aware intelligence

### Where It's Used

- Research AI systems
- Semantic search
- Academic knowledge agents

### Workflow

```
Data linked → Ontology loaded → Query constructed → Graph traversal
↑                                                                   ↓
Response generated ← Knowledge validation ← Insight extraction ← Semantic reasoning
```

---

## OAP — Open Agent Protocol

**Purpose:** Open standard for integrating agents across frameworks and ecosystems.

**Core Idea:** Agents should remain framework-independent and interoperable.

### Key Capabilities

- Agent discovery APIs
- Task assignment standards
- Status reporting models
- Cross-platform execution

### Where It's Used

- Open-source agent ecosystems
- Interoperable AI infrastructures

### Workflow

```
Agent registered → Capability announced → Task requested → Assignment validated
↑                                                                               ↓
Session closed ← Result published ← Status reported ← Execution initiated
```

---

## Tool Abstraction Protocol (LangChain)

**Purpose:** Standardizes how AI agents understand and execute tools.

**Core Idea:** Tools become structured, reusable capabilities accessible to agents.

### Key Capabilities

- Tool schema definition
- Dynamic tool routing
- Structured execution calls
- Tool interoperability

### Where It's Used

- LangChain agents
- Automation workflows
- AI copilots

### Workflow

```
Tool registered → Schema defined → Capability indexed → Tool selected
↑                                                                     ↓
Output returned ← Result captured ← Execution triggered ← Argument parsing
```

---

## MCP — Model Context Protocol (Anthropic)

**Purpose:** Unified protocol for feeding structured context, tools, and memory into LLMs.

**Core Idea:** Models operate better when external knowledge is dynamically injected.

### Key Capabilities

- Tool embedding
- Memory injection
- Dynamic context shaping
- External knowledge linking

### Where It's Used

- Claude agents
- RAG pipelines
- Enterprise AI copilots

### Workflow

```
Context requested → Tool discovery → Memory retrieval → Context packaging
↑                                                                         ↓
Response generation ← Tool interaction ← Reasoning execution ← Model injection
```

---

## A2A — Agent-to-Agent Protocol (Google)

**Purpose:** Structured communication framework enabling collaboration between autonomous agents.

**Core Idea:** Agents coordinate tasks through negotiated roles and shared context.

### Key Capabilities

- Multi-agent negotiation
- Shared reasoning context
- Collaborative execution
- Distributed decision making

### Where It's Used

- Gemini ecosystems
- Autonomous research agents
- Collaborative AI workflows

### Workflow

```
Agent discovery → Role negotiation → Context sharing → Goal alignment
↑                                                                     ↓
Outcome confirmation ← Response synthesis ← Task coordination ← Message passing
```

---

## AGP — Agent Gateway Protocol

**Purpose:** Communication bridge connecting AI agents with external APIs and enterprise systems.

**Core Idea:** A gateway layer translates agent instructions into system-compatible actions.

### Key Capabilities

- Protocol translation
- Security enforcement
- Access governance
- Message routing control

### Where It's Used

- Enterprise integrations
- SaaS automation
- API orchestration layers

### Workflow

```
Request received → Identity verification → Protocol translation → Message normalization
↑                                                                                      ↓
Output delivery ← Response transformation ← System routing ← Access validation
```

---

## ACP — Agent Communication Protocol (IBM)

**Purpose:** Standardized interface for agent interaction and workflow management across platforms.

**Core Idea:** Agents communicate using shared operational standards to ensure interoperability.

### Key Capabilities

- Agent invocation standards
- Workflow lifecycle control
- Cross-agent coordination
- Structured communication contracts

### Where It's Used

- Enterprise automation
- Workflow orchestration
- Multi-agent business systems

### Workflow

```
Agent initializes → Capability discovery → Intent declaration → Workflow configuration
↑                                                                                      ↓
Lifecycle completion ← Result aggregation ← Status synchronization ← Task delegation
```

---

## Quick Comparison Table

| Protocol | Origin | Primary Use Case | Key Differentiator |
| --- | --- | --- | --- |
| FCP | OpenAI | Tool/function calling | Typed outputs, argument validation |
| TDF | Stanford | Task planning | Formal task structuring with constraints |
| AgentOS | Enterprise | Long-running agents | OS-like process model with persistent state |
| RDF-Agent | Semantic Web | Knowledge reasoning | Knowledge graphs over plain text |
| OAP | Open Source | Cross-framework agents | Framework-independent interoperability |
| Tool Abstraction | LangChain | Tool reusability | Structured, reusable tool capabilities |
| MCP | Anthropic | Context injection | Dynamic memory & tool embedding into LLMs |
| A2A | Google | Multi-agent collaboration | Negotiated roles, shared reasoning context |
| AGP | Generic | Enterprise API bridging | Gateway translation + security enforcement |
| ACP | IBM | Enterprise workflow mgmt | Standardized cross-platform communication contracts |

---

## Source: `consolidated\LangChain-Ollama-Investment-Agent.md`

> Source content follows verbatim. The archived source is the canonical copy.

# LangChain-Powered Investment Research Agent with Ollama & Qwen3

> **Source:** [How I Built a LangChain Investment Research Agent](https://medium.com/@shahrukh.akhter486/how-i-built-a-langchain-powered-investment-research-agent-using-ollama-qwen3-financial-apis-and-1c927e9fa7e3) — Shahrukh Akhter, Medium **Last Updated:** July 2026

---

## Table of Contents

 1. [What Is This System?](#1-what-is-this-system)
 2. [Core Architecture](#2-core-architecture)
 3. [Key Components and Tech Stack](#3-key-components-and-tech-stack)
 4. [How It Works — 7-Stage Pipeline](#4-how-it-works--7-stage-pipeline)
 5. [ReAct Agent — Technical Deep Dive](#5-react-agent--technical-deep-dive)
 6. [Classic vs Local-LLM Comparison](#6-classic-vs-local-llm-comparison)
 7. [Hallucination Prevention Strategy](#7-hallucination-prevention-strategy)
 8. [Security and Governance](#8-security-and-governance)
 9. [Getting Started](#9-getting-started)
10. [Interview Q&A Cheatsheet](#10-interview-qa-cheatsheet)

---

## 1. What Is This System?

A **locally-hosted, zero-cost investment research agent** that generates structured 5-year investment theses for publicly traded companies by combining financial APIs, news retrieval, and a local LLM (Qwen3 14B via Ollama), all orchestrated with LangChain's ReAct agent framework. It replaces opaque, per-query commercial AI investment tools with a fully transparent, auditable, privacy-preserving pipeline that runs on standard developer hardware.

**The core insight:** The LLM's role is *reasoning and synthesis*, not arithmetic. All quantitative calculations use deterministic Python code against real API data. The LLM only interprets, connects, and narrates.

### Key Value Propositions

| Feature | Description |
| --- | --- |
| **Zero LLM API cost** | All inference runs locally via Ollama — no per-token billing |
| **Full data privacy** | Portfolio data never leaves your machine — no third-party LLM transmission |
| **Transparent reasoning** | ReAct loop makes every inference step auditable and debuggable |
| **Grounded analysis** | All numbers from live financial APIs, not model hallucination |
| **Multi-scenario output** | Bull / Base / Bear cases with DCF valuation bands, not single price targets |
| **Extensible architecture** | Plug in new tools (SEC filings, earnings transcripts) without rewriting the agent |

---

## 2. Core Architecture

```mermaid
flowchart TD
    User(["👤 Analyst\n'Analyze AAPL'"])

    subgraph AgentLayer["LangChain Agent Layer"]
        Orchestrator["🤖 LangChain Agent\nReAct Orchestrator"]
        Memory["🗂 Conversation Memory\nContext Window"]
        Orchestrator <--> Memory
    end

    subgraph ToolLayer["Tool Layer — Deterministic Data"]
        YF["📊 yfinance\nRevenue / FCF / Margins\nROE / Debt ratios"]
        Tavily["📰 Tavily Search\nNews & Sentiment\nEarnings / Product / Regulatory"]
        FRED["🏦 FRED API\nMacroeconomic Indicators\nInterest rates / CPI / GDP"]
        DCF["🧮 Python DCF Engine\nValuation Bands\nBull / Base / Bear"]
    end

    subgraph LLMLayer["Local LLM Layer"]
        Ollama["⚙️ Ollama\nModel Server\nlocalhost:11434"]
        Qwen3["🧠 Qwen3 14B\nReasoning & Synthesis\nFinancial Chain-of-Thought"]
        Ollama --> Qwen3
    end

    subgraph OutputLayer["Output Layer"]
        Thesis["📋 Investment Thesis\n5-Year Structured Report"]
        Scenarios["📈 Scenario Valuations\nBull / Base / Bear DCF Bands"]
        Rating["⭐ Overall Rating\nCatalysts + Risk Register"]
    end

    User --> Orchestrator
    Orchestrator -->|"Tool calls"| YF
    Orchestrator -->|"Tool calls"| Tavily
    Orchestrator -->|"Tool calls"| FRED
    Orchestrator -->|"Python exec"| DCF
    YF & Tavily & FRED & DCF -->|"Retrieved data"| Orchestrator
    Orchestrator -->|"LLM chat"| Ollama
    Qwen3 -->|"Reasoning output"| Orchestrator
    Orchestrator --> Thesis
    Orchestrator --> Scenarios
    Orchestrator --> Rating

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff

    class User userNode
    class Orchestrator,Memory aiNode
    class YF,Tavily,FRED dataNode
    class DCF processNode
    class Ollama,Qwen3 infraNode
    class Thesis,Scenarios,Rating outputNode
```

### Why Qwen3 14B?

| Attribute | Detail |
| --- | --- |
| **Thinking mode** | Qwen3 has a built-in extended-thinking toggle (`thinking: true`) for deep multi-step reasoning |
| **Financial vocabulary** | Pre-trained on financial text including earnings reports and analyst notes |
| **Context window** | 32K tokens — sufficient to hold all tool outputs in a single synthesis pass |
| **Ollama compatibility** | `ollama pull qwen3:14b` — one command, no GGUF conversion needed |
| **Alternatives** | Llama 3.1 8B (faster, lighter), Mistral Nemo (multilingual), Phi-4 (Microsoft, efficient) |

---

## 3. Key Components and Tech Stack

| Component | Library / Service | Role |
| --- | --- | --- |
| **Agent Framework** | LangChain `langchain-core` + `langchain-ollama` | Orchestration, tool-calling, ReAct loop |
| **Local LLM Server** | Ollama | OpenAI-compatible REST API at `localhost:11434` |
| **Language Model** | Qwen3 14B (`qwen3:14b`) | Multi-step financial reasoning and thesis synthesis |
| **Financial Data** | yfinance (`yfinance`) | Stock price, revenue, FCF, margins, balance sheet |
| **News & Sentiment** | Tavily Search API | Real-time web search with relevance ranking |
| **Macro Data** | FRED API (`fredapi`) | Interest rates (DFF), CPI, GDP growth, unemployment |
| **Valuation Engine** | Custom Python | DCF model with scenario-based terminal value |
| **Memory** | LangChain `ConversationBufferMemory` | Carries context across multi-turn analysis |

### Data Flow Per Tool

```
yfinance  → Revenue growth, FCF yield, gross/operating margins, ROE, D/E ratio
Tavily    → Top-N news articles ranked by relevance, earnings summaries
FRED      → Risk-free rate (10Y Treasury), CPI for real return calc
Python    → DCF: (FCF × growth scenarios) / (WACC - g), terminal value
Qwen3     → Interprets ALL above → generates thesis, catalysts, risks, rating
```

---

## 4. How It Works — 7-Stage Pipeline

```mermaid
flowchart LR
    S1["Stage 1\n📊 Financial\nData Retrieval\nyfinance"]
    S2["Stage 2\n🔍 Financial\nHealth Eval\nGrowth + Balance"]
    S3["Stage 3\n📰 News &\nSentiment\nTavily Search"]
    S4["Stage 4\n🏭 Industry\nAnalysis\nCAGR + Disruption"]
    S5["Stage 5\n🤖 ReAct\nIntegration\nReason+Act+Observe"]
    S6["Stage 6\n📈 Multi-Scenario\nValuation\nBull/Base/Bear"]
    S7["Stage 7\n🧮 DCF\nAnchoring\nValuation Bands"]

    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7

    classDef c1 fill:#0078D4,stroke:#005A9E,color:#fff
    classDef c2 fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef c3 fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef c4 fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef c5 fill:#E81123,stroke:#B30D1A,color:#fff
    classDef c6 fill:#00B294,stroke:#007D68,color:#fff
    classDef c7 fill:#605E5C,stroke:#3B3A39,color:#fff

    class S1 c1
    class S2 c2
    class S3 c3
    class S4 c4
    class S5 c5
    class S6 c6
    class S7 c7
```

### Stage 1 — Financial Data Retrieval

**Tool:** `yfinance`\
**Principle:** Retrieve *deterministic* metrics — no LLM-generated numbers at this stage.

| Metric | yfinance Field | Purpose |
| --- | --- | --- |
| Revenue growth (3Y CAGR) | `financials.loc["Total Revenue"]` | Growth trajectory |
| Free Cash Flow | `cashflow.loc["Free Cash Flow"]` | Capital generation quality |
| Operating Margin | `financials` derived | Profitability efficiency |
| Return on Equity | `info["returnOnEquity"]` | Capital allocation |
| Debt-to-Equity | `info["debtToEquity"]` | Balance sheet risk |
| Current Ratio | `info["currentRatio"]` | Liquidity health |

### Stage 2 — Financial Health Evaluation

**Decomposed LLM reasoning** (not raw scoring) on four sub-dimensions:

- **Growth quality:** Is revenue growth accelerating or decelerating? Is FCF tracking revenue or diverging?
- **Balance sheet strength:** Debt load vs. interest coverage; covenant risk
- **Capital allocation:** ROIC vs. WACC spread; buyback vs. reinvestment split
- **Risk flags:** Negative FCF, heavy dilution, covenant triggers

### Stage 3 — News and Sentiment Integration

**Tool:** Tavily Search\
Query pattern: `"{TICKER} {company_name} earnings product regulatory 2024 2025"`

| News Category | Captured Signal |
| --- | --- |
| Earnings releases | Revenue beats/misses, guidance revisions |
| Product launches | New revenue lines, addressable market expansion |
| Competitive news | Market share shifts, pricing pressure |
| Regulatory filings | Antitrust risk, compliance burden |
| Management changes | Leadership stability, strategic pivot signals |

### Stage 4 — Industry Analysis

**Tool:** Tavily + FRED + LLM synthesis

- **CAGR estimation:** Industry revenue compound growth from analyst reports
- **Structural opportunities:** Tailwinds (AI, electrification, nearshoring, etc.)
- **Structural challenges:** Commoditization, disruption vectors, regulatory headwinds
- **Macro linkage:** FRED rate environment impact on sector valuation multiples

### Stage 5 — Agent Integration via ReAct

See [Section 5](#5-react-agent--technical-deep-dive) for full deep dive.

### Stage 6 — Multi-Scenario Generation

Instead of a single price target (false precision), three probability-weighted scenarios:

| Scenario | Growth Assumption | Margin Assumption | Probability |
| --- | --- | --- | --- |
| **Bull Case** | Accelerated growth (+20–30% vs base) | Margin expansion (+200–400 bps) | 25% |
| **Base Case** | Normalized growth (historical CAGR) | Stable margins | 50% |
| **Bear Case** | Growth deceleration (−30–50% vs base) | Margin compression | 25% |

### Stage 7 — DCF Anchoring

```
Intrinsic Value = Σ (FCF_t / (1 + WACC)^t) + Terminal Value / (1 + WACC)^n

Terminal Value = FCF_n × (1 + g) / (WACC − g)

Where:
  WACC  = risk-free rate (FRED 10Y) + beta × equity risk premium
  g     = long-term GDP growth (FRED) ≈ 2.5%
  FCF_t = scenario-adjusted free cash flow per year t
```

Output is a **valuation band** across Bull/Base/Bear, not a single number.

---

## 5. ReAct Agent — Technical Deep Dive

**ReAct = Reason → Act → Observe** — a prompting pattern that interleaves thinking with tool execution in a loop.

```mermaid
sequenceDiagram
    participant User
    participant Agent as LangChain Agent
    participant LLM as Qwen3 via Ollama
    participant Tools as Financial Tools

    User->>Agent: "Analyze NVDA for 5-year investment thesis"
    Agent->>LLM: Thought: What do I need first?
    LLM-->>Agent: Action: get_financial_data(NVDA)
    Agent->>Tools: yfinance.Ticker("NVDA")
    Tools-->>Agent: Revenue: $60B, FCF: $27B, Margins: 55%
    Agent->>LLM: Observation: Strong FCF. Next?
    LLM-->>Agent: Action: search_news(NVDA, "AI GPU competition regulatory")
    Agent->>Tools: Tavily.search(query)
    Tools-->>Agent: Export restrictions, AMD MI300X, Blackwell ramp
    Agent->>LLM: Observation: Regulatory risk notable. Next?
    LLM-->>Agent: Action: get_macro_indicators()
    Agent->>Tools: FRED API — 10Y yield, CPI
    Tools-->>Agent: Rate: 4.2%, CPI: 3.1%
    Agent->>LLM: Observation: Rate environment moderately restrictive
    LLM-->>Agent: Action: run_dcf(FCF=27B, WACC=9.5%, scenarios=[bull,base,bear])
    Agent->>Tools: Python DCF engine
    Tools-->>Agent: Bull $1,200 / Base $900 / Bear $600
    Agent->>LLM: Final synthesis: all data collected
    LLM-->>Agent: Investment thesis + catalysts + risks + rating
    Agent->>User: Structured 5-year investment report
```

### LangChain ReAct Implementation Pattern

```python
from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain.tools import Tool

# 1. Initialize local LLM
llm = ChatOllama(
    model="qwen3:14b",
    base_url="http://localhost:11434",
    temperature=0.1,        # Low temp for factual financial reasoning
    num_ctx=32768,          # Full context window
)

# 2. Define tools
tools = [
    Tool(name="get_financial_data",
         func=get_financial_data,
         description="Retrieve revenue, FCF, margins, ROE, D/E for a stock ticker"),
    Tool(name="search_news",
         func=search_news,
         description="Search recent news about a company: earnings, products, regulatory"),
    Tool(name="get_macro_indicators",
         func=get_macro_indicators,
         description="Get FRED macro data: 10Y yield, CPI, GDP growth"),
    Tool(name="run_dcf_valuation",
         func=run_dcf,
         description="Run DCF model across Bull/Base/Bear scenarios. Returns valuation bands."),
]

# 3. ReAct prompt template
react_prompt = PromptTemplate.from_template("""
You are a professional investment analyst. Use the tools to gather data, then synthesize.
Always: retrieve real data before making claims. Never invent financial numbers.

Tools: {tools}
Tool names: {tool_names}

Question: {input}
Thought: {agent_scratchpad}
""")

# 4. Create agent + executor
agent = create_react_agent(llm, tools, react_prompt)
executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,           # Shows Thought/Action/Observation loop
    max_iterations=10,      # Safety cap on tool calls
    handle_parsing_errors=True,
)

# 5. Run
result = executor.invoke({"input": "Analyze AAPL for a 5-year investment thesis"})
print(result["output"])
```

### ReAct vs Chain vs Simple LLM

| Dimension | Simple LLM call | LangChain Chain | ReAct Agent |
| --- | --- | --- | --- |
| **Data source** | Model memory only | Fixed pipeline | Dynamic tool selection |
| **Reasoning steps** | Single pass | Predetermined | Iterative, adaptive |
| **Hallucination risk** | Very high (no grounding) | Medium (fixed grounding) | Low (data-first) |
| **New information** | Training cutoff | Tool-limited | Any tool can be added |
| **Debuggability** | Black box | Partially | Full step trace |
| **When to use** | Brainstorming | ETL pipelines | Research, analysis |

---

## 6. Classic vs Local-LLM Comparison

```mermaid
flowchart LR
    subgraph Classic["Classic AI Investment Tools"]
        C1["💳 Paid API\nPer-query cost\n$0.01–$0.10 per call"]
        C2["☁️ External LLM\nData sent to vendor\nPrivacy risk"]
        C3["📦 Black Box\nNo reasoning trace\nNot auditable"]
        C4["🔒 Fixed Tools\nNo customization\nVendor-defined scope"]
        C5["📊 Single Answer\nOne price target\nFalse precision"]
        C1 --> C2 --> C3 --> C4 --> C5
    end

    subgraph Local["This System — Local LLM Agent"]
        L1["🆓 Zero Inference Cost\nOllama localhost\nNo API billing"]
        L2["🏠 Full Privacy\nData stays local\nNo transmission"]
        L3["🔍 Transparent ReAct\nEvery step logged\nFully auditable"]
        L4["🔧 Extensible Tools\nAdd SEC / FRED / custom\nAny Python function"]
        L5["📊 Scenario Range\nBull/Base/Bear bands\nProbabilistic output"]
        L1 --> L2 --> L3 --> L4 --> L5
    end

    classDef classicNode fill:#E81123,stroke:#B30D1A,color:#fff
    classDef localNode   fill:#107C10,stroke:#0A5C0A,color:#fff

    class C1,C2,C3,C4,C5 classicNode
    class L1,L2,L3,L4,L5 localNode
```

| Dimension | Commercial AI Tools (Bloomberg GPT, Perplexity Finance) | This Local Agent |
| --- | --- | --- |
| **Cost** | $0.01–$0.10 per query; subscription fees | $0 (local inference) |
| **Data privacy** | Portfolio sent to vendor LLM | All data stays on-premise |
| **Reasoning transparency** | Black-box output | Full ReAct trace logged |
| **Data freshness** | Training cutoff or vendor-controlled | Live API: yfinance + Tavily |
| **Customizability** | Locked to vendor features | Add any Python tool |
| **Valuation method** | Vendor-defined (often hidden) | Explicit DCF with your WACC |
| **Output format** | Fixed templates | Configurable prompt templates |
| **Arithmetic accuracy** | LLM-generated numbers (risky) | Deterministic Python calculations |
| **Model choice** | Vendor-selected | Any Ollama model |
| **Latency** | 2–10 sec API round-trip | 5–30 sec local (GPU-dependent) |
| **Hardware needed** | None | 16 GB RAM for 14B at Q4 |
| **SEC filing support** | Partial (vendor) | Extensible via RAG + LlamaIndex |

**Use Local Agent when:** Privacy matters, cost at scale is a concern, you want full control over the valuation model.\
**Use Commercial tools when:** You need maximum accuracy on short-term price prediction, have no GPU, or need Bloomberg Terminal integration.

---

## 7. Hallucination Prevention Strategy

The three-layer defense against LLM fabrication in financial contexts:

```mermaid
flowchart TD
    Threat["⚠️ Hallucination Risk\nLLM invents financial numbers\nor plausible-sounding false facts"]

    subgraph Layer1["Layer 1 — Data Grounding"]
        D1["All metrics from yfinance API\nRevenue, FCF, margins — live data"]
        D2["All news from Tavily Search\nReal articles, not model memory"]
        D3["All macro from FRED API\nOfficial Fed / BLS data"]
    end

    subgraph Layer2["Layer 2 — Deterministic Calculation"]
        C1["Python DCF engine\nNo LLM arithmetic\nExplicit WACC / FCF / terminal value"]
        C2["Revenue CAGR calculated\nin Python, not described by LLM"]
        C3["Ratio calculations\nD/E, ROE, current ratio\nall from yfinance fields"]
    end

    subgraph Layer3["Layer 3 — Transparent Reasoning"]
        R1["ReAct loop logged\nEvery Thought/Action/Observation visible"]
        R2["System prompt enforces\n'Never state a number you did not retrieve'"]
        R3["Source citation in output\nEach claim tagged to tool that provided data"]
    end

    Output["✅ Grounded Investment Thesis\nAll claims sourced to APIs\nAll math deterministic"]

    Threat --> Layer1 --> Layer2 --> Layer3 --> Output

    classDef threatNode  fill:#E81123,stroke:#B30D1A,color:#fff
    classDef layer1Node  fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef layer2Node  fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef layer3Node  fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff

    class Threat threatNode
    class D1,D2,D3 layer1Node
    class C1,C2,C3 layer2Node
    class R1,R2,R3 layer3Node
    class Output outputNode
```

### System Prompt Engineering for Grounding

```python
SYSTEM_PROMPT = """
You are a professional investment analyst with CFA-level expertise.

MANDATORY RULES:
1. NEVER state a financial metric (revenue, FCF, margin, price) that you did not 
   receive from a tool call in this conversation.
2. ALWAYS call get_financial_data BEFORE making any quantitative claims.
3. ALWAYS call run_dcf_valuation to produce price targets — never estimate them.
4. If a tool call fails, state: "Data unavailable — qualitative analysis only."
5. Distinguish FACT (from API) from JUDGMENT (your synthesis) using prefixes:
   - "Data shows: [metric from API]"
   - "Assessment: [your interpretation]"
"""
```

---

## 8. Security and Governance

### Data Privacy

| Control | Implementation |
| --- | --- |
| **On-premise inference** | Ollama runs at `localhost:11434` — no outbound LLM traffic |
| **API key isolation** | Tavily + FRED keys in `.env` — never hardcoded, never logged |
| **No persistent storage** | Agent memory is in-process only — no DB, no cloud sync |
| **Network isolation** | Can run fully air-gapped if Ollama model pre-pulled |

### Responsible AI Controls

| Risk | Mitigation |
| --- | --- |
| **Financial advice misuse** | Explicit disclaimer in output: "Analytical framework, not investment advice" |
| **Stale data** | All API calls made at query time — no caching beyond conversation |
| **Overconfidence** | Three-scenario output with explicit probability weights prevents single-answer bias |
| **Arithmetic errors** | All calculations delegated to Python — LLM never performs math |
| **Prompt injection** | System prompt locked; user input sanitized before tool calls |

### Compliance Notes

- This system produces **analytical output**, not regulated financial advice
- Output should be reviewed by a licensed financial advisor before acting
- FRED and yfinance data are public/open — no licensing concerns
- Tavily API usage subject to Tavily ToS (fair use for research)

---

## 9. Getting Started

### Prerequisites

```bash
# 1. Install Ollama
brew install ollama          # macOS
# or: curl -fsSL https://ollama.com/install.sh | sh  # Linux

# 2. Pull Qwen3 14B
ollama pull qwen3:14b

# 3. Verify Ollama is running
ollama serve &
curl http://localhost:11434/api/tags

# 4. Install Python dependencies
pip install langchain langchain-ollama langchain-community \
            yfinance fredapi tavily-python python-dotenv
```

### Environment Setup

```bash
# .env
TAVILY_API_KEY=tvly-xxxxxxxxxxxx
FRED_API_KEY=your_fred_api_key_here
OLLAMA_BASE_URL=http://localhost:11434
```

### Core Implementation

```python
import os
import yfinance as yf
from fredapi import Fred
from tavily import TavilyClient
from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain.tools import Tool
from dotenv import load_dotenv

load_dotenv()

# --- Tool Implementations ---

def get_financial_data(ticker: str) -> dict:
    """Retrieve key financial metrics from yfinance."""
    t = yf.Ticker(ticker.upper())
    info = t.info
    return {
        "ticker": ticker.upper(),
        "revenue_ttm": info.get("totalRevenue"),
        "gross_margin": info.get("grossMargins"),
        "operating_margin": info.get("operatingMargins"),
        "roe": info.get("returnOnEquity"),
        "debt_to_equity": info.get("debtToEquity"),
        "free_cashflow": info.get("freeCashflow"),
        "current_ratio": info.get("currentRatio"),
        "market_cap": info.get("marketCap"),
        "pe_ratio": info.get("trailingPE"),
        "sector": info.get("sector"),
        "industry": info.get("industry"),
    }

def search_news(query: str) -> str:
    """Search recent news via Tavily."""
    client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    results = client.search(query=query, max_results=5, search_depth="advanced")
    summaries = [f"- {r['title']}: {r['content'][:300]}" for r in results["results"]]
    return "\n".join(summaries)

def get_macro_indicators(_: str = "") -> dict:
    """Fetch key macro indicators from FRED."""
    fred = Fred(api_key=os.getenv("FRED_API_KEY"))
    return {
        "fed_funds_rate": float(fred.get_series("DFF").iloc[-1]),
        "10y_treasury": float(fred.get_series("DGS10").dropna().iloc[-1]),
        "cpi_yoy": float(fred.get_series("CPIAUCSL").pct_change(12).iloc[-1] * 100),
        "gdp_growth": float(fred.get_series("GDPC1").pct_change(4).iloc[-1] * 100),
    }

def run_dcf(params: str) -> str:
    """Run DCF across Bull/Base/Bear scenarios. Input: 'FCF=27B,WACC=9.5'"""
    # Parse simple string input from LLM
    import re
    fcf_match = re.search(r"FCF=(\d+\.?\d*)", params)
    wacc_match = re.search(r"WACC=(\d+\.?\d*)", params)
    fcf = float(fcf_match.group(1)) * 1e9 if fcf_match else 10e9
    wacc = float(wacc_match.group(1)) / 100 if wacc_match else 0.10

    scenarios = {
        "Bull":  {"growth": 0.20, "terminal_g": 0.03, "prob": 0.25},
        "Base":  {"growth": 0.12, "terminal_g": 0.025, "prob": 0.50},
        "Bear":  {"growth": 0.05, "terminal_g": 0.02, "prob": 0.25},
    }
    results = {}
    for name, s in scenarios.items():
        pv = sum(fcf * (1 + s["growth"])**t / (1 + wacc)**t for t in range(1, 6))
        terminal = (fcf * (1 + s["growth"])**5 * (1 + s["terminal_g"])
                    / (wacc - s["terminal_g"]) / (1 + wacc)**5)
        results[name] = round((pv + terminal) / 1e9, 1)
    return str(results)

# --- Agent Setup ---

llm = ChatOllama(model="qwen3:14b", base_url="http://localhost:11434", temperature=0.1)

tools = [
    Tool("get_financial_data", get_financial_data,
         "Get revenue, FCF, margins, ROE, D/E for a ticker. Input: ticker symbol"),
    Tool("search_news", search_news,
         "Search recent news for a company. Input: 'TICKER company earnings regulatory'"),
    Tool("get_macro_indicators", get_macro_indicators,
         "Get FRED macro: fed funds rate, 10Y yield, CPI, GDP. Input: empty string"),
    Tool("run_dcf_valuation", run_dcf,
         "DCF valuation. Input: 'FCF=27B,WACC=9.5' — returns Bull/Base/Bear values in $B"),
]

react_prompt = PromptTemplate.from_template("""
You are a CFA-level investment analyst. Use tools to gather data before making claims.
NEVER invent financial numbers — always retrieve them via tools.

Tools available: {tools}
Tool names: {tool_names}

Produce a structured 5-year investment thesis: financial health, catalysts, risks,
valuation scenarios, and a final rating (Strong Buy / Buy / Hold / Sell).

Question: {input}
{agent_scratchpad}
""")

agent = create_react_agent(llm, tools, react_prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True, max_iterations=12,
                         handle_parsing_errors=True)

if __name__ == "__main__":
    ticker = input("Enter ticker to analyze: ").strip().upper()
    result = executor.invoke({"input": f"Analyze {ticker} for a 5-year investment thesis"})
    print("\n" + "="*60)
    print(result["output"])
```

### Planned Multi-Agent Architecture

```python
# Future: supervisor + specialist agents
from langchain.agents import create_openai_tools_agent

financial_analyst  = create_react_agent(llm, [get_financial_data, run_dcf], ...)
news_researcher    = create_react_agent(llm, [search_news], ...)
risk_assessor      = create_react_agent(llm, [get_macro_indicators], ...)
supervisor         = create_react_agent(llm, [financial_analyst, news_researcher,
                                              risk_assessor], ...)
```

### Learning Resources

| Type | Resource |
| --- | --- |
| **Docs** | [LangChain Agents](https://python.langchain.com/docs/concepts/agents/) |
| **Docs** | [Ollama Model Library](https://ollama.com/library/qwen3) |
| **Docs** | [yfinance Reference](https://ranaroussi.github.io/yfinance/) |
| **Docs** | [FRED API Docs](https://fred.stlouisfed.org/docs/api/fred/) |
| **Docs** | [Tavily Search API](https://docs.tavily.com/) |
| **Paper** | [ReAct: Synergizing Reasoning and Acting in LLMs](https://arxiv.org/abs/2210.03629) |
| **Code** | Original Medium article by Shahrukh Akhter |

---

## 10. Interview Q&A Cheatsheet

**Q: What is the ReAct pattern and why is it used for financial analysis?**

> ReAct (Reason + Act) is an LLM prompting pattern that interleaves explicit reasoning steps with tool calls. Each iteration produces a Thought (what to do next), an Action (tool call), and an Observation (tool result), which are fed back into the LLM. For financial analysis, this is critical because it forces the model to *retrieve before reasoning*, preventing hallucination of financial metrics and making every conclusion traceable to a concrete data source.

**Q: Why use Ollama + Qwen3 instead of OpenAI GPT-4 for this use case?**

> Three reasons: (1) **Cost** — local inference has zero per-token cost; at scale (hundreds of tickers) GPT-4 would cost thousands of dollars monthly. (2) **Privacy** — portfolio positions and financial queries never leave the machine, which is critical in fund management contexts. (3) **Control** — the analyst can tune the model's system prompt, context window, and temperature without vendor restrictions. Qwen3 14B specifically offers extended thinking mode, making it strong at multi-step financial reasoning.

**Q: How does this system prevent the LLM from hallucinating financial numbers?**

> Three-layer defense: (1) All quantitative data is retrieved via APIs (yfinance, FRED) before the LLM sees it — the LLM reads retrieved numbers, it doesn't generate them. (2) All arithmetic (CAGR, DCF, ratio calculations) is delegated to Python code, not the LLM. (3) The system prompt explicitly instructs the model "never state a metric you did not receive from a tool call," and the ReAct loop logs every data source, making outputs auditable.

**Q: Why does the system produce Bull/Base/Bear scenarios instead of a single price target?**

> A single price target implies false precision — stock prices depend on outcomes that are genuinely probabilistic. The three-scenario DCF approach (Bull 25%, Base 50%, Bear 25% probability weights) produces a valuation band that reflects uncertainty honestly. Analysts can weight the scenarios differently based on their macro view, and the system shows sensitivity to growth and margin assumptions, which is more useful for risk management than a single number.

**Q: What is yfinance and what are its limitations for this use case?**

> yfinance is an open-source Python wrapper around Yahoo Finance's unofficial API. It provides historical price data, income statements, balance sheets, and cash flow statements. Limitations: (1) Data can lag official filings by hours to days; (2) Some international tickers have incomplete data; (3) The API is unofficial and can break without notice; (4) Intraday granularity is limited. For production use, replace with Bloomberg API, Refinitiv, or FactSet for guaranteed data quality and SLA coverage.

**Q: How would you extend this system to analyze 10-K SEC filings?**

> Add a RAG (Retrieval-Augmented Generation) layer using LlamaIndex or LangChain's document loaders. Pipeline: (1) Download 10-K PDFs from SEC EDGAR API (`https://efts.sec.gov/LATEST/search-index?q={ticker}&dateRange=custom`); (2) Chunk with a `RecursiveCharacterTextSplitter`; (3) Embed with a local model (e.g., `nomic-embed-text` via Ollama); (4) Store in ChromaDB or FAISS; (5) Add a `retrieval_tool` to the agent that queries this vector store. The LLM can then ask "What does the 10-K say about China revenue exposure?" and get exact quoted passages.

**Q: What is the difference between LangChain Chains and LangChain Agents?**

> A **Chain** is a fixed, predetermined sequence of LLM calls and tool invocations — the developer defines exactly what runs in what order. An **Agent** uses the LLM itself to *decide* which tools to call, in what order, and when to stop, based on the current state of the conversation. Chains are predictable and fast; agents are adaptive and can handle novel situations. For investment research — where you don't know ahead of time whether a company needs more news search or more DCF sensitivity analysis — an agent is the right choice.

**Q: How would you scale this to a production fund management system?**

> Five changes for production: (1) Replace Ollama with a self-hosted vLLM cluster for concurrent requests; (2) Add a message queue (Celery + Redis) to batch ticker analyses asynchronously; (3) Replace yfinance with a licensed data vendor (Bloomberg Terminal API); (4) Persist agent outputs to a structured DB (PostgreSQL) for audit and backtesting; (5) Add a human-in-the-loop review step where a licensed analyst approves outputs before they reach portfolio managers — required by most financial regulations.

---

*Sources: [Shahrukh Akhter — Medium, June 2026](https://medium.com/@shahrukh.akhter486/how-i-built-a-langchain-powered-investment-research-agent-using-ollama-qwen3-financial-apis-and-1c927e9fa7e3) | Enriched with LangChain agent architecture, ReAct pattern, DCF methodology, and financial AI domain knowledge | Last Updated: July 2026*

---

## Source: `consolidated\Redis-for-AI-Agents.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Redis for AI Agents

> **Source:** [YouTube — Redis for AI Agents](https://www.youtube.com/watch?v=qhsVMiBjxM0)**Channel/Event:** Redis **Topic:** Redis, AI Agents, Vector Search, Semantic Caching, Agent Memory, RAG, LangGraph, Context Engine **Key Claim:** Redis sub-millisecond in-memory architecture is the purpose-built foundation for production AI agents at scale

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

Redis for AI Agents positions Redis as the real-time infrastructure backbone for agentic systems — providing fast vector search, persistent two-tier memory, semantic caching, and live data synchronization in a single platform. Unlike traditional databases, Redis is purpose-built for the speed and structure that AI agents demand: sub-millisecond reads/writes that prevent latency compounding across multi-step agent pipelines. The **Redis Context Engine (Redis Iris)** unifies four managed services — LangCache, Agent Memory, Context Retriever, and Data Integration — that together give agents fresh, relevant, governed context at inference time. The result is agents that are faster, cheaper to run, and capable of maintaining consistent memory across sessions at production scale.

---

## 2. Problem Statement

AI agents fail in production for predictable infrastructure reasons: data is fragmented across systems, memory is lost between sessions, LLM API costs spiral with repeated queries, and latency compounds at every step in a multi-agent pipeline.

### Classic Approach Pain Points

| Problem | Impact |
| --- | --- |
| No persistent memory | Agent forgets context between sessions; users repeat themselves |
| Repeated LLM calls for similar queries | Cost spirals; "How do I reset my password?" hits the LLM 10,000× |
| Fragmented data across Snowflake, Oracle, Postgres | Agent cannot access live business data reliably |
| High latency at each hop | Multi-step pipeline: 5 hops × 200ms = 1s minimum; degrades UX |
| No governed tool access | Agents hallucinate answers when business data is inaccessible |
| Vector DB separate from app DB | Extra network hop, operational complexity, stale data |

> **Key Insight:** "Latency is not additive in agentic systems — it is multiplicative. Design for real-time from step one."

---

## 3. Core Concepts

### AI Agent

An individual actor that completes a specific task using a GenAI model. It can decide which steps to take, call external tools, and evaluate intermediary results before returning output — not just respond to a single prompt.

### Agentic System

Multiple agents or components working together, orchestrated by frameworks like LangGraph, AutoGen, or CrewAI. Decomposes complex tasks into component pieces for better control and output quality.

### RAG (Retrieval Augmented Generation)

Technique where unstructured/structured data is converted to vector embeddings capturing semantic meaning, stored in a vector database, then retrieved to ground and augment LLM responses with factual context.

### Semantic Caching

Storing LLM responses keyed by semantic similarity rather than exact string match. When a new query is semantically close to a cached query, the stored response is returned — bypassing the LLM entirely. Can reduce LLM API costs by up to 90%.

### Context Engineering

The discipline of designing exactly what an LLM receives at inference time — including four core operations: retrieval, compression, formatting, and freshness. Redis provides the infrastructure for all four operations.

### Two-Tier Agent Memory

- **Short-term (session) memory**: Stores task-duration info (user inputs, tool call results) for fast retrieval within a session
- **Long-term (persistent) memory**: Survives across sessions — retains user preferences, past queries, evolving objectives

---

## 4. Architecture

### High-Level Agent Infrastructure

```mermaid
flowchart TD
    User(["👤 User / Trigger"])

    subgraph Orchestration ["Orchestration Layer"]
        Orch["LangGraph / AutoGen\nCrewAI / Semantic Kernel"]
    end

    subgraph AgentCore ["Agent Core"]
        LLM["LLM\n(OpenAI / Anthropic / Llama)"]
        Tools["Tool Calls\n(Search / APIs / DBs)"]
        SemCache["Semantic Cache\n(LangCache)"]
        LLM --> SemCache
    end

    subgraph ContextEngine ["Redis Context Engine (Redis Iris)"]
        AgentMem["Agent Memory\n(Short-term + Long-term)"]
        VectorDB["Vector Search\n(KNN / Range / Filtered)"]
        CtxRetriever["Context Retriever\n(Governed Business Tools)"]
        RDI["Data Integration\n(CDC — Live Sync)"]
    end

    subgraph DataSources ["External Data Sources"]
        RDBMS["Relational DBs\n(Postgres / Oracle / MySQL)"]
        Cloud["Cloud DW\n(Snowflake / Databricks)"]
        EmbedModels["Embedding Models\n(OpenAI / Cohere / HuggingFace)"]
    end

    subgraph Infra ["Scale & Ops"]
        Hosting["Cloud Hosting\n(AWS / Azure / GCP)"]
        LLMOps["LLMOps\n(LangSmith / MLflow)"]
        RedisCloud["Redis Cloud / Redis Flex"]
    end

    User --> Orchestration
    Orchestration --> AgentCore
    AgentCore --> ContextEngine
    ContextEngine --> DataSources
    DataSources -->|"CDC Real-time Sync"| RDI
    RDI --> VectorDB
    AgentCore --> Infra
    ContextEngine --> Infra

    style User fill:#0078D4,color:#fff,stroke:none
    style ContextEngine fill:#EFF6FC,stroke:#0078D4
    style AgentCore fill:#FFF4CE,stroke:#D83B01
    style Orchestration fill:#DFF6DD,stroke:#107C10
    style DataSources fill:#F3F2F1,stroke:#5C2D91
    style Infra fill:#F3F2F1,stroke:#5C2D91
```

### Redis Context Engine (Redis Iris) — Internal

```mermaid
flowchart LR
    Agent(["🤖 AI Agent"])

    LangCache["LangCache\nSemantic Caching"]
    AgMem["Agent Memory\nShort + Long Term"]
    CtxRet["Context Retriever\nGoverned Tools"]
    DI["Data Integration\nCDC Sync"]

    PrimaryDB["Primary DB\n(Postgres / MySQL)"]
    LLM["LLM API\n(OpenAI / Anthropic)"]

    Agent -->|"Similar query?"| LangCache
    LangCache -->|"Cache hit → skip LLM"| Agent
    LangCache -->|"Cache miss"| LLM
    LLM -->|"Response cached"| LangCache

    Agent -->|"Store / recall memory"| AgMem
    Agent -->|"Query business data"| CtxRet
    PrimaryDB -->|"Change Data Capture"| DI
    DI -->|"Live sync"| CtxRet

    style Agent fill:#0078D4,color:#fff,stroke:none
    style LangCache fill:#5C2D91,color:#fff
    style AgMem fill:#5C2D91,color:#fff
    style CtxRet fill:#5C2D91,color:#fff
    style DI fill:#5C2D91,color:#fff
    style LLM fill:#D83B01,color:#fff
    style PrimaryDB fill:#107C10,color:#fff
```

---

## 5. Key Components

| Component | Service / Tool | Role |
| --- | --- | --- |
| **Redis Iris** | Context Engine (managed) | Unified real-time context platform for AI agents |
| **LangCache** | Context Engine — Semantic Cache | Reduce LLM API costs; reuse cached responses for semantically similar prompts |
| **Agent Memory** | Context Engine — Memory | Two-tier persistent memory (session + long-term) via REST API and Python SDK |
| **Context Retriever** | Context Engine — Data Access | Expose business data as governed tools agents can reliably query |
| **Data Integration (RDI)** | Context Engine — CDC | Keep Redis Cloud in sync with primary relational DB via Change Data Capture |
| **Redis Vector Search** | Core Redis Feature | KNN and range vector search over embeddings stored in Hash or JSON documents |
| **Redis Flex** | Redis Cloud tier | Tiered RAM+SSD storage — more data at lower cost for less-frequently-accessed items |
| **Redis as Feature Store** | Core Redis Feature | Real-time ML feature pipeline for apps and agents |
| **Pub/Sub & Streams** | Core Redis Feature | Event-driven messaging and real-time data pipelines between agent components |

### LangCache — Semantic Caching Detail

- Stores LLM responses indexed by vector embedding of the query
- On new query: compute embedding → search cache → if similarity &gt; threshold, return cached response
- Threshold tunable per use case (stricter for factual queries, looser for support FAQs)
- Can cut LLM API costs by up to 90% for repetitive workloads

### Agent Memory — Two-Tier Detail

- **Session memory**: fast Redis Hash/JSON storage; expires at session end; holds tool call results, intermediate steps
- **Long-term memory**: persisted with configurable TTL or indefinitely; holds preferences, historical summaries, user profile
- Accessible via REST API (any language) or Python SDK
- Supports configurable memory strategies: discrete, summary, preferences, custom

### Context Retriever — Governed Access Detail

- Business data defined as typed tools once; reused across all agents
- Prevents hallucination by giving agents structured, verified access to live data
- Tools defined with schema → agents call them reliably without ad-hoc SQL or API calls

---

## 6. How It Works — Step by Step

```mermaid
sequenceDiagram
    participant U as User
    participant O as Orchestrator
    participant A as Agent
    participant LC as LangCache
    participant AM as Agent Memory
    participant CR as Context Retriever
    participant LLM as LLM API
    participant VDB as Redis Vector DB

    U->>O: Send query / trigger task
    O->>A: Dispatch agent with instructions
    A->>AM: Recall long-term memory (preferences, history)
    AM-->>A: Return relevant memory context
    A->>CR: Query governed business tool
    CR-->>A: Return structured business data
    A->>VDB: Vector search for relevant documents
    VDB-->>A: Return top-k semantically similar chunks
    A->>LC: Check semantic cache for similar LLM call
    LC-->>A: Cache HIT → return cached response
    alt Cache MISS
        A->>LLM: Call LLM with full context
        LLM-->>A: Generate response
        A->>LC: Store response in semantic cache
    end
    A->>AM: Store new memory (session + long-term update)
    A-->>O: Return result
    O-->>U: Final response
```

**Step-by-step explanation:**

1. **User triggers** an agent task via orchestration layer (LangGraph, AutoGen, CrewAI)
2. **Agent recalls long-term memory** from Redis Agent Memory — user preferences, past interactions
3. **Context Retriever** provides live, governed business data — no hallucination, no stale data
4. **Vector search** retrieves semantically relevant document chunks from Redis Vector DB for RAG
5. **Semantic cache check** via LangCache — if similar query was answered before, skip LLM call entirely
6. On cache miss, **LLM is called** with the assembled context (memory + retrieval + business data)
7. **Response is cached** in LangCache for future similar queries
8. **Memory is updated** — session memory for this interaction, long-term memory updated with new facts
9. **Result returned** through orchestrator to user

---

## 7. Comparison Table

| Dimension | Traditional App / Chatbot | Redis-Powered AI Agent |
| --- | --- | --- |
| Memory across sessions | None — stateless | Persistent two-tier memory (session + long-term) |
| LLM cost per repeated query | Full LLM call every time | Semantic cache hit — $0 LLM cost |
| Access to business data | Manual API integrations; often stale | Context Retriever with CDC-synced live data |
| Vector search latency | 50–500ms (external vector DB) | Sub-millisecond (in-memory, co-located) |
| Agent framework support | Custom per-framework glue code | Native integrations: LangGraph, LlamaIndex, AutoGen, Semantic Kernel |
| Operational complexity | Separate vector DB + cache + DB + message queue | Single Redis platform covers all |
| Scalability | Independent scaling per component | Redis Cluster + Redis Flex for unified scale |
| Data freshness | Batch syncs; potentially hours stale | Change Data Capture — near real-time |
| Memory strategy | Hardcoded or none | Configurable: discrete, summary, preferences, custom |

---

## 8. Code Examples

### Python — Vector Search with redis-py

```python
import redis
import numpy as np
from redis.commands.search.field import VectorField, TextField
from redis.commands.search.query import Query
from redis.commands.search.indexDefinition import IndexDefinition, IndexType

r = redis.Redis(host="localhost", port=6379, decode_responses=False)

# Create a vector index (HNSW for production, FLAT for small datasets)
schema = [
    TextField("content"),
    VectorField(
        "embedding",
        "HNSW",
        {
            "TYPE": "FLOAT32",
            "DIM": 1536,           # OpenAI text-embedding-ada-002 dimension
            "DISTANCE_METRIC": "COSINE",
            "M": 16,               # Number of connections per layer
            "EF_CONSTRUCTION": 200 # Build-time accuracy/speed tradeoff
        }
    )
]

r.ft("doc_index").create_index(
    schema,
    definition=IndexDefinition(prefix=["doc:"], index_type=IndexType.HASH)
)

# Store a document with its embedding
def store_document(doc_id: str, content: str, embedding: list[float]):
    r.hset(f"doc:{doc_id}", mapping={
        "content": content,
        "embedding": np.array(embedding, dtype=np.float32).tobytes()
    })

# KNN vector search — find top 5 semantically similar documents
def vector_search(query_embedding: list[float], k: int = 5):
    query_bytes = np.array(query_embedding, dtype=np.float32).tobytes()
    q = (
        Query(f"*=>[KNN {k} @embedding $vec AS score]")
        .sort_by("score")
        .return_fields("content", "score")
        .dialect(2)
    )
    results = r.ft("doc_index").search(q, query_params={"vec": query_bytes})
    return [(doc.content, float(doc.score)) for doc in results.docs]
```

### Python — Semantic Caching with LangCache (REST API)

```python
import httpx
import hashlib

LANGCACHE_URL = "https://your-redis-cloud.redis.io/langcache/v1"
HEADERS = {"Authorization": "Bearer <api-key>", "Content-Type": "application/json"}

async def cached_llm_call(prompt: str, call_llm_fn, similarity_threshold: float = 0.95):
    # Check cache
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{LANGCACHE_URL}/search",
            headers=HEADERS,
            json={"prompt": prompt, "threshold": similarity_threshold}
        )
        result = resp.json()

    if result.get("hit"):
        return result["response"]  # Return cached response

    # Cache miss — call LLM
    llm_response = await call_llm_fn(prompt)

    # Store in cache
    async with httpx.AsyncClient() as client:
        await client.post(
            f"{LANGCACHE_URL}/store",
            headers=HEADERS,
            json={"prompt": prompt, "response": llm_response}
        )

    return llm_response
```

### Python — Agent Memory (REST API)

```python
import httpx

AGENT_MEMORY_URL = "https://your-redis-cloud.redis.io/agent-memory/v1"
HEADERS = {"Authorization": "Bearer <api-key>", "Content-Type": "application/json"}

async def save_session_memory(session_id: str, key: str, value: str):
    async with httpx.AsyncClient() as client:
        await client.post(
            f"{AGENT_MEMORY_URL}/session/{session_id}",
            headers=HEADERS,
            json={"key": key, "value": value, "ttl": 3600}  # expires in 1 hour
        )

async def save_long_term_memory(user_id: str, memory: dict):
    async with httpx.AsyncClient() as client:
        await client.post(
            f"{AGENT_MEMORY_URL}/long-term/{user_id}",
            headers=HEADERS,
            json=memory  # e.g., {"preference": "dark mode", "last_product": "Redis Cloud"}
        )

async def recall_memory(user_id: str, query: str):
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{AGENT_MEMORY_URL}/long-term/{user_id}/search",
            headers=HEADERS,
            params={"q": query, "k": 5}
        )
        return resp.json()["memories"]
```

### Python — LangGraph Agent with Redis Memory

```python
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.redis import RedisSaver

# Redis-backed checkpointer for LangGraph — persists agent state
checkpointer = RedisSaver.from_conn_string("redis://localhost:6379")

def build_agent_graph():
    graph = StateGraph(AgentState)
    graph.add_node("reason", reason_node)
    graph.add_node("act", act_node)
    graph.add_node("observe", observe_node)
    graph.add_edge("reason", "act")
    graph.add_edge("act", "observe")
    graph.add_conditional_edges("observe", should_continue, {"continue": "reason", "end": END})
    graph.set_entry_point("reason")
    return graph.compile(checkpointer=checkpointer)

# Thread ID = session — Redis stores the full agent state across invocations
agent = build_agent_graph()
config = {"configurable": {"thread_id": "user-42-session-001"}}
result = agent.invoke({"messages": [("user", "Book a flight to London")]}, config=config)
```

### Install / Setup

```bash
# Redis Stack (local dev — includes vector search modules)
docker run -d --name redis-stack -p 6379:6379 redis/redis-stack:latest

# Python dependencies
pip install redis numpy openai langchain langchain-redis langgraph

# Verify connection
redis-cli ping  # → PONG
redis-cli FT._LIST  # → shows available search indexes
```

---

## 9. Configuration Reference

### Vector Index Parameters (HNSW)

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `TYPE` | string | `FLOAT32` | Vector data type: `FLOAT32` or `FLOAT64` |
| `DIM` | int | required | Embedding dimension (e.g., 1536 for OpenAI ada-002, 3072 for text-embedding-3-large) |
| `DISTANCE_METRIC` | string | `COSINE` | `COSINE`, `L2`, or `IP` (inner product) |
| `M` | int | `16` | Max connections per HNSW node — higher = better recall, more memory |
| `EF_CONSTRUCTION` | int | `200` | Build-time accuracy/speed tradeoff — higher = better index quality |
| `EF_RUNTIME` | int | `10` | Query-time accuracy/speed tradeoff — override per query |
| `INITIAL_CAP` | int | `1000` | Pre-allocated capacity — set to expected dataset size |

### Vector Index Parameters (FLAT — for small datasets)

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `TYPE` | string | `FLOAT32` | Vector data type |
| `DIM` | int | required | Embedding dimension |
| `DISTANCE_METRIC` | string | `COSINE` | Distance metric |
| `BLOCK_SIZE` | int | `1024` | Internal block size for FLAT index |

### LangCache Threshold Guide

| Use Case | Recommended Threshold | Rationale |
| --- | --- | --- |
| Customer support FAQs | 0.90 | High repetition; loose match acceptable |
| Factual Q&A | 0.97 | Strict — wrong cached answer is worse than LLM call |
| Product descriptions | 0.92 | Moderate; similar products get similar answers |
| Code generation | 0.99 | Code must be exact; almost never reuse |

---

## 10. Best Practices

### Memory Design

- ✅ Use session memory for within-task state (tool results, intermediate reasoning)
- ✅ Use long-term memory for user profile, preferences, historical summaries
- ✅ Set TTL on session memory to auto-expire (e.g., 1–24 hours)
- ❌ Don't store raw full conversation in long-term memory — summarize first
- ❌ Don't use a single memory namespace across all users — always scope to user/session ID

### Vector Search

- ✅ Use HNSW for production (&gt;10k vectors) — much faster query than FLAT
- ✅ Add metadata filters alongside vector search to narrow results (e.g., `@category:{finance}`)
- ✅ Pre-allocate `INITIAL_CAP` to dataset size to avoid index rebuilds
- ❌ Don't store raw text and embeddings in separate databases — co-locate in Redis for single-hop retrieval
- ❌ Don't use COSINE distance for inner-product-optimized models (e.g., OpenAI text-embedding-3 models work best with `IP`)

### Semantic Caching

- ✅ Cache at the semantic layer, not the exact string layer
- ✅ Tune similarity threshold per use case — stricter for factual, looser for general
- ✅ Monitor cache hit rate in production — target &gt;40% for support/FAQ workloads
- ❌ Don't cache personalized or time-sensitive responses (e.g., "what's my account balance?")
- ❌ Don't set cache TTL too long for fast-changing domains (e.g., pricing, news)

### Latency

- ✅ Design for sub-millisecond from the start — latency compounds in multi-agent pipelines
- ✅ Use Redis co-located with compute (same VPC/region) — eliminates cross-region round trips
- ✅ Pipeline Redis commands in batches where possible
- ❌ Don't add a separate vector database when Redis already handles vector search — unnecessary hop
- ❌ Don't use synchronous blocking calls inside async agent loops

---

## 11. Interview Talking Points

### "Why use Redis specifically for AI agents rather than a dedicated vector database?"

> Redis eliminates the architectural complexity of maintaining a separate vector database, cache, session store, and message broker. In agentic systems, latency compounds across every hop — a dedicated vector DB adds a network round trip on every retrieval step. Redis runs in-memory and can co-locate vector embeddings with session state and cached responses, achieving sub-millisecond reads. It also supports metadata filtering alongside vector search in a single query, which purpose-built vector databases often handle poorly. The operational simplicity of a single platform that handles all agent memory needs is also a significant advantage in production.

### "Explain the difference between short-term and long-term agent memory and how Redis implements both."

> Short-term (session) memory holds within-task state: the current user input, tool call results, intermediate reasoning steps. It exists for the duration of a session and is typically keyed by session ID with a TTL. Long-term memory persists across sessions — it stores user preferences, historical summaries, and evolving objectives. Redis implements both in the same platform: session memory uses Redis Hashes or JSON with key expiry, while long-term memory uses vector-indexed storage that supports semantic search to retrieve relevant past interactions. Redis Agent Memory (part of the Context Engine) provides a unified REST API and Python SDK over both tiers.

### "What is semantic caching and what's the business case for it?"

> Semantic caching stores LLM responses indexed by the vector embedding of the prompt rather than the exact string. When a new query arrives, its embedding is compared against cached entries; if similarity exceeds a threshold, the cached response is returned without calling the LLM. The business case is significant: in workloads with repetitive queries — customer support, internal help desks, FAQ bots — a large fraction of queries are semantically equivalent ("How do I reset my password?" vs "I forgot my password, what do I do?"). Redis LangCache can reduce LLM API costs by up to 90% for these workloads while also improving response latency since cache hits are sub-millisecond vs. LLM calls that take 1–3 seconds.

### "How does the Context Retriever solve the hallucination problem in agentic systems?"

> Hallucination in agents often occurs not because the LLM is wrong, but because it lacks access to current, specific business data and resorts to generating plausible-sounding answers. The Context Retriever addresses this by exposing business data as typed, governed tools that agents can call reliably. Data is defined once with a schema and kept live through Change Data Capture (Data Integration / RDI). Agents never make ad-hoc SQL queries or raw API calls — they call the defined tool, which returns structured, validated data. This eliminates the gap between what the LLM knows and what the business actually knows, replacing hallucination with grounded retrieval.

### "How does Redis support multi-agent orchestration frameworks like LangGraph?"

> Redis integrates natively with LangGraph through the `RedisSaver` checkpointer, which persists the full agent graph state (messages, intermediate outputs, current node) to Redis after every step. This enables stateful, resumable agent workflows: if a multi-agent pipeline fails mid-execution, the state is preserved and can be resumed from the last checkpoint. Cross-thread memory allows agents in the same workflow to share persistent context. Redis also provides Pub/Sub and Streams for event-driven communication between agents, enabling parallel execution patterns where multiple agents process sub-tasks simultaneously and write results to a shared Redis channel.

---

## 12. Learning Resources

| Resource | Link | Type |
| --- | --- | --- |
| Redis for AI Agents (Video) | [YouTube](https://www.youtube.com/watch?v=qhsVMiBjxM0) | Video |
| Redis AI Agents Infrastructure Guide | [redis.io/guides/ai-agents-infrastructure](https://redis.io/guides/ai-agents-infrastructure/) | Guide |
| Redis for AI and Search Docs | [redis.io/docs/latest/develop/ai](https://redis.io/docs/latest/develop/ai/) | Official Docs |
| Redis Context Engine (Redis Iris) | [redis.io/docs/latest/develop/ai/context-engine](https://redis.io/docs/latest/develop/ai/context-engine) | Official Docs |
| Agent Memory Docs | [redis.io/docs/latest/develop/ai/context-engine/agent-memory](https://redis.io/docs/latest/develop/ai/context-engine/agent-memory) | Official Docs |
| LangCache Docs | [redis.io/docs/latest/develop/ai/context-engine/langcache](https://redis.io/docs/latest/develop/ai/context-engine/langcache) | Official Docs |
| AI Agent Builder | [redis.io/docs/latest/develop/ai/agent-builder](https://redis.io/docs/latest/develop/ai/agent-builder) | Official Docs |
| LangGraph + Redis Examples | [github.com/redis-developer/langgraph-redis](https://github.com/redis-developer/langgraph-redis/tree/main/examples) | GitHub |
| Agent Memory Server (OSS) | [github.com/redis/agent-memory-server](https://github.com/redis/agent-memory-server) | GitHub |
| Agentic RAG Tutorial | [github.com/redis-developer/agentic-rag](https://github.com/redis-developer/agentic-rag) | GitHub |
| Vector DB Benchmarks | [redis.io/blog/benchmarking-results-for-vector-databases](https://redis.io/blog/benchmarking-results-for-vector-databases/) | Blog |
| Redis University — Context Engineering | [university.redis.io](https://university.redis.io/course/vsgabnbkd3f5cd?tab=details) | Course |

---

*Last Updated: July 2026 | Source: Redis — Redis for AI Agents*

---

## Source: `consolidated_backup_20260705_012106\Agentic-AI-Complete-Course.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Complete Agentic AI — Agents, RAG, Embeddings, Architectures, Frameworks, VectorDB & Memory

> **Consolidated From:** Agentic-AI-Complete-Course.md, Agentic-AI-Complete-Course-2.md **Topics Covered:** Agentic AI, RAG, Embeddings, Vector Databases, LangChain, LangGraph, CrewAI, AutoGen, Agent Memory, ReAct, Multi-Agent Orchestration **Consolidation Date:** 2026-07-04 **Original Documents:** 2 → **Content Preserved:** 100% (Course-2 was byte-identical to Course)

---

> **Source:** [YouTube — Complete Agentic AI Course](https://www.youtube.com/watch?v=Pn95eOlw5qk)**Channel/Event:** Free YouTube Course **Topic:** Agentic AI, RAG, Embeddings, Vector Databases, LangChain, LangGraph, CrewAI, AutoGen, Memory, AI Architectures **Key Claim:** A single course covering the complete Agentic AI stack — from embeddings and VectorDBs to multi-agent orchestration frameworks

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

Agentic AI represents the shift from single-shot LLM calls to autonomous systems that reason, plan, retrieve information, use tools, and loop until a goal is achieved. This course covers the complete stack: Retrieval-Augmented Generation (RAG) for grounding LLMs in external knowledge, embeddings for semantic search, vector databases for storage, and orchestration frameworks (LangChain, LangGraph, CrewAI, AutoGen) for building multi-agent pipelines. The key insight is that production AI applications require agents — not just prompts — because real tasks are multi-step, require external data, and need persistent memory across turns.

---

## 2. Problem Statement

### Why Plain LLMs Are Not Enough

| Problem | Impact |
| --- | --- |
| Knowledge cutoff — LLM trained data is static | Hallucinations on recent or private data |
| No tool use — LLM can't query databases or APIs | Cannot act on the real world |
| Stateless — no memory across sessions | Users must re-explain context every turn |
| Single-step — one prompt, one response | Complex multi-step tasks fail |
| No self-correction — errors propagate | Low reliability in production pipelines |

> **Key Insight:** "An agent is an LLM that decides its own next steps, uses tools to take action, and loops until the task is complete — it's the difference between a chatbot and a coworker."

---

## 3. Core Concepts

### AI Agent

An autonomous system built on an LLM that perceives inputs, reasons about what to do next, takes actions via tools, observes results, and loops until the goal is achieved. The LLM acts as the "brain" while tools, memory, and planning scaffolding form the rest of the system.

### RAG (Retrieval-Augmented Generation)

A pattern that grounds LLM responses in external knowledge by retrieving relevant documents at query time and injecting them into the prompt context. Solves hallucination and knowledge-cutoff problems without retraining the model.

### Embeddings

Dense numerical vector representations of text that capture semantic meaning. Similar texts produce similar vectors. Used for semantic search: embed a query, find nearest vectors in a database, retrieve their source documents.

### Vector Database

A specialized database that stores and indexes embedding vectors, enabling fast Approximate Nearest Neighbor (ANN) search at scale. Core infrastructure for RAG and agent long-term memory.

### Agent Memory

The mechanism by which agents retain information across steps or sessions:

- **Short-term (in-context):** Conversation history within the current context window
- **Working memory:** Intermediate reasoning and scratchpad within a single agent run
- **Long-term (external):** VectorDB-backed semantic memory persisted across sessions

### Agentic Framework

Libraries that provide scaffolding for building agents: tool routing, chain orchestration, multi-agent communication, state management, and observability. Examples: LangChain, LangGraph, CrewAI, AutoGen, LlamaIndex.

---

## 4. Architecture

### Complete Agentic AI System Architecture

```mermaid
flowchart TD
    User(["👤 User Query"])

    subgraph Agent ["🤖 Agent Layer"]
        Brain["LLM Brain\n(GPT-4 / Claude / Gemini)"]
        Planner["Planner\n(ReAct / Plan-and-Execute)"]
        Executor["Tool Executor"]
    end

    subgraph Tools ["🔧 Tools"]
        RAGTool["RAG Tool\n(Document Retrieval)"]
        WebTool["Web Search Tool"]
        CodeTool["Code Interpreter"]
        APItool["External API Tool"]
    end

    subgraph Memory ["🧠 Memory"]
        ShortMem["Short-Term Memory\n(Conversation Buffer)"]
        LongMem["Long-Term Memory\n(VectorDB)"]
        EntityMem["Entity Memory\n(Key Facts)"]
    end

    subgraph RAG ["📚 RAG Pipeline"]
        Embed["Embedding Model"]
        VecDB[("Vector Database\nFAISS / Pinecone / Chroma")]
        Retriever["Retriever\n(ANN Search)"]
        Augment["Context Augmentation"]
    end

    subgraph DataIngestion ["📥 Data Ingestion"]
        Docs["Documents\n(PDF / Web / DB)"]
        Chunker["Chunker\n(Fixed / Semantic)"]
        EmbedStore["Embed + Store"]
        Docs --> Chunker --> EmbedStore --> VecDB
    end

    User --> Brain
    Brain --> Planner
    Planner --> Executor
    Executor --> RAGTool & WebTool & CodeTool & APItool
    RAGTool --> Retriever
    Retriever --> VecDB
    VecDB --> Augment
    Augment --> Brain
    Brain <--> ShortMem
    Brain <--> LongMem
    Brain <--> EntityMem
    Brain -->|"Final Answer"| User

    style Brain fill:#0078D4,color:#fff
    style VecDB fill:#5C2D91,color:#fff
    style User fill:#107C10,color:#fff
    style Planner fill:#0078D4,color:#fff
    style Executor fill:#0078D4,color:#fff
```

---

## 5. Key Components

| Component | Technology Options | Role |
| --- | --- | --- |
| **LLM Brain** | GPT-4o, Claude 3.5, Gemini 1.5, Llama 3 | Reasoning, planning, generating responses |
| **Embedding Model** | text-embedding-3-large, ada-002, BGE, E5 | Convert text to dense vectors for search |
| **Vector Database** | FAISS, Chroma, Pinecone, Weaviate, Milvus, Qdrant | Store & search embeddings at scale |
| **Retriever** | Similarity search, MMR, hybrid BM25+dense | Fetch top-k relevant documents for a query |
| **Agent Framework** | LangChain, LangGraph, CrewAI, AutoGen | Orchestrate agent loops, tools, memory |
| **Tools** | Web search, code executor, DB query, APIs | Let the agent take real-world actions |
| **Memory Store** | Redis, Postgres, VectorDB, in-context buffer | Persist state across steps and sessions |
| **Chunker** | RecursiveCharacterTextSplitter, semantic | Split documents into indexable chunks |

### Embedding Models

| Model | Provider | Dimensions | Best For |
| --- | --- | --- | --- |
| `text-embedding-3-large` | OpenAI | 3072 | Highest accuracy, production RAG |
| `text-embedding-3-small` | OpenAI | 1536 | Cost-efficient, good accuracy |
| `text-embedding-ada-002` | OpenAI | 1536 | Legacy, widely used |
| `BAAI/bge-large-en-v1.5` | HuggingFace | 1024 | Open-source, self-hosted |
| `sentence-transformers/all-MiniLM-L6-v2` | HuggingFace | 384 | Lightweight, fast, local dev |

### Vector Databases

| DB | Deployment | Strengths |
| --- | --- | --- |
| **FAISS** | Local / in-memory | Fastest for prototyping, Meta-developed |
| **ChromaDB** | Local / server | Easy setup, Python-native, persistent |
| **Pinecone** | Managed cloud | Serverless, production-grade, managed index |
| **Weaviate** | Self-hosted / cloud | Hybrid search built-in, GraphQL API |
| **Milvus** | Self-hosted / cloud | Enterprise scale, GPU acceleration |
| **Qdrant** | Self-hosted / cloud | Rust-based, fast, filtering support |

### Agent Frameworks

| Framework | Paradigm | Best For |
| --- | --- | --- |
| **LangChain** | Chain/LCEL + Agents | General-purpose, huge ecosystem |
| **LangGraph** | Graph-based stateful | Multi-agent workflows, loops, human-in-loop |
| **CrewAI** | Role-based crews | Structured teams of specialized agents |
| **AutoGen** | Conversational multi-agent | Microsoft's debate/collaboration pattern |
| **LlamaIndex** | Data-centric | Complex RAG pipelines, document indexing |

---

## 6. How It Works — Step by Step

### RAG Pipeline

```mermaid
flowchart LR
    subgraph Ingestion ["📥 Offline: Data Ingestion"]
        D["Raw Documents\n(PDF / HTML / DB)"]
        C["Chunker\n(split into passages)"]
        E["Embedding Model"]
        V[("Vector Store")]
        D --> C --> E --> V
    end

    subgraph Query ["🔍 Online: Query Time"]
        Q["User Query"]
        QE["Embed Query"]
        Search["ANN Search\n(top-k chunks)"]
        Context["Retrieved Context"]
        Prompt["Augmented Prompt\nquery + context"]
        LLM["LLM"]
        Ans["Grounded Answer"]
        Q --> QE --> Search --> Context --> Prompt --> LLM --> Ans
    end

    V --> Search

    style V fill:#5C2D91,color:#fff
    style LLM fill:#0078D4,color:#fff
    style Ans fill:#107C10,color:#fff
```

### Agent ReAct Loop

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent (LLM)
    participant T as Tool
    participant M as Memory

    U->>A: User Query
    A->>M: Load conversation history
    M-->>A: Prior context
    loop ReAct Loop
        A->>A: Thought: What should I do next?
        A->>T: Action: call_tool(name, args)
        T-->>A: Observation: tool result
        A->>A: Reason over observation
        A->>A: Final Answer reached?
    end
    A->>M: Save updated context
    A-->>U: Final Response
```

**ReAct Loop Steps:**

1. **Thought** — LLM reasons about what information or action is needed
2. **Action** — LLM selects a tool and generates arguments
3. **Observation** — Tool executes and returns result to the LLM
4. **Repeat** — LLM re-reasons with new observation until goal is met
5. **Final Answer** — LLM returns answer to user when loop terminates

### Multi-Agent Supervisor Pattern

```mermaid
flowchart TD
    U(["User Request"])
    S["Supervisor Agent\n(Router)"]
    R["Research Agent\n(Web + RAG)"]
    C["Coder Agent\n(Code Executor)"]
    W["Writer Agent\n(Content Generation)"]
    Agg["Aggregator\n(Combine Outputs)"]
    Out(["Final Output"])

    U --> S
    S -->|"Research task"| R
    S -->|"Code task"| C
    S -->|"Write task"| W
    R & C & W --> Agg --> Out

    style S fill:#D83B01,color:#fff
    style R fill:#5C2D91,color:#fff
    style C fill:#5C2D91,color:#fff
    style W fill:#5C2D91,color:#fff
    style Out fill:#107C10,color:#fff
```

---

## 7. Comparison Table

| Dimension | Traditional LLM Call | Agentic AI System |
| --- | --- | --- |
| **Knowledge** | Static training data, cutoff date | Dynamic — retrieves real-time external docs |
| **Actions** | Text output only | Executes tools: search, code, APIs, DB |
| **Steps** | Single prompt → single response | Multi-step loops with self-correction |
| **Memory** | Stateless (no cross-session context) | Short + long-term memory with persistence |
| **Error handling** | None — errors in output silently | Observation loop enables self-correction |
| **Scalability** | Single model handles everything | Specialist agents handle sub-tasks in parallel |
| **Grounding** | Prone to hallucination | RAG grounds responses in real documents |
| **Cost** | Low (single call) | Higher (multiple calls, retrieval overhead) |

### RAG vs Fine-Tuning

| Dimension | RAG | Fine-Tuning |
| --- | --- | --- |
| **Knowledge update** | Instant — update vector store | Slow — retrain model |
| **Cost** | Low inference cost | High training cost |
| **Hallucination** | Grounded in retrieved docs | Still hallucinates outside training scope |
| **Private data** | Yes — keep docs external | Yes — baked into weights |
| **Transparency** | Source citations possible | Black box |
| **Best for** | Dynamic, frequently-changing knowledge | Tone/style/format specialization |

---

## 8. Code Examples

### Python — Basic RAG Pipeline with LangChain + ChromaDB

```python
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA

# 1. Load and chunk documents
loader = PyPDFLoader("company_docs.pdf")
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks = splitter.split_documents(docs)

# 2. Embed and store in vector database
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

# 3. Build RAG chain
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
llm = ChatOpenAI(model="gpt-4o", temperature=0)

rag_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    return_source_documents=True
)

# 4. Query
result = rag_chain.invoke({"query": "What is the refund policy?"})
print(result["result"])
print("Sources:", [doc.metadata["source"] for doc in result["source_documents"]])
```

### Python — ReAct Agent with Tools (LangChain)

```python
from langchain_openai import ChatOpenAI
from langchain.agents import create_react_agent, AgentExecutor
from langchain.tools import Tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.prompts import PromptTemplate

llm = ChatOpenAI(model="gpt-4o", temperature=0)

# Define tools
search = DuckDuckGoSearchRun()
tools = [
    Tool(
        name="web_search",
        func=search.run,
        description="Search the web for current information. Input: search query string."
    ),
    Tool(
        name="calculator",
        func=lambda x: str(eval(x)),
        description="Evaluate math expressions. Input: valid Python math expression."
    )
]

# ReAct prompt (Thought / Action / Observation loop)
template = """Answer the following question using the tools available.

Tools:
{tools}

Tool names: {tool_names}

Format:
Thought: [your reasoning]
Action: [tool name]
Action Input: [tool input]
Observation: [tool result]
... (repeat as needed)
Final Answer: [your answer]

Question: {input}
{agent_scratchpad}"""

prompt = PromptTemplate.from_template(template)
agent = create_react_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True, max_iterations=5)

result = executor.invoke({"input": "What is the current price of Bitcoin in USD?"})
print(result["output"])
```

### Python — Multi-Agent with CrewAI

```python
from crewai import Agent, Task, Crew, Process

# Define specialist agents
researcher = Agent(
    role="Research Analyst",
    goal="Find accurate and up-to-date information on any topic",
    backstory="Expert researcher with access to web search and document analysis",
    verbose=True,
    tools=[search_tool]
)

writer = Agent(
    role="Technical Writer",
    goal="Transform research into clear, structured documentation",
    backstory="Experienced technical writer who creates concise summaries",
    verbose=True
)

# Define tasks
research_task = Task(
    description="Research the latest trends in agentic AI for 2026",
    expected_output="A bullet-point summary of 5 key trends with sources",
    agent=researcher
)

write_task = Task(
    description="Create a professional report based on the research findings",
    expected_output="A 500-word structured report in markdown format",
    agent=writer,
    context=[research_task]
)

# Assemble crew and run
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, write_task],
    process=Process.sequential
)

result = crew.kickoff()
print(result)
```

### Python — Embeddings and Semantic Search

```python
from openai import OpenAI
import numpy as np

client = OpenAI()

def embed(text: str) -> list[float]:
    response = client.embeddings.create(
        input=text,
        model="text-embedding-3-small"
    )
    return response.data[0].embedding

def cosine_similarity(a: list[float], b: list[float]) -> float:
    a, b = np.array(a), np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

# Index documents
documents = [
    "Azure AI Search provides vector search capabilities",
    "LangChain is a framework for building LLM applications",
    "ChromaDB is an open-source vector database"
]
doc_embeddings = [embed(doc) for doc in documents]

# Query
query = "Which tool helps with vector search in cloud?"
query_embedding = embed(query)

# Rank by similarity
scores = [(cosine_similarity(query_embedding, de), doc)
          for de, doc in zip(doc_embeddings, documents)]
scores.sort(reverse=True)

for score, doc in scores:
    print(f"{score:.3f} | {doc}")
```

### Install / Setup

```bash
# Core dependencies
pip install langchain langchain-openai langchain-community
pip install chromadb          # Local vector store
pip install openai            # OpenAI embeddings + LLMs
pip install pypdf             # PDF loading

# Multi-agent frameworks
pip install crewai            # CrewAI
pip install pyautogen         # AutoGen (Microsoft)
pip install langgraph         # LangGraph (stateful multi-agent)
pip install llama-index       # LlamaIndex (data-centric RAG)

# Production vector stores
pip install pinecone-client   # Pinecone
pip install weaviate-client   # Weaviate
pip install qdrant-client     # Qdrant

# Observability
pip install langsmith          # LangChain tracing + eval
```

---

## 9. Configuration Reference

### Chunking Parameters

| Parameter | Type | Typical Value | Description |
| --- | --- | --- | --- |
| `chunk_size` | int | 500–1500 | Max characters per chunk |
| `chunk_overlap` | int | 50–200 | Overlap between consecutive chunks to preserve context |
| `separators` | list | `["\n\n", "\n", " "]` | Priority order for split points |

### Retriever Parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `k` | int | 4 | Number of top documents to retrieve |
| `score_threshold` | float | 0.7 | Minimum similarity score to include a result |
| `search_type` | str | `"similarity"` | `"similarity"`, `"mmr"`, `"similarity_score_threshold"` |
| `lambda_mult` | float | 0.5 | MMR diversity vs relevance tradeoff (0=max diversity) |

### Agent Parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `max_iterations` | int | 10 | Max ReAct loop iterations before stopping |
| `max_execution_time` | float | None | Timeout in seconds for agent execution |
| `early_stopping_method` | str | `"force"` | `"force"` or `"generate"` — how to stop at limit |
| `handle_parsing_errors` | bool | False | Retry on malformed tool call outputs |

---

## 10. Best Practices

### RAG Design

- ✅ Use semantic chunking (split at paragraph/sentence boundaries, not fixed char counts)
- ✅ Store metadata (source, page, date) alongside embeddings — enables filtered retrieval
- ✅ Use hybrid search (dense + BM25 keyword) for better recall on exact-match queries
- ✅ Evaluate retrieval quality separately from generation quality (context precision/recall)
- ❌ Don't use chunks larger than 1500 chars — context pollution degrades LLM answer quality
- ❌ Don't skip re-ranking — raw ANN top-k often includes irrelevant results

### Agent Design

- ✅ Give each tool a precise `description` — the LLM reads descriptions to decide which tool to call
- ✅ Set `max_iterations` — unbounded agents will loop forever on ambiguous tasks
- ✅ Use `verbose=True` during development to see the full Thought/Action/Observation trace
- ✅ Add a human-in-the-loop checkpoint before irreversible actions (send email, delete record)
- ❌ Don't give agents too many tools (&gt;10) — LLM struggles to choose correctly
- ❌ Don't let agents call external APIs without input validation — prompt injection is a real risk

### Embeddings & VectorDB

- ✅ Use the same embedding model at index time and query time — mismatch breaks search
- ✅ Normalize vectors before storing if using cosine similarity
- ✅ Use metadata filtering to pre-filter before ANN search — reduces noise, speeds retrieval
- ❌ Don't store raw LLM outputs in vector stores — embed the source documents, not summaries

### Multi-Agent Systems

- ✅ Assign clear, narrow roles to each agent — avoid agents that do "everything"
- ✅ Use a supervisor agent for routing — prevents circular delegation
- ✅ Share context between agents via structured output (JSON), not free-form text
- ❌ Don't trust agent-to-agent messages without validation — agents can hallucinate tool results

---

## 11. Interview Talking Points

### "What is an AI agent and how is it different from a regular LLM call?"

> An AI agent is a system that wraps an LLM with tools, memory, and a reasoning loop — it can decide what action to take next, execute that action via a tool, observe the result, and iterate until the task is done. A regular LLM call is stateless and single-step: one prompt in, one response out. Agents enable multi-step problem solving, real-world action, and self-correction — the difference is like asking someone a question versus assigning them a task.

---

### "Explain the RAG architecture and when you would use it vs fine-tuning."

> RAG works in two phases: offline ingestion (chunk documents, embed them, store in a vector database) and online retrieval (embed the query, fetch the top-k similar chunks via ANN search, inject those chunks into the LLM prompt as context). I'd choose RAG when the knowledge changes frequently, when I need source citations, or when I need to keep data private without baking it into model weights. Fine-tuning is better for changing the model's behavior, tone, or output format — not for injecting new factual knowledge, since fine-tuned models still hallucinate outside their training distribution.

---

### "What are the main agentic AI frameworks and how do they differ?"

> LangChain provides the broadest ecosystem — chains, LCEL, tool integrations, and a pluggable agent abstraction. LangGraph is built on top of LangChain but uses a directed graph model for stateful, cyclical workflows, making it the best choice for complex multi-agent pipelines with conditional branching and human-in-the-loop steps. CrewAI uses a role-based metaphor — you define agents as crew members with explicit roles and tasks, which makes it intuitive for sequential or hierarchical agent teams. AutoGen (Microsoft) is conversation-driven — agents communicate by passing messages, enabling emergent collaboration and debate patterns. LlamaIndex focuses on the data layer, making it ideal when the primary challenge is complex document ingestion and retrieval rather than agent orchestration.

---

### "How does a vector database work and why can't you just use a traditional database for RAG?"

> A vector database stores numerical embedding vectors and enables fast Approximate Nearest Neighbor (ANN) search using algorithms like HNSW or IVF. Traditional databases search by exact match or range on structured fields — they can't compute cosine similarity across millions of high-dimensional vectors efficiently. A SQL `WHERE` clause comparing a 1536-dimensional float array is O(n) and impractically slow. VectorDBs index the embedding space so that semantically similar queries return relevant results in milliseconds, even at millions-of-document scale. You'd use a traditional DB alongside a vector DB — relational for structured metadata and filtering, vector DB for semantic retrieval.

---

### "What is the ReAct pattern and why is it important for agents?"

> ReAct (Reason + Act) is an agent prompting pattern where the LLM alternates between a Thought step (explicit reasoning about what to do) and an Action step (calling a tool), followed by an Observation (the tool's output). This loop continues until the LLM produces a Final Answer. It's important because it makes the agent's reasoning transparent and debuggable — you can read the trace and see exactly why the agent chose each tool. It also enables self-correction: if a tool returns an unexpected result, the next Thought step can reason about it and try a different approach, rather than failing silently as a single-shot prompt would.

---

### "What types of memory do AI agents use?"

> Agent memory falls into three tiers. Short-term memory is the conversation buffer — the raw message history kept in the context window; it's fast but limited by token length. Working memory is the scratchpad within a single agent run — the Thought/Observation trace that lets the agent reason across multiple tool calls. Long-term memory is external storage, typically a vector database, that persists facts and user preferences across sessions; the agent embeds information before storing and retrieves by semantic similarity when needed. Production agents often layer all three: a rolling window for short-term, structured scratchpad for working memory, and VectorDB-backed semantic memory for long-term recall.

---

## 12. Learning Resources

| Resource | Link | Type |
| --- | --- | --- |
| Complete Agentic AI Course | [YouTube](https://www.youtube.com/watch?v=Pn95eOlw5qk) | Video Course |
| LangChain Documentation | [docs.langchain.com](https://docs.langchain.com) | Official Docs |
| LangGraph Docs | [langchain-ai.github.io/langgraph](https://langchain-ai.github.io/langgraph/) | Official Docs |
| CrewAI Documentation | [docs.crewai.com](https://docs.crewai.com) | Official Docs |
| AutoGen (Microsoft) | [microsoft.github.io/autogen](https://microsoft.github.io/autogen/stable/) | Official Docs |
| LlamaIndex Docs | [docs.llamaindex.ai](https://docs.llamaindex.ai) | Official Docs |
| OpenAI Embeddings Guide | [platform.openai.com/docs/guides/embeddings](https://platform.openai.com/docs/guides/embeddings) | Official Docs |
| Pinecone Learning Center | [pinecone.io/learn](https://www.pinecone.io/learn/) | Learning Resource |
| RAGAS — RAG Evaluation | [docs.ragas.io](https://docs.ragas.io) | Evaluation Framework |

---

*Last Updated: June 2026 | Source: YouTube — Complete Agentic AI Course (Pn95eOlw5qk)*

---

## Source Attribution

| Section | Primary Source | Additional Sources |
| --- | --- | --- |
| All sections (Overview → Learning Resources) | Agentic-AI-Complete-Course.md | Agentic-AI-Complete-Course-2.md (byte-identical duplicate) |

*Consolidated: July 2026 | DocDedupAnalyzer Agent v1.0Original files: Agentic-AI-Complete-Course.md, Agentic-AI-Complete-Course-2.md | Zero data loss guaranteed*

---

## Source: `consolidated_backup_20260705_012106\azure-agent-orchestration.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Azure Agent Orchestration — AutoGen, Semantic Kernel & Microsoft Agent Framework

> **Consolidated From:** Azure-AI-Agent-Service-AutoGen-Semantic-Kernel-Multi-Agent.md, Semantic-Kernel-AI-Agent-Development.md, Microsoft-Agent-Framework-Complete-Guide.md **Topics Covered:** Multi-agent orchestration, Azure AI Agent Service, AutoGen, Semantic Kernel, plugins/tool-calling, thread management, Microsoft Agent Framework, migration paths, enterprise adoption **Consolidation Date:** 2026-07-04 **Original Documents:** 3 → **Content Preserved:** 100%

---

> **Source:** [Microsoft Tech Community — Educator Developer Blog](https://techcommunity.microsoft.com/blog/educatordeveloperblog/using-azure-ai-agent-service-with-autogen--semantic-kernel-to-build-a-multi-agen/4363121)**Published:** January 7, 2025 (Updated) **Topic:** Azure AI Agent Service, AutoGen, Semantic Kernel, Multi-Agent Orchestration **Key Claim:** Enterprises can orchestrate multiple Azure AI Agents using AutoGen or Semantic Kernel to automate complex multi-step workflows end-to-end.

---

## Table of Contents

 1. [Overview](#1-overview)
 2. [What is Azure AI Agent Service?](#2-what-is-azure-ai-agent-service)
 3. [Azure AI Agent Service vs Azure OpenAI Assistants API](#3-azure-ai-agent-service-vs-azure-openai-assistants-api)
 4. [Azure AI Foundry — The Platform](#4-azure-ai-foundry--the-platform)
 5. [Getting Started — SDK Setup](#5-getting-started--sdk-setup)
 6. [Use Case: Blog Writing Multi-Agent System](#6-use-case-blog-writing-multi-agent-system)
 7. [Single Agent Definitions](#7-single-agent-definitions)
 8. [Multi-Agent Orchestration with AutoGen](#8-multi-agent-orchestration-with-autogen)
 9. [Multi-Agent Orchestration with Semantic Kernel](#9-multi-agent-orchestration-with-semantic-kernel)
10. [AutoGen vs Semantic Kernel — Comparison](#10-autogen-vs-semantic-kernel--comparison)
11. [Agent Tools Deep Dive](#11-agent-tools-deep-dive)
12. [Architecture Diagrams](#12-architecture-diagrams)
13. [Code Examples](#13-code-examples)
14. [Best Practices](#14-best-practices)
15. [Interview Talking Points](#15-interview-talking-points)
16. [Learning Resources](#16-learning-resources)

---

## 1. Overview

At **Microsoft Ignite 2024**, Microsoft released **Azure AI Agent Service** as a Public Preview capability within **Azure AI Foundry**. This service allows enterprises to build production-grade AI agents backed by flexible LLM models (GPT-4o, Llama 3, Mistral, Cohere), enterprise data connectors (SharePoint, Fabric, Bing, AI Search), and enterprise-grade security with managed data storage.

The key challenge this solves: individual agents are useful, but real business workflows require **multiple specialized agents collaborating** — one searching the web, another generating content, another saving the output. Azure AI Agent Service provides the single-agent building block; **AutoGen** and **Semantic Kernel** provide the multi-agent orchestration layer on top.

The blog post demonstrates this with a practical **blog writing scenario**: a Content Collection agent finds research, a Writer agent composes the blog, and a Save agent persists the output — all orchestrated automatically.

---

## 2. What is Azure AI Agent Service?

### Definition

Azure AI Agent Service is a **fully managed, serverless agent runtime** hosted within Azure AI Foundry. It provides:

- **Persistent threads**: Conversation history is stored server-side (no need to send full context each call)
- **Built-in tools**: Code interpreter, File search, Grounding with Bing, Function calling, Azure AI Search, Microsoft Fabric, SharePoint
- **Flexible models**: Not locked to OpenAI — supports Llama 3, Mistral, Cohere via model catalog
- **Enterprise security**: Data stays within your Azure tenant (no OpenAI-side storage)
- **Managed infrastructure**: No need to provision compute, manage threads, or handle tool execution yourself

### Core Concepts

| Concept | Description |
| --- | --- |
| **Agent** | A configured AI entity with a model, instructions, and tools attached |
| **Thread** | A persistent conversation session that stores message history server-side |
| **Message** | A single turn in a thread (user message or assistant response) |
| **Run** | The execution of an agent against a thread (processes messages, calls tools) |
| **Tool** | A capability the agent can invoke during a Run (code interpreter, Bing, functions) |
| **File** | Uploaded content the agent can read/search during execution |
| **Vector Store** | An indexed file collection enabling semantic search within the agent |

### How a Run Works (internally)

```
1. User adds a Message to a Thread
2. Client calls CreateRun (attaches agent to thread)
3. Agent service receives instructions + thread history
4. LLM decides: respond directly OR call a tool
5. If tool call: agent executes tool, appends result to thread
6. LLM generates final response from tool output
7. Run completes → client reads response from thread
```

---

## 3. Azure AI Agent Service vs Azure OpenAI Assistants API

Both services use the same conceptual model (Agents, Threads, Runs, Tools), but they differ in critical enterprise dimensions:

| Dimension | Azure OpenAI Assistants API | Azure AI Agent Service |
| --- | --- | --- |
| **LLM Models** | OpenAI models only (GPT-4o, GPT-4 Turbo) | GPT-4o + Llama 3.1-70B, Mistral-large, Cohere R+ |
| **Data Storage** | Stored in OpenAI's infrastructure | Stored in your Azure Storage Account |
| **Enterprise Connectors** | Limited (code interpreter, file search) | Bing, SharePoint, Microsoft Fabric, Azure AI Search |
| **Security** | OpenAI data residency policies | Azure RBAC, Private Endpoints, Customer-Managed Keys |
| **Compliance** | OpenAI compliance certifications | Azure compliance (ISO, SOC2, HIPAA, FedRAMP) |
| **Pricing Model** | Token-based (OpenAI pricing) | Azure consumption pricing |
| **Orchestration** | Manual / Assistants API only | Native AutoGen + Semantic Kernel integration |
| **Deployment Region** | OpenAI's data centers | Your chosen Azure region |
| **Private Network** | Not supported | Supported via VNet integration |

> **Key Insight:** For enterprises with strict data sovereignty, compliance requirements, or need for open-source LLMs, Azure AI Agent Service is the production-ready path. Azure OpenAI Assistants API is better for rapid prototyping with GPT models only.

---

## 4. Azure AI Foundry — The Platform

Azure AI Agent Service lives inside **Azure AI Foundry** (previously Azure AI Studio). Understanding the platform is essential.

### Azure AI Foundry Architecture

```mermaid
flowchart TD
    User["👤 Developer / Enterprise"]

    subgraph Foundry ["Azure AI Foundry"]
        Hub["AI Hub\n(Shared infrastructure,\nconnections, security)"]
        Project["AI Project\n(Workspace for agents,\ndeployments, experiments)"]
        ModelCatalog["Model Catalog\n(GPT-4o, Llama 3,\nMistral, Cohere, Phi-3)"]
        AgentService["Azure AI Agent Service\n(Agent runtime,\nthreads, tools)"]
        AISearch["Azure AI Search\nIntegration"]
        Bing["Grounding with Bing"]
        Fabric["Microsoft Fabric\nConnector"]
        SharePoint["SharePoint\nConnector"]
    end

    subgraph SDK ["SDK Layer"]
        PythonSDK["azure-ai-projects\n(Python)"]
        DotNetSDK["Azure.AI.Projects\n(.NET)"]
    end

    User --> SDK
    PythonSDK --> Project
    DotNetSDK --> Project
    Project --> Hub
    Project --> ModelCatalog
    Project --> AgentService
    AgentService --> Bing
    AgentService --> AISearch
    AgentService --> Fabric
    AgentService --> SharePoint

    style Foundry fill:#EFF6FC,stroke:#0078D4
    style AgentService fill:#0078D4,color:#fff
    style Hub fill:#5C2D91,color:#fff
    style User fill:#107C10,color:#fff
```

### Supported Models in Azure AI Foundry Model Catalog

| Model | Provider | Use Case |
| --- | --- | --- |
| GPT-4o | OpenAI | General purpose, multimodal |
| GPT-4 Turbo | OpenAI | Long context, complex reasoning |
| Llama 3.1-70B-Instruct | Meta | Open source, cost-effective |
| Mistral-large-2407 | Mistral AI | Multilingual, instruction following |
| Cohere Command R+ | Cohere | RAG-optimized, enterprise search |
| Phi-3-mini | Microsoft | Edge/lightweight scenarios |

### Supported Regions (Public Preview)

Azure AI Agent Service in Public Preview is available in specific Azure regions. Always check the latest Azure documentation for current region availability, as this expands over time. Typical early regions include East US, West US, West Europe, and North Europe.

---

## 5. Getting Started — SDK Setup

### Prerequisites

1. Azure subscription with Azure AI Foundry Hub + Project created
2. Azure AI Agent Service enabled in your project
3. A model deployed (GPT-4o recommended for getting started)
4. Python 3.8+ or .NET 8+

### Recommended: Use the Azure Quickstart Template

Deploy the full infrastructure (Hub, Project, Storage, AI Services) using the official ARM template:

```
https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Frefs%2Fheads%2Fmaster%2Fquickstarts%2Fmicrosoft.azure-ai-agent-service%2Fstandard-agent%2Fazuredeploy.json
```

This template provisions:

- Azure AI Hub
- Azure AI Project
- Azure Storage Account (for thread/file storage)
- Azure AI Services resource
- Managed identity + RBAC assignments

### Python SDK Installation

```bash
pip install azure-ai-projects
pip install azure-identity
```

### .NET SDK Installation

```bash
dotnet add package Azure.AI.Projects --version 1.0.0-beta.1
```

### Authentication Setup (Python)

```python
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

# Use DefaultAzureCredential for managed identity / local dev
client = AIProjectClient.from_connection_string(
    credential=DefaultAzureCredential(),
    conn_str="<your-project-connection-string>"  # From AI Foundry portal
)
```

### Connection String

Find your project connection string in Azure AI Foundry portal: `Settings → Project details → Connection string`

Format: `<region>.api.azureml.ms;<subscription-id>;<resource-group>;<project-name>`

---

## 6. Use Case: Blog Writing Multi-Agent System

The blog demonstrates a **3-agent pipeline** for automated blog post creation:

```mermaid
flowchart LR
    Topic["📝 Blog Topic\n(User Input)"]

    subgraph Agents ["Multi-Agent Pipeline"]
        CA["🔍 Content Collection Agent\nBing Search + Grounding\nGathers research data"]
        WA["📖 Writer Agent\nLLM-powered\nComposes blog content"]
        SA["🛠️ Save Agent\nCode Interpreter\nPersists final output"]
    end

    Output["📄 Final Blog Post\n(Saved File)"]

    Topic --> CA
    CA -->|"Research data"| WA
    WA -->|"Draft content"| SA
    SA --> Output

    style Topic fill:#0078D4,color:#fff
    style CA fill:#5C2D91,color:#fff
    style WA fill:#107C10,color:#fff
    style SA fill:#D83B01,color:#fff
    style Output fill:#107C10,color:#fff
```

### Why This Pattern?

Each agent has a **single responsibility** (SRP applied to AI agents):

- **Content Collection**: Specializes in web search/retrieval — doesn't write, just gathers
- **Writer**: Specializes in synthesis/composition — doesn't search or save, just writes
- **Save**: Specializes in persistence — doesn't write content, just handles I/O

This separation makes each agent easier to test, replace, and scale independently.

---

## 7. Single Agent Definitions

### 🔍 Content Collection Agent

**Purpose:** Search the web for content related to a given blog outline/topic, returning structured research data.

**Tool used:** [Grounding with Bing](https://learn.microsoft.com/en-us/azure/ai-services/agents/how-to/tools/bing-grounding) — a built-in Azure AI Agent Service tool that connects the agent to real-time Bing search results.

**How Grounding with Bing works:**

1. Agent receives a topic/outline
2. Agent service sends search query to Bing Search API (managed by Azure)
3. Bing returns ranked web results with citations
4. LLM synthesizes the search results into structured content
5. Response includes source citations for verification

**Why Grounding with Bing vs raw Bing API?**

- No API key management — connection managed by Azure AI Agent Service
- Citations automatically included in response
- Search results are grounded to the model's response (reduces hallucination)
- Respects Bing's SafeSearch and content policies

**Sample notebooks:**

- Python: `github.com/kinfey/MultiAIAgent/blob/main/03.AzureAIAgentWithAutoGen01.ipynb`
- C#: `github.com/kinfey/MultiAIAgent/blob/main/08.AzureAIAgentWithSK01.ipynb`

**Defining the Content Collection Agent (Python):**

```python
from azure.ai.projects.models import BingGroundingTool

# Create Bing connection
bing_connection = client.connections.get(connection_name="<bing-connection-name>")
bing_tool = BingGroundingTool(connection_id=bing_connection.id)

# Create the Content Collection Agent
content_agent = client.agents.create_agent(
    model="gpt-4o",
    name="content-collection-agent",
    instructions="""You are a research assistant. Given a blog topic or outline,
    search the web to find relevant, accurate, and recent information.
    Return structured research notes with key facts and source citations.""",
    tools=bing_tool.definitions,
    tool_resources=bing_tool.resources,
)
```

---

### 📖 Writer Agent

**Purpose:** Take the research data from the Content Collection Agent and compose a well-structured, engaging blog post.

**Tool used:** LLM capabilities only — no external tools needed. The Writer Agent's value is in its **instruction tuning** and **prompt engineering**.

**Key design decisions for the Writer Agent:**

- Receives structured research as input (from Content Collection Agent output)
- Has strong writing-style instructions (tone, structure, length)
- Outputs Markdown-formatted content for easy storage and rendering
- Can be given a specific persona (technical blogger, beginner-friendly explainer, etc.)

**Defining the Writer Agent (Python):**

```python
# Create the Writer Agent (no external tools — LLM only)
writer_agent = client.agents.create_agent(
    model="gpt-4o",
    name="writer-agent",
    instructions="""You are a professional technical blog writer. 
    Given research notes, write a comprehensive, engaging blog post with:
    - Clear introduction with a hook
    - Well-structured sections with headings
    - Code examples where appropriate
    - Conclusion with key takeaways
    Format your output in Markdown.""",
)
```

---

### 🛠️ Save Agent

**Purpose:** Take the final blog post content and persist it to a file using the Code Interpreter tool.

**Tool used:** [Code Interpreter](https://learn.microsoft.com/en-us/azure/ai-services/agents/how-to/tools/code-interpreter) — the agent executes Python code in a sandboxed environment to write files.

**How Code Interpreter works:**

1. Agent generates Python code to perform the file operation
2. Code runs in a secure, sandboxed container managed by Azure
3. Output files are stored as agent artifacts (accessible via the Files API)
4. Files can be downloaded by the client application

**Important:** Code Interpreter files are stored within the agent's session context. The client application must explicitly download them using the Files API to persist them outside the agent service.

**Sample notebooks:**

- Python: `github.com/kinfey/MultiAIAgent/blob/main/01.AzureAIAgentCode.ipynb`
- C#: `github.com/kinfey/MultiAIAgent/blob/main/05.AzureAIAgentCodedotNET.ipynb`

**Defining the Save Agent (Python):**

```python
from azure.ai.projects.models import CodeInterpreterTool

code_tool = CodeInterpreterTool()

# Create the Save Agent
save_agent = client.agents.create_agent(
    model="gpt-4o",
    name="save-agent",
    instructions="""You are a file management agent. 
    Given content, save it to a file with an appropriate name.
    Use Python's file I/O to write the content to a .md file.
    Return the filename and confirm the save was successful.""",
    tools=code_tool.definitions,
    tool_resources=code_tool.resources,
)
```

---

## 8. Multi-Agent Orchestration with AutoGen

### What is AutoGen?

[AutoGen](https://microsoft.github.io/autogen/dev/) is Microsoft's open-source framework for building **multi-agent conversational systems**. It enables multiple agents to collaborate through structured conversations, with a human-in-the-loop optional at any step.

AutoGen core concepts:

- **ConversableAgent**: Base class — any agent that can send/receive messages
- **AssistantAgent**: An AI-powered agent (backed by LLM)
- **UserProxyAgent**: Represents a human or executes code on their behalf
- **GroupChat**: Manages multi-agent conversations with turn-taking strategies
- **GroupChatManager**: The LLM-based orchestrator that decides which agent speaks next

### How AutoGen Wraps Azure AI Agent Service

AutoGen integrates with Azure AI Agent Service through **AzureAIAgent** — a specialized AutoGen agent class that wraps an Azure AI Agent Service agent. This allows:

1. Each Azure AI Agent Service agent (with its tools) to become an AutoGen agent
2. AutoGen's GroupChat to orchestrate the conversation between them
3. Tool execution happening within Azure AI Agent Service (managed, secure)
4. AutoGen handling the turn-taking and message routing logic

### AutoGen Multi-Agent Architecture

```mermaid
flowchart TD
    User["👤 User Input\n(Blog Topic)"]

    subgraph AutoGen ["AutoGen Orchestration Layer"]
        Manager["GroupChatManager\n(LLM decides next speaker)"]
        
        subgraph Agents ["AutoGen Agent Wrappers"]
            AGContent["AzureAIAgent\ncontent-collection-agent\n[wraps Azure AI Agent]"]
            AGWriter["AzureAIAgent\nwriter-agent\n[wraps Azure AI Agent]"]
            AGSave["AzureAIAgent\nsave-agent\n[wraps Azure AI Agent]"]
        end
        
        Chat["GroupChat\n(shared message history)"]
    end

    subgraph AzureService ["Azure AI Agent Service"]
        ContentBackend["Content Collection Agent\n+ Bing Tool"]
        WriterBackend["Writer Agent\n+ LLM"]
        SaveBackend["Save Agent\n+ Code Interpreter"]
    end

    User --> Manager
    Manager --> Chat
    Chat --> AGContent & AGWriter & AGSave
    AGContent --> ContentBackend
    AGWriter --> WriterBackend
    AGSave --> SaveBackend

    style AutoGen fill:#EFF6FC,stroke:#0078D4
    style AzureService fill:#FFF4CE,stroke:#D83B01
    style Manager fill:#0078D4,color:#fff
    style ContentBackend fill:#5C2D91,color:#fff
    style WriterBackend fill:#107C10,color:#fff
    style SaveBackend fill:#D83B01,color:#fff
```

### AutoGen Orchestration Code Pattern (Python)

```python
import asyncio
from autogen_ext.agents.azure import AzureAIAgent
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination

async def run_blog_pipeline(topic: str):
    # Wrap Azure AI Agent Service agents as AutoGen agents
    content_autogen_agent = AzureAIAgent(
        name="ContentCollectionAgent",
        description="Searches the web for research on a given blog topic",
        project_client=client,
        agent_id=content_agent.id,
    )
    
    writer_autogen_agent = AzureAIAgent(
        name="WriterAgent",
        description="Writes a blog post from research notes",
        project_client=client,
        agent_id=writer_agent.id,
    )
    
    save_autogen_agent = AzureAIAgent(
        name="SaveAgent",
        description="Saves the final blog post content to a file",
        project_client=client,
        agent_id=save_agent.id,
    )
    
    # Define termination condition
    termination = TextMentionTermination("BLOG_SAVED")
    
    # Create a round-robin group chat (sequential execution)
    team = RoundRobinGroupChat(
        participants=[content_autogen_agent, writer_autogen_agent, save_autogen_agent],
        termination_condition=termination
    )
    
    # Run the pipeline
    result = await team.run(task=f"Create a blog post about: {topic}")
    return result

# Execute
asyncio.run(run_blog_pipeline("Azure AI Agent Service Multi-Agent Architecture"))
```

### AutoGen Turn-Taking Strategies

| Strategy | Class | When to Use |
| --- | --- | --- |
| **Round Robin** | `RoundRobinGroupChat` | Sequential pipelines (A → B → C) |
| **Selector** | `SelectorGroupChat` | LLM decides next speaker dynamically |
| **Swarm** | `Swarm` | Each agent hands off to the next explicitly |
| **Magentic-One** | `MagenticOneGroupChat` | Complex planning + execution scenarios |

### Sample Notebook

Full working example: `github.com/kinfey/MultiAIAgent/blob/main/04.AzureAIAgentWithAutoGen02.ipynb`

---

## 9. Multi-Agent Orchestration with Semantic Kernel

### What is Semantic Kernel?

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) is Microsoft's open-source SDK for integrating LLMs into applications. It provides:

- **Kernel**: The central orchestrator that manages plugins, services, and memory
- **Plugin**: A collection of functions the AI can invoke (like tools, but organized)
- **KernelFunction**: A single callable function (Python function or prompt template)
- **Planner**: Automatic plan generation and execution from a high-level goal
- **AgentGroupChat**: Multi-agent conversation management

### How Semantic Kernel Wraps Azure AI Agent Service

Semantic Kernel uses **AzureAIAgent** (SK version) to wrap Azure AI Agent Service agents as SK agents. Orchestration is done via:

- **KernelFunction / Plugin**: Azure AI Agent invocation exposed as an SK function
- **AgentGroupChat**: SK's built-in group chat that manages agent turns
- **SelectionStrategy**: Determines which agent speaks next (sequential, LLM-based, custom)

### Semantic Kernel Multi-Agent Architecture

```mermaid
flowchart TD
    User["👤 User Input\n(Blog Topic)"]

    subgraph SK ["Semantic Kernel Orchestration Layer"]
        Kernel["SK Kernel\n(Central orchestrator)"]
        
        subgraph GroupChat ["AgentGroupChat"]
            SKContent["AzureAIAgent\ncontent-collection-agent"]
            SKWriter["AzureAIAgent\nwriter-agent"]
            SKSave["AzureAIAgent\nsave-agent"]
        end
        
        Strategy["SequentialSelectionStrategy\nor KernelFunctionSelectionStrategy"]
        Termination["KernelFunctionTerminationStrategy\nor RegexTerminationStrategy"]
    end

    subgraph AzureService ["Azure AI Agent Service"]
        ContentBackend["Content Collection Agent\n+ Bing Tool"]
        WriterBackend["Writer Agent\n+ LLM"]
        SaveBackend["Save Agent\n+ Code Interpreter"]
    end

    User --> Kernel
    Kernel --> GroupChat
    GroupChat --> Strategy
    Strategy --> SKContent & SKWriter & SKSave
    GroupChat --> Termination
    SKContent --> ContentBackend
    SKWriter --> WriterBackend
    SKSave --> SaveBackend

    style SK fill:#EFF6FC,stroke:#5C2D91
    style AzureService fill:#FFF4CE,stroke:#D83B01
    style Kernel fill:#5C2D91,color:#fff
    style Strategy fill:#0078D4,color:#fff
    style Termination fill:#D83B01,color:#fff
```

### Semantic Kernel Orchestration Code Pattern (Python)

```python
from semantic_kernel import Kernel
from semantic_kernel.agents import AzureAIAgent, AgentGroupChat
from semantic_kernel.agents.strategies import SequentialSelectionStrategy, RegexTerminationStrategy

async def run_blog_pipeline_sk(topic: str):
    kernel = Kernel()
    
    # Create SK wrappers around Azure AI Agent Service agents
    sk_content_agent = AzureAIAgent(
        client=client,
        definition=content_agent,  # Azure AI Agent Service agent definition
    )
    
    sk_writer_agent = AzureAIAgent(
        client=client,
        definition=writer_agent,
    )
    
    sk_save_agent = AzureAIAgent(
        client=client,
        definition=save_agent,
    )
    
    # Create group chat with sequential selection
    group_chat = AgentGroupChat(
        agents=[sk_content_agent, sk_writer_agent, sk_save_agent],
        selection_strategy=SequentialSelectionStrategy(),  # Content → Writer → Save
        termination_strategy=RegexTerminationStrategy(
            pattern="BLOG_SAVED",
            agents=[sk_save_agent],
            maximum_iterations=10
        )
    )
    
    # Add the user message and run
    await group_chat.add_chat_message(
        message=f"Create a blog post about: {topic}"
    )
    
    async for response in group_chat.invoke():
        print(f"[{response.name}]: {response.content}")

# .NET version pattern
# var kernel = Kernel.CreateBuilder().Build();
# var contentAgent = await AzureAIAgent.CreateAsync(client, contentAgentDef, kernel);
# var groupChat = new AgentGroupChat(contentAgent, writerAgent, saveAgent);
```

### Sample Notebook

Full working example: `github.com/kinfey/MultiAIAgent/blob/main/09.AzureAIAgentWithSK02.ipynb`

---

## 10. AutoGen vs Semantic Kernel — Comparison

| Dimension | AutoGen | Semantic Kernel |
| --- | --- | --- |
| **Primary Focus** | Multi-agent conversations & coordination | LLM orchestration + plugin ecosystem |
| **Learning Curve** | Moderate — agent-centric mental model | Steeper — kernel, plugins, planners, memory |
| **Multi-Agent API** | `GroupChat`, `RoundRobin`, `Swarm`, `Magentic-One` | `AgentGroupChat` + selection/termination strategies |
| **Planning** | Human-defined turn-taking or LLM-selected | Built-in `FunctionChoiceBehavior`, Stepwise Planner |
| **Plugin/Tool System** | Function calling via agent tools | `KernelPlugin` + `KernelFunction` decorators |
| **Memory** | External (bring your own) | Built-in memory connectors (volatile, Redis, etc.) |
| **Language Support** | Python (primary), .NET (preview) | Python + .NET (equal support) |
| **Best For** | Research, complex agentic workflows | Enterprise app integration, RAG pipelines |
| **Azure AI Agent Integration** | `AzureAIAgent` in `autogen_ext.agents.azure` | `AzureAIAgent` in `semantic_kernel.agents` |
| **Human-in-the-Loop** | Native `UserProxyAgent` support | Via custom termination strategy |
| **Code Execution** | Built-in Docker/local executor | Delegates to Azure AI Agent Code Interpreter |

### When to Choose AutoGen

- You need **dynamic agent-to-agent conversations** (not just sequential pipelines)
- You're building **research agents** that need to explore and backtrack
- You want **human-in-the-loop** at natural checkpoints
- Your team prefers a **conversation-first** mental model

### When to Choose Semantic Kernel

- You're integrating agents into an **existing .NET enterprise application**
- You need rich **plugin ecosystem** (auth, email, calendar, databases)
- You want **automatic planning** from natural language goals
- You're building **RAG pipelines** alongside agents

---

## 11. Agent Tools Deep Dive

### Grounding with Bing

```mermaid
sequenceDiagram
    participant Client
    participant AgentService as "Azure AI Agent Service"
    participant LLM as "LLM (GPT-4o)"
    participant Bing as "Bing Search API"

    Client->>AgentService: CreateRun (topic: "AI in healthcare")
    AgentService->>LLM: Process instructions + message
    LLM->>AgentService: ToolCall: bing_search(query="AI healthcare trends 2024")
    AgentService->>Bing: Execute search
    Bing->>AgentService: Results with URLs and snippets
    AgentService->>LLM: Tool result (search data + citations)
    LLM->>AgentService: Final response with grounded content
    AgentService->>Client: Message with citations
```

**Setup:**

1. Create a Bing Search resource in Azure
2. Add the Bing connection in Azure AI Foundry (Settings → Connections)
3. Reference the connection name when creating the agent

### Code Interpreter

```mermaid
sequenceDiagram
    participant Client
    participant AgentService as "Azure AI Agent Service"
    participant LLM as "LLM (GPT-4o)"
    participant Sandbox as "Sandboxed Python"

    Client->>AgentService: CreateRun (content: "Save this blog post...")
    AgentService->>LLM: Process instructions
    LLM->>AgentService: ToolCall: code_interpreter(code="with open('blog.md','w')...")
    AgentService->>Sandbox: Execute Python code
    Sandbox->>AgentService: Output + file artifact created
    AgentService->>LLM: Code execution result
    LLM->>AgentService: "File saved as blog.md"
    AgentService->>Client: Message + file_id reference
    Client->>AgentService: DownloadFile(file_id)
    AgentService->>Client: File bytes (blog.md)
```

### Function Calling (Custom Tools)

Function calling allows agents to call your own business logic:

```python
from azure.ai.projects.models import FunctionTool

# Define your custom function
def get_company_data(company_name: str) -> str:
    """Fetch internal company data from CRM"""
    # Your business logic here
    return f"Revenue: $10M, Employees: 500, Founded: 2015"

# Register it as a tool
function_tool = FunctionTool(functions={get_company_data})

agent = client.agents.create_agent(
    model="gpt-4o",
    name="data-agent",
    instructions="Fetch and analyze company data when asked.",
    tools=function_tool.definitions,
)
```

### Azure AI Search Integration

```python
from azure.ai.projects.models import AzureAISearchTool

# Connect to your AI Search index
search_tool = AzureAISearchTool(
    index_connection_id="<ai-search-connection-id>",
    index_name="your-knowledge-base-index"
)

agent = client.agents.create_agent(
    model="gpt-4o",
    name="knowledge-agent",
    instructions="Answer questions using the knowledge base.",
    tools=search_tool.definitions,
    tool_resources=search_tool.resources,
)
```

---

## 12. Architecture Diagrams

### Complete Multi-Agent System Architecture

```mermaid
flowchart TD
    User["👤 Enterprise User"]
    
    subgraph Orchestration ["Orchestration Layer (AutoGen OR Semantic Kernel)"]
        Orch["Orchestrator\n(GroupChat / AgentGroupChat)"]
        Wrapper1["Agent Wrapper 1\n(Content Collection)"]
        Wrapper2["Agent Wrapper 2\n(Writer)"]
        Wrapper3["Agent Wrapper 3\n(Save)"]
    end

    subgraph AAAS ["Azure AI Agent Service"]
        direction LR
        Agent1["Content Agent\nModel: GPT-4o"]
        Agent2["Writer Agent\nModel: GPT-4o / Llama 3"]
        Agent3["Save Agent\nModel: GPT-4o"]
        Thread1["Thread 1"]
        Thread2["Thread 2"]
        Thread3["Thread 3"]
    end

    subgraph Tools ["Built-in Tools"]
        Bing["Grounding\nwith Bing"]
        CodeInt["Code\nInterpreter"]
    end

    subgraph Storage ["Azure Storage"]
        Files["Agent Files\n(code interpreter output)"]
        Threads["Thread History\n(persistent messages)"]
    end

    User --> Orch
    Orch --> Wrapper1 & Wrapper2 & Wrapper3
    Wrapper1 --> Agent1
    Wrapper2 --> Agent2
    Wrapper3 --> Agent3
    Agent1 --> Thread1
    Agent2 --> Thread2
    Agent3 --> Thread3
    Agent1 --> Bing
    Agent3 --> CodeInt
    CodeInt --> Files
    Thread1 & Thread2 & Thread3 --> Threads

    style Orchestration fill:#EFF6FC,stroke:#0078D4
    style AAAS fill:#FFF4CE,stroke:#D83B01
    style Tools fill:#DFF6DD,stroke:#107C10
    style Storage fill:#F3F2F1,stroke:#605E5C
    style Orch fill:#0078D4,color:#fff
    style User fill:#107C10,color:#fff
```

---

## 13. Code Examples

### Complete Agent Lifecycle (Python)

```python
import time
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from azure.ai.projects.models import (
    BingGroundingTool,
    CodeInterpreterTool,
    RunStatus
)

# Initialize client
client = AIProjectClient.from_connection_string(
    credential=DefaultAzureCredential(),
    conn_str="<connection-string>"
)

# ──────────────────────────────────────
# Step 1: Create agents
# ──────────────────────────────────────

# Content Collection Agent
bing_connection = client.connections.get(connection_name="bing-search")
bing_tool = BingGroundingTool(connection_id=bing_connection.id)

content_agent = client.agents.create_agent(
    model="gpt-4o",
    name="content-collection-agent",
    instructions="Search the web and return research for the given blog topic.",
    tools=bing_tool.definitions,
    tool_resources=bing_tool.resources,
)

# Writer Agent
writer_agent = client.agents.create_agent(
    model="gpt-4o",
    name="writer-agent",
    instructions="Write a structured Markdown blog post from the given research.",
)

# Save Agent
code_tool = CodeInterpreterTool()
save_agent = client.agents.create_agent(
    model="gpt-4o",
    name="save-agent",
    instructions="Save the provided blog content to a .md file using Python.",
    tools=code_tool.definitions,
    tool_resources=code_tool.resources,
)

# ──────────────────────────────────────
# Step 2: Run each agent sequentially
# ──────────────────────────────────────

def run_agent(agent, user_message: str) -> str:
    """Create a thread, add a message, run the agent, return the response."""
    thread = client.agents.create_thread()
    
    client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content=user_message
    )
    
    run = client.agents.create_run(
        thread_id=thread.id,
        agent_id=agent.id
    )
    
    # Poll until complete
    while run.status in [RunStatus.QUEUED, RunStatus.IN_PROGRESS, RunStatus.REQUIRES_ACTION]:
        time.sleep(2)
        run = client.agents.get_run(thread_id=thread.id, run_id=run.id)
    
    if run.status == RunStatus.FAILED:
        raise Exception(f"Run failed: {run.last_error}")
    
    # Get the last assistant message
    messages = client.agents.list_messages(thread_id=thread.id)
    for msg in messages.data:
        if msg.role == "assistant":
            return msg.content[0].text.value
    
    return ""

# Execute pipeline
topic = "Building Multi-Agent Systems with Azure AI"

print("Step 1: Collecting research...")
research = run_agent(content_agent, f"Research this blog topic: {topic}")

print("Step 2: Writing blog post...")
blog_content = run_agent(writer_agent, f"Write a blog post using this research:\n{research}")

print("Step 3: Saving blog post...")
save_result = run_agent(save_agent, f"Save this blog post:\n{blog_content}")

print(f"Done! {save_result}")

# ──────────────────────────────────────
# Step 3: Cleanup (optional)
# ──────────────────────────────────────
client.agents.delete_agent(content_agent.id)
client.agents.delete_agent(writer_agent.id)
client.agents.delete_agent(save_agent.id)
```

### .NET Version (C#)

```csharp
using Azure.AI.Projects;
using Azure.Identity;

// Initialize client
var connectionString = "<connection-string>";
var client = new AIProjectClient(connectionString, new DefaultAzureCredential());
var agentsClient = client.GetAgentsClient();

// Create agent
var agentResponse = await agentsClient.CreateAgentAsync(
    model: "gpt-4o",
    name: "writer-agent",
    instructions: "Write comprehensive blog posts in Markdown format."
);
var agent = agentResponse.Value;

// Create thread and run
var threadResponse = await agentsClient.CreateThreadAsync();
var thread = threadResponse.Value;

await agentsClient.CreateMessageAsync(
    thread.Id,
    MessageRole.User,
    "Write a blog post about Azure AI Agent Service."
);

var runResponse = await agentsClient.CreateRunAsync(thread.Id, agent.Id);
var run = runResponse.Value;

// Poll for completion
do {
    await Task.Delay(TimeSpan.FromSeconds(2));
    runResponse = await agentsClient.GetRunAsync(thread.Id, run.Id);
    run = runResponse.Value;
} while (run.Status == RunStatus.Queued || run.Status == RunStatus.InProgress);

// Get response
var messages = agentsClient.GetMessages(thread.Id);
await foreach (var message in messages) {
    if (message.Role == MessageRole.Agent) {
        Console.WriteLine(message.ContentItems[0].As<MessageTextContent>().Text);
        break;
    }
}
```

---

## 14. Best Practices

### Agent Design

- ✅ **Single Responsibility**: Each agent should do one thing well — don't overload agents with multiple concerns
- ✅ **Clear instructions**: Write precise system prompts with expected input/output formats
- ✅ **Explicit output format**: Tell the agent exactly how to format its response (Markdown, JSON, plain text)
- ❌ **Avoid mega-agents**: One agent trying to search, write, AND save creates unpredictable behavior
- ❌ **Don't skip tool setup**: Verify connections (Bing, AI Search) are correctly configured before deploying

### Thread Management

- ✅ **Reuse threads** for ongoing conversations with the same user/session
- ✅ **New thread per pipeline run** for isolated, reproducible workflows
- ✅ **Clean up threads** after use to avoid storage accumulation
- ❌ **Don't share threads** across different agent pipelines — messages from one run can confuse subsequent runs

### Orchestration

- ✅ **Sequential for pipelines**: Use `RoundRobinGroupChat` (AutoGen) or `SequentialSelectionStrategy` (SK) for deterministic A→B→C flows
- ✅ **LLM-based selection for dynamic tasks**: Let the orchestrator's LLM decide which agent runs next when task flow is unpredictable
- ✅ **Define clear termination conditions**: Always set a termination condition to prevent infinite loops
- ❌ **Don't rely on message length** as a termination signal — use explicit keywords or structured output flags

### Model Selection

- ✅ Use **GPT-4o** for complex reasoning, writing, and multi-step planning
- ✅ Use **Llama 3.1-70B** for cost-sensitive scenarios with good instruction following
- ✅ Use **Cohere Command R+** for RAG-heavy workflows (optimized for retrieval)
- ❌ Don't use lightweight models (Phi-3-mini) for complex orchestration — they struggle with precise tool calling

### Security

- ✅ Use **Managed Identity** (`DefaultAzureCredential`) instead of API keys
- ✅ Store the connection string in **Azure Key Vault** or environment variables, never in code
- ✅ Apply **RBAC** — give agents only the permissions they need (principle of least privilege)
- ❌ Never hard-code credentials in notebooks or source files

---

## 15. Interview Talking Points

### "What is Azure AI Agent Service and how does it differ from the Assistants API?"

> Azure AI Agent Service is Microsoft's managed agent runtime within Azure AI Foundry. It follows the same Assistants API pattern (Agents, Threads, Runs, Tools) but adds enterprise-critical capabilities: support for open-source LLMs like Llama 3 and Mistral, enterprise connectors to SharePoint and Microsoft Fabric, data storage within your own Azure tenant (not OpenAI's), and Azure-native security with RBAC and private endpoints. The Assistants API is faster to start with but limited to OpenAI models and infrastructure.

### "How do AutoGen and Semantic Kernel complement Azure AI Agent Service?"

> Azure AI Agent Service defines and executes individual agents with tools. AutoGen and Semantic Kernel operate at a higher level — they orchestrate multiple agents into collaborative workflows. AutoGen wraps Azure AI agents as `AzureAIAgent` instances in a `GroupChat`, managing turn-taking and agent-to-agent communication. Semantic Kernel does the same via `AgentGroupChat` with pluggable selection strategies. Neither replaces the other; Azure AI Agent Service is the execution layer, AutoGen/SK is the coordination layer.

### "Walk me through the blog writing multi-agent pipeline."

> Three agents are defined in Azure AI Agent Service: a Content Collection agent with Grounding with Bing (real-time web search), a Writer agent powered purely by LLM, and a Save agent with Code Interpreter. AutoGen or Semantic Kernel wraps these as orchestrated agents. When given a topic, the Content agent searches the web and returns research, the Writer agent synthesizes a blog post from that research, and the Save agent uses Python's file I/O (via Code Interpreter) to persist the Markdown file. Each agent has a single responsibility, making the system modular and testable.

### "What is Grounding with Bing and why does it matter for agents?"

> Grounding with Bing is a built-in Azure AI Agent Service tool that connects agents to real-time Bing search results. It matters because LLMs have a knowledge cutoff and cannot access current information. With Grounding with Bing, an agent can search the web mid-conversation, retrieve current facts and citations, and include them in responses. This dramatically reduces hallucination on time-sensitive topics. The connection is managed by Azure — no separate Bing API key is needed in the agent code.

### "When would you choose AutoGen over Semantic Kernel for multi-agent orchestration?"

> Choose AutoGen when your workflow is conversation-driven, requires dynamic agent-to-agent negotiation, or benefits from human-in-the-loop at checkpoints. AutoGen's mental model (agents conversing) is natural for research and planning tasks. Choose Semantic Kernel when integrating agents into an existing enterprise .NET application, when you need the rich plugin ecosystem (databases, calendars, email), or when you want automatic planning from high-level goals. Semantic Kernel's equal Python and .NET support is also a major advantage in .NET shops.

### "How does Code Interpreter work within an agent?"

> Code Interpreter is a built-in Azure AI Agent Service tool that gives an agent access to a sandboxed Python runtime. When the agent needs to process data, generate visualizations, or save files, it writes Python code, and the agent service executes it in an isolated container. The output — including generated files — is stored as agent artifacts and retrieved by the client via the Files API. It's particularly useful for the Save Agent pattern: instead of building custom file persistence logic, the agent simply writes Python `open()` calls, and Code Interpreter handles the execution.

---

## 16. Learning Resources

| Resource | URL | Type |
| --- | --- | --- |
| Azure AI Agent Service Quickstart | https://learn.microsoft.com/en-us/azure/ai-services/agents/quickstart | Official Docs |
| Azure AI Agent Service Overview | https://learn.microsoft.com/en-us/azure/ai-services/agents/ | Official Docs |
| Microsoft AutoGen Documentation | https://microsoft.github.io/autogen/dev/ | Official Docs |
| Semantic Kernel GitHub | https://github.com/microsoft/semantic-kernel | GitHub |
| Grounding with Bing Guide | https://learn.microsoft.com/en-us/azure/ai-services/agents/how-to/tools/bing-grounding | Official Docs |
| Code Interpreter Guide | https://learn.microsoft.com/en-us/azure/ai-services/agents/how-to/tools/code-interpreter | Official Docs |
| MultiAIAgent Sample Repo | https://github.com/kinfey/MultiAIAgent | GitHub Samples |
| AutoGen + Azure AI (Python) | https://github.com/kinfey/MultiAIAgent/blob/main/04.AzureAIAgentWithAutoGen02.ipynb | Notebook |
| Semantic Kernel + Azure AI (Python) | https://github.com/kinfey/MultiAIAgent/blob/main/09.AzureAIAgentWithSK02.ipynb | Notebook |
| Azure AI Foundry Portal | https://ai.azure.com | Portal |
| Quickstart ARM Template | https://portal.azure.com/#create/Microsoft.Template/uri/... | ARM Template |

---

*Last Updated: June 2026 | Source: Microsoft Tech Community — Educator Developer Blog*

---

## Additional Material from Semantic-Kernel-AI-Agent-Development.md

> Unique additions: plugin/tool-calling depth and thread-management.

> **Source:** [YouTube – Learn Live: Develop an AI agent with Semantic Kernel](https://www.youtube.com/watch?v=ySsiPmYXUTY&t=261s)\
****Platform:** Microsoft Learn Live / Microsoft Reactor\
****Topic:** Building AI Agents using Azure AI Foundry + Semantic Kernel SDK\
****Languages Covered:** Python, C#, Java

---

## 📋 Table of Contents

 1. [Overview](#overview)
 2. [What Is Semantic Kernel?](#what-is-semantic-kernel)
 3. [Core Architecture](#core-architecture)
 4. [Key Components](#key-components)
    - [The Kernel](#1-the-kernel)
    - [AI Service Connectors](#2-ai-service-connectors)
    - [Plugins & Functions](#3-plugins--functions)
    - [Memory & Vector Storage](#4-memory--vector-storage)
    - [Prompt Templates](#5-prompt-templates)
 5. [Azure AI Agent Service](#azure-ai-agent-service)
 6. [Building Your First AI Agent](#building-your-first-ai-agent)
    - [Environment Setup](#environment-setup)
    - [Creating the Kernel](#creating-the-kernel)
    - [Creating an Agent](#creating-an-agent)
    - [Managing Threads & Conversations](#managing-threads--conversations)
 7. [Plugins & Tool Calling](#plugins--tool-calling)
 8. [Multi-Agent Collaboration](#multi-agent-collaboration)
 9. [Key Concepts Summary Table](#key-concepts-summary-table)
10. [Architecture Flow Diagram](#architecture-flow-diagram)
11. [Code Examples](#code-examples)
12. [Best Practices](#best-practices)
13. [Learning Resources](#learning-resources)

---

## Overview

This session is part of the **Microsoft Learn Live** series and covers how to build intelligent AI agents using the **Semantic Kernel SDK** integrated with **Azure AI Foundry** (formerly Azure AI Studio).

The session walks through:

- What Semantic Kernel is and why it matters for AI agent development
- Core building blocks: Kernel, Plugins, Memory, Connectors
- How to use **Azure AI Agent Service** to create and manage agents
- Managing multi-turn conversation threads
- Enabling multi-agent collaboration using `AgentGroupChat`
- Practical, hands-on coding demonstrations

---

## What Is Semantic Kernel?

**Semantic Kernel (SK)** is an **open-source, lightweight SDK** maintained by Microsoft that acts as an **orchestration middleware** between your application code and Large Language Models (LLMs).

### Why Semantic Kernel?

| Problem | How Semantic Kernel Solves It |
| --- | --- |
| Tight coupling to one AI provider | Model-agnostic connector system – swap OpenAI for Mistral without rewriting code |
| No structure for LLM tool use | First-class function/plugin system with automatic function calling |
| No memory or context management | Built-in memory connectors for RAG and persistent context |
| Complexity of multi-agent systems | `AgentGroupChat` orchestration for agent collaboration |
| Production readiness | Observability, telemetry, and enterprise security hooks |

### Core Philosophy

```mermaid
flowchart LR
    A["🖥️ Code"] --> K["⚙️ Semantic Kernel"]
    B["🤖 AI Models"] --> K
    C["🧠 Memory"] --> K
    D["🔧 Plugins"] --> K
    K --> E["✨ Intelligent Agent"]
```

Semantic Kernel treats AI as a **first-class citizen** in software development – not an afterthought.

---

## Core Architecture

```mermaid
flowchart TD
    App(["🖥️ Your Application"])
    SK["⚙️ Semantic Kernel\n(Orchestrator Core)"]
    P["🔧 Plugins\n(Tools)"]
    M["🧠 Memory\n(RAG)"]
    C["🔌 Connectors\n(AI / Data)"]
    AI["🤖 AI Models & Services\nAzure OpenAI · OpenAI · Mistral · Llama · Claude"]

    App --> SK
    SK --> P
    SK --> M
    SK --> C
    P --> AI
    M --> AI
    C --> AI

    style App fill:#0078D4,color:#fff,stroke:none
    style SK fill:#5C2D91,color:#fff,stroke:none
    style P fill:#107C10,color:#fff,stroke:none
    style M fill:#D83B01,color:#fff,stroke:none
    style C fill:#008575,color:#fff,stroke:none
    style AI fill:#1b1b2f,color:#fff,stroke:#0078D4,stroke-width:2px
```

---

## Key Components

### 1. The Kernel

The **Kernel** is the central hub – the dependency injection container of Semantic Kernel. Every interaction flows through it.

- Manages the lifecycle of AI services
- Routes requests to the appropriate model or plugin
- Handles context and invocation pipelines

```python
# Python Example
from semantic_kernel import Kernel

kernel = Kernel()
```

```csharp
// C# Example
var kernel = Kernel.CreateBuilder()
    .AddAzureOpenAIChatCompletion(
        deploymentName: "gpt-4o",
        endpoint: "https://<your-resource>.openai.azure.com/",
        apiKey: "<your-api-key>")
    .Build();
```

---

### 2. AI Service Connectors

Connectors provide a **unified interface** to various AI providers. You swap providers without changing your agent logic.

| Connector | Description |
| --- | --- |
| `AzureOpenAIChatCompletion` | Azure-hosted GPT-4o, GPT-4, etc. |
| `OpenAIChatCompletion` | Direct OpenAI models |
| `AzureAIInferenceChatCompletion` | Models via Azure AI Foundry inference |
| `OllamaChatCompletion` | Locally hosted models (Llama, Mistral) |
| `HuggingFaceChatCompletion` | Open-source models via HuggingFace |

---

### 3. Plugins & Functions

**Plugins** are collections of **functions** that extend what the AI can do. They are the "tools" an agent can call.

There are two types of functions:

| Type | Description | Example |
| --- | --- | --- |
| **Native Functions** | Regular code methods decorated as SK functions | Fetch weather, call a database, send email |
| **Semantic Functions** | Prompt templates that call an LLM | Summarize text, translate language, classify content |

#### How Function Calling Works

```mermaid
sequenceDiagram
    participant U as 👤 User
    participant K as ⚙️ Kernel
    participant P as 🔧 WeatherPlugin
    participant L as 🤖 LLM

    U->>K: "What's the weather in London?"
    K->>L: Analyze intent + available tools
    L-->>K: Tool call → GetWeather("London")
    K->>P: Execute GetWeather("London")
    P-->>K: "22°C, sunny"
    K->>L: Append result to context
    L-->>K: Final natural language response
    K-->>U: "The weather in London is 22°C and sunny!"
```

#### Defining a Native Function (Python)

```python
from semantic_kernel.functions import kernel_function

class WeatherPlugin:
    @kernel_function(
        name="GetWeather",
        description="Gets the current weather for a given city"
    )
    def get_weather(self, city: str) -> str:
        # Actual API call logic here
        return f"The weather in {city} is 22°C and sunny."
```

#### Defining a Native Function (C#)

```csharp
public class WeatherPlugin
{
    [KernelFunction("GetWeather")]
    [Description("Gets the current weather for a given city")]
    public string GetWeather(string city)
    {
        // API call logic
        return $"The weather in {city} is 22°C and sunny.";
    }
}
```

---

### 4. Memory & Vector Storage

**Memory connectors** allow agents to retrieve relevant information from a vector database — enabling **Retrieval-Augmented Generation (RAG)**.

```mermaid
flowchart LR
    Q(["❓ User Query"])
    E["📐 Embedding\nModel"]
    VS["🗄️ Vector Store\nAzure AI Search / Qdrant"]
    RC["📄 Relevant\nChunks"]
    CTX["📋 Context\nAssembly"]
    LLM["🤖 LLM"]
    R(["✅ Grounded Response"])

    Q --> E
    E -->|"similarity search"| VS
    VS --> RC
    RC --> CTX
    Q --> CTX
    CTX --> LLM
    LLM --> R

    style Q fill:#0078D4,color:#fff,stroke:none
    style R fill:#107C10,color:#fff,stroke:none
    style VS fill:#5C2D91,color:#fff,stroke:none
    style LLM fill:#D83B01,color:#fff,stroke:none
```

#### Supported Vector Stores

| Store | Use Case |
| --- | --- |
| **Azure AI Search** | Enterprise-scale semantic + keyword hybrid search |
| **Qdrant** | High-performance open-source vector DB |
| **Pinecone** | Managed cloud vector DB |
| **Chroma** | Local development and testing |
| **In-Memory** | Prototyping, testing |
| **Azure Cosmos DB** | Multi-model DB with vector support |

---

### 5. Prompt Templates

Semantic Kernel supports **parameterized prompt templates** with variable substitution and function calls embedded directly in the prompt.

```
You are a helpful assistant.

{{$history}}

User: {{$user_input}}

Available tools: {{$tools}}

Respond concisely and accurately.
```

---

## Azure AI Agent Service

**Azure AI Agent Service** is a fully managed, cloud-hosted service within **Azure AI Foundry** that runs stateful AI agents with built-in:

- 🔒 **Authentication** via Azure Identity (RBAC-based)
- 💾 **Thread Management** (persistent conversation history)
- 🔧 **Tool Integration** (Bing, Azure AI Search, code interpreter, custom functions)
- 📊 **Observability & Tracing**

### How It Relates to Semantic Kernel

```mermaid
flowchart TD
    subgraph Foundry ["☁️ Azure AI Foundry"]
        direction TB
        AIAS["🛡️ Azure AI Agent Service\n────────────────────\n• Manages agent state\n• Stores conversation threads\n• Executes tool runs\n• Auth & RBAC security"]
    end

    SK["⚙️ Semantic Kernel SDK\nAzureAIAgent class"]
    App(["🖥️ Your Application"])

    App -->|"invoke / send message"| SK
    SK <-->|"REST API"| AIAS

    style Foundry fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
    style AIAS fill:#0078D4,color:#fff,stroke:none
    style SK fill:#5C2D91,color:#fff,stroke:none
    style App fill:#107C10,color:#fff,stroke:none
```

The `AzureAIAgent` class in Semantic Kernel **wraps** the Azure AI Agent Service REST API, giving you a Pythonic/C# developer experience.

---

## Building Your First AI Agent

### Environment Setup

#### Prerequisites

- Azure subscription with AI Foundry project created
- Python 3.10+ or .NET 8+
- Azure CLI authenticated (`az login`)

#### Python Setup

```bash
pip install semantic-kernel azure-identity
```

#### C# Setup

```bash
dotnet add package Microsoft.SemanticKernel
dotnet add package Microsoft.SemanticKernel.Agents.AzureAI
dotnet add package Azure.Identity
```

#### Configuration (`.env` or `appsettings.json`)

```env
AZURE_AI_FOUNDRY_ENDPOINT=https://<your-project>.services.ai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-4o
```

---

### Creating the Kernel

```python
# Python
import os
from azure.identity import DefaultAzureCredential
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.azure_ai_inference import AzureAIInferenceChatCompletion

kernel = Kernel()

kernel.add_service(
    AzureAIInferenceChatCompletion(
        ai_model_id="gpt-4o",
        endpoint=os.environ["AZURE_AI_FOUNDRY_ENDPOINT"],
        credential=DefaultAzureCredential()
    )
)
```

```csharp
// C#
var kernel = Kernel.CreateBuilder()
    .AddAzureOpenAIChatCompletion(
        deploymentName: "gpt-4o",
        endpoint: Environment.GetEnvironmentVariable("AZURE_AI_FOUNDRY_ENDPOINT"),
        credential: new DefaultAzureCredential())
    .Build();
```

---

### Creating an Agent

```python
# Python – Creating an Azure AI Agent
from semantic_kernel.agents import AzureAIAgent, AzureAIAgentSettings

async with (
    AzureAIAgent.create_client(credential=DefaultAzureCredential()) as client
):
    agent_definition = await client.agents.create(
        model="gpt-4o",
        name="TravelAgent",
        instructions="""
            You are a helpful travel assistant.
            Help users plan trips, book flights, and find hotels.
            Always ask for travel dates and budget.
        """
    )

    agent = AzureAIAgent(
        client=client,
        definition=agent_definition
    )
```

```csharp
// C#
AzureAIAgentSettings settings = new()
{
    Endpoint = new Uri(Environment.GetEnvironmentVariable("AZURE_AI_FOUNDRY_ENDPOINT")),
};

AzureAIAgent agent = await AzureAIAgent.CreateAsync(
    kernel: kernel,
    settings: settings,
    name: "TravelAgent",
    instructions: "You are a helpful travel assistant."
);
```

---

### Managing Threads & Conversations

**Threads** represent a single conversation session. They store the message history server-side in Azure AI Agent Service.

```python
# Python – Thread Management
async with AzureAIAgent.create_client(credential=DefaultAzureCredential()) as client:
    
    # Create a conversation thread
    thread = await client.agents.create_thread()
    
    try:
        # Send messages and get responses
        async for response in agent.invoke(
            thread_id=thread.id,
            messages="Plan a 5-day trip to Paris on a budget of $2000"
        ):
            print(response.content)
    finally:
        # Clean up thread when done
        await client.agents.delete_thread(thread.id)
```

#### Thread Lifecycle

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Created : create_thread()
    Created --> Active : send message
    Active --> ToolExecution : LLM requests tool
    ToolExecution --> Active : tool result returned
    Active --> Active : user sends next message
    Active --> Deleted : delete_thread()
    Deleted --> [*]

    note right of ToolExecution
        Plugins fire automatically
        Results appended to context
    end note
    note right of Created
        Thread ID stored
        server-side in
        Azure AI Agent Service
    end note
```

---

## Plugins & Tool Calling

### Registering Plugins with an Agent

```python
# Python – Adding Plugins to an Agent
from semantic_kernel.agents import AzureAIAgent

class ItineraryPlugin:
    @kernel_function(description="Creates a daily travel itinerary")
    def create_itinerary(self, destination: str, days: int, budget: float) -> str:
        return f"Day 1: Arrive in {destination}. Budget per day: ${budget/days:.0f}"
    
    @kernel_function(description="Finds hotels in a city within a budget")
    def find_hotels(self, city: str, max_price_per_night: float) -> str:
        return f"Found 3 hotels in {city} under ${max_price_per_night}/night"

# Register plugins on the kernel
kernel.add_plugin(ItineraryPlugin(), plugin_name="Itinerary")

# The agent will automatically call these functions when appropriate
```

### Automatic Function Calling Flow

```mermaid
sequenceDiagram
    participant U as 👤 User
    participant A as 🤖 Agent
    participant K as ⚙️ Kernel
    participant IP as 🔧 ItineraryPlugin

    U->>A: "Find hotels in Rome under $150/night"
    A->>K: Process intent with available plugins
    K->>A: Tool call → find_hotels(city="Rome", max_price=150)
    A->>IP: find_hotels(city="Rome", max_price_per_night=150)
    IP-->>A: "Found 3 hotels in Rome under $150/night"
    A->>K: Append tool result to context
    K-->>A: Generate final response
    A-->>U: "Great news! I found 3 hotels in Rome under $150/night. Here are your options..."
```

### Built-in Azure Tools Available

| Tool | Capability |
| --- | --- |
| **Bing Grounding** | Real-time web search within agent responses |
| **Azure AI Search** | Enterprise document retrieval |
| **Code Interpreter** | Execute Python code, generate charts |
| **File Search** | Search through uploaded documents |
| **Custom Functions** | Any native function you write |

---

## Multi-Agent Collaboration

### AgentGroupChat

`AgentGroupChat` enables multiple specialized agents to work together to solve a problem – each agent brings a different capability or perspective.

```mermaid
flowchart TD
    U(["👤 User Request"])
    GC["🗣️ AgentGroupChat\nOrchestrator"]
    TS["🛑 Termination Strategy\n(max turns · keyword · custom logic)"]

    subgraph Agents ["Specialized Agents"]
        PA["📋 Planner Agent"]
        RA["🔍 Researcher Agent"]
        WA["✍️ Writer Agent"]
    end

    R(["✅ Final Response to User"])

    U --> GC
    GC --> Agents
    PA <-->|"collaborate"| RA
    RA <-->|"collaborate"| WA
    WA <-->|"collaborate"| PA
    Agents --> TS
    TS -->|"not done yet"| GC
    TS -->|"done"| R

    style U fill:#0078D4,color:#fff,stroke:none
    style GC fill:#5C2D91,color:#fff,stroke:none
    style TS fill:#D83B01,color:#fff,stroke:none
    style R fill:#107C10,color:#fff,stroke:none
    style Agents fill:#EFF6FC,stroke:#5C2D91,stroke-width:2px
    style PA fill:#5C2D91,color:#fff,stroke:none
    style RA fill:#5C2D91,color:#fff,stroke:none
    style WA fill:#5C2D91,color:#fff,stroke:none
```

### Example Use Cases for Multi-Agent Systems

| Pattern | Agents Involved | Use Case |
| --- | --- | --- |
| **Writer + Critic** | ContentAgent + ReviewAgent | Generate and review marketing copy |
| **Planner + Executor** | PlanAgent + CodeAgent | Plan and implement software features |
| **Researcher + Synthesizer** | SearchAgent + SummaryAgent | Research topics and produce reports |
| **Debater pattern** | ExpertA + ExpertB + Moderator | Validate AI decisions by debate |

### Code: Setting Up AgentGroupChat (Python)

```python
from semantic_kernel.agents import AgentGroupChat, AzureAIAgent
from semantic_kernel.agents.strategies import TerminationStrategy

# Define termination: stop after 10 turns or when "DONE" is in the response
class SimpleTermination(TerminationStrategy):
    async def should_terminate(self, agent, history):
        return len(history) > 10 or "DONE" in history[-1].content

# Create agents
planner = AzureAIAgent(...)  # Planning agent
researcher = AzureAIAgent(...)  # Research agent

# Create group chat
group_chat = AgentGroupChat(
    agents=[planner, researcher],
    termination_strategy=SimpleTermination()
)

# Run the collaboration
async for message in group_chat.invoke(
    messages="Research and summarize the latest trends in quantum computing"
):
    print(f"[{message.author_name}]: {message.content}")
```

---

## Key Concepts Summary Table

| Concept | Description | Analogy |
| --- | --- | --- |
| **Kernel** | Central orchestrator managing all components | Like a DI container / application host |
| **Plugin** | A named collection of functions | Like a NuGet package / Python module |
| **Function** | An individual capability the AI can invoke | Like a REST API endpoint |
| **Connector** | Bridge to an AI service or data store | Like a database driver |
| **Thread** | A stateful conversation session | Like a chat history record |
| **Agent** | An AI entity with instructions and tools | Like a specialized employee |
| **AgentGroupChat** | Multiple agents collaborating together | Like a team meeting |
| **Memory** | Persistent context via vector search | Like a knowledge base |
| **Prompt Template** | Reusable, parameterized prompt | Like an HTML template |

---

## Architecture Flow Diagram

### Single Agent — Complete Lifecycle

```mermaid
flowchart TD
    U(["👤 User Input"])

    subgraph SK ["⚙️ Semantic Kernel"]
        direction TB
        S1["1️⃣ Parse user intent"]
        S2["2️⃣ Select plugins / tools"]
        S3["3️⃣ Auto function calling"]
        S4["4️⃣ Retrieve memory (RAG)"]
        S5["5️⃣ Build complete LLM context"]
        S6["6️⃣ Call Azure OpenAI / AI model"]
        S7["7️⃣ Return structured response"]
        S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7
    end

    subgraph AIAS ["☁️ Azure AI Agent Service"]
        direction TB
        T1["💾 Stores thread history"]
        T2["🔧 Manages tool execution"]
        T3["🔒 Handles auth & security"]
    end

    RES(["📤 Response to User"])

    U --> SK
    SK <-->|"thread state / tool runs"| AIAS
    SK --> RES

    style U fill:#0078D4,color:#fff,stroke:none
    style RES fill:#107C10,color:#fff,stroke:none
    style SK fill:#EFF6FC,stroke:#5C2D91,stroke-width:2px
    style AIAS fill:#FFF4CE,stroke:#D83B01,stroke-width:2px
    style S1 fill:#5C2D91,color:#fff,stroke:none
    style S2 fill:#5C2D91,color:#fff,stroke:none
    style S3 fill:#5C2D91,color:#fff,stroke:none
    style S4 fill:#5C2D91,color:#fff,stroke:none
    style S5 fill:#5C2D91,color:#fff,stroke:none
    style S6 fill:#5C2D91,color:#fff,stroke:none
    style S7 fill:#5C2D91,color:#fff,stroke:none
    style T1 fill:#D83B01,color:#fff,stroke:none
    style T2 fill:#D83B01,color:#fff,stroke:none
    style T3 fill:#D83B01,color:#fff,stroke:none
```

---

## Code Examples

### Complete End-to-End Agent (Python)

```python
import asyncio
import os
from azure.identity import DefaultAzureCredential
from semantic_kernel import Kernel
from semantic_kernel.agents import AzureAIAgent
from semantic_kernel.functions import kernel_function

# --- 1. Define a Plugin ---
class MathPlugin:
    @kernel_function(description="Adds two numbers together")
    def add(self, a: float, b: float) -> float:
        return a + b

    @kernel_function(description="Multiplies two numbers")
    def multiply(self, a: float, b: float) -> float:
        return a * b

# --- 2. Setup Kernel with Plugin ---
kernel = Kernel()
kernel.add_plugin(MathPlugin(), plugin_name="Math")

# --- 3. Create & Use Agent ---
async def main():
    async with AzureAIAgent.create_client(
        credential=DefaultAzureCredential()
    ) as client:
        
        # Create agent definition in Azure
        agent_definition = await client.agents.create(
            model="gpt-4o",
            name="MathAssistant",
            instructions="You are a math assistant. Use the available tools to solve math problems."
        )
        
        # Wrap with SK AzureAIAgent
        agent = AzureAIAgent(
            client=client,
            definition=agent_definition,
            kernel=kernel
        )
        
        # Create a conversation thread
        thread = await client.agents.create_thread()
        
        try:
            # Interact with the agent
            async for response in agent.invoke(
                thread_id=thread.id,
                messages="What is 42 multiplied by 7, then add 15?"
            ):
                print(f"Agent: {response.content}")
        finally:
            # Cleanup
            await client.agents.delete_thread(thread.id)
            await client.agents.delete(agent_definition.id)

asyncio.run(main())
```

### Complete End-to-End Agent (C#)

```csharp
using Azure.Identity;
using Microsoft.SemanticKernel;
using Microsoft.SemanticKernel.Agents;
using Microsoft.SemanticKernel.Agents.AzureAI;
using System.ComponentModel;

// 1. Define Plugin
public class MathPlugin
{
    [KernelFunction("Add")]
    [Description("Adds two numbers together")]
    public double Add(double a, double b) => a + b;

    [KernelFunction("Multiply")]
    [Description("Multiplies two numbers")]
    public double Multiply(double a, double b) => a * b;
}

// 2. Main program
var credential = new DefaultAzureCredential();
var endpoint = new Uri(Environment.GetEnvironmentVariable("AZURE_AI_FOUNDRY_ENDPOINT")!);

// Build kernel with plugin
var kernel = Kernel.CreateBuilder()
    .AddAzureOpenAIChatCompletion("gpt-4o", endpoint.ToString(), credential)
    .Build();
kernel.Plugins.AddFromType<MathPlugin>();

// 3. Create Agent
AzureAIAgentSettings settings = new() { Endpoint = endpoint };

AzureAIAgent agent = await AzureAIAgent.CreateAsync(
    kernel: kernel,
    settings: settings,
    name: "MathAssistant",
    instructions: "You are a math assistant. Use the available tools to solve problems."
);

// 4. Create Thread and Chat
AgentThread thread = await agent.CreateThreadAsync();

try
{
    await foreach (var response in agent.InvokeAsync(
        thread.Id,
        "What is 42 multiplied by 7, then add 15?"))
    {
        Console.WriteLine($"Agent: {response.Content}");
    }
}
finally
{
    await thread.DeleteAsync();
    await agent.DeleteAsync();
}
```

---

## Best Practices

### Agent Design

- ✅ Give agents **clear, specific instructions** – ambiguous instructions lead to unpredictable behavior
- ✅ Use **descriptive function names and descriptions** so the LLM can select the right tool
- ✅ **Limit agent scope** – specialized agents outperform generalist ones
- ✅ Always **clean up threads** after conversations end to avoid cost accumulation
- ❌ Don't put all capabilities in a single agent – use multi-agent patterns instead

### Plugin Development

- ✅ Keep function descriptions **concise but informative** (the LLM reads them)
- ✅ Functions should have **clear return types** – avoid unstructured text where possible
- ✅ **Validate inputs** inside functions – the LLM may call with unexpected arguments
- ✅ Make functions **idempotent** where possible for reliability

### Production Readiness

- ✅ Use `DefaultAzureCredential` for authentication – never hardcode API keys
- ✅ Enable **telemetry** with Application Insights for agent observability
- ✅ Implement **retry logic** – LLM calls can fail transiently
- ✅ Set **max token limits** to control cost
- ✅ Use **structured logging** to trace agent decisions

### Cost Optimization

- ✅ Use `gpt-4o-mini` for simple classification/extraction tasks
- ✅ Reserve `gpt-4o` for complex reasoning
- ✅ Cache frequently used plugin results
- ✅ Keep conversation threads short – long history = higher token cost

---

## Learning Resources

| Resource | Link | Type |
| --- | --- | --- |
| Semantic Kernel Overview | [learn.microsoft.com/semantic-kernel](https://learn.microsoft.com/en-us/semantic-kernel/overview/) | Official Docs |
| Azure AI Agent Service Docs | [learn.microsoft.com/azure/ai-services/agents](https://learn.microsoft.com/en-us/azure/ai-services/agents/overview) | Official Docs |
| Semantic Kernel GitHub | [github.com/microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) | Code Samples |
| SK Cookbook | [github.com/microsoft/SemanticKernelCookBook](https://github.com/microsoft/SemanticKernelCookBook) | Tutorials |
| Azure AI Foundry Portal | [ai.azure.com](https://ai.azure.com) | Platform |
| Microsoft Reactor Sessions | [developer.microsoft.com/reactor](https://developer.microsoft.com/en-us/reactor/) | Live Training |

---

## Interview-Ready Talking Points

### "What is Semantic Kernel and how does it differ from LangChain?"

> Semantic Kernel is Microsoft's open-source SDK for orchestrating LLMs with application code. Like LangChain, it provides abstractions for prompts, memory, and tools — but SK has stronger first-class support for Microsoft Azure services, a more mature C# SDK, built-in enterprise security patterns, and tighter integration with Azure AI Foundry for managed agent hosting.

### "How does automatic function calling work?"

> When you register plugins with a kernel, Semantic Kernel exposes the function signatures and descriptions to the LLM. When the LLM determines a function is needed to answer a question, it emits a structured "tool call" in its response. Semantic Kernel intercepts this, executes the actual function, appends the result to the conversation, and calls the LLM again — all transparently.

### "What problem does AgentGroupChat solve?"

> Complex workflows often require different types of expertise. AgentGroupChat lets you define specialized agents (e.g., a researcher, a coder, a reviewer) and orchestrate them to collaborate on a task. Each agent can see what the others said and respond accordingly, with a termination strategy deciding when the group has reached a satisfactory result.

### "How are Azure AI Agent Service threads different from just storing chat history yourself?"

> Azure AI Agent Service manages threads server-side — they persist between calls, support file attachments, handle tool-run lifecycle (including retry and failure tracking), and store results securely in your Azure tenant. You don't need to implement your own history store, serialization, or concurrency handling.

---

*Last Updated: June 2026 | Based on Learn Live: Develop an AI agent with Semantic Kernel*

---

## Additional Material from Microsoft-Agent-Framework-Complete-Guide.md

> Unique additions: migration-paths and enterprise-adoption guidance.

> **Sources:** [Microsoft Foundry Blog — Introducing Microsoft Agent Framework](https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/)**Authors:** Takuto Higuchi, Shawn Henry, Elijah Straight **Last Updated:** June 2026

---

## Table of Contents

 1. [What is Microsoft Agent Framework?](#1-what-is-microsoft-agent-framework)
 2. [Core Architecture — Four Pillars](#2-core-architecture--four-pillars)
 3. [Key Components and Services](#3-key-components-and-services)
 4. [How It Works — Technical Deep Dive](#4-how-it-works--technical-deep-dive)
 5. [Orchestration Patterns](#5-orchestration-patterns)
 6. [Classic vs New — SK & AutoGen vs Agent Framework](#6-classic-vs-new--sk--autogen-vs-agent-framework)
 7. [Migration Paths](#7-migration-paths)
 8. [Security and Governance](#8-security-and-governance)
 9. [Getting Started](#9-getting-started)
10. [Enterprise Adoption](#10-enterprise-adoption)
11. [Interview Q&A Cheatsheet](#11-interview-qa-cheatsheet)

---

## 1. What is Microsoft Agent Framework?

Microsoft Agent Framework is a **unified open-source SDK and runtime** that consolidates capabilities from Semantic Kernel and AutoGen into a single, production-ready platform for building multi-agent AI systems. Announced in October 2025 by the Azure AI Foundry team, it bridges the gap between AI research prototyping and enterprise production deployment.

The framework addresses three core pain points that previously blocked production adoption:

- **API fragmentation** — incompatible interfaces across open-source agent frameworks
- **Dev-to-cloud gap** — local prototypes did not map cleanly to cloud deployments
- **Missing enterprise features** — observability, compliance, durability, and security were afterthoughts

Agent Framework is not a replacement for Semantic Kernel or AutoGen — both projects remain active — but it is now the primary investment focal point, unifying their strengths into a single coherent platform.

### Key Value Propositions

| Feature | Description |
| --- | --- |
| **Unified SDK** | Combines SK enterprise connectors + AutoGen multi-agent research patterns |
| **Protocol-first** | Native MCP, A2A, and OpenAPI support out of the box |
| **Cloud-agnostic** | Deploy to containers, on-premises, Azure, AWS, or multi-cloud |
| **Production-ready** | Durability, checkpointing, human-in-the-loop, CI/CD pipelines |
| **Declarative definitions** | YAML/JSON agent specs for version control and team templates |
| **Enterprise security** | Entra ID, RBAC, Content Safety, VNet integration |

---

## 2. Core Architecture — Four Pillars

```mermaid
flowchart TD
    User(["Developer / Enterprise App"])

    subgraph Pillar1["Pillar 1 — Open Standards"]
        MCP["MCP\nModel Context Protocol\nTool Discovery"]
        A2A["A2A\nAgent-to-Agent\nCross-Runtime Messaging"]
        OA["OpenAPI-First\nREST Integration\nNo Custom Wrappers"]
        CloudAgnostic["Cloud-Agnostic Runtime\nContainer / On-Prem / Multi-Cloud"]
    end

    subgraph Pillar2["Pillar 2 — Research-to-Production"]
        Sequential["Sequential\nOrchestration"]
        Concurrent["Concurrent\nOrchestration"]
        GroupChat["Group Chat\nOrchestration"]
        Handoff["Handoff\nOrchestration"]
        Dynamic["Dynamic Task Ledger\nAgentic Orchestration"]
    end

    subgraph Pillar3["Pillar 3 — Extensible by Design"]
        Connectors["Built-in Connectors\nAzure AI Foundry, Graph,\nFabric, SharePoint, MongoDB"]
        Memory["Pluggable Memory\nRedis, Pinecone, Qdrant,\nWeaviate, PostgreSQL"]
        Declarative["Declarative Specs\nYAML / JSON\nVersion-Controlled"]
    end

    subgraph Pillar4["Pillar 4 — Production Ready"]
        OTel["OpenTelemetry\nObservability"]
        Security["VNet + Entra ID\nRBAC + Content Safety"]
        Durability["Checkpointing\nPause / Resume\nError Recovery"]
        HITL["Human-in-the-Loop\nApproval Workflows"]
        CICD["CI/CD\nGitHub Actions\nAzure DevOps"]
    end

    Output(["Production Multi-Agent App"])

    User --> Pillar1
    Pillar1 --> Pillar2
    Pillar2 --> Pillar3
    Pillar3 --> Pillar4
    Pillar4 --> Output

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef p1Node      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef p2Node      fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef p3Node      fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef p4Node      fill:#00B294,stroke:#007D68,color:#fff
    classDef outputNode  fill:#605E5C,stroke:#3B3A39,color:#fff

    class User userNode
    class MCP,A2A,OA,CloudAgnostic p1Node
    class Sequential,Concurrent,GroupChat,Handoff,Dynamic p2Node
    class Connectors,Memory,Declarative p3Node
    class OTel,Security,Durability,HITL,CICD p4Node
    class Output outputNode
```

### Pillar 1: Open Standards & Interoperability

- **MCP (Model Context Protocol):** Dynamic tool discovery and invocation — agents find and call tools without hardcoded bindings
- **Agent-to-Agent (A2A):** Cross-runtime collaboration via structured async messaging; agents from different runtimes can hand off tasks
- **OpenAPI-first:** Any REST API becomes an agent tool automatically through OpenAPI spec import — no custom wrapper code
- **Cloud-agnostic runtime:** Same binary runs in a Docker container locally, in Azure Container Apps, on-premises, or across clouds

### Pillar 2: Research-to-Production Pipeline

Supports five orchestration topologies, allowing developers to choose the right pattern per use case without rewriting agent logic:

- **Sequential:** Steps execute in order; output of one agent feeds the next
- **Concurrent:** Fan-out parallel execution; results merged via aggregator
- **Group Chat:** LLM-moderated multi-turn discussion between specialized agents
- **Handoff:** One agent transfers control with context to another based on topic/capability
- **Dynamic Task Ledger:** Orchestrator generates and tracks a dynamic work queue, routing tasks as they emerge

### Pillar 3: Extensible by Design

**Built-in Connectors:**

| Category | Services |
| --- | --- |
| Microsoft | Azure AI Foundry, Microsoft Graph, Microsoft Fabric, SharePoint, Azure Logic Apps |
| Third-party | Oracle, Amazon Bedrock, MongoDB, Elastic |
| SaaS | Thousands via Azure Logic Apps connectors |

**Memory Backends (Pluggable):**

- **Vector stores:** Redis, Pinecone, Qdrant, Weaviate, Elasticsearch
- **Relational:** PostgreSQL with pgvector extension
- **Custom:** Implement `IMemoryStore` interface for any backend

**Declarative Agent Specs:**

```yaml
name: ResearchAgent
description: Searches and summarizes technical documents
model: gpt-4o
tools:
  - type: web_search
  - type: file_search
    index: my-azure-ai-search-index
memory:
  backend: qdrant
  collection: agent-memory
instructions: |
  You are a technical research specialist. Always cite sources.
```

### Pillar 4: Production Readiness

- **OpenTelemetry:** Every agent call emits traces, spans, and metrics to Azure Monitor, Grafana, or any OTel-compatible backend
- **Durability:** Checkpointing saves agent state to durable storage — resume after failure or planned pause without replay
- **Human-in-the-Loop:** Define approval gates; agents pause and surface decisions to human reviewers before proceeding
- **CI/CD Integration:** Agent definitions are declarative files — branch, PR, test, and deploy agents just like application code

---

## 3. Key Components and Services

| Component | Layer | Role |
| --- | --- | --- |
| **Agent** | Core | Stateful unit with tools, memory, instructions, and an LLM backbone |
| **Tool** | Core | Callable function — built-in (web search, code interpreter) or custom via MCP/OpenAPI |
| **Workflow** | Orchestration | Graph-based multi-agent topology with typed edges and checkpointing |
| **ChatAgent** | Specialization | Multi-turn conversation agent (replaces AutoGen's AssistantAgent) |
| **Memory Store** | State | Pluggable vector/relational backend for episodic and semantic memory |
| **Task Ledger** | Orchestration | Dynamic work queue managed by the orchestrator in agentic patterns |
| **@ai_function** | Python API | Decorator auto-inferring tool schema from type hints — no manual JSON schema |
| **ChatMessage** | Messaging | Unified message type replacing AutoGen's multiple message classes |
| **IMemoryStore** | Extensibility | Interface for custom memory backend plugins |
| **OTel Instrumentation** | Observability | Auto-emitted traces + spans for every agent call and tool use |

---

## 4. How It Works — Technical Deep Dive

```mermaid
flowchart LR
    DevReq(["Developer\nRequest"])

    subgraph Local["Local Development"]
        AgentDef["Agent Definition\nYAML / Code"]
        LocalRuntime["Local Runtime\nSame binary as prod"]
        LocalOTel["Local Telemetry\nConsole / Aspire"]
    end

    subgraph Protocol["Protocol Layer"]
        MCPServer["MCP Server\nTool Discovery"]
        A2AHub["A2A Hub\nAgent Messaging Bus"]
        OApiGW["OpenAPI Gateway\nREST Tool Import"]
    end

    subgraph Agents["Agent Layer"]
        Orch(["Orchestrator Agent\nTask Ledger"])
        AgentA["Agent A\nSpecialist 1"]
        AgentB["Agent B\nSpecialist 2"]
        AgentC["Agent C\nSpecialist 3"]
    end

    subgraph Memory["Memory Layer"]
        VectorDB["Vector Store\nSemantic Memory"]
        RelDB["Relational DB\nEpisodic Memory"]
        Checkpoint["Checkpoint Store\nDurable State"]
    end

    subgraph Cloud["Cloud / Production"]
        AzureFoundry["Azure AI\nFoundry Agent Service"]
        ACA["Azure Container\nApps Runtime"]
        Monitor["Azure Monitor\nOTel Traces"]
        ContentSafety["Azure AI\nContent Safety"]
    end

    Output(["Final Response\nto User"])

    DevReq --> AgentDef --> LocalRuntime --> A2AHub
    A2AHub --> MCPServer --> AgentA
    A2AHub --> OApiGW --> AgentB
    Orch --> A2AHub
    AgentA --> VectorDB
    AgentB --> RelDB
    Orch --> Checkpoint
    LocalRuntime -.->|"same code"| ACA
    ACA --> AzureFoundry
    ACA --> Monitor
    AgentA --> ContentSafety
    AgentC --> Output

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff

    class DevReq userNode
    class AgentDef,LocalRuntime,LocalOTel processNode
    class MCPServer,A2AHub,OApiGW infraNode
    class Orch,AgentA,AgentB,AgentC aiNode
    class VectorDB,RelDB,Checkpoint dataNode
    class AzureFoundry,ACA,Monitor,ContentSafety infraNode
    class Output outputNode
```

**Step-by-step execution flow:**

1. **Developer defines the agent** — using YAML declarative spec or Python/C# code with `@ai_function` decorators on tools
2. **Local runtime starts** — identical binary to production; telemetry emits to local console or .NET Aspire dashboard
3. **Orchestrator receives task** — creates a task ledger, plans sub-tasks, assigns to specialist agents
4. **Protocol negotiation** — agents discover tools via MCP, communicate via A2A structured messages, call REST APIs via OpenAPI gateway
5. **Specialist agents execute** — each agent queries memory (vector/relational), calls tools, generates partial results
6. **State checkpoint saved** — at each milestone, state is serialized to durable store; failure at any step triggers resume, not full replay
7. **Human-in-the-loop gate** — if an approval workflow is defined, agent pauses and surfaces decision to reviewer
8. **Results aggregated** — orchestrator collects outputs, synthesizes final response, emits OTel spans
9. **Same code deploys to cloud** — `az containerapp up` deploys the same runtime image to Azure; zero code rewrites needed

---

## 5. Orchestration Patterns

```mermaid
flowchart TD
    Input(["User Task"])

    subgraph Sequential["Sequential Orchestration"]
        S1["Agent 1\nData Fetch"] --> S2["Agent 2\nAnalysis"] --> S3["Agent 3\nReport"]
    end

    subgraph Concurrent["Concurrent Orchestration"]
        C0["Splitter"] --> C1["Agent A\nPath 1"]
        C0 --> C2["Agent B\nPath 2"]
        C0 --> C3["Agent C\nPath 3"]
        C1 --> Agg["Aggregator"]
        C2 --> Agg
        C3 --> Agg
    end

    subgraph GroupChat["Group Chat Orchestration"]
        Mod["LLM Moderator"] --> GA["Domain Expert A"]
        Mod --> GB["Domain Expert B"]
        GA --> Mod
        GB --> Mod
    end

    subgraph Handoff["Handoff Orchestration"]
        H1["Triage Agent"] -->|"topic: billing"| H2["Billing Agent"]
        H1 -->|"topic: tech"| H3["Tech Support Agent"]
    end

    subgraph Dynamic["Dynamic Task Ledger"]
        DOrch["Orchestrator\nTask Ledger"] -->|"creates tasks"| DT1["Task 1"]
        DOrch --> DT2["Task 2"]
        DT1 -->|"spawns"| DT3["Task 3"]
        DT2 --> DOrch
    end

    Input --> Sequential
    Input --> Concurrent
    Input --> GroupChat
    Input --> Handoff
    Input --> Dynamic

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff

    class Input userNode
    class S1,S2,S3 aiNode
    class C0,Agg processNode
    class C1,C2,C3 aiNode
    class Mod,GA,GB aiNode
    class H1,H2,H3 aiNode
    class DOrch processNode
    class DT1,DT2,DT3 dataNode
```

| Pattern | When to Use | Latency | Complexity |
| --- | --- | --- | --- |
| **Sequential** | Dependent pipeline steps; audit trails | Highest | Low |
| **Concurrent** | Independent parallel subtasks | Lowest | Medium |
| **Group Chat** | Debate, peer review, consensus building | Medium | Medium |
| **Handoff** | Customer service routing; topic-based delegation | Low | Low |
| **Dynamic Task Ledger** | Unknown task scope at start; emergent planning | Variable | High |

---

## 6. Classic vs New — SK & AutoGen vs Agent Framework

| Dimension | Semantic Kernel (Classic) | AutoGen (Classic) | Agent Framework (New) |
| --- | --- | --- | --- |
| **Primary Focus** | Enterprise SDK with connectors and plugins | Research-grade multi-agent orchestration | Unified: SK stability + AutoGen innovation |
| **Interoperability** | Plugins, MCP (partial), OpenAPI | Limited tool integration, no A2A | Native MCP + A2A + OpenAPI, cloud-agnostic |
| **Memory** | Multiple vector store connectors | In-memory buffer + optional external | Pluggable across all stores, persistent + adaptive |
| **Orchestration** | Deterministic + some dynamic | LLM-driven dynamic (GroupChat) | Both: deterministic, dynamic, graph-based Workflow API |
| **Enterprise Readiness** | Telemetry + observability | Minimal; research-first | Full: approvals, CI/CD, durability, VNet |
| **API Surface (Python)** | `kernel.add_plugin()`, `@kernel_function` | `AssistantAgent`, `GroupChat`, `FunctionTool` | `Agent`, `@ai_function`, `ChatMessage`, `Workflow` |
| **API Surface (.NET)** | `Microsoft.SemanticKernel.*` | Limited .NET support | `Microsoft.Extensions.AI.*` |
| **Durability** | No built-in checkpointing | No built-in checkpointing | Checkpoint store; pause/resume; error recovery |
| **Human-in-the-Loop** | Manual implementation required | Manual implementation required | Built-in approval workflow primitive |
| **Dev-to-Prod Gap** | Moderate — some rewrites for cloud | High — local ≠ cloud runtime | Zero — same binary runs locally and in production |
| **Protocol Standard** | Partial MCP support | Not supported | Full MCP + A2A specification compliance |
| **Declarative Config** | Partial (prompt templates) | None | Full YAML/JSON agent specs with version control |
| **Primary Investment** | Maintained, not primary | Maintained, not primary | Primary Microsoft investment focal point |

**Use Agent Framework when:**

- Building multi-agent systems targeting production Azure or multi-cloud
- You need human-in-the-loop approvals, durable long-running agents, or CI/CD pipelines for agents
- You want protocol-standard interoperability (MCP/A2A) with external ecosystems
- Starting a new project — the unified SDK is the recommended path

**Use Semantic Kernel directly when:**

- You have deep existing SK codebase investment with heavy kernel/plugin patterns
- Your use case is primarily .NET and uses SK-specific orchestration that isn't yet in Agent Framework

**Use AutoGen directly when:**

- Research-grade multi-agent experiments where production deployment is not the goal
- You rely on specific AutoGen research features (debate patterns, emergent orchestration) not yet ported

---

## 7. Migration Paths

### From Semantic Kernel to Agent Framework

```python
# BEFORE — Semantic Kernel
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion

kernel = Kernel()
kernel.add_service(AzureChatCompletion(deployment_name="gpt-4o", ...))
kernel.add_plugin(MyPlugin(), plugin_name="my_plugin")
result = await kernel.invoke("my_plugin", "my_function", input="query")
```

```python
# AFTER — Agent Framework
from agent_framework import Agent
from agent_framework.azure_ai import AzureAIFoundryConnection

agent = Agent(
    name="MyAgent",
    model="gpt-4o",
    connection=AzureAIFoundryConnection(...),
    tools=[my_tool],  # @ai_function decorated functions
)
result = await agent.run("query")
```

**Migration checklist (SK → Agent Framework):**

- `Kernel` → `Agent` (stateful, with built-in memory)
- `KernelPlugin` → `Tool` (auto-schema via `@ai_function`)
- `@kernel_function` → `@ai_function` decorator
- `Microsoft.SemanticKernel.*` → `Microsoft.Extensions.AI.*` (.NET)
- Thread management → built-in multi-turn `ChatAgent`
- External memory wiring → `memory.backend` in agent spec

### From AutoGen to Agent Framework

```python
# BEFORE — AutoGen
from autogen import AssistantAgent, UserProxyAgent, GroupChat

assistant = AssistantAgent("assistant", llm_config={"model": "gpt-4o"})
user_proxy = UserProxyAgent("user_proxy", human_input_mode="NEVER")
group_chat = GroupChat(agents=[assistant, user_proxy], messages=[])
manager = GroupChatManager(groupchat=group_chat)
user_proxy.initiate_chat(manager, message="Analyze this data")
```

```python
# AFTER — Agent Framework
from agent_framework import ChatAgent, Workflow

analyst = ChatAgent(name="DataAnalyst", model="gpt-4o", tools=[data_tool])
reviewer = ChatAgent(name="Reviewer", model="gpt-4o")

workflow = Workflow()
workflow.add_agent(analyst)
workflow.add_agent(reviewer)
workflow.add_edge(analyst, reviewer, condition="draft_ready")

result = await workflow.run("Analyze this data")
```

**Migration checklist (AutoGen → Agent Framework):**

- `AssistantAgent` → `ChatAgent` (multi-turn by default)
- `FunctionTool` → `@ai_function` decorator with automatic schema inference
- `GroupChat` / `GraphFlow` → `Workflow` abstraction with typed graph edges
- Multiple message classes → unified `ChatMessage` type
- Event-driven pattern → typed, graph-based Workflow API with checkpointing

---

## 8. Security and Governance

```mermaid
flowchart TD
    UserRequest(["User / App Request"])

    subgraph AuthZ["Authentication & Authorization"]
        EntraID["Entra ID\nOAuth 2.0 / OIDC"]
        RBAC["Azure RBAC\nRole-Based Access\nper Agent / Tool"]
        ManagedID["Managed Identity\nNo Credential Storage"]
    end

    subgraph Network["Network Security"]
        VNet["Virtual Network\nPrivate Endpoints"]
        PrivateDNS["Private DNS\nNo Public Exposure"]
        TLS["TLS 1.3\nIn-Transit Encryption"]
    end

    subgraph Safety["AI Safety Controls"]
        ContentSafety["Azure AI Content Safety\nInput + Output Filtering"]
        GroundednessChk["Groundedness Check\nHallucination Detection"]
        HITL["Human-in-the-Loop\nApproval Gates"]
    end

    subgraph DataSec["Data Security"]
        CMK["Customer-Managed Keys\nCMK for Memory Stores"]
        LogAudit["Audit Logging\nEvery Tool Call + Decision"]
        DataSov["Data Sovereignty\nRegion-Pinned Deployment"]
    end

    subgraph Compliance["Compliance"]
        OTelTrace["OpenTelemetry Traces\nFull Decision Audit Trail"]
        CICD["Policy-as-Code\nCI/CD Gate Enforcement"]
        Policies["Azure Policy\nCompliance Guardrails"]
    end

    UserRequest --> EntraID --> RBAC --> VNet
    VNet --> ContentSafety --> HITL
    ManagedID --> PrivateDNS
    ContentSafety --> GroundednessChk
    HITL --> LogAudit --> OTelTrace

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef errorNode   fill:#E81123,stroke:#B30D1A,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff

    class UserRequest userNode
    class EntraID,RBAC,ManagedID aiNode
    class VNet,PrivateDNS,TLS infraNode
    class ContentSafety,GroundednessChk,HITL errorNode
    class CMK,LogAudit,DataSov dataNode
    class OTelTrace,CICD,Policies outputNode
```

### Authentication & Identity

- **Entra ID:** OAuth 2.0 / OIDC authentication for all agent endpoints and tool access
- **Managed Identity:** Agents authenticate to Azure services without storing credentials — no secrets in config
- **RBAC:** Fine-grained roles per agent definition, per tool, per memory store — principle of least privilege

### Network Security

- **VNet Integration:** Deploy agents into private virtual networks with private endpoints for all Azure service calls
- **No public exposure:** Agent-to-agent A2A messaging routes through private network fabric
- **TLS 1.3:** All in-transit communication encrypted; no plaintext protocol support

### AI Safety Controls

| Control | Description |
| --- | --- |
| **Azure AI Content Safety** | Scans both user inputs and agent outputs for harmful content, jailbreaks, and policy violations |
| **Groundedness Check** | Validates agent responses against retrieved context to detect hallucinations before delivery |
| **Prompt Shield** | Detects and blocks prompt injection attacks in user-provided tool inputs |
| **Human-in-the-Loop** | Declarative approval gates — agent pauses, surfaces decision, waits for human confirmation |

### Data Security

- **Customer-Managed Keys (CMK):** Memory stores and checkpoint storage support CMK via Azure Key Vault
- **Audit logging:** Every tool call, agent decision, and A2A message is logged with full context for audit trails
- **Data residency:** Deploy to specific Azure regions to satisfy data sovereignty requirements
- **No training data leakage:** Agent memory and conversation history never used for model training

### Compliance

- **OpenTelemetry traces:** Every agent reasoning step emits structured spans — supports full decision audit trail for regulated industries
- **Azure Policy:** Enforce agent deployment guardrails (allowed regions, required tags, network restrictions) via policy-as-code
- **CI/CD gate enforcement:** Automated compliance checks run in GitHub Actions / Azure DevOps before agent definitions deploy to production

---

## 9. Getting Started

### Option 1: Python SDK Quickstart

```bash
# Install Agent Framework
pip install agent-framework
pip install agent-framework-azure-ai  # Azure AI Foundry connector

# Or install specific components
pip install agent-framework-memory-qdrant
pip install agent-framework-tools-web-search
```

```python
import asyncio
from agent_framework import Agent
from agent_framework.azure_ai import AzureAIFoundryConnection
from agent_framework.tools import web_search

# Define a tool using @ai_function
from agent_framework import ai_function

@ai_function
async def get_stock_price(ticker: str) -> str:
    """Fetch the current stock price for a given ticker symbol."""
    # tool implementation
    return f"Price for {ticker}: $150.00"

# Create an agent
agent = Agent(
    name="FinanceAssistant",
    description="Financial analysis agent with market data access",
    model="gpt-4o",
    connection=AzureAIFoundryConnection(
        endpoint="https://YOUR-PROJECT.services.ai.azure.com",
        credential="DefaultAzureCredential",
    ),
    tools=[get_stock_price, web_search],
    instructions="You are a financial analyst. Always cite data sources.",
    memory={"backend": "qdrant", "collection": "finance-agent"},
)

async def main():
    result = await agent.run("What is the current state of MSFT stock?")
    print(result.content)

asyncio.run(main())
```

### Option 2: Multi-Agent Workflow

```python
from agent_framework import ChatAgent, Workflow

# Define specialized agents
researcher = ChatAgent(
    name="Researcher",
    model="gpt-4o",
    tools=[web_search],
    instructions="Research the topic thoroughly and return structured findings.",
)

analyst = ChatAgent(
    name="Analyst",
    model="gpt-4o",
    instructions="Analyze research findings and produce recommendations.",
)

writer = ChatAgent(
    name="Writer",
    model="gpt-4o",
    instructions="Transform analysis into a professional report.",
)

# Wire into a workflow
workflow = Workflow(name="ResearchWorkflow")
workflow.add_agent(researcher)
workflow.add_agent(analyst)
workflow.add_agent(writer)
workflow.add_edge(researcher, analyst)
workflow.add_edge(analyst, writer)

# Run with checkpointing
result = await workflow.run(
    task="Analyze the competitive landscape of enterprise AI platforms",
    checkpoint_store="azure://my-storage-account/checkpoints",
)
print(result.final_output)
```

### Option 3: Declarative YAML Agent

```yaml
# agent.yaml
name: CustomerSupportAgent
description: Handles billing, technical, and general customer queries
model: gpt-4o
connection:
  type: azure_ai_foundry
  endpoint: https://YOUR-PROJECT.services.ai.azure.com

tools:
  - type: web_search
  - type: file_search
    index: customer-docs-index
  - type: custom
    function: lookup_customer_account

memory:
  backend: redis
  ttl_hours: 24

safety:
  content_safety: enabled
  groundedness_check: enabled

human_in_the_loop:
  triggers:
    - condition: "refund_amount > 500"
      reviewer_group: billing-supervisors

observability:
  otel_endpoint: https://YOUR-MONITOR.monitor.azure.com
  trace_level: detailed
```

```bash
# Deploy from YAML
agent-framework deploy --file agent.yaml --target azure-container-apps
```

### Option 4: CLI Quick Deploy

```bash
# Install CLI
pip install agent-framework-cli

# Initialize project
af init my-agent-project
cd my-agent-project

# Test locally
af run --agent agent.yaml --input "Hello, I need help with my account"

# Deploy to Azure
az login
af deploy --target aca --resource-group my-rg --env production
```

### Learning Resources

| Type | Resource |
| --- | --- |
| **SDK Docs** | aka.ms/AgentFramework/Docs |
| **SDK Repo** | aka.ms/AgentFramework |
| **Video** | AI Show — Microsoft Agent Framework deep dive |
| **Video** | Open at Microsoft — Agentic AI patterns |
| **Course** | Microsoft Learn — "AI Agents for Beginners" |
| **Community** | Azure AI Foundry Discord |
| **Demos** | GitHub Azure-Samples / agent-framework-samples |

---

## 10. Enterprise Adoption

Early production deployments as of October 2025:

| Organization | Use Case | Agent Pattern |
| --- | --- | --- |
| **KPMG** | Clara AI — automated audit testing and documentation | Sequential + HITL approval |
| **Commerzbank** | Avatar-driven customer support | Handoff orchestration |
| **BMW** | Real-time vehicle telemetry analysis at scale | Concurrent fan-out |
| **Fujitsu** | Safe advanced orchestration (group chat, debate patterns) | Group chat |
| **Citrix** | VDI-integrated agentic AI | Dynamic task ledger |
| **TCS** | Multi-agent practice for finance, IT ops, retail | Workflow graph |
| **TeamViewer** | Real-time diagnostics in IT support | Sequential + tool calling |
| **MTech Systems** | Transactional anomaly detection with approvals | Dynamic + HITL |
| **Elastic** | Native Elasticsearch connector integration | Memory-augmented agents |
| **Weights & Biases** | Training and operationalization at scale | Concurrent + observability |

---

## 11. Interview Q&A Cheatsheet

**Q: What is Microsoft Agent Framework and how does it differ from Semantic Kernel and AutoGen?**

> Microsoft Agent Framework is a unified open-source SDK and runtime that consolidates Semantic Kernel's enterprise connector ecosystem with AutoGen's multi-agent orchestration research. The key differentiators are: (1) cloud-agnostic runtime — same binary runs locally and in production, (2) native MCP and A2A protocol support for cross-framework interoperability, (3) built-in production features like durable checkpointing, human-in-the-loop approvals, and CI/CD integration that were manual implementations in both predecessors. Both SK and AutoGen remain supported, but Agent Framework is now Microsoft's primary investment target.

**Q: Explain the five orchestration patterns supported by Agent Framework.**

> The five patterns are: (1) **Sequential** — agents execute in a fixed chain where each output feeds the next, ideal for audit-traced pipelines; (2) **Concurrent** — task is fanned out to multiple agents in parallel with an aggregator, minimizing latency for independent subtasks; (3) **Group Chat** — an LLM moderator facilitates multi-turn debate between specialist agents, useful for peer review or consensus; (4) **Handoff** — a triage agent routes the task to the appropriate specialist based on topic or capability; (5) **Dynamic Task Ledger** — an orchestrator generates and tracks a work queue dynamically, spawning tasks as they emerge — best for open-ended complex goals where scope is unknown upfront.

**Q: How does Agent Framework achieve zero dev-to-production gap?**

> The runtime binary is identical in local development and cloud deployment — the same container image runs on a developer's machine via Docker and in Azure Container Apps or any Kubernetes cluster. Observability also spans both environments: locally, OpenTelemetry traces emit to console or .NET Aspire dashboard; in production, the same traces flow to Azure Monitor or any OTel-compatible backend. Declarative YAML/JSON agent definitions are version-controlled files deployed via standard CI/CD pipelines, so there is no environment-specific rewrite or configuration drift.

**Q: What protocols does Agent Framework use for agent interoperability, and why does this matter?**

> Agent Framework natively implements MCP (Model Context Protocol) for dynamic tool discovery and invocation, and A2A (Agent-to-Agent) for cross-runtime agent messaging. MCP matters because agents can discover and call tools without hardcoded bindings — any MCP server (local or remote) becomes available automatically. A2A matters because it enables agents built on different frameworks or runtimes to collaborate via a standard structured message format, breaking vendor lock-in at the agent orchestration layer. OpenAPI-first integration means any REST API becomes an agent tool by importing its spec — zero wrapper code required.

**Q: How does Agent Framework handle long-running agent durability?**

> The framework includes a built-in checkpointing system that serializes agent state — including task ledger state, conversation history, tool call results, and memory references — to a durable storage backend (Azure Blob, Redis, or any pluggable store) at defined milestone points. If a long-running agent fails mid-execution due to an error, timeout, or infrastructure issue, it resumes from the last checkpoint rather than replaying from the beginning. Human-in-the-loop approval gates also leverage this mechanism — the agent checkpoints before a high-stakes decision, waits for human approval, and resumes only after confirmation.

**Q: Describe the security model for enterprise Agent Framework deployments.**

> The security model operates at four layers: (1) **Identity** — Entra ID for authentication, Managed Identity to eliminate credential storage, Azure RBAC per agent/tool/memory-store at the principal-of-least-privilege level; (2) **Network** — VNet integration with private endpoints routes all Azure service calls through private network fabric, no public internet exposure for agent-to-agent or agent-to-tool communication; (3) **AI Safety** — Azure AI Content Safety scans inputs and outputs, Groundedness Check detects hallucinations, Prompt Shield blocks injection attacks, and human-in-the-loop gates enforce human oversight for high-stakes decisions; (4) **Data** — Customer-Managed Keys for memory stores and checkpoint storage, full audit logging of every tool call and agent decision, and region-pinned deployment for data sovereignty compliance.

**Q: How do you migrate from AutoGen's GroupChat to Agent Framework's Workflow?**

> The conceptual mapping is: `AssistantAgent` → `ChatAgent` (which is multi-turn by default), `FunctionTool` → `@ai_function` decorator (which auto-infers JSON schema from Python type hints), `GroupChat` → `Workflow` with typed graph edges between agents, and multiple AutoGen message classes → unified `ChatMessage` type. The Workflow API adds capabilities AutoGen lacked: typed edges with conditions, checkpointing at each edge transition, and human-in-the-loop gates as first-class primitives. The event-driven paradigm of AutoGen's event bus becomes explicit, inspectable graph topology in Workflow.

**Q: What observability does Agent Framework provide and how does it support regulated industries?**

> Agent Framework auto-instruments every agent call, tool invocation, memory read/write, and A2A message with OpenTelemetry traces and spans — no manual instrumentation required. These traces emit to Azure Monitor, Grafana, Jaeger, or any OTel-compatible backend. For regulated industries, this provides a full, structured decision audit trail: every reasoning step is a traceable span with inputs, outputs, latency, and model metadata. Combined with Azure Policy enforcement (guardrails on allowed regions, required tags, network restrictions) and policy-as-code in CI/CD pipelines, the framework satisfies audit requirements for financial services (KPMG, Commerzbank), automotive (BMW), and enterprise IT (TCS, TeamViewer).

---

*Sources: [Microsoft Foundry Blog — Introducing Microsoft Agent Framework](https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/) + domain knowledge enrichment | Last Updated: June 2026*

---

## Source Attribution

| Section | Primary Source | Additional Sources |
| --- | --- | --- |
| Multi-agent orchestration, AutoGen + SK | Azure-AI-Agent-Service-AutoGen-Semantic-Kernel-Multi-Agent.md | Semantic-Kernel-AI-Agent-Development.md, Microsoft-Agent-Framework-Complete-Guide.md |
| Plugin/tool-calling depth, thread management | Semantic-Kernel-AI-Agent-Development.md | — |
| Migration paths, enterprise adoption | Microsoft-Agent-Framework-Complete-Guide.md | — |

*Consolidated: July 2026 | DocDedupAnalyzer Agent v1.0Original files: Azure-AI-Agent-Service-AutoGen-Semantic-Kernel-Multi-Agent.md, Semantic-Kernel-AI-Agent-Development.md, Microsoft-Agent-Framework-Complete-Guide.md | Zero data loss guaranteed*

---

## Source: `consolidated_backup_20260705_012106\azure-ai-foundry-agents.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Azure AI Foundry Agents — Hands-On Complete Guide

> **Consolidated From:** Azure-AI-Foundry-Agents-Hands-On.md, Microsoft-Foundry-Agent-Guide.md, Azure-AI-Foundry-Getting-Started.md **Topics Covered:** Azure AI Foundry agents, portal navigation, gift-tracker walkthrough, onboarding basics, agent creation, tools, deployment, hands-on labs **Consolidation Date:** 2026-07-04 **Original Documents:** 3 → **Content Preserved:** 100%

---

> **Source:** [YouTube — Build AI Agents Using Azure AI Foundry | Azure AI Foundry Hands-On Tutorial | K21Academy](https://www.youtube.com/watch?v=iFKFfOQVxF8)\
****Channel:** K21Academy\
****Topic:** Azure AI Foundry Agent Service — concepts, architecture, and hands-on code\
****Related Certification:** AI-103: Design and Implement a Microsoft Azure AI Solution

---

## Table of Contents

 1. [What Is an AI Agent?](#1-what-is-an-ai-agent)
 2. [What Is Microsoft Foundry Agent Service?](#2-what-is-microsoft-foundry-agent-service)
 3. [Agent Types](#3-agent-types)
 4. [Core Components of an Agent](#4-core-components-of-an-agent)
 5. [Agent Service at a Glance](#5-agent-service-at-a-glance)
 6. [Tools Available to Agents](#6-tools-available-to-agents)
 7. [Agent Development Lifecycle](#7-agent-development-lifecycle)
 8. [Hands-On: Create an Agent via Portal](#8-hands-on-create-an-agent-via-portal)
 9. [Hands-On: Create an Agent via Python SDK](#9-hands-on-create-an-agent-via-python-sdk)
10. [Hands-On: Create an Agent via C# SDK](#10-hands-on-create-an-agent-via-c-sdk)
11. [Hands-On: Create an Agent via TypeScript SDK](#11-hands-on-create-an-agent-via-typescript-sdk)
12. [Hands-On: Create an Agent via REST API](#12-hands-on-create-an-agent-via-rest-api)
13. [Architecture Diagram](#13-architecture-diagram)
14. [Enterprise Capabilities](#14-enterprise-capabilities)
15. [Security & Identity](#15-security--identity)
16. [Publishing & Sharing Agents](#16-publishing--sharing-agents)
17. [Interview Talking Points](#17-interview-talking-points)
18. [Learning Resources](#18-learning-resources)

---

## 1. What Is an AI Agent?

An **AI agent** is an AI application that uses a model from the Foundry model catalog to **reason about user requests and take autonomous actions** to fulfill them.

Unlike a simple chatbot that only generates text, an agent can:

- **Call tools** (web search, code execution, file access)
- **Access external data** (SharePoint, Blob Storage, databases)
- **Make decisions across multiple steps** to complete a task
- **Act without a chat interface** — working autonomously in the background, triggered by system events

### The Three Core Components of Every Agent

```mermaid
flowchart LR
    M["🧠 Model\n(Reasoning & Language)"]
    I["📋 Instructions\n(Goals, constraints, behavior)"]
    T["🔧 Tools\n(Search, files, APIs, code)"]

    Agent["🤖 AI Agent"] --- M
    Agent --- I
    Agent --- T

    style Agent fill:#0078D4,color:#fff,stroke:none
    style M fill:#5C2D91,color:#fff,stroke:none
    style I fill:#D83B01,color:#fff,stroke:none
    style T fill:#107C10,color:#fff,stroke:none
```

---

## 2. What Is Microsoft Foundry Agent Service?

**Foundry Agent Service** is a managed platform for **building, deploying, and scaling AI agents**. It supports any framework, any model from the Foundry model catalog, and uses the **Responses API** as a single entry point.

### Key Value Proposition

| You Choose | What You Get |
| --- | --- |
| **Prompt agents** | No code to maintain, no compute to pay for — Foundry runs it for you |
| **Hosted agents** | Bring your own code/container; Foundry adds managed endpoint, scaling, identity, observability |
| **Responses API only** | Call from existing code — get Foundry models and tools without migrating |

> **Portal:** [ai.azure.com](https://ai.azure.com)\
****Endpoint format:** `https://<AIFoundryResourceName>.services.ai.azure.com/api/projects/<ProjectName>`

---

## 3. Agent Types

### Prompt Agents

Defined entirely through **configuration** — instructions, model selection, and tools. No application code to maintain.

- Author in **Foundry portal** (portal-first) or via **SDK/REST** (code-first)
- Foundry handles runtime, scaling, monitoring
- Best for: fast start, internal tools, production agents without custom orchestration

### Hosted Agents *(Preview)*

**Code-based agents** packaged as a container or zip of source code, run by Foundry with:

- Managed endpoint + autoscaling
- Dedicated Microsoft Entra identity per agent
- Session-level state persistence
- End-to-end observability

Supported frameworks:

- Agent Framework
- LangGraph
- OpenAI Agents SDK
- Anthropic Agent SDK
- GitHub Copilot SDK
- Custom code

Best for: agents that call into custom code; custom orchestration logic; multi-agent systems.

### Comparison

| Dimension | Prompt Agents | Hosted Agents (Preview) |
| --- | --- | --- |
| **Authoring** | Portal, SDK, or REST | Agent Framework, LangGraph, OpenAI SDK, custom code |
| **Runtime code** | None — fully managed | Yes — your agent logic |
| **Compute** | None — Foundry-managed | Container compute, Foundry-managed |
| **Managed endpoint** | Yes | Yes |
| **Autoscale** | Automatic | Automatic (per session + request volume) |
| **Agent identity (Entra)** | Yes | Automatic, dedicated per agent |
| **Best for** | Fast start, production agents | Custom orchestration, multi-agent systems |

---

## 4. Core Components of an Agent

Every agent in Foundry Agent Service consists of:

| Component | Description |
| --- | --- |
| **Model** | A model from the Foundry catalog (GPT-4o, Llama, DeepSeek, etc.) providing reasoning |
| **Instructions** | Natural language goals, constraints, behavior definition (the system prompt) |
| **Tools** | Capabilities the agent can invoke — search, code interpreter, file access, custom APIs |
| **Thread** | A conversation session between the agent and a user (maintains context) |
| **Run** | A single execution of the agent against a thread — processes messages and executes tools |
| **Messages** | The conversation history within a thread (user + assistant turns) |

---

## 5. Agent Service at a Glance

| Component | What It Does |
| --- | --- |
| **Responses API** | Single entry point for every agent type. Gives any framework access to Foundry models + platform tools |
| **Agent Runtime** | Hosts and scales prompt agents and hosted agents. Manages conversations, tool calls, and lifecycle |
| **Tools** | Built-in: web search, file search, memory, code interpreter, MCP servers, custom functions |
| **Models** | Works with GPT-4o, Llama, DeepSeek, and more from the Foundry model catalog |
| **Observability** | End-to-end tracing, metrics, Application Insights integration |
| **Identity & Security** | Microsoft Entra, RBAC, content filters, virtual network isolation |
| **Publishing** | Version agents, stable endpoints, share via Teams, Microsoft 365 Copilot, Entra Agent Registry |

---

## 6. Tools Available to Agents

```mermaid
flowchart TD
    Agent["🤖 AI Agent"]

    subgraph BuiltIn ["Built-in Platform Tools"]
        WS["🌐 Web Search"]
        FS["📁 File Search"]
        CI["💻 Code Interpreter"]
        MEM["🧠 Memory"]
        MCP["🔌 MCP Servers"]
        CF["⚙️ Custom Functions"]
    end

    subgraph Foundry ["Foundry-Exclusive Tools"]
        SP["📂 SharePoint"]
        WQ["📊 WorkIQ"]
        FQ["🏭 Fabric IQ"]
    end

    Agent --> BuiltIn
    Agent --> Foundry

    style Agent fill:#0078D4,color:#fff,stroke:none
    style BuiltIn fill:#EFF6FC,stroke:#0078D4
    style Foundry fill:#FFF4CE,stroke:#D83B01
```

### Tool Descriptions

| Tool | Purpose |
| --- | --- |
| **Web Search** | Search the internet for real-time information |
| **File Search** | Search uploaded documents and files (PDFs, DOCX, etc.) |
| **Code Interpreter** | Write and execute Python code, generate charts, do math |
| **Memory** | Persist information across sessions for personalization |
| **MCP Servers** | Connect to any MCP-compatible data service or API |
| **Custom Functions** | Call your own APIs and business logic |
| **SharePoint** | Access Microsoft 365 / SharePoint content |
| **WorkIQ / Fabric IQ** | Access Microsoft Fabric data and analytics |

### MCP (Model Context Protocol) Support

Foundry supports **remote MCP servers** directly from the **Add Tools** catalog in the portal. Supported authentication:

- Key-based access
- Microsoft Entra (managed identity or project identity)
- OAuth identity passthrough (On-Behalf-Of)

### Toolbox *(Preview)*

**Toolbox** lets you define a curated set of tools once, manage them centrally, and expose them through a single MCP-compatible endpoint. Supports versioning — create, test, and promote new versions without breaking existing agents.

---

## 7. Agent Development Lifecycle

```mermaid
flowchart LR
    C["1️⃣ Create\nPortal or SDK"] -->
    T["2️⃣ Test\nAgent Playground"] -->
    TR["3️⃣ Trace\nModel + tool calls"] -->
    E["4️⃣ Evaluate\nQuality + regressions"] -->
    O["5️⃣ Optimize\nAgent optimizer"] -->
    P["6️⃣ Publish\nManaged endpoint"] -->
    M["7️⃣ Monitor\nMetrics + dashboards"]

    style C fill:#0078D4,color:#fff,stroke:none
    style T fill:#5C2D91,color:#fff,stroke:none
    style TR fill:#D83B01,color:#fff,stroke:none
    style E fill:#107C10,color:#fff,stroke:none
    style O fill:#D83B01,color:#fff,stroke:none
    style P fill:#0078D4,color:#fff,stroke:none
    style M fill:#5C2D91,color:#fff,stroke:none
```

| Stage | What Happens |
| --- | --- |
| **Create** | Define a prompt agent in portal or SDK; or write a hosted agent calling the Responses API |
| **Test** | Chat with your agent in the agents playground or run locally |
| **Trace** | Inspect every model call, tool invocation, and decision with agent tracing |
| **Evaluate** | Run evaluations to measure quality and catch regressions |
| **Optimize** | Automatically improve hosted agent instructions using the agent optimizer |
| **Publish** | Promote to a managed resource with a stable endpoint |
| **Monitor** | Track performance and reliability with service metrics and dashboards |

---

## 8. Hands-On: Create an Agent via Portal

### Prerequisites

- Azure subscription ([create free](https://azure.microsoft.com/pricing/purchase-options/azure-account))
- **Foundry Account Owner** role at subscription scope (to create projects)
- **Foundry User** role at project scope (to create agents)

### Steps

1. Navigate to [ai.azure.com](https://ai.azure.com)

2. Click **Create an agent** on the home page

3. Enter a project name → optionally configure **Advanced options**

4. Click **Create** and wait for resources to provision:

   - A Foundry account + project are created
   - `gpt-4o` model is auto-deployed
   - A default agent is created

5. You land in the **Agent Playground** — give your agent instructions:

   ```
   You are a helpful agent that can answer questions about geography.
   ```

6. Start chatting with your agent immediately

> **Tip:** To find models, go to **Models + Endpoints** in the left navigation. The endpoint string is under **Libraries &gt; Foundry** in the project overview.

---

## 9. Hands-On: Create an Agent via Python SDK

### Install Packages

```bash
pip install azure-ai-projects
pip install azure-identity
az login
```

### Environment Variables

```bash
export PROJECT_ENDPOINT="https://<AIFoundryResourceName>.services.ai.azure.com/api/projects/<ProjectName>"
export MODEL_DEPLOYMENT_NAME="gpt-4o"
```

### Create and Run an Agent

```python
import os
from pathlib import Path
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from azure.ai.agents.models import CodeInterpreterTool

project_client = AIProjectClient(
    endpoint=os.getenv("PROJECT_ENDPOINT"),
    credential=DefaultAzureCredential(),
)

with project_client:
    code_interpreter = CodeInterpreterTool()

    # 1. Create the agent
    agent = project_client.agents.create_agent(
        model=os.getenv("MODEL_DEPLOYMENT_NAME"),
        name="my-agent",
        instructions="You politely help with math questions. Use the Code Interpreter tool when asked to visualize numbers.",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    print(f"Created agent, ID: {agent.id}")

    # 2. Create a conversation thread
    thread = project_client.agents.threads.create()
    print(f"Created thread, ID: {thread.id}")

    # 3. Add a user message
    message = project_client.agents.messages.create(
        thread_id=thread.id,
        role="user",
        content="Draw a graph for a line with a slope of 4 and y-intercept of 9.",
    )

    # 4. Run the agent (polls until complete)
    run = project_client.agents.runs.create_and_process(
        thread_id=thread.id,
        agent_id=agent.id,
        additional_instructions="Please address the user as Jane Doe. The user has a premium account.",
    )

    print(f"Run status: {run.status}")

    # 5. Retrieve messages
    messages = project_client.agents.messages.list(thread_id=thread.id)
    for message in messages:
        print(f"Role: {message.role}")
        for content in message.content:
            print(f"  Content: {content}")

    # Cleanup (optional)
    # project_client.agents.delete_agent(agent.id)
```

### Thread + Run Lifecycle

```mermaid
sequenceDiagram
    participant App
    participant Foundry as Foundry Agent Service
    participant Model as LLM (GPT-4o)
    participant Tool as Code Interpreter

    App->>Foundry: create_agent(model, instructions, tools)
    App->>Foundry: threads.create()
    App->>Foundry: messages.create(thread_id, "user", content)
    App->>Foundry: runs.create_and_process(thread_id, agent_id)
    Foundry->>Model: Send messages + instructions
    Model-->>Foundry: Request tool call
    Foundry->>Tool: Execute code interpreter
    Tool-->>Foundry: Return result (image/output)
    Foundry->>Model: Return tool results
    Model-->>Foundry: Final response
    Foundry-->>App: Run complete
    App->>Foundry: messages.list(thread_id)
    Foundry-->>App: Full conversation with assistant reply
```

---

## 10. Hands-On: Create an Agent via C# SDK

### Install Packages

```bash
dotnet new console
dotnet add package Azure.AI.Agents.Persistent
dotnet add package Azure.Identity
az login
```

### Environment Variables

```bash
export ProjectEndpoint="https://<AIFoundryResourceName>.services.ai.azure.com/api/projects/<ProjectName>"
export ModelDeploymentName="gpt-4o"
```

### C# Code

```csharp
using Azure.AI.Agents.Persistent;
using Azure.Identity;

var projectEndpoint = Environment.GetEnvironmentVariable("ProjectEndpoint");
var modelDeploymentName = Environment.GetEnvironmentVariable("ModelDeploymentName");

// 1. Initialize client
PersistentAgentsClient client = new(projectEndpoint, new DefaultAzureCredential());

// 2. Create agent with Code Interpreter tool
PersistentAgent agent = client.Administration.CreateAgent(
    model: modelDeploymentName,
    name: "My Test Agent",
    instructions: "You politely help with math questions. Use the code interpreter tool when asked to visualize numbers.",
    tools: [new CodeInterpreterToolDefinition()]
);

// 3. Create thread and send message
PersistentAgentThread thread = client.Threads.CreateThread();
client.Messages.CreateMessage(
    thread.Id,
    MessageRole.User,
    "Draw a graph for a line with a slope of 4 and y-intercept of 9."
);

// 4. Create and poll run
ThreadRun run = client.Runs.CreateRun(
    thread.Id,
    agent.Id,
    additionalInstructions: "Please address the user as Jane Doe. The user has a premium account."
);

do {
    Thread.Sleep(500);
    run = client.Runs.GetRun(thread.Id, run.Id);
} while (run.Status == RunStatus.Queued || run.Status == RunStatus.InProgress);

// 5. Read messages
foreach (var message in client.Messages.GetMessages(thread.Id, order: ListSortOrder.Ascending))
{
    foreach (var content in message.ContentItems)
    {
        if (content is MessageTextContent text)
            Console.WriteLine($"[{message.Role}]: {text.Text}");
    }
}

// Cleanup
// client.Threads.DeleteThread(thread.Id);
// client.Administration.DeleteAgent(agent.Id);
```

---

## 11. Hands-On: Create an Agent via TypeScript SDK

### Install Packages

```bash
npm init -y
npm pkg set type="module"
npm install @azure/ai-agents @azure/identity
npm install @types/node typescript --save-dev
az login
```

### TypeScript Code

```typescript
import { AgentsClient } from "@azure/ai-agents";
import { DefaultAzureCredential } from "@azure/identity";

const projectEndpoint = process.env["PROJECT_ENDPOINT"]!;
const modelDeploymentName = process.env["MODEL_DEPLOYMENT_NAME"] ?? "gpt-4o";

const client = new AgentsClient(projectEndpoint, new DefaultAzureCredential());

// 1. Create agent
const agent = await client.createAgent(modelDeploymentName, {
  name: "my-agent",
  instructions: "You are a helpful agent specialized in math.",
});

// 2. Create thread and message
const thread = await client.threads.create();
await client.messages.create(thread.id, "user",
  "I need to solve the equation `3x + 11 = 14`. Can you help me?"
);

// 3. Run (with polling)
const run = await client.runs.createAndPoll(thread.id, agent.id, {
  pollingOptions: { intervalInMs: 2000 },
});
console.log(`Run status: ${run.status}`);

// 4. Display conversation
const messages = [];
for await (const m of client.messages.list(thread.id)) {
  messages.push(m);
}
messages.reverse();

for (const m of messages) {
  const text = Array.isArray(m.content) && m.content[0]?.type === "text"
    ? (m.content[0] as any).text.value
    : JSON.stringify(m.content);
  console.log(`[${m.role.toUpperCase()}]: ${text}`);
}

// Cleanup
await client.threads.delete(thread.id);
await client.deleteAgent(agent.id);
```

---

## 12. Hands-On: Create an Agent via REST API

### Setup

```bash
az login

# Get bearer token
export AGENT_TOKEN=$(az account get-access-token --resource 'https://ai.azure.com' | jq -r .accessToken)
export AZURE_AI_FOUNDRY_PROJECT_ENDPOINT="https://<service>.services.ai.azure.com/api/projects/<project>"
export API_VERSION="2025-05-01"
```

### Step 1 — Create Agent

```bash
curl --request POST \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/assistants?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "instructions": "You are a helpful agent.",
    "name": "my-agent",
    "tools": [{"type": "code_interpreter"}],
    "model": "gpt-4o-mini"
  }'
```

### Step 2 — Create Thread

```bash
curl --request POST \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN" \
  -H "Content-Type: application/json" \
  -d ''
```

### Step 3 — Add User Message

```bash
curl --request POST \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads/{thread_id}/messages?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "user",
    "content": "I need to solve the equation 3x + 11 = 14. Can you help me?"
  }'
```

### Step 4 — Run the Thread

```bash
curl --request POST \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads/{thread_id}/runs?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"assistant_id": "{agent_id}"}'
```

### Step 5 — Poll Run Status

```bash
curl --request GET \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads/{thread_id}/runs/{run_id}?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN"
```

### Step 6 — Retrieve Response

```bash
curl --request GET \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads/{thread_id}/messages?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN"
```

---

## 13. Architecture Diagram

```mermaid
flowchart TD
    subgraph App ["🖥️ Your Application"]
        Code["App Code / Agent Framework\n(Python, C#, TypeScript, REST)"]
    end

    subgraph Foundry ["☁️ Microsoft Foundry Agent Service"]
        RA["Responses API\n(single entry point)"]
        AR["Agent Runtime\n(manages threads, runs, tool calls)"]

        subgraph Tools ["🔧 Platform Tools"]
            WS["🌐 Web Search"]
            FS["📁 File Search"]
            CI["💻 Code Interpreter"]
            MCP["🔌 MCP Servers"]
            MEM["🧠 Memory"]
        end

        subgraph Security ["🔐 Security Layer"]
            EntraID["Microsoft Entra Identity"]
            RBAC["RBAC Roles"]
            CF["Content Filters"]
            VNet["Virtual Network Isolation"]
        end
    end

    subgraph Models ["🧠 Foundry Model Catalog"]
        GPT["GPT-4o / GPT-4o-mini"]
        Llama["Meta Llama"]
        DS["DeepSeek"]
    end

    subgraph Publish ["📢 Publishing"]
        Teams["Microsoft Teams"]
        M365["Microsoft 365 Copilot"]
        A2A["Agent-to-Agent (A2A Protocol)"]
    end

    Code -->|"SDK / REST"| RA
    RA --> AR
    AR --> Tools
    AR <-->|"inference"| Models
    AR --> Security
    AR --> Publish

    style App fill:#EFF6FC,stroke:#0078D4
    style Foundry fill:#FFF4CE,stroke:#D83B01
    style Models fill:#F3F2F1,stroke:#5C2D91
    style Publish fill:#DFF6DD,stroke:#107C10
    style RA fill:#0078D4,color:#fff,stroke:none
    style AR fill:#5C2D91,color:#fff,stroke:none
```

---

## 14. Enterprise Capabilities

### Identity

Each hosted agent gets a **dedicated Microsoft Entra identity**, enabling:

- Scoped access to resources and APIs without sharing credentials
- Authentication to external MCP servers
- OAuth On-Behalf-Of (OBO) passthrough when configured

### Private Networking

- **Prompt agents** — run within your Azure virtual network
- **Hosted agents** — support BYO VNet; each session runs in a VM-isolated sandbox connected to your VNet

### RBAC Roles

| Role | Scope | Capabilities |
| --- | --- | --- |
| **Foundry Account Owner** | Subscription | Create accounts and projects |
| **Foundry Owner** | Project | Full control of project resources |
| **Foundry User** | Project | Create and invoke agents (`agents/*/read`, `agents/*/action`, `agents/*/delete`) |
| **Foundry Project Manager** | Project | Manage project settings and team |

> **Note:** These roles were previously named Azure AI User/Owner/Account Owner/Project Manager. Role IDs and permissions are unchanged.

### Content Safety

Integrated **content filters** help:

- Mitigate prompt injection risks (including cross-prompt injection attacks / XPIA)
- Prevent unsafe outputs
- Enforce responsible AI policies

---

## 15. Security & Identity

```mermaid
flowchart TD
    User["👤 User / App"]
    Entra["🔐 Microsoft Entra ID\n(Authentication)"]
    RBAC["📋 RBAC\n(Authorization)"]
    Agent["🤖 Foundry Agent"]
    Resources["☁️ Azure Resources\n(Storage, Search, Cosmos DB)"]

    User -->|"az login / SDK"| Entra
    Entra -->|"token"| RBAC
    RBAC -->|"authorized"| Agent
    Agent -->|"managed identity"| Resources

    style Entra fill:#D83B01,color:#fff,stroke:none
    style RBAC fill:#5C2D91,color:#fff,stroke:none
    style Agent fill:#0078D4,color:#fff,stroke:none
```

### Best Practices

- Use `DefaultAzureCredential()` — supports local (`az login`) and production (Managed Identity) without code changes
- Never hardcode API keys — use environment variables or Azure Key Vault
- Never commit `.env` files — add to `.gitignore`
- Use **private endpoints** to keep traffic inside your VNet
- Enable **Application Insights** for end-to-end tracing in production

---

## 16. Publishing & Sharing Agents

### Versioning

- As you iterate, Foundry **automatically snapshots versions**
- Roll back to any previous version or compare changes

### Publishing Channels

| Channel | Protocol |
| --- | --- |
| **Microsoft 365 Copilot & Teams** | OpenResponses + Activity Protocols |
| **Custom Apps** | Invocations protocol |
| **Agent-to-Agent (A2A)** | A2A Protocol (Preview) |
| **Entra Agent Registry** | Register and discover agents across your org |

### Bring Your Own Resources

You can use your own Azure resources for compliance:

- Azure Blob Storage (files)
- Azure AI Search (knowledge)
- Azure Cosmos DB (conversation state)

---

## 17. Interview Talking Points

### "What is the difference between a Prompt Agent and a Hosted Agent in Azure AI Foundry?"

> A Prompt Agent is defined entirely through configuration — instructions, model, and tools — and Foundry runs it without any application code to write or maintain. A Hosted Agent is code you write (using LangGraph, OpenAI Agents SDK, or your own framework), packaged as a container, and run by Foundry with a managed endpoint, autoscaling, and dedicated Entra identity. You choose Prompt Agents for fast starts and production agents without custom logic; Hosted Agents when you need full control over orchestration or need to call your own custom code.

### "What are Threads and Runs in Foundry Agent Service?"

> A Thread represents a conversation session between an agent and a user — it holds the message history. A Run is a single execution of the agent against a thread: the agent reads the messages, reasons about them, optionally calls tools (like Code Interpreter or Web Search), and produces a reply. Runs go through states: queued → in_progress → completed (or failed). You poll for completion, then retrieve the messages to get the agent's response.

### "How does authentication work for Foundry agents?"

> The recommended approach is `DefaultAzureCredential()` from the Azure Identity SDK. Locally, it picks up `az login` credentials; in production, it automatically uses Managed Identity — no code changes required. Each Hosted Agent gets a dedicated Microsoft Entra identity, so it can access Azure resources (Storage, Search, Cosmos DB) without sharing credentials. RBAC roles control who can create and invoke agents at the project level.

### "What tools can an Azure AI Foundry agent use?"

> Agents have access to built-in platform tools including Web Search (real-time internet), File Search (uploaded documents), Code Interpreter (executes Python, generates charts), Memory (cross-session persistence), and MCP Servers (any MCP-compatible API). Foundry-exclusive tools include SharePoint, WorkIQ, and Fabric IQ. You can also register custom functions (your own APIs) or connect remote MCP servers authenticated via Entra managed identity or OAuth OBO.

### "What is the Responses API?"

> The Responses API is the single entry point behind every agent type in Foundry. It gives any framework — whether a Prompt Agent, Hosted Agent, or external application — access to Foundry models and platform tools. You can call it directly from existing code without creating a Foundry agent resource, making it easy to add Foundry capabilities incrementally. It replaces the older connection-string based approach (changed in May 2025 to project endpoint format).

---

## 18. Learning Resources

| Resource | Link | Type |
| --- | --- | --- |
| Foundry Agent Service Overview | [learn.microsoft.com/azure/ai-foundry/agents/overview](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/overview) | Official Docs |
| Quickstart — Create an Agent | [learn.microsoft.com/azure/ai-foundry/agents/quickstart](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/quickstart) | Tutorial |
| Develop AI Agents on Azure (Learning Path) | [learn.microsoft.com/training/paths/develop-ai-agents-azure](https://learn.microsoft.com/en-us/training/paths/develop-ai-agents-azure/) | Microsoft Learn |
| Agent Framework (GitHub) | [github.com/microsoft/agent-framework](https://github.com/microsoft/agent-framework) | Code |
| AI Agents for Beginners (12 Lessons) | [github.com/microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | Course |
| Python SDK Samples | [github.com/Azure-Samples/azure-search-python-samples](https://github.com/Azure-Samples/azure-search-python-samples) | Code Samples |
| K21Academy AI-103 Labs Guide | [k21academy.com/azure-aiml/ai-103-labs](https://k21academy.com/azure-aiml/ai-103-labs-build-ai-apps-agents/) | Labs |
| Azure AI Foundry Portal | [ai.azure.com](https://ai.azure.com) | Platform |
| YouTube Tutorial (this video) | [youtube.com/watch?v=iFKFfOQVxF8](https://www.youtube.com/watch?v=iFKFfOQVxF8) | Video |

---

*Last Updated: June 2026 | Source: K21Academy — Build AI Agents Using Azure AI Foundry Hands-On Tutorial*

---

## Additional Material from Microsoft-Foundry-Agent-Guide.md

> Unique additions: portal-navigation and gift-tracker walkthrough.

> **Source:** [YouTube — Build a Gift Tracker Agent in Microsoft Foundry (20 min)](https://www.youtube.com/watch?v=zKqyLB8qHeM)\
****Presenter:** Frankie — Microsoft Azure MVP\
****Extracted & Structured:** End-to-end walkthrough of the Microsoft Foundry portal, agent creation, file search, web search, memory, code interpreter, and deployment.

---

## Table of Contents

 1. [What Is Microsoft Foundry Portal?](#1-what-is-microsoft-foundry-portal)
 2. [Foundry Portal Navigation Overview](#2-foundry-portal-navigation-overview)
 3. [Creating a New Project from Scratch](#3-creating-a-new-project-from-scratch)
 4. [The Gift Tracker Agent — Concept](#4-the-gift-tracker-agent--concept)
 5. [Agent Tools Overview](#5-agent-tools-overview)
 6. [Building the Agent — Step by Step](#6-building-the-agent--step-by-step)
    - [Step 1 — System Prompt (Instructions)](#step-1--system-prompt-instructions)
    - [Step 2 — File Search (Knowledge)](#step-2--file-search-knowledge)
    - [Step 3 — Web Search Tool](#step-3--web-search-tool)
    - [Step 4 — Code Interpreter](#step-4--code-interpreter)
    - [Step 5 — Memory Store](#step-5--memory-store)
 7. [Testing the Agent](#7-testing-the-agent)
 8. [Operate Tab — Monitoring](#8-operate-tab--monitoring)
 9. [Docs Tab & Built-in AI Chatbot](#9-docs-tab--built-in-ai-chatbot)
10. [Deployment Options](#10-deployment-options)
11. [Architecture Diagram](#11-architecture-diagram)
12. [Interview Quick Reference](#12-interview-quick-reference)

---

## 1. What Is Microsoft Foundry Portal?

**Microsoft Foundry** (accessed at [ai.azure.com](https://ai.azure.com)) is the **unified enterprise portal** for building, deploying, and monitoring Azure AI agents and AI applications. It is the successor/evolution of the Azure AI Studio interface.

```mermaid
flowchart LR
    Dev["👩‍💻 Developer"] --> Portal["ai.azure.com\n(Microsoft Foundry Portal)"]
    Portal --> Proj["📁 Projects"]
    Proj --> Agent["🤖 AI Agents\n(Build tab)"]
    Proj --> Models["🧠 Models\n(Model Catalog)"]
    Proj --> Operate["📊 Operate tab\n(Monitoring)"]
    Proj --> Docs["📖 Docs tab\n(Built-in Help)"]

    style Portal fill:#0f172a,color:#fff
    style Agent fill:#1e40af,color:#fff
    style Operate fill:#7c3aed,color:#fff
```

### Key Characteristics

- **Single hub** — discover models, build agents, monitor performance
- **Project-based** — each project scopes its models, agents, and resources
- **Backed by Azure** — all resources live in a linked Azure Resource Group
- **AI chatbot built-in** — ask Foundry questions about the portal itself

---

## 2. Foundry Portal Navigation Overview

```mermaid
graph TB
    subgraph Foundry["🏗️ Microsoft Foundry Portal (ai.azure.com)"]
        direction TB
        Home["🏠 Home / Projects"]

        subgraph Build["🔨 Build Tab"]
            Agents["Agents\n(Create + manage)"]
            Playground["Playground\n(Test models directly)"]
            Models2["Model Deployments"]
        end

        subgraph Operate["📊 Operate Tab"]
            AgentList["Registered Agents"]
            Metrics["Performance Metrics"]
            Register["Register External Agent"]
        end

        Docs["📖 Docs Tab\n(Documentation + AI chatbot)"]
    end

    Home --> Build
    Home --> Operate
    Home --> Docs

    style Build fill:#1e40af,color:#fff
    style Operate fill:#7c3aed,color:#fff
    style Docs fill:#059669,color:#fff
```

| Tab | Purpose |
| --- | --- |
| **Build** | Create and configure agents, add tools, set instructions |
| **Operate** | Monitor running agents, register existing agents, view metrics |
| **Docs** | Access Microsoft Foundry documentation + ask the built-in AI chatbot |

---

## 3. Creating a New Project from Scratch

### Prerequisites

- An Azure subscription
- A resource group (e.g., `rg-ais-eus2-demo-gift-tracker`)

### Steps

```mermaid
flowchart LR
    A(["🌐 ai.azure.com"]) --> B["Click Projects\n→ New Project"]
    B --> C["Enter Project Name\n(e.g. gift-tracker)"]
    C --> D["Link Azure\nResource Group"]
    D --> E["Select Region\n(e.g. East US 2)"]
    E --> F["Create Project"]
    F --> G(["✅ Project Created\nwith auto-deployed models"])

    style G fill:#059669,color:#fff
    style D fill:#1e40af,color:#fff
```

### What Gets Auto-Deployed in a New Project

When you create a new project, Microsoft Foundry **automatically deploys**:

| Resource | Purpose |
| --- | --- |
| **GPT-4.1** | Default LLM for your agents |
| **text-embedding-3-small** | Embedding model for vector search / file search |
| **Azure AI Search** (Microsoft-managed) | Powers file search tool for agents |

> **Note:** These auto-deployed resources are **Microsoft-managed** — you don't pay for the compute separately; they are included through the project's resource allocation. For production or large-scale use, create your own dedicated resources.

---

## 4. The Gift Tracker Agent — Concept

The demo builds a **Gift Tracker Agent** — a personal AI assistant that helps a user:

```mermaid
mindmap
  root(("🎁 Gift Tracker\nAgent"))
    Track Past Gifts
      What was given last year
      Avoid repeating gifts
      Per-family-member history
    Budget Planning
      Calculate total spend
      Set per-person budgets
      Math via code interpreter
    Gift Ideas
      Personalized to each person
      Based on interests and dislikes
      Web search for current ideas
    Memory
      Remember past conversations
      Store preferences
      Cross-session continuity
    Family Profiles
      Children, spouse, etc.
      Individual interests
      Upcoming birthdays/holidays
```

### Use Case Summary

> *"Imagine you want to plan gifts for your children ahead of time — you don't want to repeat gifts, you want to stay on budget, find things they'll love, and not be surprised when holidays arrive."*

---

## 5. Agent Tools Overview

An Azure AI Agent in Foundry can be equipped with **four types of tools**:

```mermaid
flowchart TD
    AGENT["🤖 Azure AI Agent\n(GPT-4.1 core)"]

    FS["📂 File Search\n(RAG over uploaded files)\nUses: Azure AI Search\n(Microsoft-managed)"]
    WS["🌐 Web Search\n(Real-time internet queries)\nUses: Bing Search API"]
    CI["🐍 Code Interpreter\n(Python execution sandbox)\nUses: Sandboxed container"]
    MEM["🧠 Memory\n(Cross-session recall)\nUses: Memory store\n(Auto-created vector store)"]

    AGENT --> FS
    AGENT --> WS
    AGENT --> CI
    AGENT --> MEM

    style AGENT fill:#0f172a,color:#fff
    style FS fill:#1e40af,color:#fff
    style WS fill:#059669,color:#fff
    style CI fill:#7c3aed,color:#fff
    style MEM fill:#dc2626,color:#fff
```

| Tool | What It Does | Best For |
| --- | --- | --- |
| **File Search** | RAG over documents you upload (JSON, PDF, DOCX, TXT) | Private knowledge base |
| **Web Search** | Real-time Bing web search | Current events, live data, product research |
| **Code Interpreter** | Executes Python in a sandbox | Math, data analysis, charting, computation |
| **Memory** | Stores chat summaries for cross-session recall | Personalization, conversation continuity |

---

## 6. Building the Agent — Step by Step

### Step 1 — System Prompt (Instructions)

The **system prompt** defines the agent's personality, scope, and behavior rules.

```mermaid
flowchart LR
    Foundry["Foundry\nBuild Tab"] --> NewAgent["Create New Agent"]
    NewAgent --> Name["Set Agent Name\n(e.g. 'Gift Tracker Agent')"]
    Name --> Model["Select Model\n(GPT-4.1 default)"]
    Model --> Prompt["Add System Instructions\n(Paste system prompt)"]
    Prompt --> Save["💾 Save Agent\n(creates a version)"]

    style Prompt fill:#7c3aed,color:#fff
    style Save fill:#059669,color:#fff
```

**Example System Prompt for the Gift Tracker Agent:**

```
You are a specialized Gift Tracker assistant. Your purpose is to help users:
- Track gifts given to family members across all occasions (birthdays, Christmas, etc.)
- Plan and budget future gifts based on the family member's profile and preferences
- Suggest personalized gift ideas using their interests and past gift history
- Remember past conversations and user preferences
- Use web search to find current, up-to-date gift ideas

Only answer questions related to gift tracking, planning, and suggestions.
Always cite the source of information (file search, web search, or memory).
```

> **Best Practice:** Save the agent frequently — Foundry keeps **version history**, letting you roll back to any previous version if you make a mistake.

---

### Step 2 — File Search (Knowledge)

**File Search** is the simplest way to add a **private knowledge base** to your agent. It uses a Microsoft-managed Azure AI Search instance behind the scenes.

```mermaid
flowchart LR
    Files["📁 JSON / PDF / DOCX files\n(Family profiles, gift history)"]
    Upload["Drag & Drop Upload\nin Foundry Build tab"]
    MgdAIS["Microsoft-Managed\nAzure AI Search\n(auto-created)"]
    Embed["text-embedding-3-small\n(auto-vectorized)"]
    FileIdx["File Search Index"]
    Agent2["🤖 Agent uses File Search\nduring conversations"]

    Files --> Upload
    Upload --> Embed
    Embed --> MgdAIS
    MgdAIS --> FileIdx
    FileIdx --> Agent2

    style MgdAIS fill:#1e40af,color:#fff
    style Embed fill:#7c3aed,color:#fff
    style Agent2 fill:#059669,color:#fff
```

#### Files Used in the Demo

The demo uploads **JSON files** containing:

- **Family member profiles** (name, age, interests, dislikes)
- **Past gift history** (what was given on which occasion, year, cost)
- **Upcoming events** (birthday dates, holiday schedules)

#### When to Use File Search vs Azure AI Search

| Situation | Use File Search | Use Azure AI Search |
| --- | --- | --- |
| Quick demo / prototype | ✅ | ❌ |
| Small document set (&lt; few hundred files) | ✅ | ❌ |
| SQL Database, Cosmos DB, or Blob Storage source | ❌ | ✅ |
| Large enterprise knowledge base | ❌ | ✅ |
| Need custom indexing, filters, or hybrid search | ❌ | ✅ |

> **Quote from video:** *"File Search is quick and easy to show how you can upload information and then retrieve it quickly — we're using a Microsoft-managed Azure AI Search resource. This is a very simple and fast way to set up RAG for your Azure AI agents."*

---

### Step 3 — Web Search Tool

**Web Search** gives the agent access to **real-time Bing search** results — enabling it to find current product listings, prices, news, and more that aren't in the uploaded files.

```mermaid
sequenceDiagram
    participant User
    participant Agent as Gift Tracker Agent
    participant Files as File Search
    participant Web as Bing Web Search

    User->>Agent: "Find 2 more gift ideas for Adam based on his profile"
    Agent->>Files: Retrieve Adam's interests and dislikes
    Files-->>Agent: Adam: likes tech, dislikes sports
    Agent->>Web: Search "tech gifts for teens 2025 under $50"
    Web-->>Agent: Top web results with prices
    Agent-->>User: Here are 2 more ideas:\n1. Raspberry Pi kit — $35\n2. LED desk lamp — $29
```

**Behaviour observed in demo:**

- Agent automatically retrieved the profile from file search first
- Then used Adam's interests/dislikes as search query context for Bing
- Results included **real-time pricing** from web

---

### Step 4 — Code Interpreter

**Code Interpreter** runs a Python sandbox allowing the agent to perform **accurate mathematical calculations**, data analysis, and show its work.

```mermaid
flowchart LR
    UserQ["User: 'Do math on all gifts\ngiven to Adam last year\nusing Code Interpreter'"]
    CI2["🐍 Code Interpreter\n(Python sandbox)"]
    Data["Data pulled from\nFile Search\n(birthday + Christmas gifts)"]
    Code["Generated Python:\ngifts = [35, 29, 45, 80, 20]\nprint(f'Total: ${sum(gifts)}')"]
    Result["Result: Total = $209\n(showing work step by step)"]

    UserQ --> CI2
    CI2 --> Data
    Data --> Code
    Code --> Result

    style CI2 fill:#7c3aed,color:#fff
    style Result fill:#059669,color:#fff
```

**Key capability:** Code Interpreter ensures **mathematical accuracy** — rather than having the LLM estimate totals in its response, it actually executes Python code and returns the verified result.

**Demo example query:**

```
"Do math on all of the gifts that were given to Adam last year and add them all up 
using code interpreter. Include both birthday and Christmas gifts."
```

---

### Step 5 — Memory Store

**Memory** enables the agent to **remember past conversations** across separate sessions — unlike standard chat which has no memory between conversations.

```mermaid
flowchart TB
    Conv1["💬 Conversation 1\nUser discusses gift ideas for Adam's birthday\nAgent suggests 5 ideas"]
    Summary1["📝 Chat Summary Stored\nin Memory Store\n(vector store)"]

    Conv2["💬 Conversation 2 (new session)\nUser: 'Which child were we\ndiscussing gifts for?'"]
    MemSearch["🔍 Memory Search\n(semantic search over stored summaries)"]
    Recall["✅ Agent Recalls:\n'You were discussing Adam's birthday.\nHere were the ideas...'"]

    Conv1 --> Summary1
    Conv2 --> MemSearch
    Summary1 --> MemSearch
    MemSearch --> Recall

    style Summary1 fill:#1e40af,color:#fff
    style MemSearch fill:#7c3aed,color:#fff
    style Recall fill:#059669,color:#fff
```

#### How to Create a Memory Store

1. In the Foundry Build tab → scroll to **Memory** section
2. Click **Add Memory → Create Memory Store**
3. A default memory store is auto-created (backed by a vector store)
4. Click **Save Agent**

> **What gets stored:** At the end of each conversation, a **summary of the chat** is automatically written to the memory store. When the agent starts a new conversation, it semantically searches past summaries to recall relevant context.

---

## 7. Testing the Agent

### Test Queries Used in Demo

| Query | Tool Invoked | Result |
| --- | --- | --- |
| `"What can you do?"` | None | Describes its capabilities |
| `"Give me gift ideas for Adam for his birthday"` | File Search + Memory | Pulled Adam's profile from files, searched memory for past discussions |
| `"Search online for 2 more ideas based on Adam's preferences"` | Web Search + File Search | Combined profile data with live Bing results |
| `"Which child were we discussing?"` *(new session)* | Memory | Recalled "Adam" from previous session summary |
| `"Do math on all Adam's gifts last year using code interpreter"` | Code Interpreter + File Search | Pulled gift data from files, ran Python, showed calculation |

### Multi-Tool Behaviour

```mermaid
sequenceDiagram
    participant User
    participant Agent as Gift Tracker Agent
    participant FS2 as File Search
    participant Mem as Memory Store
    participant Web2 as Web Search
    participant CI3 as Code Interpreter

    Note over Agent: Each query may invoke multiple tools automatically

    User->>Agent: "Gift ideas for Adam's birthday"
    Agent->>FS2: Retrieve Adam's profile + gift history
    Agent->>Mem: Search past conversations about Adam
    FS2-->>Agent: Interests, past gifts
    Mem-->>Agent: Previous discussion context
    Agent-->>User: Personalised gift suggestions

    User->>Agent: "Find 2 more ideas online"
    Agent->>FS2: Re-fetch Adam's interests
    Agent->>Web2: Bing search with profile context
    Web2-->>Agent: Current products + prices
    Agent-->>User: 2 new ideas with real prices

    User->>Agent: "Calculate total gifts last year"
    Agent->>FS2: Fetch all gift records
    Agent->>CI3: Execute Python sum calculation
    CI3-->>Agent: Verified total
    Agent-->>User: Total = $209 (showing Python work)
```

---

## 8. Operate Tab — Monitoring

The **Operate tab** in Foundry is where you monitor and manage your deployed agents.

```mermaid
flowchart LR
    Op["📊 Operate Tab"] --> AL["Agent List\n(All agents in project)"]
    Op --> Metrics2["Performance Metrics\n(per agent)"]
    Op --> Register2["Register External Agent\n(containerized / hosted elsewhere)"]

    AL --> Filter["Filter by:\n- Project\n- All projects\n- Agent status"]
    Metrics2 --> Info["View:\n- Request counts\n- Latency\n- Tool usage"]

    style Op fill:#7c3aed,color:#fff
    style Register2 fill:#1e40af,color:#fff
```

### Key Features

| Feature | Description |
| --- | --- |
| **Agent Dashboard** | See all running agents, their status, and usage metrics |
| **Per-Project View** | Filter metrics to a single project or view all projects |
| **Register Agent** | Add an existing externally-hosted agent to the Foundry dashboard |
| **Containerize** | Wrap an existing agent in a container and register it for unified monitoring |

> **Use case for Register Agent:** If you already have an agent running on another platform or backend, you can register it in Foundry to see its performance on the same Foundry dashboard — without migrating the agent itself.

---

## 9. Docs Tab & Built-in AI Chatbot

The **Docs tab** provides documentation and a **built-in AI chatbot** that answers questions about Foundry itself.

```mermaid
flowchart LR
    User2["Developer"] --> DocTab["📖 Docs Tab"]
    DocTab --> Static["Static Documentation\n(Foundry guides)"]
    DocTab --> Chatbot["🤖 Built-in AI Chatbot\n(Ask questions about Foundry)"]

    Chatbot --> Q1["'What models are\navailable in my region?'"]
    Chatbot --> Q2["'How do I set up\nagentic RAG?'"]
    Chatbot --> Q3["'What is the difference\nbetween file search\nand Azure AI Search?'"]

    Q1 & Q2 & Q3 --> Ans["Real-time answers\nbased on Foundry docs"]

    style Chatbot fill:#059669,color:#fff
    style Ans fill:#0f172a,color:#fff
```

> **Practical tip:** If you're unsure where to go or what to do in Foundry, the built-in chatbot is a fast way to get contextual help — it searches the actual Foundry documentation to answer your questions.

---

## 10. Deployment Options

Once your agent is working in Foundry, you can deploy it through multiple channels:

```mermaid
flowchart TB
    Agent3["✅ Completed Agent\n(Gift Tracker)"]

    Pub1["📋 Copy API Endpoint\n+ Code Sample\n(Python / JS / C#)"]
    Pub2["🏢 Microsoft 365 Copilot\n(Publish as M365\nCopilot agent)"]
    Pub3["💬 Microsoft Teams\n(Publish as Teams bot)"]
    Pub4["🔗 Backend API\n(Integrate into\nyour own UI/app)"]
    Pub5["☁️ Azure App Service /\nAzure Container Apps\n(Host agent as API)"]

    Agent3 --> Pub1
    Agent3 --> Pub2
    Agent3 --> Pub3
    Agent3 --> Pub4
    Agent3 --> Pub5

    style Agent3 fill:#0f172a,color:#fff
    style Pub2 fill:#059669,color:#fff
    style Pub3 fill:#1e40af,color:#fff
```

| Deployment Path | How | Best For |
| --- | --- | --- |
| **M365 Copilot** | Foundry → Publish → M365 Copilot | Enterprise users already on Microsoft 365 |
| **Microsoft Teams** | Foundry → Publish → Teams | Internal team tool |
| **API Endpoint** | Use the auto-generated endpoint code | Custom web/mobile app |
| **Backend service** | Copy Python/JS/C# SDK code | Any custom backend |

---

## 11. Architecture Diagram

### Complete Gift Tracker Agent Architecture

```mermaid
flowchart TB
    User3["👤 User\n(Gift Planner)"]

    subgraph Foundry2["🏗️ Microsoft Foundry (ai.azure.com)"]
        Agent4["🤖 Gift Tracker Agent\n(GPT-4.1)"]
        SysPrompt["📋 System Instructions\n(Scope + behavior rules)"]
        Versioning["🔄 Version History"]
    end

    subgraph Tools["🛠️ Agent Tools"]
        FS3["📂 File Search\n(Family profiles, gift history\nin JSON files)"]
        WS3["🌐 Web Search\n(Bing — live gift ideas)"]
        CI4["🐍 Code Interpreter\n(Budget math, calculations)"]
        Mem3["🧠 Memory Store\n(Cross-session recall via\nchat summaries)"]
    end

    subgraph Azure["☁️ Azure Backend"]
        AIS3["Azure AI Search\n(Microsoft-managed)\n(Powers File Search)"]
        Embed2["text-embedding-3-small\n(Auto-vectorization)"]
        GPT4["GPT-4.1\n(Inference)"]
    end

    subgraph Deploy["🚀 Deployment"]
        M365["M365 Copilot"]
        Teams2["Microsoft Teams"]
        API2["API Endpoint\n(Python/JS/C#)"]
    end

    User3 <--> Agent4
    Agent4 --> SysPrompt
    Agent4 --> FS3
    Agent4 --> WS3
    Agent4 --> CI4
    Agent4 --> Mem3
    FS3 --> AIS3
    AIS3 --> Embed2
    Agent4 --> GPT4
    Agent4 --> Deploy

    style Agent4 fill:#0f172a,color:#fff
    style AIS3 fill:#1e40af,color:#fff
    style Embed2 fill:#7c3aed,color:#fff
    style GPT4 fill:#059669,color:#fff
    style Deploy fill:#374151,color:#fff
```

---

## 12. Interview Quick Reference

### Core Concepts from This Video

**Q: What is Microsoft Foundry and how does it differ from Azure AI Studio?**

> Microsoft Foundry (ai.azure.com) is the evolution of Azure AI Studio — the unified enterprise portal for building, testing, and monitoring Azure AI agents. It organises work into **projects**, each backed by an Azure Resource Group, and auto-provisions models like GPT-4.1 and `text-embedding-3-small` on project creation.

**Q: What is the difference between File Search and Azure AI Search for agents?**

> **File Search** is a simplified, Microsoft-managed RAG tool ideal for quickly uploading documents (PDF, JSON, DOCX) to give an agent a knowledge base. It uses a **Microsoft-managed Azure AI Search** resource behind the scenes. **Azure AI Search** (self-provisioned) should be used when your data lives in Blob Storage, SQL, or Cosmos DB; when you need large-scale indexing; or when you need custom hybrid search configurations.

**Q: How does Memory work in Azure AI Agents?**

> Memory stores **summaries of past conversations** in a vector store. When a new conversation starts, the agent semantically searches these summaries for relevant context. This enables **cross-session continuity** — the agent can remember which family member you discussed in a previous session without you repeating yourself.

**Q: What is Code Interpreter used for?**

> Code Interpreter runs a **Python sandbox** inside the agent's reasoning loop. It is used for any task requiring deterministic computation — budget calculations, data analysis, showing mathematical work step-by-step. This avoids LLM hallucination on math since the code is actually executed.

**Q: What are the four main tools available to an Azure AI Agent?**

| Tool | What It Does |
| --- | --- |
| **File Search** | RAG over uploaded documents via managed Azure AI Search |
| **Web Search** | Real-time Bing search for current information |
| **Code Interpreter** | Python execution sandbox for accurate computation |
| **Memory** | Cross-session vector-based recall of past conversations |

**Q: How do you deploy an Azure AI Agent built in Foundry?**

> From the Foundry Build tab, you can: (1) **Publish to M365 Copilot** as a Copilot agent, (2) **Publish to Microsoft Teams** as a bot, (3) **Copy the API endpoint** code (Python/JS/C#) for integration into any custom backend, or (4) **Register an external agent** in the Operate tab for unified monitoring.

**Q: What is the Operate tab for?**

> The Operate tab is the **monitoring dashboard** for your deployed agents. You can view performance metrics (request count, latency, tool usage), filter by project, and register externally-hosted agents so they appear in the same Foundry dashboard.

### Decision Guide — Which Tool to Add?

```mermaid
flowchart TD
    START(["🤖 Configure Your Agent"])

    NeedK{{"Agent needs\nprivate knowledge?"}}
    NeedRT{{"Need real-time\nor web data?"}}
    NeedMath{{"Agent needs to\ndo calculations?"}}
    NeedMem{{"Need to remember\npast conversations?"}}

    FS4["✅ Add File Search\n(or Azure AI Search for\nlarge-scale data)"]
    WS4["✅ Add Web Search\n(Bing API)"]
    CI5["✅ Add Code Interpreter\n(Python sandbox)"]
    Mem4["✅ Add Memory Store\n(vector summary store)"]

    START --> NeedK
    NeedK -->|Yes| FS4
    NeedK -->|No / Next| NeedRT
    NeedRT -->|Yes| WS4
    NeedRT -->|No / Next| NeedMath
    NeedMath -->|Yes| CI5
    NeedMath -->|No / Next| NeedMem
    NeedMem -->|Yes| Mem4

    style START fill:#0f172a,color:#fff
    style FS4 fill:#1e40af,color:#fff
    style WS4 fill:#059669,color:#fff
    style CI5 fill:#7c3aed,color:#fff
    style Mem4 fill:#dc2626,color:#fff
```

---

*Last updated: June 2026 | Microsoft Foundry Portal — ai.azure.com*

---

## Additional Material from Azure-AI-Foundry-Getting-Started.md

> Unique additions: onboarding basics / getting-started fundamentals.

> **Source:** [YouTube — How do I get started in Azure AI Foundry?](https://www.youtube.com/watch?v=yZgC1KhfSxo)**Instagram Post:** [azuredevelopers — @azuredevelopers](https://www.instagram.com/p/DTYHeZmlmuN/)**Channel/Series:** Azure Developers · One Dev Question **Topic:** Azure AI Foundry, Microsoft Foundry SDK, AI Agents, Model Deployment, Getting Started **Key Claim:** "From picking your first model to building agents you can actually talk to, the path is shorter than you think."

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

Azure AI Foundry (rebranded as **Microsoft Foundry** in 2025) is Microsoft's unified platform for building, customizing, and deploying generative AI applications. It consolidates model access, agent orchestration, deployment infrastructure, and responsible AI tooling into a single project-based workspace. The *One Dev Question* episode answers the single most-asked question from developers new to the platform: where do you even begin? The answer is three steps — deploy a model, create an agent with instructions, and hold a stateful multi-turn conversation — all achievable in under 30 minutes.

---

## 2. Problem Statement

Before Foundry, building an AI application on Azure required stitching together Azure OpenAI Service, Azure Cognitive Services, Azure ML, and separate deployment pipelines — each with its own SDK, auth model, and quota system.

### Classic Approach Pain Points

| Problem | Impact |
| --- | --- |
| Multiple disconnected SDKs per service | High boilerplate; brittle integration code |
| No unified agent concept | Developers reinvented stateful conversation loops manually |
| Separate auth per resource | Credential management sprawl across the app |
| No built-in conversation history | Multi-turn chat required custom state management |
| Fragmented observability | Logs scattered across Azure Monitor, App Insights, and OpenAI dashboards |

> **Key Insight:** "Azure AI Foundry is a unified platform for developers to build, customize, and manage generative AI applications — it simplifies workflows across model deployment, agent orchestration, and observability."

---

## 3. Core Concepts

### Microsoft Foundry (Azure AI Foundry)

The umbrella platform at `https://ai.azure.com`. Wraps models, agents, data, evaluations, and deployment under one roof. A project-centric mental model: every resource lives inside a **Project**.

### Project

The top-level organizational unit. Contains your deployed models, agents, files, and data connections. Exposes a single **Project Endpoint** (`https://<resource>.ai.azure.com/api/projects/<project>`). Think of it as a namespaced workspace.

### Agent

A named, versioned entity that encapsulates a model + system instructions. Once created, it enforces consistent behavior across all conversations without repeating the system prompt on every call.

### Conversation

A server-side session object that stores turn history. Passing the `conversation.id` across calls gives the agent memory of prior exchanges — no client-side history tracking needed.

### Instant Models (Preview)

Pre-deployed model instances (e.g., in West US 3) that skip the deployment step entirely. Ideal for prototyping. Available as a drop-in replacement for self-deployed models in code.

### Azure AI Projects SDK v2

The `azure-ai-projects >= 2.0.0` library. **Breaking change from v1** — uses the new Foundry projects API. v1 (`azure-ai-projects == 1.0.0`) targets the classic portal and is incompatible.

---

## 4. Architecture

```mermaid
flowchart TD
    Dev["Developer / App"]

    subgraph Foundry ["Microsoft Foundry Platform — ai.azure.com"]
        Portal["Foundry Portal\n(ai.azure.com)"]
        Project["Project\n(Endpoint + API Key)"]

        subgraph Services ["Project Services"]
            Models["Models + Endpoints\n(GPT-5, GPT-4.1, etc.)"]
            AgentSvc["Agent Service\nNamed + Versioned Agents"]
            ConvSvc["Conversation Service\nServer-side Turn History"]
            Files["Files & Data\nConnections"]
        end

        Project --> Services
    end

    subgraph SDK ["Azure AI Projects SDK v2"]
        AIProjectClient["AIProjectClient\nUnified Entry Point"]
        OpenAIClient["OpenAI Client\nResponses API"]
        AgentsAdmin["Agent Administration\nCRUD on Agents"]
        ConvClient["Conversations Client\nCreate + Resume Sessions"]
    end

    subgraph Auth ["Authentication"]
        CLI["az login"]
        DAC["DefaultAzureCredential"]
    end

    Dev --> SDK
    SDK --> Auth
    Auth --> Foundry
    AIProjectClient --> OpenAIClient
    AIProjectClient --> AgentsAdmin
    AIProjectClient --> ConvClient
    OpenAIClient --> Models
    AgentsAdmin --> AgentSvc
    ConvClient --> ConvSvc

    style Dev fill:#0078D4,color:#fff
    style Foundry fill:#EFF6FC,stroke:#0078D4
    style SDK fill:#FFF4CE,stroke:#D83B01
    style Auth fill:#DFF6DD,stroke:#107C10
    style Project fill:#0078D4,color:#fff
    style AIProjectClient fill:#5C2D91,color:#fff
```

---

## 5. Key Components

| Component | Service / Tool | Role |
| --- | --- | --- |
| Foundry Portal | `ai.azure.com` | Browser-based IDE for model exploration, agent creation, playground |
| AIProjectClient | `azure-ai-projects >= 2.0.0` | Single client connecting to the project endpoint |
| Responses API | OpenAI-compatible | Send prompts, get model completions (stateless or via conversation ID) |
| Agent Service | Foundry Agents API | Create/version/delete agents with model + system instructions |
| Conversation Service | Foundry Conversations API | Server-managed turn history — enables multi-turn without client state |
| DefaultAzureCredential | `azure-identity` | Picks up `az login` credentials locally; MSI/workload identity in prod |
| Model Deployment | Models + Endpoints | Hosts the base LLM (GPT-5-mini, GPT-4.1, etc.) under a deployment name |
| Instant Models | West US 3 (Preview) | Skip deployment step — use pre-hosted models directly |

### AIProjectClient — Entry Point

The single object that bootstraps all SDK calls:

```python
project = AIProjectClient(
    endpoint="https://<resource>.ai.azure.com/api/projects/<project>",
    credential=DefaultAzureCredential(),
)
openai  = project.get_openai_client()        # responses + conversations
agents  = project.agents                     # agent CRUD
```

### Agent Service

Agents are versioned resources. `create_version` returns an `(id, name, version)` tuple. You can update instructions by creating a new version — old versions are immutable.

### Conversation Service

A conversation is a lightweight session handle. Passing its `id` to the Responses API makes the model aware of all prior turns automatically.

---

## 6. How It Works — Step by Step

```mermaid
sequenceDiagram
    participant Dev as Developer
    participant CLI as az login
    participant SDK as AIProjectClient
    participant Foundry as Microsoft Foundry
    participant LLM as Deployed Model

    Dev->>CLI: az login
    CLI-->>Dev: Access token (90 min TTL)

    Dev->>SDK: AIProjectClient(endpoint, DefaultAzureCredential)
    SDK->>Foundry: Authenticate via token

    Dev->>SDK: openai.responses.create(model, input)
    SDK->>LLM: POST /openai/v1/responses
    LLM-->>SDK: response.output_text
    SDK-->>Dev: Print answer

    Dev->>SDK: agents.create_version(name, PromptAgentDefinition)
    SDK->>Foundry: POST /agents
    Foundry-->>SDK: agent.id + agent.version

    Dev->>SDK: openai.conversations.create()
    SDK->>Foundry: POST /conversations
    Foundry-->>SDK: conversation.id

    Dev->>SDK: openai.responses.create(conversation.id, agent_ref, input1)
    SDK->>Foundry: Route to agent + append turn 1
    Foundry->>LLM: Turn 1 with system instructions
    LLM-->>Dev: Response 1

    Dev->>SDK: openai.responses.create(conversation.id, agent_ref, input2)
    SDK->>Foundry: Append turn 2 (has history)
    Foundry->>LLM: Full conversation context
    LLM-->>Dev: Response 2 (contextually aware)
```

**Step-by-step breakdown:**

1. **Authenticate** — `az login` locally; `DefaultAzureCredential` picks it up automatically. No API keys in code.
2. **Create client** — `AIProjectClient(endpoint, credential)` — endpoint from the Foundry portal Overview page.
3. **Chat with model** — `openai.responses.create(model, input)` — stateless single-turn call. Confirms connectivity.
4. **Create agent** — `agents.create_version(name, PromptAgentDefinition(model, instructions))` — bakes system prompt into a reusable, versioned resource.
5. **Create conversation** — `openai.conversations.create()` — server allocates a session ID.
6. **Multi-turn chat** — pass `conversation.id` + `agent_reference` in each `responses.create()` call. Server maintains history automatically.
7. **Follow-up** — second call uses same conversation ID. Agent "remembers" the first question without any client-side state.

---

## 7. Comparison Table

| Dimension | Classic Azure OpenAI / AI Projects v1 | Microsoft Foundry SDK v2 |
| --- | --- | --- |
| Entry point | Separate clients per service | Single `AIProjectClient` |
| Agent concept | None (manual system-prompt injection) | First-class versioned `Agent` resource |
| Conversation history | Client must manage full message array | Server-side `Conversation` object |
| Auth | API key or per-resource MSI | `DefaultAzureCredential` across all services |
| Package | `azure-ai-projects==1.0.0` | `azure-ai-projects>=2.0.0` |
| API version | Classic / legacy endpoints | Foundry projects (new) API |
| Portal | Azure AI Studio (classic) | Microsoft Foundry (`ai.azure.com`) |
| Instant models | Not available | Available in West US 3 (preview) |
| Multi-language support | Python + REST | Python, C#, TypeScript, Java, REST |

---

## 8. Code Examples

### Python — Chat with a Model (stateless)

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

PROJECT_ENDPOINT = "https://<resource>.ai.azure.com/api/projects/<project>"

project = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()

response = openai.responses.create(
    model="gpt-5-mini",
    input="What is the size of France in square miles?",
)
print(response.output_text)
```

### Python — Create an Agent

```python
from azure.ai.projects.models import PromptAgentDefinition

agent = project.agents.create_version(
    agent_name="MyAgent",
    definition=PromptAgentDefinition(
        model="gpt-5-mini",
        instructions="You are a helpful assistant that answers general questions",
    ),
)
print(f"Agent created — id: {agent.id}, version: {agent.version}")
```

### Python — Multi-Turn Conversation with Agent

```python
openai = project.get_openai_client()

# Server allocates session — stores all turns
conversation = openai.conversations.create()

def ask(question):
    return openai.responses.create(
        conversation=conversation.id,
        extra_body={"agent_reference": {"name": "MyAgent", "type": "agent_reference"}},
        input=question,
    ).output_text

print(ask("What is the size of France in square miles?"))
print(ask("And what is the capital city?"))  # agent remembers France context
```

### REST API — Chat with Agent

```bash
curl -X POST https://<resource>.services.ai.azure.com/api/projects/<project>/openai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $AZURE_AI_AUTH_TOKEN" \
  -d '{
    "agent_reference": {"type": "agent_reference", "name": "MyAgent"},
    "input": [{"role": "user", "content": "What is the capital of France?"}]
  }'
```

### Install & Setup

```bash
# Install SDK (v2 — Foundry new API)
pip install azure-ai-projects>=2.0.0 azure-identity

# C#
dotnet add package Azure.AI.Projects
dotnet add package Azure.AI.Projects.Agents
dotnet add package Azure.AI.Extensions.OpenAI
dotnet add package Azure.Identity

# TypeScript
npm install @azure/ai-projects

# Authenticate (all languages — local dev)
az login

# Get bearer token for REST calls (expires in 60-90 min)
az account get-access-token --scope https://ai.azure.com/.default
```

---

## 9. Configuration Reference

| Variable | Where to Get | Required | Description |
| --- | --- | --- | --- |
| `PROJECT_ENDPOINT` | Foundry Portal → Project Overview → Libraries → Foundry | Yes | Format: `https://<resource>.ai.azure.com/api/projects/<project>` |
| `MODEL_DEPLOYMENT_NAME` | Foundry Portal → Models + Endpoints | Yes | Name of your deployed model (e.g., `gpt-5-mini`) |
| `AGENT_NAME` | User-defined at `create_version()` time | Yes | Human-readable name; used to reference agent in API calls |
| `AZURE_AI_AUTH_TOKEN` | `az account get-access-token --scope https://ai.azure.com/.default` | REST only | Short-lived bearer token; refresh every 60-90 min |

---

## 10. Best Practices

### Authentication

- ✅ Use `DefaultAzureCredential` — works locally (`az login`) and in production (Managed Identity) without code changes
- ❌ Don't hardcode API keys — they're a secret sprawl risk and don't rotate automatically
- ✅ In CI/CD, assign the service principal the `Azure AI Owner` role on the Foundry resource

### Model Selection

- ✅ Start with `gpt-5-mini` (or an Instant Model in West US 3) for fast prototyping — lower cost, faster response
- ✅ Use `gpt-5.1` / `gpt-4.1` only when quality requirements justify the cost
- ❌ Don't commit to reserved capacity until you've measured real usage patterns with pay-as-you-go

### Agent Design

- ✅ Keep system instructions focused — one agent, one job
- ✅ Version agents explicitly: create a new version when changing instructions; old version remains stable
- ❌ Don't put per-user context in system instructions — pass it in user turns or via conversation history
- ✅ Use the portal playground to iterate on instructions before committing to code

### SDK Version

- ✅ Always pin `azure-ai-projects>=2.0.0` — v2 is the new Foundry API
- ❌ Don't mix v1 and v2 in the same project — APIs are incompatible
- ✅ Refer to Foundry Classic docs (`/azure/foundry-classic/`) if you're maintaining a legacy v1 app

### Cost & Billing

- ✅ Monitor token usage per agent/conversation in Foundry portal observability dashboards
- ❌ Don't forget: tokens add up at scale — set budget alerts in Azure Cost Management
- ✅ Delete unused agent versions and conversations to avoid orphaned resources

---

## 11. Interview Talking Points

### "What is Microsoft Foundry and how does it differ from Azure OpenAI Service?"

> Microsoft Foundry is a unified platform that combines model hosting, agent orchestration, conversation management, and deployment tooling in a single project-centric workspace. Azure OpenAI Service is purely a model API — it gives you completions but no first-class concept of agents, versioned instructions, or server-side conversation history. Foundry sits on top of Azure OpenAI and extends it with those higher-level primitives, accessed through a single `AIProjectClient` rather than disparate service clients.

### "What is an Agent in Azure AI Foundry and why use one instead of just passing a system prompt?"

> An Agent in Foundry is a named, versioned server-side resource that packages a model and a system prompt together. The advantage over inline system prompts is reuse and governance: you define the agent once, reference it by name in every API call, and can update instructions by publishing a new version without changing client code. Old versions remain immutable, so you get auditability. This is especially valuable in teams where instructions need to be reviewed and approved before deployment.

### "How does multi-turn conversation work in Foundry SDK v2?"

> Foundry's Conversation Service manages turn history on the server. You call `openai.conversations.create()` once to get a `conversation.id`, then pass that ID in every subsequent `responses.create()` call. The server automatically appends each turn and feeds the full history to the model. The client never needs to maintain a message array — this eliminates a whole class of bugs where client-side history gets truncated, corrupted, or lost on page reload.

### "What breaking change should you watch for when upgrading from Azure AI Projects v1 to v2?"

> The v1 package (`azure-ai-projects==1.0.0`) targets the classic Azure AI Studio / Foundry (classic) API — it's incompatible with the new Foundry projects API. v2 (`azure-ai-projects>=2.0.0`) introduces a unified `AIProjectClient`, a new project endpoint format, first-class Agent and Conversation resources, and drops the old thread-based assistant model. Mixing both versions in a single project will cause runtime errors because the endpoints and authentication scopes are different.

### "How would you authenticate a Foundry application in production vs. local development?"

> For local development, `DefaultAzureCredential` picks up credentials from `az login` automatically — no code change needed. In production on Azure (App Service, AKS, Azure Functions), assign a **Managed Identity** to the compute resource and grant it the `Azure AI Owner` or `Azure AI Developer` role on the Foundry resource. `DefaultAzureCredential` then picks up the managed identity token transparently. For REST calls in CI pipelines, use `az account get-access-token --scope https://ai.azure.com/.default` to obtain a short-lived bearer token — refresh it every 60-90 minutes.

---

## 12. Learning Resources

| Resource | Link | Type |
| --- | --- | --- |
| Microsoft Foundry Quickstart (SDK) | [learn.microsoft.com/azure/foundry/quickstarts/get-started-code](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code) | Official Docs |
| Microsoft Foundry Documentation Hub | [learn.microsoft.com/azure/foundry](https://learn.microsoft.com/en-us/azure/foundry/) | Official Docs |
| Agent Service Quickstart | [learn.microsoft.com/azure/ai-foundry/agents/quickstart](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/quickstart) | Official Docs |
| Training & Learning Paths | [learn.microsoft.com/training/azure/ai-foundry](https://learn.microsoft.com/en-us/training/azure/ai-foundry) | Training |
| How do I get started in Azure AI Foundry? | [youtube.com/watch?v=yZgC1KhfSxo](https://www.youtube.com/watch?v=yZgC1KhfSxo) | Video |
| Instagram post (azuredevelopers) | [instagram.com/p/DTYHeZmlmuN](https://www.instagram.com/p/DTYHeZmlmuN/) | Social |
| Set up development environment | [learn.microsoft.com/azure/foundry/how-to/develop/install-cli-sdk](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/install-cli-sdk) | Official Docs |
| Foundry Portal | [ai.azure.com](https://ai.azure.com) | Tool |

---

*Last Updated: July 2026 | Source: Azure Developers (One Dev Question) — How do I get started in Azure AI Foundry?*

---

## Source Attribution

| Section | Primary Source | Additional Sources |
| --- | --- | --- |
| Core hands-on agent labs | Azure-AI-Foundry-Agents-Hands-On.md | Microsoft-Foundry-Agent-Guide.md, Azure-AI-Foundry-Getting-Started.md |
| Portal navigation, gift-tracker walkthrough | Microsoft-Foundry-Agent-Guide.md | — |
| Onboarding basics | Azure-AI-Foundry-Getting-Started.md | — |

*Consolidated: July 2026 | DocDedupAnalyzer Agent v1.0Original files: Azure-AI-Foundry-Agents-Hands-On.md, Microsoft-Foundry-Agent-Guide.md, Azure-AI-Foundry-Getting-Started.md | Zero data loss guaranteed*

---

## Source: `consolidated_txt\Description-NewConcepts.txt`

> Source content follows verbatim. The archived source is the canonical copy.

System Design

1. What is the difference between redundancy and replication?

AI and ML topics

---

Learn more on IAAS (Infrastructure as a service)

- Deep proficiency in HashiCorp Terraform and DevOps/GitOps models.
- Solid understanding of cloud networking (subnets, routing, firewalls, load balancing).
- Experience building enterprise-scale IaaS and PaaS solutions.

---

---

TOGAF (Learn about that) - This framework is very important for enterprise architecture

Enterprise Architecture (EA) frameworks provide standardized blueprints for aligning an organization's business goals with its IT infrastructure. They minimize system complexity and guide organizations through digital transformations by structuring how people, processes, and technology interact.The most prominent EA frameworks are categorized by how they are applied:1. Comprehensive FrameworksThese are vendor-neutral and broadly applicable across any industry or domain.TOGAF (The Open Group Architecture Framework): The industry-standard framework. It centers on the Architecture Development Method (ADM), a step-by-step, iterative cycle used to plan, design, implement, and govern enterprise architectures. Learn more via The Open Group.Zachman Framework: More of a classification matrix than a step-by-step process. It categorizes the enterprise based on what (data), how (function), where (network), who (people), when (time), and why (motivation).2. Industry-Specific FrameworksThese frameworks are pre-tailored to handle the unique compliance, data, and stakeholder requirements of specific sectors.DoDAF (Department of Defense Architecture Framework): Tailored specifically for defense, military, and national security agencies.FEAF (Federal Enterprise Architecture Framework): Designed to standardize and organize IT systems across the U.S. Federal Government.3. Domain FrameworksThese focus on specific functional disciplines within an organization rather than the entire enterprise.SABSA (Sherwood Applied Business Security Architecture): A specialized framework designed entirely around enterprise risk management and information security architecture.If you'd like, let me know:Your industryWhether you need a step-by-step methodology or just a classification modelWhat your primary business goals areI can help you evaluate which framework fits your organization best.

\------------------ QUESTIONS FOR AI ENGINEERS ------------------------- 08/07/2025

1. Which LLM will you choose and why.
2. Refer a use case.
3. What is MCP server. Explain.
4. How to use MCP server. Best practices. Design patterns.
5. What are temperature and top, and other parts of the GenUI query.
6. What are User Query and System Query in GenUI prompts.
7. What are tokens.
8. How to create agents. How to use agents to create a workflow.
9. What is RAG search. Utlities of RAG

AI concepts - LLM, transformer, underlying algorithm, from base to LLM, Rag all concepts Tools, skills, hooks, agents , mcp, plugins

Langgraph, Langchain, crewAi,

Multi agent system

RAG MS Copilot

Python tutorial

Agentic AI Evaluation Framework

RICEFWID????

AI Agent 4 Part loop framework, structured graphs for Agentic AI, gaurdrail A2A protocol, framework, agent card AGI

9 AI Concepts Explained (Simple & Clear)

1. Transformers (LLM Foundation) Analogy: A smart sorting machine that weighs and orders words. In simple terms: LLMs (like GPT) don’t read left-to-right like humans. They use “Transformers” with “Attention mechanisms.” Attention lets the model look at all words in a sentence at once and decide which words are most important to understand the context of any single word. Example: In “The bank of the river,” Attention helps the model know “bank” means the side of a river, not a financial institution.
2. RAG (Retrieval-Augmented Generation) Analogy: Using Google before answering. In simple terms: Instead of relying only on its training data (which might be old), the LLM first searches a private database (vector store) for relevant documents and then uses that info to generate an answer. Diagram: Search → Retrieve → Generate
3. RLHF (Reinforcement Learning from Human Feedback) Analogy: Training a dog with treats. In simple terms: It’s a fine-tuning process to make LLMs safer and more helpful. Stage 1: Supervised Fine-Tuning (SFT) - Teach it basic responses. Stage 2: Reward Model - Train a model to rank which answers are "good" or "bad." Stage 3: PPO (Proximal Policy Optimization) - Use the reward model to guide the LLM to produce better answers.
4. Diffusion Models (Image Generation) Analogy: Sculpting from noise. In simple terms: Models like DALL-E or Stable Diffusion start with random noise and gradually "denoise" it step-by-step to create an image, guided by a text prompt. Process: Noise → Denoise (many steps) → Image
5. LoRA (Low-Rank Adaptation) Analogy: Adding stickers to a book. In simple terms: Instead of retraining the whole giant LLM (too expensive!), LoRA freezes the original model and injects small, trainable "adapter" layers (matrices). This allows for fast, cheap fine-tuning. Math: ΔW = B × A (where B and A are small matrices).
6. A2A (Agent to Agent) Protocol Analogy: A team of workers with standardized ID badges. In simple terms: A way for different AI agents to find, identify, and communicate with each other. Key Concept: “Agent Card” - A JSON file containing metadata (name, version, inputs, outputs) so agents can understand each other.
7. AutoGen vs. Semantic Kernel Orchestration frameworks for multi-agent systems. AutoGen: More flexible, chat-focused. Great for diverse, custom agents collaborating (GroupChat). Semantic Kernel: More structured, plugin/tool-focused. Better for enterprise workflows calling existing code.
8. RICEFWID Framework Purpose: Evaluating and designing autonomous AI agents. Stands for: Resources, Intent, Capabilities, Experience, Features, Workflows, Inputs, Data, Skills Helps you analyze: "Does this agent have what it needs to do this job?"
9. AI Agent 4-Part Loop Core loop for any autonomous agent: Perception: Observe the environment (read files, user input). Reasoning: Think about what to do (plan, analyze). Action: Do something (write code, call API). Memory: Store results and learn (update context). (This is a general pattern; specific frameworks like LangGraph implement it.)

AI Error regression model -&gt; MAE vs MSE vs RMSE

Regression error metrics help us understand how far off our model’s predictions are from the actual values. Here’s a clear breakdown of MAE, MSE, and RMSE — when to use them, and the key differences.

---

AI - Harness Engg, Design, Build, Testing and DevOps -

---

Agentic AI Deployment Pattern / Strategy

---

7 Best Practices for Deploying Agents in Production

Agentic AI Evaluation Framework - Deep Eval, Google ADK

---

Deploying Actual Multi Agent Systems in Production - Crew AI AutoGen LangGraph

---

Claude Loops:

- Temperature
- Top P

Claude Agentic Harness - https://platform.claude.com/docs/concepts-and-architecture

---

Microsoft Co-pilot Studio

- Full details
- How to use

Azure AI service for conversational AI and agentic AI. Text to Speech and Speech to Text

Zero Shot to Few Shot to

• • Multi-step workflows with LLMs → common in RAG + automation pipelines tool calling

Multi-step workflows with Large Language Models (LLMs) break complex tasks into a sequence of steps rather than relying on a single prompt. By combining AI with tools, data, and human feedback, these workflows significantly improve the reliability, reasoning power, and autonomy of AI applications.Why Multi-Step Workflows MatterStandard prompting ("zero-shot") often leads to hallucinations or incomplete reasoning. Multi-step workflows address this by providing:Decomposition: Breaking hard problems into smaller, manageable subtasks.Tool Usage: Enabling the LLM to search the web, run code, or read databases.Reflection & Refactoring: Allowing one model to generate an answer, a second to critique it, and a third to refine it.Common Design PatternsWorkflows range from simple and predictable to highly autonomous multi-agent networks.1. Prompt ChainingThe output of one LLM call is passed as the input to the next. This allows the AI to refine data progressively (e.g., extracting entities from a document -&gt; summarizing the entities -&gt; translating the summary).2. RoutingUsing an LLM as a classifier to determine which tool or specialized LLM to call next. For example, a customer service query might be routed to a "billing agent" or a "technical support agent".3. Orchestrator-WorkersA central "orchestrator" LLM analyzes a main goal, decomposes it into subtasks, delegates those subtasks to independent "worker" LLMs or tools, and then synthesizes all the results into a final output.4. Human in the Loop (Evaluator-Optimizer)The LLM generates an outcome, but a human (or automated test suite) checks the output, provides feedback, and allows the LLM to try again based on that input.Frameworks and ToolsBuilding these workflows requires frameworks that manage state, memory, and tool integration:LangGraph: Highly favored for building cyclical, stateful, multi-agent workflows.CrewAI: A popular framework for creating role-playing agent teams that collaborate on a shared task.LangChain: Great for standard prompt chaining and data preprocessing pipelines.MCP (Model Context Protocol): A standard allowing agents to safely and directly connect to local files, servers, and data repositories.

Scalable architecture

exploration of LLMOps concepts (model integration, prompt iteration, evaluation feedback loops, and deployment considerations) as part of enterprise AI readiness initiatives.

FAST APIS (PYTHON)

Python Turorials.

Pandas

Existing Improved AI Agents AI Engineering Multi-Agent Systems Multi-Agent Orchestration Agentic AI Autonomous Agents AI Solution Architecture Enterprise AI Architecture Workflow Automation Intelligent Workflow Orchestration MCP MCP-based Tool Integration AI Adoption Enterprise AI Modernization AI Workflows LLM Applications — Tool Calling — Function Calling — Prompt Engineering — Structured Outputs — Context-aware Reasoning — Agent Planning — Agent Memory Concepts — Human-in-the-loop — Responsible AI

API-First vs. Traditional Code-FirstFeatureAPI-First StrategyTraditional Code-First StrategyStarting PointFormal API contract and data structureCore application codebase and database architectureTeam WorkflowParallel (frontend, backend, and QA work simultaneously)Sequential (frontend waits for backend endpoints to be coded)ReusabilityHighly reusable across web, mobile, IoT, and third-party appsLow; features are often tightly coupled to a specific user interfaceSystem RisksReduced technical debt and fewer integration bugsHigher risk of fragmented interfaces and brittle systems

AI engineering architectural patterns

• Designed enterprise AI solution architectures leveraging Azure AI Foundry, Azure OpenAI, Azure AI services, Model Context Protocol (MCP), AI Agents, and Multi-Agent System concepts to automate complex business workflows, improve decision-making, and accelerate enterprise AI adoption. • Evaluated and prototyped Agentic AI architectures incorporating tool calling, function calling, MCP-based tool integration, agent planning, multi-agent orchestration, context-aware reasoning, and autonomous task execution for enterprise workflow automation and integration scenarios. • Defined architectural patterns for AI engineering, including LLM application integration, prompt engineering strategies, structured outputs, retrieval-augmented workflows (RAG), agent memory concepts, workflow orchestration, human-in-the-loop interactions, and responsible AI design to support scalable enterprise AI adoption.

• Implemented enterprise-grade security using OAuth 2.0, API Management policies, Managed Identity, Key Vault integration, secure API authentication, and governance controls aligned with enterprise compliance requirements. • Configured Azure AI services, Azure OpenAI, and AI Foundry for scalable AI deployments, including prompt engineering, agent orchestration, and integration with existing enterprise systems using secure, enterprise-ready patterns.

• Designed enterprise AI solution architectures leveraging Azure AI Foundry, Azure OpenAI, Azure AI services, Model Context Protocol (MCP), AI Agents, and Multi-Agent System concepts to automate complex business workflows, improve decision-making, and accelerate enterprise AI adoption. • Evaluated and prototyped Agentic AI architectures incorporating tool calling, function calling, MCP-based tool integration, agent planning, multi-agent orchestration, context-aware reasoning, and autonomous task execution for enterprise workflow automation and integration scenarios. • Worked on AI engineering and enterprise architecture implementation for LLM-based applications, including prompt engineering, structured outputs, Retrieval-Augmented Generation (RAG), agent memory, context management, workflow orchestration, human-in-the-loop interactions, AI guardrails, and Responsible AI principles to enable scalable, secure, and production-ready enterprise AI solutions.

Symantic Kernel Context Rot

Tools vs skills vs hooks vs agents vs mcp

Azure AI Search

ML Ops , LLM Ops

Toons (like JSON) - Other token utilization Strategy GaurdRail - Different Strategies

AI Deployment pipelines

Popular QUESTIONs related to AI Engineering, Basic and Advanced.

Claude Concepts and terms

MLOps, LLM Ops

Toons Sharding

AI Agent Loops

AGI - Artificial General Intelligence

---

## Source: `deduplication_original\LangChain-Ollama-Investment-Agent.md`

> Source content follows verbatim. The archived source is the canonical copy.

# LangChain-Powered Investment Research Agent with Ollama & Qwen3

> **Source:** [How I Built a LangChain Investment Research Agent](https://medium.com/@shahrukh.akhter486/how-i-built-a-langchain-powered-investment-research-agent-using-ollama-qwen3-financial-apis-and-1c927e9fa7e3) — Shahrukh Akhter, Medium **Last Updated:** July 2026

---

## Table of Contents

 1. [What Is This System?](#1-what-is-this-system)
 2. [Core Architecture](#2-core-architecture)
 3. [Key Components and Tech Stack](#3-key-components-and-tech-stack)
 4. [How It Works — 7-Stage Pipeline](#4-how-it-works--7-stage-pipeline)
 5. [ReAct Agent — Technical Deep Dive](#5-react-agent--technical-deep-dive)
 6. [Classic vs Local-LLM Comparison](#6-classic-vs-local-llm-comparison)
 7. [Hallucination Prevention Strategy](#7-hallucination-prevention-strategy)
 8. [Security and Governance](#8-security-and-governance)
 9. [Getting Started](#9-getting-started)
10. [Interview Q&A Cheatsheet](#10-interview-qa-cheatsheet)

---

## 1. What Is This System?

A **locally-hosted, zero-cost investment research agent** that generates structured 5-year investment theses for publicly traded companies by combining financial APIs, news retrieval, and a local LLM (Qwen3 14B via Ollama), all orchestrated with LangChain's ReAct agent framework. It replaces opaque, per-query commercial AI investment tools with a fully transparent, auditable, privacy-preserving pipeline that runs on standard developer hardware.

**The core insight:** The LLM's role is *reasoning and synthesis*, not arithmetic. All quantitative calculations use deterministic Python code against real API data. The LLM only interprets, connects, and narrates.

### Key Value Propositions

| Feature | Description |
| --- | --- |
| **Zero LLM API cost** | All inference runs locally via Ollama — no per-token billing |
| **Full data privacy** | Portfolio data never leaves your machine — no third-party LLM transmission |
| **Transparent reasoning** | ReAct loop makes every inference step auditable and debuggable |
| **Grounded analysis** | All numbers from live financial APIs, not model hallucination |
| **Multi-scenario output** | Bull / Base / Bear cases with DCF valuation bands, not single price targets |
| **Extensible architecture** | Plug in new tools (SEC filings, earnings transcripts) without rewriting the agent |

---

## 2. Core Architecture

```mermaid
flowchart TD
    User(["👤 Analyst\n'Analyze AAPL'"])

    subgraph AgentLayer["LangChain Agent Layer"]
        Orchestrator["🤖 LangChain Agent\nReAct Orchestrator"]
        Memory["🗂 Conversation Memory\nContext Window"]
        Orchestrator <--> Memory
    end

    subgraph ToolLayer["Tool Layer — Deterministic Data"]
        YF["📊 yfinance\nRevenue / FCF / Margins\nROE / Debt ratios"]
        Tavily["📰 Tavily Search\nNews & Sentiment\nEarnings / Product / Regulatory"]
        FRED["🏦 FRED API\nMacroeconomic Indicators\nInterest rates / CPI / GDP"]
        DCF["🧮 Python DCF Engine\nValuation Bands\nBull / Base / Bear"]
    end

    subgraph LLMLayer["Local LLM Layer"]
        Ollama["⚙️ Ollama\nModel Server\nlocalhost:11434"]
        Qwen3["🧠 Qwen3 14B\nReasoning & Synthesis\nFinancial Chain-of-Thought"]
        Ollama --> Qwen3
    end

    subgraph OutputLayer["Output Layer"]
        Thesis["📋 Investment Thesis\n5-Year Structured Report"]
        Scenarios["📈 Scenario Valuations\nBull / Base / Bear DCF Bands"]
        Rating["⭐ Overall Rating\nCatalysts + Risk Register"]
    end

    User --> Orchestrator
    Orchestrator -->|"Tool calls"| YF
    Orchestrator -->|"Tool calls"| Tavily
    Orchestrator -->|"Tool calls"| FRED
    Orchestrator -->|"Python exec"| DCF
    YF & Tavily & FRED & DCF -->|"Retrieved data"| Orchestrator
    Orchestrator -->|"LLM chat"| Ollama
    Qwen3 -->|"Reasoning output"| Orchestrator
    Orchestrator --> Thesis
    Orchestrator --> Scenarios
    Orchestrator --> Rating

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff

    class User userNode
    class Orchestrator,Memory aiNode
    class YF,Tavily,FRED dataNode
    class DCF processNode
    class Ollama,Qwen3 infraNode
    class Thesis,Scenarios,Rating outputNode
```

### Why Qwen3 14B?

| Attribute | Detail |
| --- | --- |
| **Thinking mode** | Qwen3 has a built-in extended-thinking toggle (`thinking: true`) for deep multi-step reasoning |
| **Financial vocabulary** | Pre-trained on financial text including earnings reports and analyst notes |
| **Context window** | 32K tokens — sufficient to hold all tool outputs in a single synthesis pass |
| **Ollama compatibility** | `ollama pull qwen3:14b` — one command, no GGUF conversion needed |
| **Alternatives** | Llama 3.1 8B (faster, lighter), Mistral Nemo (multilingual), Phi-4 (Microsoft, efficient) |

---

## 3. Key Components and Tech Stack

| Component | Library / Service | Role |
| --- | --- | --- |
| **Agent Framework** | LangChain `langchain-core` + `langchain-ollama` | Orchestration, tool-calling, ReAct loop |
| **Local LLM Server** | Ollama | OpenAI-compatible REST API at `localhost:11434` |
| **Language Model** | Qwen3 14B (`qwen3:14b`) | Multi-step financial reasoning and thesis synthesis |
| **Financial Data** | yfinance (`yfinance`) | Stock price, revenue, FCF, margins, balance sheet |
| **News & Sentiment** | Tavily Search API | Real-time web search with relevance ranking |
| **Macro Data** | FRED API (`fredapi`) | Interest rates (DFF), CPI, GDP growth, unemployment |
| **Valuation Engine** | Custom Python | DCF model with scenario-based terminal value |
| **Memory** | LangChain `ConversationBufferMemory` | Carries context across multi-turn analysis |

### Data Flow Per Tool

```
yfinance  → Revenue growth, FCF yield, gross/operating margins, ROE, D/E ratio
Tavily    → Top-N news articles ranked by relevance, earnings summaries
FRED      → Risk-free rate (10Y Treasury), CPI for real return calc
Python    → DCF: (FCF × growth scenarios) / (WACC - g), terminal value
Qwen3     → Interprets ALL above → generates thesis, catalysts, risks, rating
```

---

## 4. How It Works — 7-Stage Pipeline

```mermaid
flowchart LR
    S1["Stage 1\n📊 Financial\nData Retrieval\nyfinance"]
    S2["Stage 2\n🔍 Financial\nHealth Eval\nGrowth + Balance"]
    S3["Stage 3\n📰 News &\nSentiment\nTavily Search"]
    S4["Stage 4\n🏭 Industry\nAnalysis\nCAGR + Disruption"]
    S5["Stage 5\n🤖 ReAct\nIntegration\nReason+Act+Observe"]
    S6["Stage 6\n📈 Multi-Scenario\nValuation\nBull/Base/Bear"]
    S7["Stage 7\n🧮 DCF\nAnchoring\nValuation Bands"]

    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7

    classDef c1 fill:#0078D4,stroke:#005A9E,color:#fff
    classDef c2 fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef c3 fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef c4 fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef c5 fill:#E81123,stroke:#B30D1A,color:#fff
    classDef c6 fill:#00B294,stroke:#007D68,color:#fff
    classDef c7 fill:#605E5C,stroke:#3B3A39,color:#fff

    class S1 c1
    class S2 c2
    class S3 c3
    class S4 c4
    class S5 c5
    class S6 c6
    class S7 c7
```

### Stage 1 — Financial Data Retrieval

**Tool:** `yfinance`\
**Principle:** Retrieve *deterministic* metrics — no LLM-generated numbers at this stage.

| Metric | yfinance Field | Purpose |
| --- | --- | --- |
| Revenue growth (3Y CAGR) | `financials.loc["Total Revenue"]` | Growth trajectory |
| Free Cash Flow | `cashflow.loc["Free Cash Flow"]` | Capital generation quality |
| Operating Margin | `financials` derived | Profitability efficiency |
| Return on Equity | `info["returnOnEquity"]` | Capital allocation |
| Debt-to-Equity | `info["debtToEquity"]` | Balance sheet risk |
| Current Ratio | `info["currentRatio"]` | Liquidity health |

### Stage 2 — Financial Health Evaluation

**Decomposed LLM reasoning** (not raw scoring) on four sub-dimensions:

- **Growth quality:** Is revenue growth accelerating or decelerating? Is FCF tracking revenue or diverging?
- **Balance sheet strength:** Debt load vs. interest coverage; covenant risk
- **Capital allocation:** ROIC vs. WACC spread; buyback vs. reinvestment split
- **Risk flags:** Negative FCF, heavy dilution, covenant triggers

### Stage 3 — News and Sentiment Integration

**Tool:** Tavily Search\
Query pattern: `"{TICKER} {company_name} earnings product regulatory 2024 2025"`

| News Category | Captured Signal |
| --- | --- |
| Earnings releases | Revenue beats/misses, guidance revisions |
| Product launches | New revenue lines, addressable market expansion |
| Competitive news | Market share shifts, pricing pressure |
| Regulatory filings | Antitrust risk, compliance burden |
| Management changes | Leadership stability, strategic pivot signals |

### Stage 4 — Industry Analysis

**Tool:** Tavily + FRED + LLM synthesis

- **CAGR estimation:** Industry revenue compound growth from analyst reports
- **Structural opportunities:** Tailwinds (AI, electrification, nearshoring, etc.)
- **Structural challenges:** Commoditization, disruption vectors, regulatory headwinds
- **Macro linkage:** FRED rate environment impact on sector valuation multiples

### Stage 5 — Agent Integration via ReAct

See [Section 5](#5-react-agent--technical-deep-dive) for full deep dive.

### Stage 6 — Multi-Scenario Generation

Instead of a single price target (false precision), three probability-weighted scenarios:

| Scenario | Growth Assumption | Margin Assumption | Probability |
| --- | --- | --- | --- |
| **Bull Case** | Accelerated growth (+20–30% vs base) | Margin expansion (+200–400 bps) | 25% |
| **Base Case** | Normalized growth (historical CAGR) | Stable margins | 50% |
| **Bear Case** | Growth deceleration (−30–50% vs base) | Margin compression | 25% |

### Stage 7 — DCF Anchoring

```
Intrinsic Value = Σ (FCF_t / (1 + WACC)^t) + Terminal Value / (1 + WACC)^n

Terminal Value = FCF_n × (1 + g) / (WACC − g)

Where:
  WACC  = risk-free rate (FRED 10Y) + beta × equity risk premium
  g     = long-term GDP growth (FRED) ≈ 2.5%
  FCF_t = scenario-adjusted free cash flow per year t
```

Output is a **valuation band** across Bull/Base/Bear, not a single number.

---

## 5. ReAct Agent — Technical Deep Dive

**ReAct = Reason → Act → Observe** — a prompting pattern that interleaves thinking with tool execution in a loop.

```mermaid
sequenceDiagram
    participant User
    participant Agent as LangChain Agent
    participant LLM as Qwen3 via Ollama
    participant Tools as Financial Tools

    User->>Agent: "Analyze NVDA for 5-year investment thesis"
    Agent->>LLM: Thought: What do I need first?
    LLM-->>Agent: Action: get_financial_data(NVDA)
    Agent->>Tools: yfinance.Ticker("NVDA")
    Tools-->>Agent: Revenue: $60B, FCF: $27B, Margins: 55%
    Agent->>LLM: Observation: Strong FCF. Next?
    LLM-->>Agent: Action: search_news(NVDA, "AI GPU competition regulatory")
    Agent->>Tools: Tavily.search(query)
    Tools-->>Agent: Export restrictions, AMD MI300X, Blackwell ramp
    Agent->>LLM: Observation: Regulatory risk notable. Next?
    LLM-->>Agent: Action: get_macro_indicators()
    Agent->>Tools: FRED API — 10Y yield, CPI
    Tools-->>Agent: Rate: 4.2%, CPI: 3.1%
    Agent->>LLM: Observation: Rate environment moderately restrictive
    LLM-->>Agent: Action: run_dcf(FCF=27B, WACC=9.5%, scenarios=[bull,base,bear])
    Agent->>Tools: Python DCF engine
    Tools-->>Agent: Bull $1,200 / Base $900 / Bear $600
    Agent->>LLM: Final synthesis: all data collected
    LLM-->>Agent: Investment thesis + catalysts + risks + rating
    Agent->>User: Structured 5-year investment report
```

### LangChain ReAct Implementation Pattern

```python
from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain.tools import Tool

# 1. Initialize local LLM
llm = ChatOllama(
    model="qwen3:14b",
    base_url="http://localhost:11434",
    temperature=0.1,        # Low temp for factual financial reasoning
    num_ctx=32768,          # Full context window
)

# 2. Define tools
tools = [
    Tool(name="get_financial_data",
         func=get_financial_data,
         description="Retrieve revenue, FCF, margins, ROE, D/E for a stock ticker"),
    Tool(name="search_news",
         func=search_news,
         description="Search recent news about a company: earnings, products, regulatory"),
    Tool(name="get_macro_indicators",
         func=get_macro_indicators,
         description="Get FRED macro data: 10Y yield, CPI, GDP growth"),
    Tool(name="run_dcf_valuation",
         func=run_dcf,
         description="Run DCF model across Bull/Base/Bear scenarios. Returns valuation bands."),
]

# 3. ReAct prompt template
react_prompt = PromptTemplate.from_template("""
You are a professional investment analyst. Use the tools to gather data, then synthesize.
Always: retrieve real data before making claims. Never invent financial numbers.

Tools: {tools}
Tool names: {tool_names}

Question: {input}
Thought: {agent_scratchpad}
""")

# 4. Create agent + executor
agent = create_react_agent(llm, tools, react_prompt)
executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,           # Shows Thought/Action/Observation loop
    max_iterations=10,      # Safety cap on tool calls
    handle_parsing_errors=True,
)

# 5. Run
result = executor.invoke({"input": "Analyze AAPL for a 5-year investment thesis"})
print(result["output"])
```

### ReAct vs Chain vs Simple LLM

| Dimension | Simple LLM call | LangChain Chain | ReAct Agent |
| --- | --- | --- | --- |
| **Data source** | Model memory only | Fixed pipeline | Dynamic tool selection |
| **Reasoning steps** | Single pass | Predetermined | Iterative, adaptive |
| **Hallucination risk** | Very high (no grounding) | Medium (fixed grounding) | Low (data-first) |
| **New information** | Training cutoff | Tool-limited | Any tool can be added |
| **Debuggability** | Black box | Partially | Full step trace |
| **When to use** | Brainstorming | ETL pipelines | Research, analysis |

---

## 6. Classic vs Local-LLM Comparison

```mermaid
flowchart LR
    subgraph Classic["Classic AI Investment Tools"]
        C1["💳 Paid API\nPer-query cost\n$0.01–$0.10 per call"]
        C2["☁️ External LLM\nData sent to vendor\nPrivacy risk"]
        C3["📦 Black Box\nNo reasoning trace\nNot auditable"]
        C4["🔒 Fixed Tools\nNo customization\nVendor-defined scope"]
        C5["📊 Single Answer\nOne price target\nFalse precision"]
        C1 --> C2 --> C3 --> C4 --> C5
    end

    subgraph Local["This System — Local LLM Agent"]
        L1["🆓 Zero Inference Cost\nOllama localhost\nNo API billing"]
        L2["🏠 Full Privacy\nData stays local\nNo transmission"]
        L3["🔍 Transparent ReAct\nEvery step logged\nFully auditable"]
        L4["🔧 Extensible Tools\nAdd SEC / FRED / custom\nAny Python function"]
        L5["📊 Scenario Range\nBull/Base/Bear bands\nProbabilistic output"]
        L1 --> L2 --> L3 --> L4 --> L5
    end

    classDef classicNode fill:#E81123,stroke:#B30D1A,color:#fff
    classDef localNode   fill:#107C10,stroke:#0A5C0A,color:#fff

    class C1,C2,C3,C4,C5 classicNode
    class L1,L2,L3,L4,L5 localNode
```

| Dimension | Commercial AI Tools (Bloomberg GPT, Perplexity Finance) | This Local Agent |
| --- | --- | --- |
| **Cost** | $0.01–$0.10 per query; subscription fees | $0 (local inference) |
| **Data privacy** | Portfolio sent to vendor LLM | All data stays on-premise |
| **Reasoning transparency** | Black-box output | Full ReAct trace logged |
| **Data freshness** | Training cutoff or vendor-controlled | Live API: yfinance + Tavily |
| **Customizability** | Locked to vendor features | Add any Python tool |
| **Valuation method** | Vendor-defined (often hidden) | Explicit DCF with your WACC |
| **Output format** | Fixed templates | Configurable prompt templates |
| **Arithmetic accuracy** | LLM-generated numbers (risky) | Deterministic Python calculations |
| **Model choice** | Vendor-selected | Any Ollama model |
| **Latency** | 2–10 sec API round-trip | 5–30 sec local (GPU-dependent) |
| **Hardware needed** | None | 16 GB RAM for 14B at Q4 |
| **SEC filing support** | Partial (vendor) | Extensible via RAG + LlamaIndex |

**Use Local Agent when:** Privacy matters, cost at scale is a concern, you want full control over the valuation model.\
**Use Commercial tools when:** You need maximum accuracy on short-term price prediction, have no GPU, or need Bloomberg Terminal integration.

---

## 7. Hallucination Prevention Strategy

The three-layer defense against LLM fabrication in financial contexts:

```mermaid
flowchart TD
    Threat["⚠️ Hallucination Risk\nLLM invents financial numbers\nor plausible-sounding false facts"]

    subgraph Layer1["Layer 1 — Data Grounding"]
        D1["All metrics from yfinance API\nRevenue, FCF, margins — live data"]
        D2["All news from Tavily Search\nReal articles, not model memory"]
        D3["All macro from FRED API\nOfficial Fed / BLS data"]
    end

    subgraph Layer2["Layer 2 — Deterministic Calculation"]
        C1["Python DCF engine\nNo LLM arithmetic\nExplicit WACC / FCF / terminal value"]
        C2["Revenue CAGR calculated\nin Python, not described by LLM"]
        C3["Ratio calculations\nD/E, ROE, current ratio\nall from yfinance fields"]
    end

    subgraph Layer3["Layer 3 — Transparent Reasoning"]
        R1["ReAct loop logged\nEvery Thought/Action/Observation visible"]
        R2["System prompt enforces\n'Never state a number you did not retrieve'"]
        R3["Source citation in output\nEach claim tagged to tool that provided data"]
    end

    Output["✅ Grounded Investment Thesis\nAll claims sourced to APIs\nAll math deterministic"]

    Threat --> Layer1 --> Layer2 --> Layer3 --> Output

    classDef threatNode  fill:#E81123,stroke:#B30D1A,color:#fff
    classDef layer1Node  fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef layer2Node  fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef layer3Node  fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff

    class Threat threatNode
    class D1,D2,D3 layer1Node
    class C1,C2,C3 layer2Node
    class R1,R2,R3 layer3Node
    class Output outputNode
```

### System Prompt Engineering for Grounding

```python
SYSTEM_PROMPT = """
You are a professional investment analyst with CFA-level expertise.

MANDATORY RULES:
1. NEVER state a financial metric (revenue, FCF, margin, price) that you did not 
   receive from a tool call in this conversation.
2. ALWAYS call get_financial_data BEFORE making any quantitative claims.
3. ALWAYS call run_dcf_valuation to produce price targets — never estimate them.
4. If a tool call fails, state: "Data unavailable — qualitative analysis only."
5. Distinguish FACT (from API) from JUDGMENT (your synthesis) using prefixes:
   - "Data shows: [metric from API]"
   - "Assessment: [your interpretation]"
"""
```

---

## 8. Security and Governance

### Data Privacy

| Control | Implementation |
| --- | --- |
| **On-premise inference** | Ollama runs at `localhost:11434` — no outbound LLM traffic |
| **API key isolation** | Tavily + FRED keys in `.env` — never hardcoded, never logged |
| **No persistent storage** | Agent memory is in-process only — no DB, no cloud sync |
| **Network isolation** | Can run fully air-gapped if Ollama model pre-pulled |

### Responsible AI Controls

| Risk | Mitigation |
| --- | --- |
| **Financial advice misuse** | Explicit disclaimer in output: "Analytical framework, not investment advice" |
| **Stale data** | All API calls made at query time — no caching beyond conversation |
| **Overconfidence** | Three-scenario output with explicit probability weights prevents single-answer bias |
| **Arithmetic errors** | All calculations delegated to Python — LLM never performs math |
| **Prompt injection** | System prompt locked; user input sanitized before tool calls |

### Compliance Notes

- This system produces **analytical output**, not regulated financial advice
- Output should be reviewed by a licensed financial advisor before acting
- FRED and yfinance data are public/open — no licensing concerns
- Tavily API usage subject to Tavily ToS (fair use for research)

---

## 9. Getting Started

### Prerequisites

```bash
# 1. Install Ollama
brew install ollama          # macOS
# or: curl -fsSL https://ollama.com/install.sh | sh  # Linux

# 2. Pull Qwen3 14B
ollama pull qwen3:14b

# 3. Verify Ollama is running
ollama serve &
curl http://localhost:11434/api/tags

# 4. Install Python dependencies
pip install langchain langchain-ollama langchain-community \
            yfinance fredapi tavily-python python-dotenv
```

### Environment Setup

```bash
# .env
TAVILY_API_KEY=tvly-xxxxxxxxxxxx
FRED_API_KEY=your_fred_api_key_here
OLLAMA_BASE_URL=http://localhost:11434
```

### Core Implementation

```python
import os
import yfinance as yf
from fredapi import Fred
from tavily import TavilyClient
from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain.tools import Tool
from dotenv import load_dotenv

load_dotenv()

# --- Tool Implementations ---

def get_financial_data(ticker: str) -> dict:
    """Retrieve key financial metrics from yfinance."""
    t = yf.Ticker(ticker.upper())
    info = t.info
    return {
        "ticker": ticker.upper(),
        "revenue_ttm": info.get("totalRevenue"),
        "gross_margin": info.get("grossMargins"),
        "operating_margin": info.get("operatingMargins"),
        "roe": info.get("returnOnEquity"),
        "debt_to_equity": info.get("debtToEquity"),
        "free_cashflow": info.get("freeCashflow"),
        "current_ratio": info.get("currentRatio"),
        "market_cap": info.get("marketCap"),
        "pe_ratio": info.get("trailingPE"),
        "sector": info.get("sector"),
        "industry": info.get("industry"),
    }

def search_news(query: str) -> str:
    """Search recent news via Tavily."""
    client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    results = client.search(query=query, max_results=5, search_depth="advanced")
    summaries = [f"- {r['title']}: {r['content'][:300]}" for r in results["results"]]
    return "\n".join(summaries)

def get_macro_indicators(_: str = "") -> dict:
    """Fetch key macro indicators from FRED."""
    fred = Fred(api_key=os.getenv("FRED_API_KEY"))
    return {
        "fed_funds_rate": float(fred.get_series("DFF").iloc[-1]),
        "10y_treasury": float(fred.get_series("DGS10").dropna().iloc[-1]),
        "cpi_yoy": float(fred.get_series("CPIAUCSL").pct_change(12).iloc[-1] * 100),
        "gdp_growth": float(fred.get_series("GDPC1").pct_change(4).iloc[-1] * 100),
    }

def run_dcf(params: str) -> str:
    """Run DCF across Bull/Base/Bear scenarios. Input: 'FCF=27B,WACC=9.5'"""
    # Parse simple string input from LLM
    import re
    fcf_match = re.search(r"FCF=(\d+\.?\d*)", params)
    wacc_match = re.search(r"WACC=(\d+\.?\d*)", params)
    fcf = float(fcf_match.group(1)) * 1e9 if fcf_match else 10e9
    wacc = float(wacc_match.group(1)) / 100 if wacc_match else 0.10

    scenarios = {
        "Bull":  {"growth": 0.20, "terminal_g": 0.03, "prob": 0.25},
        "Base":  {"growth": 0.12, "terminal_g": 0.025, "prob": 0.50},
        "Bear":  {"growth": 0.05, "terminal_g": 0.02, "prob": 0.25},
    }
    results = {}
    for name, s in scenarios.items():
        pv = sum(fcf * (1 + s["growth"])**t / (1 + wacc)**t for t in range(1, 6))
        terminal = (fcf * (1 + s["growth"])**5 * (1 + s["terminal_g"])
                    / (wacc - s["terminal_g"]) / (1 + wacc)**5)
        results[name] = round((pv + terminal) / 1e9, 1)
    return str(results)

# --- Agent Setup ---

llm = ChatOllama(model="qwen3:14b", base_url="http://localhost:11434", temperature=0.1)

tools = [
    Tool("get_financial_data", get_financial_data,
         "Get revenue, FCF, margins, ROE, D/E for a ticker. Input: ticker symbol"),
    Tool("search_news", search_news,
         "Search recent news for a company. Input: 'TICKER company earnings regulatory'"),
    Tool("get_macro_indicators", get_macro_indicators,
         "Get FRED macro: fed funds rate, 10Y yield, CPI, GDP. Input: empty string"),
    Tool("run_dcf_valuation", run_dcf,
         "DCF valuation. Input: 'FCF=27B,WACC=9.5' — returns Bull/Base/Bear values in $B"),
]

react_prompt = PromptTemplate.from_template("""
You are a CFA-level investment analyst. Use tools to gather data before making claims.
NEVER invent financial numbers — always retrieve them via tools.

Tools available: {tools}
Tool names: {tool_names}

Produce a structured 5-year investment thesis: financial health, catalysts, risks,
valuation scenarios, and a final rating (Strong Buy / Buy / Hold / Sell).

Question: {input}
{agent_scratchpad}
""")

agent = create_react_agent(llm, tools, react_prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True, max_iterations=12,
                         handle_parsing_errors=True)

if __name__ == "__main__":
    ticker = input("Enter ticker to analyze: ").strip().upper()
    result = executor.invoke({"input": f"Analyze {ticker} for a 5-year investment thesis"})
    print("\n" + "="*60)
    print(result["output"])
```

### Planned Multi-Agent Architecture

```python
# Future: supervisor + specialist agents
from langchain.agents import create_openai_tools_agent

financial_analyst  = create_react_agent(llm, [get_financial_data, run_dcf], ...)
news_researcher    = create_react_agent(llm, [search_news], ...)
risk_assessor      = create_react_agent(llm, [get_macro_indicators], ...)
supervisor         = create_react_agent(llm, [financial_analyst, news_researcher,
                                              risk_assessor], ...)
```

### Learning Resources

| Type | Resource |
| --- | --- |
| **Docs** | [LangChain Agents](https://python.langchain.com/docs/concepts/agents/) |
| **Docs** | [Ollama Model Library](https://ollama.com/library/qwen3) |
| **Docs** | [yfinance Reference](https://ranaroussi.github.io/yfinance/) |
| **Docs** | [FRED API Docs](https://fred.stlouisfed.org/docs/api/fred/) |
| **Docs** | [Tavily Search API](https://docs.tavily.com/) |
| **Paper** | [ReAct: Synergizing Reasoning and Acting in LLMs](https://arxiv.org/abs/2210.03629) |
| **Code** | Original Medium article by Shahrukh Akhter |

---

## 10. Interview Q&A Cheatsheet

**Q: What is the ReAct pattern and why is it used for financial analysis?**

> ReAct (Reason + Act) is an LLM prompting pattern that interleaves explicit reasoning steps with tool calls. Each iteration produces a Thought (what to do next), an Action (tool call), and an Observation (tool result), which are fed back into the LLM. For financial analysis, this is critical because it forces the model to *retrieve before reasoning*, preventing hallucination of financial metrics and making every conclusion traceable to a concrete data source.

**Q: Why use Ollama + Qwen3 instead of OpenAI GPT-4 for this use case?**

> Three reasons: (1) **Cost** — local inference has zero per-token cost; at scale (hundreds of tickers) GPT-4 would cost thousands of dollars monthly. (2) **Privacy** — portfolio positions and financial queries never leave the machine, which is critical in fund management contexts. (3) **Control** — the analyst can tune the model's system prompt, context window, and temperature without vendor restrictions. Qwen3 14B specifically offers extended thinking mode, making it strong at multi-step financial reasoning.

**Q: How does this system prevent the LLM from hallucinating financial numbers?**

> Three-layer defense: (1) All quantitative data is retrieved via APIs (yfinance, FRED) before the LLM sees it — the LLM reads retrieved numbers, it doesn't generate them. (2) All arithmetic (CAGR, DCF, ratio calculations) is delegated to Python code, not the LLM. (3) The system prompt explicitly instructs the model "never state a metric you did not receive from a tool call," and the ReAct loop logs every data source, making outputs auditable.

**Q: Why does the system produce Bull/Base/Bear scenarios instead of a single price target?**

> A single price target implies false precision — stock prices depend on outcomes that are genuinely probabilistic. The three-scenario DCF approach (Bull 25%, Base 50%, Bear 25% probability weights) produces a valuation band that reflects uncertainty honestly. Analysts can weight the scenarios differently based on their macro view, and the system shows sensitivity to growth and margin assumptions, which is more useful for risk management than a single number.

**Q: What is yfinance and what are its limitations for this use case?**

> yfinance is an open-source Python wrapper around Yahoo Finance's unofficial API. It provides historical price data, income statements, balance sheets, and cash flow statements. Limitations: (1) Data can lag official filings by hours to days; (2) Some international tickers have incomplete data; (3) The API is unofficial and can break without notice; (4) Intraday granularity is limited. For production use, replace with Bloomberg API, Refinitiv, or FactSet for guaranteed data quality and SLA coverage.

**Q: How would you extend this system to analyze 10-K SEC filings?**

> Add a RAG (Retrieval-Augmented Generation) layer using LlamaIndex or LangChain's document loaders. Pipeline: (1) Download 10-K PDFs from SEC EDGAR API (`https://efts.sec.gov/LATEST/search-index?q={ticker}&dateRange=custom`); (2) Chunk with a `RecursiveCharacterTextSplitter`; (3) Embed with a local model (e.g., `nomic-embed-text` via Ollama); (4) Store in ChromaDB or FAISS; (5) Add a `retrieval_tool` to the agent that queries this vector store. The LLM can then ask "What does the 10-K say about China revenue exposure?" and get exact quoted passages.

**Q: What is the difference between LangChain Chains and LangChain Agents?**

> A **Chain** is a fixed, predetermined sequence of LLM calls and tool invocations — the developer defines exactly what runs in what order. An **Agent** uses the LLM itself to *decide* which tools to call, in what order, and when to stop, based on the current state of the conversation. Chains are predictable and fast; agents are adaptive and can handle novel situations. For investment research — where you don't know ahead of time whether a company needs more news search or more DCF sensitivity analysis — an agent is the right choice.

**Q: How would you scale this to a production fund management system?**

> Five changes for production: (1) Replace Ollama with a self-hosted vLLM cluster for concurrent requests; (2) Add a message queue (Celery + Redis) to batch ticker analyses asynchronously; (3) Replace yfinance with a licensed data vendor (Bloomberg Terminal API); (4) Persist agent outputs to a structured DB (PostgreSQL) for audit and backtesting; (5) Add a human-in-the-loop review step where a licensed analyst approves outputs before they reach portfolio managers — required by most financial regulations.

---

*Sources: [Shahrukh Akhter — Medium, June 2026](https://medium.com/@shahrukh.akhter486/how-i-built-a-langchain-powered-investment-research-agent-using-ollama-qwen3-financial-apis-and-1c927e9fa7e3) | Enriched with LangChain agent architecture, ReAct pattern, DCF methodology, and financial AI domain knowledge | Last Updated: July 2026*

---

## Source: `deduplication_original\Redis-for-AI-Agents.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Redis for AI Agents

> **Source:** [YouTube — Redis for AI Agents](https://www.youtube.com/watch?v=qhsVMiBjxM0)**Channel/Event:** Redis **Topic:** Redis, AI Agents, Vector Search, Semantic Caching, Agent Memory, RAG, LangGraph, Context Engine **Key Claim:** Redis sub-millisecond in-memory architecture is the purpose-built foundation for production AI agents at scale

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

Redis for AI Agents positions Redis as the real-time infrastructure backbone for agentic systems — providing fast vector search, persistent two-tier memory, semantic caching, and live data synchronization in a single platform. Unlike traditional databases, Redis is purpose-built for the speed and structure that AI agents demand: sub-millisecond reads/writes that prevent latency compounding across multi-step agent pipelines. The **Redis Context Engine (Redis Iris)** unifies four managed services — LangCache, Agent Memory, Context Retriever, and Data Integration — that together give agents fresh, relevant, governed context at inference time. The result is agents that are faster, cheaper to run, and capable of maintaining consistent memory across sessions at production scale.

---

## 2. Problem Statement

AI agents fail in production for predictable infrastructure reasons: data is fragmented across systems, memory is lost between sessions, LLM API costs spiral with repeated queries, and latency compounds at every step in a multi-agent pipeline.

### Classic Approach Pain Points

| Problem | Impact |
| --- | --- |
| No persistent memory | Agent forgets context between sessions; users repeat themselves |
| Repeated LLM calls for similar queries | Cost spirals; "How do I reset my password?" hits the LLM 10,000× |
| Fragmented data across Snowflake, Oracle, Postgres | Agent cannot access live business data reliably |
| High latency at each hop | Multi-step pipeline: 5 hops × 200ms = 1s minimum; degrades UX |
| No governed tool access | Agents hallucinate answers when business data is inaccessible |
| Vector DB separate from app DB | Extra network hop, operational complexity, stale data |

> **Key Insight:** "Latency is not additive in agentic systems — it is multiplicative. Design for real-time from step one."

---

## 3. Core Concepts

### AI Agent

An individual actor that completes a specific task using a GenAI model. It can decide which steps to take, call external tools, and evaluate intermediary results before returning output — not just respond to a single prompt.

### Agentic System

Multiple agents or components working together, orchestrated by frameworks like LangGraph, AutoGen, or CrewAI. Decomposes complex tasks into component pieces for better control and output quality.

### RAG (Retrieval Augmented Generation)

Technique where unstructured/structured data is converted to vector embeddings capturing semantic meaning, stored in a vector database, then retrieved to ground and augment LLM responses with factual context.

### Semantic Caching

Storing LLM responses keyed by semantic similarity rather than exact string match. When a new query is semantically close to a cached query, the stored response is returned — bypassing the LLM entirely. Can reduce LLM API costs by up to 90%.

### Context Engineering

The discipline of designing exactly what an LLM receives at inference time — including four core operations: retrieval, compression, formatting, and freshness. Redis provides the infrastructure for all four operations.

### Two-Tier Agent Memory

- **Short-term (session) memory**: Stores task-duration info (user inputs, tool call results) for fast retrieval within a session
- **Long-term (persistent) memory**: Survives across sessions — retains user preferences, past queries, evolving objectives

---

## 4. Architecture

### High-Level Agent Infrastructure

```mermaid
flowchart TD
    User(["👤 User / Trigger"])

    subgraph Orchestration ["Orchestration Layer"]
        Orch["LangGraph / AutoGen\nCrewAI / Semantic Kernel"]
    end

    subgraph AgentCore ["Agent Core"]
        LLM["LLM\n(OpenAI / Anthropic / Llama)"]
        Tools["Tool Calls\n(Search / APIs / DBs)"]
        SemCache["Semantic Cache\n(LangCache)"]
        LLM --> SemCache
    end

    subgraph ContextEngine ["Redis Context Engine (Redis Iris)"]
        AgentMem["Agent Memory\n(Short-term + Long-term)"]
        VectorDB["Vector Search\n(KNN / Range / Filtered)"]
        CtxRetriever["Context Retriever\n(Governed Business Tools)"]
        RDI["Data Integration\n(CDC — Live Sync)"]
    end

    subgraph DataSources ["External Data Sources"]
        RDBMS["Relational DBs\n(Postgres / Oracle / MySQL)"]
        Cloud["Cloud DW\n(Snowflake / Databricks)"]
        EmbedModels["Embedding Models\n(OpenAI / Cohere / HuggingFace)"]
    end

    subgraph Infra ["Scale & Ops"]
        Hosting["Cloud Hosting\n(AWS / Azure / GCP)"]
        LLMOps["LLMOps\n(LangSmith / MLflow)"]
        RedisCloud["Redis Cloud / Redis Flex"]
    end

    User --> Orchestration
    Orchestration --> AgentCore
    AgentCore --> ContextEngine
    ContextEngine --> DataSources
    DataSources -->|"CDC Real-time Sync"| RDI
    RDI --> VectorDB
    AgentCore --> Infra
    ContextEngine --> Infra

    style User fill:#0078D4,color:#fff,stroke:none
    style ContextEngine fill:#EFF6FC,stroke:#0078D4
    style AgentCore fill:#FFF4CE,stroke:#D83B01
    style Orchestration fill:#DFF6DD,stroke:#107C10
    style DataSources fill:#F3F2F1,stroke:#5C2D91
    style Infra fill:#F3F2F1,stroke:#5C2D91
```

### Redis Context Engine (Redis Iris) — Internal

```mermaid
flowchart LR
    Agent(["🤖 AI Agent"])

    LangCache["LangCache\nSemantic Caching"]
    AgMem["Agent Memory\nShort + Long Term"]
    CtxRet["Context Retriever\nGoverned Tools"]
    DI["Data Integration\nCDC Sync"]

    PrimaryDB["Primary DB\n(Postgres / MySQL)"]
    LLM["LLM API\n(OpenAI / Anthropic)"]

    Agent -->|"Similar query?"| LangCache
    LangCache -->|"Cache hit → skip LLM"| Agent
    LangCache -->|"Cache miss"| LLM
    LLM -->|"Response cached"| LangCache

    Agent -->|"Store / recall memory"| AgMem
    Agent -->|"Query business data"| CtxRet
    PrimaryDB -->|"Change Data Capture"| DI
    DI -->|"Live sync"| CtxRet

    style Agent fill:#0078D4,color:#fff,stroke:none
    style LangCache fill:#5C2D91,color:#fff
    style AgMem fill:#5C2D91,color:#fff
    style CtxRet fill:#5C2D91,color:#fff
    style DI fill:#5C2D91,color:#fff
    style LLM fill:#D83B01,color:#fff
    style PrimaryDB fill:#107C10,color:#fff
```

---

## 5. Key Components

| Component | Service / Tool | Role |
| --- | --- | --- |
| **Redis Iris** | Context Engine (managed) | Unified real-time context platform for AI agents |
| **LangCache** | Context Engine — Semantic Cache | Reduce LLM API costs; reuse cached responses for semantically similar prompts |
| **Agent Memory** | Context Engine — Memory | Two-tier persistent memory (session + long-term) via REST API and Python SDK |
| **Context Retriever** | Context Engine — Data Access | Expose business data as governed tools agents can reliably query |
| **Data Integration (RDI)** | Context Engine — CDC | Keep Redis Cloud in sync with primary relational DB via Change Data Capture |
| **Redis Vector Search** | Core Redis Feature | KNN and range vector search over embeddings stored in Hash or JSON documents |
| **Redis Flex** | Redis Cloud tier | Tiered RAM+SSD storage — more data at lower cost for less-frequently-accessed items |
| **Redis as Feature Store** | Core Redis Feature | Real-time ML feature pipeline for apps and agents |
| **Pub/Sub & Streams** | Core Redis Feature | Event-driven messaging and real-time data pipelines between agent components |

### LangCache — Semantic Caching Detail

- Stores LLM responses indexed by vector embedding of the query
- On new query: compute embedding → search cache → if similarity &gt; threshold, return cached response
- Threshold tunable per use case (stricter for factual queries, looser for support FAQs)
- Can cut LLM API costs by up to 90% for repetitive workloads

### Agent Memory — Two-Tier Detail

- **Session memory**: fast Redis Hash/JSON storage; expires at session end; holds tool call results, intermediate steps
- **Long-term memory**: persisted with configurable TTL or indefinitely; holds preferences, historical summaries, user profile
- Accessible via REST API (any language) or Python SDK
- Supports configurable memory strategies: discrete, summary, preferences, custom

### Context Retriever — Governed Access Detail

- Business data defined as typed tools once; reused across all agents
- Prevents hallucination by giving agents structured, verified access to live data
- Tools defined with schema → agents call them reliably without ad-hoc SQL or API calls

---

## 6. How It Works — Step by Step

```mermaid
sequenceDiagram
    participant U as User
    participant O as Orchestrator
    participant A as Agent
    participant LC as LangCache
    participant AM as Agent Memory
    participant CR as Context Retriever
    participant LLM as LLM API
    participant VDB as Redis Vector DB

    U->>O: Send query / trigger task
    O->>A: Dispatch agent with instructions
    A->>AM: Recall long-term memory (preferences, history)
    AM-->>A: Return relevant memory context
    A->>CR: Query governed business tool
    CR-->>A: Return structured business data
    A->>VDB: Vector search for relevant documents
    VDB-->>A: Return top-k semantically similar chunks
    A->>LC: Check semantic cache for similar LLM call
    LC-->>A: Cache HIT → return cached response
    alt Cache MISS
        A->>LLM: Call LLM with full context
        LLM-->>A: Generate response
        A->>LC: Store response in semantic cache
    end
    A->>AM: Store new memory (session + long-term update)
    A-->>O: Return result
    O-->>U: Final response
```

**Step-by-step explanation:**

1. **User triggers** an agent task via orchestration layer (LangGraph, AutoGen, CrewAI)
2. **Agent recalls long-term memory** from Redis Agent Memory — user preferences, past interactions
3. **Context Retriever** provides live, governed business data — no hallucination, no stale data
4. **Vector search** retrieves semantically relevant document chunks from Redis Vector DB for RAG
5. **Semantic cache check** via LangCache — if similar query was answered before, skip LLM call entirely
6. On cache miss, **LLM is called** with the assembled context (memory + retrieval + business data)
7. **Response is cached** in LangCache for future similar queries
8. **Memory is updated** — session memory for this interaction, long-term memory updated with new facts
9. **Result returned** through orchestrator to user

---

## 7. Comparison Table

| Dimension | Traditional App / Chatbot | Redis-Powered AI Agent |
| --- | --- | --- |
| Memory across sessions | None — stateless | Persistent two-tier memory (session + long-term) |
| LLM cost per repeated query | Full LLM call every time | Semantic cache hit — $0 LLM cost |
| Access to business data | Manual API integrations; often stale | Context Retriever with CDC-synced live data |
| Vector search latency | 50–500ms (external vector DB) | Sub-millisecond (in-memory, co-located) |
| Agent framework support | Custom per-framework glue code | Native integrations: LangGraph, LlamaIndex, AutoGen, Semantic Kernel |
| Operational complexity | Separate vector DB + cache + DB + message queue | Single Redis platform covers all |
| Scalability | Independent scaling per component | Redis Cluster + Redis Flex for unified scale |
| Data freshness | Batch syncs; potentially hours stale | Change Data Capture — near real-time |
| Memory strategy | Hardcoded or none | Configurable: discrete, summary, preferences, custom |

---

## 8. Code Examples

### Python — Vector Search with redis-py

```python
import redis
import numpy as np
from redis.commands.search.field import VectorField, TextField
from redis.commands.search.query import Query
from redis.commands.search.indexDefinition import IndexDefinition, IndexType

r = redis.Redis(host="localhost", port=6379, decode_responses=False)

# Create a vector index (HNSW for production, FLAT for small datasets)
schema = [
    TextField("content"),
    VectorField(
        "embedding",
        "HNSW",
        {
            "TYPE": "FLOAT32",
            "DIM": 1536,           # OpenAI text-embedding-ada-002 dimension
            "DISTANCE_METRIC": "COSINE",
            "M": 16,               # Number of connections per layer
            "EF_CONSTRUCTION": 200 # Build-time accuracy/speed tradeoff
        }
    )
]

r.ft("doc_index").create_index(
    schema,
    definition=IndexDefinition(prefix=["doc:"], index_type=IndexType.HASH)
)

# Store a document with its embedding
def store_document(doc_id: str, content: str, embedding: list[float]):
    r.hset(f"doc:{doc_id}", mapping={
        "content": content,
        "embedding": np.array(embedding, dtype=np.float32).tobytes()
    })

# KNN vector search — find top 5 semantically similar documents
def vector_search(query_embedding: list[float], k: int = 5):
    query_bytes = np.array(query_embedding, dtype=np.float32).tobytes()
    q = (
        Query(f"*=>[KNN {k} @embedding $vec AS score]")
        .sort_by("score")
        .return_fields("content", "score")
        .dialect(2)
    )
    results = r.ft("doc_index").search(q, query_params={"vec": query_bytes})
    return [(doc.content, float(doc.score)) for doc in results.docs]
```

### Python — Semantic Caching with LangCache (REST API)

```python
import httpx
import hashlib

LANGCACHE_URL = "https://your-redis-cloud.redis.io/langcache/v1"
HEADERS = {"Authorization": "Bearer <api-key>", "Content-Type": "application/json"}

async def cached_llm_call(prompt: str, call_llm_fn, similarity_threshold: float = 0.95):
    # Check cache
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{LANGCACHE_URL}/search",
            headers=HEADERS,
            json={"prompt": prompt, "threshold": similarity_threshold}
        )
        result = resp.json()

    if result.get("hit"):
        return result["response"]  # Return cached response

    # Cache miss — call LLM
    llm_response = await call_llm_fn(prompt)

    # Store in cache
    async with httpx.AsyncClient() as client:
        await client.post(
            f"{LANGCACHE_URL}/store",
            headers=HEADERS,
            json={"prompt": prompt, "response": llm_response}
        )

    return llm_response
```

### Python — Agent Memory (REST API)

```python
import httpx

AGENT_MEMORY_URL = "https://your-redis-cloud.redis.io/agent-memory/v1"
HEADERS = {"Authorization": "Bearer <api-key>", "Content-Type": "application/json"}

async def save_session_memory(session_id: str, key: str, value: str):
    async with httpx.AsyncClient() as client:
        await client.post(
            f"{AGENT_MEMORY_URL}/session/{session_id}",
            headers=HEADERS,
            json={"key": key, "value": value, "ttl": 3600}  # expires in 1 hour
        )

async def save_long_term_memory(user_id: str, memory: dict):
    async with httpx.AsyncClient() as client:
        await client.post(
            f"{AGENT_MEMORY_URL}/long-term/{user_id}",
            headers=HEADERS,
            json=memory  # e.g., {"preference": "dark mode", "last_product": "Redis Cloud"}
        )

async def recall_memory(user_id: str, query: str):
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{AGENT_MEMORY_URL}/long-term/{user_id}/search",
            headers=HEADERS,
            params={"q": query, "k": 5}
        )
        return resp.json()["memories"]
```

### Python — LangGraph Agent with Redis Memory

```python
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.redis import RedisSaver

# Redis-backed checkpointer for LangGraph — persists agent state
checkpointer = RedisSaver.from_conn_string("redis://localhost:6379")

def build_agent_graph():
    graph = StateGraph(AgentState)
    graph.add_node("reason", reason_node)
    graph.add_node("act", act_node)
    graph.add_node("observe", observe_node)
    graph.add_edge("reason", "act")
    graph.add_edge("act", "observe")
    graph.add_conditional_edges("observe", should_continue, {"continue": "reason", "end": END})
    graph.set_entry_point("reason")
    return graph.compile(checkpointer=checkpointer)

# Thread ID = session — Redis stores the full agent state across invocations
agent = build_agent_graph()
config = {"configurable": {"thread_id": "user-42-session-001"}}
result = agent.invoke({"messages": [("user", "Book a flight to London")]}, config=config)
```

### Install / Setup

```bash
# Redis Stack (local dev — includes vector search modules)
docker run -d --name redis-stack -p 6379:6379 redis/redis-stack:latest

# Python dependencies
pip install redis numpy openai langchain langchain-redis langgraph

# Verify connection
redis-cli ping  # → PONG
redis-cli FT._LIST  # → shows available search indexes
```

---

## 9. Configuration Reference

### Vector Index Parameters (HNSW)

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `TYPE` | string | `FLOAT32` | Vector data type: `FLOAT32` or `FLOAT64` |
| `DIM` | int | required | Embedding dimension (e.g., 1536 for OpenAI ada-002, 3072 for text-embedding-3-large) |
| `DISTANCE_METRIC` | string | `COSINE` | `COSINE`, `L2`, or `IP` (inner product) |
| `M` | int | `16` | Max connections per HNSW node — higher = better recall, more memory |
| `EF_CONSTRUCTION` | int | `200` | Build-time accuracy/speed tradeoff — higher = better index quality |
| `EF_RUNTIME` | int | `10` | Query-time accuracy/speed tradeoff — override per query |
| `INITIAL_CAP` | int | `1000` | Pre-allocated capacity — set to expected dataset size |

### Vector Index Parameters (FLAT — for small datasets)

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `TYPE` | string | `FLOAT32` | Vector data type |
| `DIM` | int | required | Embedding dimension |
| `DISTANCE_METRIC` | string | `COSINE` | Distance metric |
| `BLOCK_SIZE` | int | `1024` | Internal block size for FLAT index |

### LangCache Threshold Guide

| Use Case | Recommended Threshold | Rationale |
| --- | --- | --- |
| Customer support FAQs | 0.90 | High repetition; loose match acceptable |
| Factual Q&A | 0.97 | Strict — wrong cached answer is worse than LLM call |
| Product descriptions | 0.92 | Moderate; similar products get similar answers |
| Code generation | 0.99 | Code must be exact; almost never reuse |

---

## 10. Best Practices

### Memory Design

- ✅ Use session memory for within-task state (tool results, intermediate reasoning)
- ✅ Use long-term memory for user profile, preferences, historical summaries
- ✅ Set TTL on session memory to auto-expire (e.g., 1–24 hours)
- ❌ Don't store raw full conversation in long-term memory — summarize first
- ❌ Don't use a single memory namespace across all users — always scope to user/session ID

### Vector Search

- ✅ Use HNSW for production (&gt;10k vectors) — much faster query than FLAT
- ✅ Add metadata filters alongside vector search to narrow results (e.g., `@category:{finance}`)
- ✅ Pre-allocate `INITIAL_CAP` to dataset size to avoid index rebuilds
- ❌ Don't store raw text and embeddings in separate databases — co-locate in Redis for single-hop retrieval
- ❌ Don't use COSINE distance for inner-product-optimized models (e.g., OpenAI text-embedding-3 models work best with `IP`)

### Semantic Caching

- ✅ Cache at the semantic layer, not the exact string layer
- ✅ Tune similarity threshold per use case — stricter for factual, looser for general
- ✅ Monitor cache hit rate in production — target &gt;40% for support/FAQ workloads
- ❌ Don't cache personalized or time-sensitive responses (e.g., "what's my account balance?")
- ❌ Don't set cache TTL too long for fast-changing domains (e.g., pricing, news)

### Latency

- ✅ Design for sub-millisecond from the start — latency compounds in multi-agent pipelines
- ✅ Use Redis co-located with compute (same VPC/region) — eliminates cross-region round trips
- ✅ Pipeline Redis commands in batches where possible
- ❌ Don't add a separate vector database when Redis already handles vector search — unnecessary hop
- ❌ Don't use synchronous blocking calls inside async agent loops

---

## 11. Interview Talking Points

### "Why use Redis specifically for AI agents rather than a dedicated vector database?"

> Redis eliminates the architectural complexity of maintaining a separate vector database, cache, session store, and message broker. In agentic systems, latency compounds across every hop — a dedicated vector DB adds a network round trip on every retrieval step. Redis runs in-memory and can co-locate vector embeddings with session state and cached responses, achieving sub-millisecond reads. It also supports metadata filtering alongside vector search in a single query, which purpose-built vector databases often handle poorly. The operational simplicity of a single platform that handles all agent memory needs is also a significant advantage in production.

### "Explain the difference between short-term and long-term agent memory and how Redis implements both."

> Short-term (session) memory holds within-task state: the current user input, tool call results, intermediate reasoning steps. It exists for the duration of a session and is typically keyed by session ID with a TTL. Long-term memory persists across sessions — it stores user preferences, historical summaries, and evolving objectives. Redis implements both in the same platform: session memory uses Redis Hashes or JSON with key expiry, while long-term memory uses vector-indexed storage that supports semantic search to retrieve relevant past interactions. Redis Agent Memory (part of the Context Engine) provides a unified REST API and Python SDK over both tiers.

### "What is semantic caching and what's the business case for it?"

> Semantic caching stores LLM responses indexed by the vector embedding of the prompt rather than the exact string. When a new query arrives, its embedding is compared against cached entries; if similarity exceeds a threshold, the cached response is returned without calling the LLM. The business case is significant: in workloads with repetitive queries — customer support, internal help desks, FAQ bots — a large fraction of queries are semantically equivalent ("How do I reset my password?" vs "I forgot my password, what do I do?"). Redis LangCache can reduce LLM API costs by up to 90% for these workloads while also improving response latency since cache hits are sub-millisecond vs. LLM calls that take 1–3 seconds.

### "How does the Context Retriever solve the hallucination problem in agentic systems?"

> Hallucination in agents often occurs not because the LLM is wrong, but because it lacks access to current, specific business data and resorts to generating plausible-sounding answers. The Context Retriever addresses this by exposing business data as typed, governed tools that agents can call reliably. Data is defined once with a schema and kept live through Change Data Capture (Data Integration / RDI). Agents never make ad-hoc SQL queries or raw API calls — they call the defined tool, which returns structured, validated data. This eliminates the gap between what the LLM knows and what the business actually knows, replacing hallucination with grounded retrieval.

### "How does Redis support multi-agent orchestration frameworks like LangGraph?"

> Redis integrates natively with LangGraph through the `RedisSaver` checkpointer, which persists the full agent graph state (messages, intermediate outputs, current node) to Redis after every step. This enables stateful, resumable agent workflows: if a multi-agent pipeline fails mid-execution, the state is preserved and can be resumed from the last checkpoint. Cross-thread memory allows agents in the same workflow to share persistent context. Redis also provides Pub/Sub and Streams for event-driven communication between agents, enabling parallel execution patterns where multiple agents process sub-tasks simultaneously and write results to a shared Redis channel.

---

## 12. Learning Resources

| Resource | Link | Type |
| --- | --- | --- |
| Redis for AI Agents (Video) | [YouTube](https://www.youtube.com/watch?v=qhsVMiBjxM0) | Video |
| Redis AI Agents Infrastructure Guide | [redis.io/guides/ai-agents-infrastructure](https://redis.io/guides/ai-agents-infrastructure/) | Guide |
| Redis for AI and Search Docs | [redis.io/docs/latest/develop/ai](https://redis.io/docs/latest/develop/ai/) | Official Docs |
| Redis Context Engine (Redis Iris) | [redis.io/docs/latest/develop/ai/context-engine](https://redis.io/docs/latest/develop/ai/context-engine) | Official Docs |
| Agent Memory Docs | [redis.io/docs/latest/develop/ai/context-engine/agent-memory](https://redis.io/docs/latest/develop/ai/context-engine/agent-memory) | Official Docs |
| LangCache Docs | [redis.io/docs/latest/develop/ai/context-engine/langcache](https://redis.io/docs/latest/develop/ai/context-engine/langcache) | Official Docs |
| AI Agent Builder | [redis.io/docs/latest/develop/ai/agent-builder](https://redis.io/docs/latest/develop/ai/agent-builder) | Official Docs |
| LangGraph + Redis Examples | [github.com/redis-developer/langgraph-redis](https://github.com/redis-developer/langgraph-redis/tree/main/examples) | GitHub |
| Agent Memory Server (OSS) | [github.com/redis/agent-memory-server](https://github.com/redis/agent-memory-server) | GitHub |
| Agentic RAG Tutorial | [github.com/redis-developer/agentic-rag](https://github.com/redis-developer/agentic-rag) | GitHub |
| Vector DB Benchmarks | [redis.io/blog/benchmarking-results-for-vector-databases](https://redis.io/blog/benchmarking-results-for-vector-databases/) | Blog |
| Redis University — Context Engineering | [university.redis.io](https://university.redis.io/course/vsgabnbkd3f5cd?tab=details) | Course |

---

*Last Updated: July 2026 | Source: Redis — Redis for AI Agents*

---

## Source: `deduplication_original_backup_20260705_012106\Agentic-AI-Complete-Course-2.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Complete Agentic AI — Agents, RAG, Embeddings, Architectures, Frameworks, VectorDB & Memory

> **Source:** [YouTube — Complete Agentic AI Course](https://www.youtube.com/watch?v=Pn95eOlw5qk)**Channel/Event:** Free YouTube Course **Topic:** Agentic AI, RAG, Embeddings, Vector Databases, LangChain, LangGraph, CrewAI, AutoGen, Memory, AI Architectures **Key Claim:** A single course covering the complete Agentic AI stack — from embeddings and VectorDBs to multi-agent orchestration frameworks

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

Agentic AI represents the shift from single-shot LLM calls to autonomous systems that reason, plan, retrieve information, use tools, and loop until a goal is achieved. This course covers the complete stack: Retrieval-Augmented Generation (RAG) for grounding LLMs in external knowledge, embeddings for semantic search, vector databases for storage, and orchestration frameworks (LangChain, LangGraph, CrewAI, AutoGen) for building multi-agent pipelines. The key insight is that production AI applications require agents — not just prompts — because real tasks are multi-step, require external data, and need persistent memory across turns.

---

## 2. Problem Statement

### Why Plain LLMs Are Not Enough

| Problem | Impact |
| --- | --- |
| Knowledge cutoff — LLM trained data is static | Hallucinations on recent or private data |
| No tool use — LLM can't query databases or APIs | Cannot act on the real world |
| Stateless — no memory across sessions | Users must re-explain context every turn |
| Single-step — one prompt, one response | Complex multi-step tasks fail |
| No self-correction — errors propagate | Low reliability in production pipelines |

> **Key Insight:** "An agent is an LLM that decides its own next steps, uses tools to take action, and loops until the task is complete — it's the difference between a chatbot and a coworker."

---

## 3. Core Concepts

### AI Agent

An autonomous system built on an LLM that perceives inputs, reasons about what to do next, takes actions via tools, observes results, and loops until the goal is achieved. The LLM acts as the "brain" while tools, memory, and planning scaffolding form the rest of the system.

### RAG (Retrieval-Augmented Generation)

A pattern that grounds LLM responses in external knowledge by retrieving relevant documents at query time and injecting them into the prompt context. Solves hallucination and knowledge-cutoff problems without retraining the model.

### Embeddings

Dense numerical vector representations of text that capture semantic meaning. Similar texts produce similar vectors. Used for semantic search: embed a query, find nearest vectors in a database, retrieve their source documents.

### Vector Database

A specialized database that stores and indexes embedding vectors, enabling fast Approximate Nearest Neighbor (ANN) search at scale. Core infrastructure for RAG and agent long-term memory.

### Agent Memory

The mechanism by which agents retain information across steps or sessions:

- **Short-term (in-context):** Conversation history within the current context window
- **Working memory:** Intermediate reasoning and scratchpad within a single agent run
- **Long-term (external):** VectorDB-backed semantic memory persisted across sessions

### Agentic Framework

Libraries that provide scaffolding for building agents: tool routing, chain orchestration, multi-agent communication, state management, and observability. Examples: LangChain, LangGraph, CrewAI, AutoGen, LlamaIndex.

---

## 4. Architecture

### Complete Agentic AI System Architecture

```mermaid
flowchart TD
    User(["👤 User Query"])

    subgraph Agent ["🤖 Agent Layer"]
        Brain["LLM Brain\n(GPT-4 / Claude / Gemini)"]
        Planner["Planner\n(ReAct / Plan-and-Execute)"]
        Executor["Tool Executor"]
    end

    subgraph Tools ["🔧 Tools"]
        RAGTool["RAG Tool\n(Document Retrieval)"]
        WebTool["Web Search Tool"]
        CodeTool["Code Interpreter"]
        APItool["External API Tool"]
    end

    subgraph Memory ["🧠 Memory"]
        ShortMem["Short-Term Memory\n(Conversation Buffer)"]
        LongMem["Long-Term Memory\n(VectorDB)"]
        EntityMem["Entity Memory\n(Key Facts)"]
    end

    subgraph RAG ["📚 RAG Pipeline"]
        Embed["Embedding Model"]
        VecDB[("Vector Database\nFAISS / Pinecone / Chroma")]
        Retriever["Retriever\n(ANN Search)"]
        Augment["Context Augmentation"]
    end

    subgraph DataIngestion ["📥 Data Ingestion"]
        Docs["Documents\n(PDF / Web / DB)"]
        Chunker["Chunker\n(Fixed / Semantic)"]
        EmbedStore["Embed + Store"]
        Docs --> Chunker --> EmbedStore --> VecDB
    end

    User --> Brain
    Brain --> Planner
    Planner --> Executor
    Executor --> RAGTool & WebTool & CodeTool & APItool
    RAGTool --> Retriever
    Retriever --> VecDB
    VecDB --> Augment
    Augment --> Brain
    Brain <--> ShortMem
    Brain <--> LongMem
    Brain <--> EntityMem
    Brain -->|"Final Answer"| User

    style Brain fill:#0078D4,color:#fff
    style VecDB fill:#5C2D91,color:#fff
    style User fill:#107C10,color:#fff
    style Planner fill:#0078D4,color:#fff
    style Executor fill:#0078D4,color:#fff
```

---

## 5. Key Components

| Component | Technology Options | Role |
| --- | --- | --- |
| **LLM Brain** | GPT-4o, Claude 3.5, Gemini 1.5, Llama 3 | Reasoning, planning, generating responses |
| **Embedding Model** | text-embedding-3-large, ada-002, BGE, E5 | Convert text to dense vectors for search |
| **Vector Database** | FAISS, Chroma, Pinecone, Weaviate, Milvus, Qdrant | Store & search embeddings at scale |
| **Retriever** | Similarity search, MMR, hybrid BM25+dense | Fetch top-k relevant documents for a query |
| **Agent Framework** | LangChain, LangGraph, CrewAI, AutoGen | Orchestrate agent loops, tools, memory |
| **Tools** | Web search, code executor, DB query, APIs | Let the agent take real-world actions |
| **Memory Store** | Redis, Postgres, VectorDB, in-context buffer | Persist state across steps and sessions |
| **Chunker** | RecursiveCharacterTextSplitter, semantic | Split documents into indexable chunks |

### Embedding Models

| Model | Provider | Dimensions | Best For |
| --- | --- | --- | --- |
| `text-embedding-3-large` | OpenAI | 3072 | Highest accuracy, production RAG |
| `text-embedding-3-small` | OpenAI | 1536 | Cost-efficient, good accuracy |
| `text-embedding-ada-002` | OpenAI | 1536 | Legacy, widely used |
| `BAAI/bge-large-en-v1.5` | HuggingFace | 1024 | Open-source, self-hosted |
| `sentence-transformers/all-MiniLM-L6-v2` | HuggingFace | 384 | Lightweight, fast, local dev |

### Vector Databases

| DB | Deployment | Strengths |
| --- | --- | --- |
| **FAISS** | Local / in-memory | Fastest for prototyping, Meta-developed |
| **ChromaDB** | Local / server | Easy setup, Python-native, persistent |
| **Pinecone** | Managed cloud | Serverless, production-grade, managed index |
| **Weaviate** | Self-hosted / cloud | Hybrid search built-in, GraphQL API |
| **Milvus** | Self-hosted / cloud | Enterprise scale, GPU acceleration |
| **Qdrant** | Self-hosted / cloud | Rust-based, fast, filtering support |

### Agent Frameworks

| Framework | Paradigm | Best For |
| --- | --- | --- |
| **LangChain** | Chain/LCEL + Agents | General-purpose, huge ecosystem |
| **LangGraph** | Graph-based stateful | Multi-agent workflows, loops, human-in-loop |
| **CrewAI** | Role-based crews | Structured teams of specialized agents |
| **AutoGen** | Conversational multi-agent | Microsoft's debate/collaboration pattern |
| **LlamaIndex** | Data-centric | Complex RAG pipelines, document indexing |

---

## 6. How It Works — Step by Step

### RAG Pipeline

```mermaid
flowchart LR
    subgraph Ingestion ["📥 Offline: Data Ingestion"]
        D["Raw Documents\n(PDF / HTML / DB)"]
        C["Chunker\n(split into passages)"]
        E["Embedding Model"]
        V[("Vector Store")]
        D --> C --> E --> V
    end

    subgraph Query ["🔍 Online: Query Time"]
        Q["User Query"]
        QE["Embed Query"]
        Search["ANN Search\n(top-k chunks)"]
        Context["Retrieved Context"]
        Prompt["Augmented Prompt\nquery + context"]
        LLM["LLM"]
        Ans["Grounded Answer"]
        Q --> QE --> Search --> Context --> Prompt --> LLM --> Ans
    end

    V --> Search

    style V fill:#5C2D91,color:#fff
    style LLM fill:#0078D4,color:#fff
    style Ans fill:#107C10,color:#fff
```

### Agent ReAct Loop

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent (LLM)
    participant T as Tool
    participant M as Memory

    U->>A: User Query
    A->>M: Load conversation history
    M-->>A: Prior context
    loop ReAct Loop
        A->>A: Thought: What should I do next?
        A->>T: Action: call_tool(name, args)
        T-->>A: Observation: tool result
        A->>A: Reason over observation
        A->>A: Final Answer reached?
    end
    A->>M: Save updated context
    A-->>U: Final Response
```

**ReAct Loop Steps:**

1. **Thought** — LLM reasons about what information or action is needed
2. **Action** — LLM selects a tool and generates arguments
3. **Observation** — Tool executes and returns result to the LLM
4. **Repeat** — LLM re-reasons with new observation until goal is met
5. **Final Answer** — LLM returns answer to user when loop terminates

### Multi-Agent Supervisor Pattern

```mermaid
flowchart TD
    U(["User Request"])
    S["Supervisor Agent\n(Router)"]
    R["Research Agent\n(Web + RAG)"]
    C["Coder Agent\n(Code Executor)"]
    W["Writer Agent\n(Content Generation)"]
    Agg["Aggregator\n(Combine Outputs)"]
    Out(["Final Output"])

    U --> S
    S -->|"Research task"| R
    S -->|"Code task"| C
    S -->|"Write task"| W
    R & C & W --> Agg --> Out

    style S fill:#D83B01,color:#fff
    style R fill:#5C2D91,color:#fff
    style C fill:#5C2D91,color:#fff
    style W fill:#5C2D91,color:#fff
    style Out fill:#107C10,color:#fff
```

---

## 7. Comparison Table

| Dimension | Traditional LLM Call | Agentic AI System |
| --- | --- | --- |
| **Knowledge** | Static training data, cutoff date | Dynamic — retrieves real-time external docs |
| **Actions** | Text output only | Executes tools: search, code, APIs, DB |
| **Steps** | Single prompt → single response | Multi-step loops with self-correction |
| **Memory** | Stateless (no cross-session context) | Short + long-term memory with persistence |
| **Error handling** | None — errors in output silently | Observation loop enables self-correction |
| **Scalability** | Single model handles everything | Specialist agents handle sub-tasks in parallel |
| **Grounding** | Prone to hallucination | RAG grounds responses in real documents |
| **Cost** | Low (single call) | Higher (multiple calls, retrieval overhead) |

### RAG vs Fine-Tuning

| Dimension | RAG | Fine-Tuning |
| --- | --- | --- |
| **Knowledge update** | Instant — update vector store | Slow — retrain model |
| **Cost** | Low inference cost | High training cost |
| **Hallucination** | Grounded in retrieved docs | Still hallucinates outside training scope |
| **Private data** | Yes — keep docs external | Yes — baked into weights |
| **Transparency** | Source citations possible | Black box |
| **Best for** | Dynamic, frequently-changing knowledge | Tone/style/format specialization |

---

## 8. Code Examples

### Python — Basic RAG Pipeline with LangChain + ChromaDB

```python
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA

# 1. Load and chunk documents
loader = PyPDFLoader("company_docs.pdf")
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks = splitter.split_documents(docs)

# 2. Embed and store in vector database
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

# 3. Build RAG chain
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
llm = ChatOpenAI(model="gpt-4o", temperature=0)

rag_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    return_source_documents=True
)

# 4. Query
result = rag_chain.invoke({"query": "What is the refund policy?"})
print(result["result"])
print("Sources:", [doc.metadata["source"] for doc in result["source_documents"]])
```

### Python — ReAct Agent with Tools (LangChain)

```python
from langchain_openai import ChatOpenAI
from langchain.agents import create_react_agent, AgentExecutor
from langchain.tools import Tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.prompts import PromptTemplate

llm = ChatOpenAI(model="gpt-4o", temperature=0)

# Define tools
search = DuckDuckGoSearchRun()
tools = [
    Tool(
        name="web_search",
        func=search.run,
        description="Search the web for current information. Input: search query string."
    ),
    Tool(
        name="calculator",
        func=lambda x: str(eval(x)),
        description="Evaluate math expressions. Input: valid Python math expression."
    )
]

# ReAct prompt (Thought / Action / Observation loop)
template = """Answer the following question using the tools available.

Tools:
{tools}

Tool names: {tool_names}

Format:
Thought: [your reasoning]
Action: [tool name]
Action Input: [tool input]
Observation: [tool result]
... (repeat as needed)
Final Answer: [your answer]

Question: {input}
{agent_scratchpad}"""

prompt = PromptTemplate.from_template(template)
agent = create_react_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True, max_iterations=5)

result = executor.invoke({"input": "What is the current price of Bitcoin in USD?"})
print(result["output"])
```

### Python — Multi-Agent with CrewAI

```python
from crewai import Agent, Task, Crew, Process

# Define specialist agents
researcher = Agent(
    role="Research Analyst",
    goal="Find accurate and up-to-date information on any topic",
    backstory="Expert researcher with access to web search and document analysis",
    verbose=True,
    tools=[search_tool]
)

writer = Agent(
    role="Technical Writer",
    goal="Transform research into clear, structured documentation",
    backstory="Experienced technical writer who creates concise summaries",
    verbose=True
)

# Define tasks
research_task = Task(
    description="Research the latest trends in agentic AI for 2026",
    expected_output="A bullet-point summary of 5 key trends with sources",
    agent=researcher
)

write_task = Task(
    description="Create a professional report based on the research findings",
    expected_output="A 500-word structured report in markdown format",
    agent=writer,
    context=[research_task]
)

# Assemble crew and run
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, write_task],
    process=Process.sequential
)

result = crew.kickoff()
print(result)
```

### Python — Embeddings and Semantic Search

```python
from openai import OpenAI
import numpy as np

client = OpenAI()

def embed(text: str) -> list[float]:
    response = client.embeddings.create(
        input=text,
        model="text-embedding-3-small"
    )
    return response.data[0].embedding

def cosine_similarity(a: list[float], b: list[float]) -> float:
    a, b = np.array(a), np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

# Index documents
documents = [
    "Azure AI Search provides vector search capabilities",
    "LangChain is a framework for building LLM applications",
    "ChromaDB is an open-source vector database"
]
doc_embeddings = [embed(doc) for doc in documents]

# Query
query = "Which tool helps with vector search in cloud?"
query_embedding = embed(query)

# Rank by similarity
scores = [(cosine_similarity(query_embedding, de), doc)
          for de, doc in zip(doc_embeddings, documents)]
scores.sort(reverse=True)

for score, doc in scores:
    print(f"{score:.3f} | {doc}")
```

### Install / Setup

```bash
# Core dependencies
pip install langchain langchain-openai langchain-community
pip install chromadb          # Local vector store
pip install openai            # OpenAI embeddings + LLMs
pip install pypdf             # PDF loading

# Multi-agent frameworks
pip install crewai            # CrewAI
pip install pyautogen         # AutoGen (Microsoft)
pip install langgraph         # LangGraph (stateful multi-agent)
pip install llama-index       # LlamaIndex (data-centric RAG)

# Production vector stores
pip install pinecone-client   # Pinecone
pip install weaviate-client   # Weaviate
pip install qdrant-client     # Qdrant

# Observability
pip install langsmith          # LangChain tracing + eval
```

---

## 9. Configuration Reference

### Chunking Parameters

| Parameter | Type | Typical Value | Description |
| --- | --- | --- | --- |
| `chunk_size` | int | 500–1500 | Max characters per chunk |
| `chunk_overlap` | int | 50–200 | Overlap between consecutive chunks to preserve context |
| `separators` | list | `["\n\n", "\n", " "]` | Priority order for split points |

### Retriever Parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `k` | int | 4 | Number of top documents to retrieve |
| `score_threshold` | float | 0.7 | Minimum similarity score to include a result |
| `search_type` | str | `"similarity"` | `"similarity"`, `"mmr"`, `"similarity_score_threshold"` |
| `lambda_mult` | float | 0.5 | MMR diversity vs relevance tradeoff (0=max diversity) |

### Agent Parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `max_iterations` | int | 10 | Max ReAct loop iterations before stopping |
| `max_execution_time` | float | None | Timeout in seconds for agent execution |
| `early_stopping_method` | str | `"force"` | `"force"` or `"generate"` — how to stop at limit |
| `handle_parsing_errors` | bool | False | Retry on malformed tool call outputs |

---

## 10. Best Practices

### RAG Design

- ✅ Use semantic chunking (split at paragraph/sentence boundaries, not fixed char counts)
- ✅ Store metadata (source, page, date) alongside embeddings — enables filtered retrieval
- ✅ Use hybrid search (dense + BM25 keyword) for better recall on exact-match queries
- ✅ Evaluate retrieval quality separately from generation quality (context precision/recall)
- ❌ Don't use chunks larger than 1500 chars — context pollution degrades LLM answer quality
- ❌ Don't skip re-ranking — raw ANN top-k often includes irrelevant results

### Agent Design

- ✅ Give each tool a precise `description` — the LLM reads descriptions to decide which tool to call
- ✅ Set `max_iterations` — unbounded agents will loop forever on ambiguous tasks
- ✅ Use `verbose=True` during development to see the full Thought/Action/Observation trace
- ✅ Add a human-in-the-loop checkpoint before irreversible actions (send email, delete record)
- ❌ Don't give agents too many tools (&gt;10) — LLM struggles to choose correctly
- ❌ Don't let agents call external APIs without input validation — prompt injection is a real risk

### Embeddings & VectorDB

- ✅ Use the same embedding model at index time and query time — mismatch breaks search
- ✅ Normalize vectors before storing if using cosine similarity
- ✅ Use metadata filtering to pre-filter before ANN search — reduces noise, speeds retrieval
- ❌ Don't store raw LLM outputs in vector stores — embed the source documents, not summaries

### Multi-Agent Systems

- ✅ Assign clear, narrow roles to each agent — avoid agents that do "everything"
- ✅ Use a supervisor agent for routing — prevents circular delegation
- ✅ Share context between agents via structured output (JSON), not free-form text
- ❌ Don't trust agent-to-agent messages without validation — agents can hallucinate tool results

---

## 11. Interview Talking Points

### "What is an AI agent and how is it different from a regular LLM call?"

> An AI agent is a system that wraps an LLM with tools, memory, and a reasoning loop — it can decide what action to take next, execute that action via a tool, observe the result, and iterate until the task is done. A regular LLM call is stateless and single-step: one prompt in, one response out. Agents enable multi-step problem solving, real-world action, and self-correction — the difference is like asking someone a question versus assigning them a task.

---

### "Explain the RAG architecture and when you would use it vs fine-tuning."

> RAG works in two phases: offline ingestion (chunk documents, embed them, store in a vector database) and online retrieval (embed the query, fetch the top-k similar chunks via ANN search, inject those chunks into the LLM prompt as context). I'd choose RAG when the knowledge changes frequently, when I need source citations, or when I need to keep data private without baking it into model weights. Fine-tuning is better for changing the model's behavior, tone, or output format — not for injecting new factual knowledge, since fine-tuned models still hallucinate outside their training distribution.

---

### "What are the main agentic AI frameworks and how do they differ?"

> LangChain provides the broadest ecosystem — chains, LCEL, tool integrations, and a pluggable agent abstraction. LangGraph is built on top of LangChain but uses a directed graph model for stateful, cyclical workflows, making it the best choice for complex multi-agent pipelines with conditional branching and human-in-the-loop steps. CrewAI uses a role-based metaphor — you define agents as crew members with explicit roles and tasks, which makes it intuitive for sequential or hierarchical agent teams. AutoGen (Microsoft) is conversation-driven — agents communicate by passing messages, enabling emergent collaboration and debate patterns. LlamaIndex focuses on the data layer, making it ideal when the primary challenge is complex document ingestion and retrieval rather than agent orchestration.

---

### "How does a vector database work and why can't you just use a traditional database for RAG?"

> A vector database stores numerical embedding vectors and enables fast Approximate Nearest Neighbor (ANN) search using algorithms like HNSW or IVF. Traditional databases search by exact match or range on structured fields — they can't compute cosine similarity across millions of high-dimensional vectors efficiently. A SQL `WHERE` clause comparing a 1536-dimensional float array is O(n) and impractically slow. VectorDBs index the embedding space so that semantically similar queries return relevant results in milliseconds, even at millions-of-document scale. You'd use a traditional DB alongside a vector DB — relational for structured metadata and filtering, vector DB for semantic retrieval.

---

### "What is the ReAct pattern and why is it important for agents?"

> ReAct (Reason + Act) is an agent prompting pattern where the LLM alternates between a Thought step (explicit reasoning about what to do) and an Action step (calling a tool), followed by an Observation (the tool's output). This loop continues until the LLM produces a Final Answer. It's important because it makes the agent's reasoning transparent and debuggable — you can read the trace and see exactly why the agent chose each tool. It also enables self-correction: if a tool returns an unexpected result, the next Thought step can reason about it and try a different approach, rather than failing silently as a single-shot prompt would.

---

### "What types of memory do AI agents use?"

> Agent memory falls into three tiers. Short-term memory is the conversation buffer — the raw message history kept in the context window; it's fast but limited by token length. Working memory is the scratchpad within a single agent run — the Thought/Observation trace that lets the agent reason across multiple tool calls. Long-term memory is external storage, typically a vector database, that persists facts and user preferences across sessions; the agent embeds information before storing and retrieves by semantic similarity when needed. Production agents often layer all three: a rolling window for short-term, structured scratchpad for working memory, and VectorDB-backed semantic memory for long-term recall.

---

## 12. Learning Resources

| Resource | Link | Type |
| --- | --- | --- |
| Complete Agentic AI Course | [YouTube](https://www.youtube.com/watch?v=Pn95eOlw5qk) | Video Course |
| LangChain Documentation | [docs.langchain.com](https://docs.langchain.com) | Official Docs |
| LangGraph Docs | [langchain-ai.github.io/langgraph](https://langchain-ai.github.io/langgraph/) | Official Docs |
| CrewAI Documentation | [docs.crewai.com](https://docs.crewai.com) | Official Docs |
| AutoGen (Microsoft) | [microsoft.github.io/autogen](https://microsoft.github.io/autogen/stable/) | Official Docs |
| LlamaIndex Docs | [docs.llamaindex.ai](https://docs.llamaindex.ai) | Official Docs |
| OpenAI Embeddings Guide | [platform.openai.com/docs/guides/embeddings](https://platform.openai.com/docs/guides/embeddings) | Official Docs |
| Pinecone Learning Center | [pinecone.io/learn](https://www.pinecone.io/learn/) | Learning Resource |
| RAGAS — RAG Evaluation | [docs.ragas.io](https://docs.ragas.io) | Evaluation Framework |

---

*Last Updated: June 2026 | Source: YouTube — Complete Agentic AI Course (Pn95eOlw5qk)*

---

## Source: `deduplication_original_backup_20260705_012106\Agentic-AI-Complete-Course.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Complete Agentic AI — Agents, RAG, Embeddings, Architectures, Frameworks, VectorDB & Memory

> **Source:** [YouTube — Complete Agentic AI Course](https://www.youtube.com/watch?v=Pn95eOlw5qk)**Channel/Event:** Free YouTube Course **Topic:** Agentic AI, RAG, Embeddings, Vector Databases, LangChain, LangGraph, CrewAI, AutoGen, Memory, AI Architectures **Key Claim:** A single course covering the complete Agentic AI stack — from embeddings and VectorDBs to multi-agent orchestration frameworks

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

Agentic AI represents the shift from single-shot LLM calls to autonomous systems that reason, plan, retrieve information, use tools, and loop until a goal is achieved. This course covers the complete stack: Retrieval-Augmented Generation (RAG) for grounding LLMs in external knowledge, embeddings for semantic search, vector databases for storage, and orchestration frameworks (LangChain, LangGraph, CrewAI, AutoGen) for building multi-agent pipelines. The key insight is that production AI applications require agents — not just prompts — because real tasks are multi-step, require external data, and need persistent memory across turns.

---

## 2. Problem Statement

### Why Plain LLMs Are Not Enough

| Problem | Impact |
| --- | --- |
| Knowledge cutoff — LLM trained data is static | Hallucinations on recent or private data |
| No tool use — LLM can't query databases or APIs | Cannot act on the real world |
| Stateless — no memory across sessions | Users must re-explain context every turn |
| Single-step — one prompt, one response | Complex multi-step tasks fail |
| No self-correction — errors propagate | Low reliability in production pipelines |

> **Key Insight:** "An agent is an LLM that decides its own next steps, uses tools to take action, and loops until the task is complete — it's the difference between a chatbot and a coworker."

---

## 3. Core Concepts

### AI Agent

An autonomous system built on an LLM that perceives inputs, reasons about what to do next, takes actions via tools, observes results, and loops until the goal is achieved. The LLM acts as the "brain" while tools, memory, and planning scaffolding form the rest of the system.

### RAG (Retrieval-Augmented Generation)

A pattern that grounds LLM responses in external knowledge by retrieving relevant documents at query time and injecting them into the prompt context. Solves hallucination and knowledge-cutoff problems without retraining the model.

### Embeddings

Dense numerical vector representations of text that capture semantic meaning. Similar texts produce similar vectors. Used for semantic search: embed a query, find nearest vectors in a database, retrieve their source documents.

### Vector Database

A specialized database that stores and indexes embedding vectors, enabling fast Approximate Nearest Neighbor (ANN) search at scale. Core infrastructure for RAG and agent long-term memory.

### Agent Memory

The mechanism by which agents retain information across steps or sessions:

- **Short-term (in-context):** Conversation history within the current context window
- **Working memory:** Intermediate reasoning and scratchpad within a single agent run
- **Long-term (external):** VectorDB-backed semantic memory persisted across sessions

### Agentic Framework

Libraries that provide scaffolding for building agents: tool routing, chain orchestration, multi-agent communication, state management, and observability. Examples: LangChain, LangGraph, CrewAI, AutoGen, LlamaIndex.

---

## 4. Architecture

### Complete Agentic AI System Architecture

```mermaid
flowchart TD
    User(["👤 User Query"])

    subgraph Agent ["🤖 Agent Layer"]
        Brain["LLM Brain\n(GPT-4 / Claude / Gemini)"]
        Planner["Planner\n(ReAct / Plan-and-Execute)"]
        Executor["Tool Executor"]
    end

    subgraph Tools ["🔧 Tools"]
        RAGTool["RAG Tool\n(Document Retrieval)"]
        WebTool["Web Search Tool"]
        CodeTool["Code Interpreter"]
        APItool["External API Tool"]
    end

    subgraph Memory ["🧠 Memory"]
        ShortMem["Short-Term Memory\n(Conversation Buffer)"]
        LongMem["Long-Term Memory\n(VectorDB)"]
        EntityMem["Entity Memory\n(Key Facts)"]
    end

    subgraph RAG ["📚 RAG Pipeline"]
        Embed["Embedding Model"]
        VecDB[("Vector Database\nFAISS / Pinecone / Chroma")]
        Retriever["Retriever\n(ANN Search)"]
        Augment["Context Augmentation"]
    end

    subgraph DataIngestion ["📥 Data Ingestion"]
        Docs["Documents\n(PDF / Web / DB)"]
        Chunker["Chunker\n(Fixed / Semantic)"]
        EmbedStore["Embed + Store"]
        Docs --> Chunker --> EmbedStore --> VecDB
    end

    User --> Brain
    Brain --> Planner
    Planner --> Executor
    Executor --> RAGTool & WebTool & CodeTool & APItool
    RAGTool --> Retriever
    Retriever --> VecDB
    VecDB --> Augment
    Augment --> Brain
    Brain <--> ShortMem
    Brain <--> LongMem
    Brain <--> EntityMem
    Brain -->|"Final Answer"| User

    style Brain fill:#0078D4,color:#fff
    style VecDB fill:#5C2D91,color:#fff
    style User fill:#107C10,color:#fff
    style Planner fill:#0078D4,color:#fff
    style Executor fill:#0078D4,color:#fff
```

---

## 5. Key Components

| Component | Technology Options | Role |
| --- | --- | --- |
| **LLM Brain** | GPT-4o, Claude 3.5, Gemini 1.5, Llama 3 | Reasoning, planning, generating responses |
| **Embedding Model** | text-embedding-3-large, ada-002, BGE, E5 | Convert text to dense vectors for search |
| **Vector Database** | FAISS, Chroma, Pinecone, Weaviate, Milvus, Qdrant | Store & search embeddings at scale |
| **Retriever** | Similarity search, MMR, hybrid BM25+dense | Fetch top-k relevant documents for a query |
| **Agent Framework** | LangChain, LangGraph, CrewAI, AutoGen | Orchestrate agent loops, tools, memory |
| **Tools** | Web search, code executor, DB query, APIs | Let the agent take real-world actions |
| **Memory Store** | Redis, Postgres, VectorDB, in-context buffer | Persist state across steps and sessions |
| **Chunker** | RecursiveCharacterTextSplitter, semantic | Split documents into indexable chunks |

### Embedding Models

| Model | Provider | Dimensions | Best For |
| --- | --- | --- | --- |
| `text-embedding-3-large` | OpenAI | 3072 | Highest accuracy, production RAG |
| `text-embedding-3-small` | OpenAI | 1536 | Cost-efficient, good accuracy |
| `text-embedding-ada-002` | OpenAI | 1536 | Legacy, widely used |
| `BAAI/bge-large-en-v1.5` | HuggingFace | 1024 | Open-source, self-hosted |
| `sentence-transformers/all-MiniLM-L6-v2` | HuggingFace | 384 | Lightweight, fast, local dev |

### Vector Databases

| DB | Deployment | Strengths |
| --- | --- | --- |
| **FAISS** | Local / in-memory | Fastest for prototyping, Meta-developed |
| **ChromaDB** | Local / server | Easy setup, Python-native, persistent |
| **Pinecone** | Managed cloud | Serverless, production-grade, managed index |
| **Weaviate** | Self-hosted / cloud | Hybrid search built-in, GraphQL API |
| **Milvus** | Self-hosted / cloud | Enterprise scale, GPU acceleration |
| **Qdrant** | Self-hosted / cloud | Rust-based, fast, filtering support |

### Agent Frameworks

| Framework | Paradigm | Best For |
| --- | --- | --- |
| **LangChain** | Chain/LCEL + Agents | General-purpose, huge ecosystem |
| **LangGraph** | Graph-based stateful | Multi-agent workflows, loops, human-in-loop |
| **CrewAI** | Role-based crews | Structured teams of specialized agents |
| **AutoGen** | Conversational multi-agent | Microsoft's debate/collaboration pattern |
| **LlamaIndex** | Data-centric | Complex RAG pipelines, document indexing |

---

## 6. How It Works — Step by Step

### RAG Pipeline

```mermaid
flowchart LR
    subgraph Ingestion ["📥 Offline: Data Ingestion"]
        D["Raw Documents\n(PDF / HTML / DB)"]
        C["Chunker\n(split into passages)"]
        E["Embedding Model"]
        V[("Vector Store")]
        D --> C --> E --> V
    end

    subgraph Query ["🔍 Online: Query Time"]
        Q["User Query"]
        QE["Embed Query"]
        Search["ANN Search\n(top-k chunks)"]
        Context["Retrieved Context"]
        Prompt["Augmented Prompt\nquery + context"]
        LLM["LLM"]
        Ans["Grounded Answer"]
        Q --> QE --> Search --> Context --> Prompt --> LLM --> Ans
    end

    V --> Search

    style V fill:#5C2D91,color:#fff
    style LLM fill:#0078D4,color:#fff
    style Ans fill:#107C10,color:#fff
```

### Agent ReAct Loop

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent (LLM)
    participant T as Tool
    participant M as Memory

    U->>A: User Query
    A->>M: Load conversation history
    M-->>A: Prior context
    loop ReAct Loop
        A->>A: Thought: What should I do next?
        A->>T: Action: call_tool(name, args)
        T-->>A: Observation: tool result
        A->>A: Reason over observation
        A->>A: Final Answer reached?
    end
    A->>M: Save updated context
    A-->>U: Final Response
```

**ReAct Loop Steps:**

1. **Thought** — LLM reasons about what information or action is needed
2. **Action** — LLM selects a tool and generates arguments
3. **Observation** — Tool executes and returns result to the LLM
4. **Repeat** — LLM re-reasons with new observation until goal is met
5. **Final Answer** — LLM returns answer to user when loop terminates

### Multi-Agent Supervisor Pattern

```mermaid
flowchart TD
    U(["User Request"])
    S["Supervisor Agent\n(Router)"]
    R["Research Agent\n(Web + RAG)"]
    C["Coder Agent\n(Code Executor)"]
    W["Writer Agent\n(Content Generation)"]
    Agg["Aggregator\n(Combine Outputs)"]
    Out(["Final Output"])

    U --> S
    S -->|"Research task"| R
    S -->|"Code task"| C
    S -->|"Write task"| W
    R & C & W --> Agg --> Out

    style S fill:#D83B01,color:#fff
    style R fill:#5C2D91,color:#fff
    style C fill:#5C2D91,color:#fff
    style W fill:#5C2D91,color:#fff
    style Out fill:#107C10,color:#fff
```

---

## 7. Comparison Table

| Dimension | Traditional LLM Call | Agentic AI System |
| --- | --- | --- |
| **Knowledge** | Static training data, cutoff date | Dynamic — retrieves real-time external docs |
| **Actions** | Text output only | Executes tools: search, code, APIs, DB |
| **Steps** | Single prompt → single response | Multi-step loops with self-correction |
| **Memory** | Stateless (no cross-session context) | Short + long-term memory with persistence |
| **Error handling** | None — errors in output silently | Observation loop enables self-correction |
| **Scalability** | Single model handles everything | Specialist agents handle sub-tasks in parallel |
| **Grounding** | Prone to hallucination | RAG grounds responses in real documents |
| **Cost** | Low (single call) | Higher (multiple calls, retrieval overhead) |

### RAG vs Fine-Tuning

| Dimension | RAG | Fine-Tuning |
| --- | --- | --- |
| **Knowledge update** | Instant — update vector store | Slow — retrain model |
| **Cost** | Low inference cost | High training cost |
| **Hallucination** | Grounded in retrieved docs | Still hallucinates outside training scope |
| **Private data** | Yes — keep docs external | Yes — baked into weights |
| **Transparency** | Source citations possible | Black box |
| **Best for** | Dynamic, frequently-changing knowledge | Tone/style/format specialization |

---

## 8. Code Examples

### Python — Basic RAG Pipeline with LangChain + ChromaDB

```python
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA

# 1. Load and chunk documents
loader = PyPDFLoader("company_docs.pdf")
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks = splitter.split_documents(docs)

# 2. Embed and store in vector database
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

# 3. Build RAG chain
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
llm = ChatOpenAI(model="gpt-4o", temperature=0)

rag_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    return_source_documents=True
)

# 4. Query
result = rag_chain.invoke({"query": "What is the refund policy?"})
print(result["result"])
print("Sources:", [doc.metadata["source"] for doc in result["source_documents"]])
```

### Python — ReAct Agent with Tools (LangChain)

```python
from langchain_openai import ChatOpenAI
from langchain.agents import create_react_agent, AgentExecutor
from langchain.tools import Tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.prompts import PromptTemplate

llm = ChatOpenAI(model="gpt-4o", temperature=0)

# Define tools
search = DuckDuckGoSearchRun()
tools = [
    Tool(
        name="web_search",
        func=search.run,
        description="Search the web for current information. Input: search query string."
    ),
    Tool(
        name="calculator",
        func=lambda x: str(eval(x)),
        description="Evaluate math expressions. Input: valid Python math expression."
    )
]

# ReAct prompt (Thought / Action / Observation loop)
template = """Answer the following question using the tools available.

Tools:
{tools}

Tool names: {tool_names}

Format:
Thought: [your reasoning]
Action: [tool name]
Action Input: [tool input]
Observation: [tool result]
... (repeat as needed)
Final Answer: [your answer]

Question: {input}
{agent_scratchpad}"""

prompt = PromptTemplate.from_template(template)
agent = create_react_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True, max_iterations=5)

result = executor.invoke({"input": "What is the current price of Bitcoin in USD?"})
print(result["output"])
```

### Python — Multi-Agent with CrewAI

```python
from crewai import Agent, Task, Crew, Process

# Define specialist agents
researcher = Agent(
    role="Research Analyst",
    goal="Find accurate and up-to-date information on any topic",
    backstory="Expert researcher with access to web search and document analysis",
    verbose=True,
    tools=[search_tool]
)

writer = Agent(
    role="Technical Writer",
    goal="Transform research into clear, structured documentation",
    backstory="Experienced technical writer who creates concise summaries",
    verbose=True
)

# Define tasks
research_task = Task(
    description="Research the latest trends in agentic AI for 2026",
    expected_output="A bullet-point summary of 5 key trends with sources",
    agent=researcher
)

write_task = Task(
    description="Create a professional report based on the research findings",
    expected_output="A 500-word structured report in markdown format",
    agent=writer,
    context=[research_task]
)

# Assemble crew and run
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, write_task],
    process=Process.sequential
)

result = crew.kickoff()
print(result)
```

### Python — Embeddings and Semantic Search

```python
from openai import OpenAI
import numpy as np

client = OpenAI()

def embed(text: str) -> list[float]:
    response = client.embeddings.create(
        input=text,
        model="text-embedding-3-small"
    )
    return response.data[0].embedding

def cosine_similarity(a: list[float], b: list[float]) -> float:
    a, b = np.array(a), np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

# Index documents
documents = [
    "Azure AI Search provides vector search capabilities",
    "LangChain is a framework for building LLM applications",
    "ChromaDB is an open-source vector database"
]
doc_embeddings = [embed(doc) for doc in documents]

# Query
query = "Which tool helps with vector search in cloud?"
query_embedding = embed(query)

# Rank by similarity
scores = [(cosine_similarity(query_embedding, de), doc)
          for de, doc in zip(doc_embeddings, documents)]
scores.sort(reverse=True)

for score, doc in scores:
    print(f"{score:.3f} | {doc}")
```

### Install / Setup

```bash
# Core dependencies
pip install langchain langchain-openai langchain-community
pip install chromadb          # Local vector store
pip install openai            # OpenAI embeddings + LLMs
pip install pypdf             # PDF loading

# Multi-agent frameworks
pip install crewai            # CrewAI
pip install pyautogen         # AutoGen (Microsoft)
pip install langgraph         # LangGraph (stateful multi-agent)
pip install llama-index       # LlamaIndex (data-centric RAG)

# Production vector stores
pip install pinecone-client   # Pinecone
pip install weaviate-client   # Weaviate
pip install qdrant-client     # Qdrant

# Observability
pip install langsmith          # LangChain tracing + eval
```

---

## 9. Configuration Reference

### Chunking Parameters

| Parameter | Type | Typical Value | Description |
| --- | --- | --- | --- |
| `chunk_size` | int | 500–1500 | Max characters per chunk |
| `chunk_overlap` | int | 50–200 | Overlap between consecutive chunks to preserve context |
| `separators` | list | `["\n\n", "\n", " "]` | Priority order for split points |

### Retriever Parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `k` | int | 4 | Number of top documents to retrieve |
| `score_threshold` | float | 0.7 | Minimum similarity score to include a result |
| `search_type` | str | `"similarity"` | `"similarity"`, `"mmr"`, `"similarity_score_threshold"` |
| `lambda_mult` | float | 0.5 | MMR diversity vs relevance tradeoff (0=max diversity) |

### Agent Parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `max_iterations` | int | 10 | Max ReAct loop iterations before stopping |
| `max_execution_time` | float | None | Timeout in seconds for agent execution |
| `early_stopping_method` | str | `"force"` | `"force"` or `"generate"` — how to stop at limit |
| `handle_parsing_errors` | bool | False | Retry on malformed tool call outputs |

---

## 10. Best Practices

### RAG Design

- ✅ Use semantic chunking (split at paragraph/sentence boundaries, not fixed char counts)
- ✅ Store metadata (source, page, date) alongside embeddings — enables filtered retrieval
- ✅ Use hybrid search (dense + BM25 keyword) for better recall on exact-match queries
- ✅ Evaluate retrieval quality separately from generation quality (context precision/recall)
- ❌ Don't use chunks larger than 1500 chars — context pollution degrades LLM answer quality
- ❌ Don't skip re-ranking — raw ANN top-k often includes irrelevant results

### Agent Design

- ✅ Give each tool a precise `description` — the LLM reads descriptions to decide which tool to call
- ✅ Set `max_iterations` — unbounded agents will loop forever on ambiguous tasks
- ✅ Use `verbose=True` during development to see the full Thought/Action/Observation trace
- ✅ Add a human-in-the-loop checkpoint before irreversible actions (send email, delete record)
- ❌ Don't give agents too many tools (&gt;10) — LLM struggles to choose correctly
- ❌ Don't let agents call external APIs without input validation — prompt injection is a real risk

### Embeddings & VectorDB

- ✅ Use the same embedding model at index time and query time — mismatch breaks search
- ✅ Normalize vectors before storing if using cosine similarity
- ✅ Use metadata filtering to pre-filter before ANN search — reduces noise, speeds retrieval
- ❌ Don't store raw LLM outputs in vector stores — embed the source documents, not summaries

### Multi-Agent Systems

- ✅ Assign clear, narrow roles to each agent — avoid agents that do "everything"
- ✅ Use a supervisor agent for routing — prevents circular delegation
- ✅ Share context between agents via structured output (JSON), not free-form text
- ❌ Don't trust agent-to-agent messages without validation — agents can hallucinate tool results

---

## 11. Interview Talking Points

### "What is an AI agent and how is it different from a regular LLM call?"

> An AI agent is a system that wraps an LLM with tools, memory, and a reasoning loop — it can decide what action to take next, execute that action via a tool, observe the result, and iterate until the task is done. A regular LLM call is stateless and single-step: one prompt in, one response out. Agents enable multi-step problem solving, real-world action, and self-correction — the difference is like asking someone a question versus assigning them a task.

---

### "Explain the RAG architecture and when you would use it vs fine-tuning."

> RAG works in two phases: offline ingestion (chunk documents, embed them, store in a vector database) and online retrieval (embed the query, fetch the top-k similar chunks via ANN search, inject those chunks into the LLM prompt as context). I'd choose RAG when the knowledge changes frequently, when I need source citations, or when I need to keep data private without baking it into model weights. Fine-tuning is better for changing the model's behavior, tone, or output format — not for injecting new factual knowledge, since fine-tuned models still hallucinate outside their training distribution.

---

### "What are the main agentic AI frameworks and how do they differ?"

> LangChain provides the broadest ecosystem — chains, LCEL, tool integrations, and a pluggable agent abstraction. LangGraph is built on top of LangChain but uses a directed graph model for stateful, cyclical workflows, making it the best choice for complex multi-agent pipelines with conditional branching and human-in-the-loop steps. CrewAI uses a role-based metaphor — you define agents as crew members with explicit roles and tasks, which makes it intuitive for sequential or hierarchical agent teams. AutoGen (Microsoft) is conversation-driven — agents communicate by passing messages, enabling emergent collaboration and debate patterns. LlamaIndex focuses on the data layer, making it ideal when the primary challenge is complex document ingestion and retrieval rather than agent orchestration.

---

### "How does a vector database work and why can't you just use a traditional database for RAG?"

> A vector database stores numerical embedding vectors and enables fast Approximate Nearest Neighbor (ANN) search using algorithms like HNSW or IVF. Traditional databases search by exact match or range on structured fields — they can't compute cosine similarity across millions of high-dimensional vectors efficiently. A SQL `WHERE` clause comparing a 1536-dimensional float array is O(n) and impractically slow. VectorDBs index the embedding space so that semantically similar queries return relevant results in milliseconds, even at millions-of-document scale. You'd use a traditional DB alongside a vector DB — relational for structured metadata and filtering, vector DB for semantic retrieval.

---

### "What is the ReAct pattern and why is it important for agents?"

> ReAct (Reason + Act) is an agent prompting pattern where the LLM alternates between a Thought step (explicit reasoning about what to do) and an Action step (calling a tool), followed by an Observation (the tool's output). This loop continues until the LLM produces a Final Answer. It's important because it makes the agent's reasoning transparent and debuggable — you can read the trace and see exactly why the agent chose each tool. It also enables self-correction: if a tool returns an unexpected result, the next Thought step can reason about it and try a different approach, rather than failing silently as a single-shot prompt would.

---

### "What types of memory do AI agents use?"

> Agent memory falls into three tiers. Short-term memory is the conversation buffer — the raw message history kept in the context window; it's fast but limited by token length. Working memory is the scratchpad within a single agent run — the Thought/Observation trace that lets the agent reason across multiple tool calls. Long-term memory is external storage, typically a vector database, that persists facts and user preferences across sessions; the agent embeds information before storing and retrieves by semantic similarity when needed. Production agents often layer all three: a rolling window for short-term, structured scratchpad for working memory, and VectorDB-backed semantic memory for long-term recall.

---

## 12. Learning Resources

| Resource | Link | Type |
| --- | --- | --- |
| Complete Agentic AI Course | [YouTube](https://www.youtube.com/watch?v=Pn95eOlw5qk) | Video Course |
| LangChain Documentation | [docs.langchain.com](https://docs.langchain.com) | Official Docs |
| LangGraph Docs | [langchain-ai.github.io/langgraph](https://langchain-ai.github.io/langgraph/) | Official Docs |
| CrewAI Documentation | [docs.crewai.com](https://docs.crewai.com) | Official Docs |
| AutoGen (Microsoft) | [microsoft.github.io/autogen](https://microsoft.github.io/autogen/stable/) | Official Docs |
| LlamaIndex Docs | [docs.llamaindex.ai](https://docs.llamaindex.ai) | Official Docs |
| OpenAI Embeddings Guide | [platform.openai.com/docs/guides/embeddings](https://platform.openai.com/docs/guides/embeddings) | Official Docs |
| Pinecone Learning Center | [pinecone.io/learn](https://www.pinecone.io/learn/) | Learning Resource |
| RAGAS — RAG Evaluation | [docs.ragas.io](https://docs.ragas.io) | Evaluation Framework |

---

*Last Updated: June 2026 | Source: YouTube — Complete Agentic AI Course (Pn95eOlw5qk)*

---

## Source: `deduplication_original_backup_20260705_012106\Azure-AI-Agent-Service-AutoGen-Semantic-Kernel-Multi-Agent.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Azure AI Agent Service with AutoGen & Semantic Kernel — Multi-Agent Solution

> **Source:** [Microsoft Tech Community — Educator Developer Blog](https://techcommunity.microsoft.com/blog/educatordeveloperblog/using-azure-ai-agent-service-with-autogen--semantic-kernel-to-build-a-multi-agen/4363121)**Published:** January 7, 2025 (Updated) **Topic:** Azure AI Agent Service, AutoGen, Semantic Kernel, Multi-Agent Orchestration **Key Claim:** Enterprises can orchestrate multiple Azure AI Agents using AutoGen or Semantic Kernel to automate complex multi-step workflows end-to-end.

---

## Table of Contents

 1. [Overview](#1-overview)
 2. [What is Azure AI Agent Service?](#2-what-is-azure-ai-agent-service)
 3. [Azure AI Agent Service vs Azure OpenAI Assistants API](#3-azure-ai-agent-service-vs-azure-openai-assistants-api)
 4. [Azure AI Foundry — The Platform](#4-azure-ai-foundry--the-platform)
 5. [Getting Started — SDK Setup](#5-getting-started--sdk-setup)
 6. [Use Case: Blog Writing Multi-Agent System](#6-use-case-blog-writing-multi-agent-system)
 7. [Single Agent Definitions](#7-single-agent-definitions)
 8. [Multi-Agent Orchestration with AutoGen](#8-multi-agent-orchestration-with-autogen)
 9. [Multi-Agent Orchestration with Semantic Kernel](#9-multi-agent-orchestration-with-semantic-kernel)
10. [AutoGen vs Semantic Kernel — Comparison](#10-autogen-vs-semantic-kernel--comparison)
11. [Agent Tools Deep Dive](#11-agent-tools-deep-dive)
12. [Architecture Diagrams](#12-architecture-diagrams)
13. [Code Examples](#13-code-examples)
14. [Best Practices](#14-best-practices)
15. [Interview Talking Points](#15-interview-talking-points)
16. [Learning Resources](#16-learning-resources)

---

## 1. Overview

At **Microsoft Ignite 2024**, Microsoft released **Azure AI Agent Service** as a Public Preview capability within **Azure AI Foundry**. This service allows enterprises to build production-grade AI agents backed by flexible LLM models (GPT-4o, Llama 3, Mistral, Cohere), enterprise data connectors (SharePoint, Fabric, Bing, AI Search), and enterprise-grade security with managed data storage.

The key challenge this solves: individual agents are useful, but real business workflows require **multiple specialized agents collaborating** — one searching the web, another generating content, another saving the output. Azure AI Agent Service provides the single-agent building block; **AutoGen** and **Semantic Kernel** provide the multi-agent orchestration layer on top.

The blog post demonstrates this with a practical **blog writing scenario**: a Content Collection agent finds research, a Writer agent composes the blog, and a Save agent persists the output — all orchestrated automatically.

---

## 2. What is Azure AI Agent Service?

### Definition

Azure AI Agent Service is a **fully managed, serverless agent runtime** hosted within Azure AI Foundry. It provides:

- **Persistent threads**: Conversation history is stored server-side (no need to send full context each call)
- **Built-in tools**: Code interpreter, File search, Grounding with Bing, Function calling, Azure AI Search, Microsoft Fabric, SharePoint
- **Flexible models**: Not locked to OpenAI — supports Llama 3, Mistral, Cohere via model catalog
- **Enterprise security**: Data stays within your Azure tenant (no OpenAI-side storage)
- **Managed infrastructure**: No need to provision compute, manage threads, or handle tool execution yourself

### Core Concepts

| Concept | Description |
| --- | --- |
| **Agent** | A configured AI entity with a model, instructions, and tools attached |
| **Thread** | A persistent conversation session that stores message history server-side |
| **Message** | A single turn in a thread (user message or assistant response) |
| **Run** | The execution of an agent against a thread (processes messages, calls tools) |
| **Tool** | A capability the agent can invoke during a Run (code interpreter, Bing, functions) |
| **File** | Uploaded content the agent can read/search during execution |
| **Vector Store** | An indexed file collection enabling semantic search within the agent |

### How a Run Works (internally)

```
1. User adds a Message to a Thread
2. Client calls CreateRun (attaches agent to thread)
3. Agent service receives instructions + thread history
4. LLM decides: respond directly OR call a tool
5. If tool call: agent executes tool, appends result to thread
6. LLM generates final response from tool output
7. Run completes → client reads response from thread
```

---

## 3. Azure AI Agent Service vs Azure OpenAI Assistants API

Both services use the same conceptual model (Agents, Threads, Runs, Tools), but they differ in critical enterprise dimensions:

| Dimension | Azure OpenAI Assistants API | Azure AI Agent Service |
| --- | --- | --- |
| **LLM Models** | OpenAI models only (GPT-4o, GPT-4 Turbo) | GPT-4o + Llama 3.1-70B, Mistral-large, Cohere R+ |
| **Data Storage** | Stored in OpenAI's infrastructure | Stored in your Azure Storage Account |
| **Enterprise Connectors** | Limited (code interpreter, file search) | Bing, SharePoint, Microsoft Fabric, Azure AI Search |
| **Security** | OpenAI data residency policies | Azure RBAC, Private Endpoints, Customer-Managed Keys |
| **Compliance** | OpenAI compliance certifications | Azure compliance (ISO, SOC2, HIPAA, FedRAMP) |
| **Pricing Model** | Token-based (OpenAI pricing) | Azure consumption pricing |
| **Orchestration** | Manual / Assistants API only | Native AutoGen + Semantic Kernel integration |
| **Deployment Region** | OpenAI's data centers | Your chosen Azure region |
| **Private Network** | Not supported | Supported via VNet integration |

> **Key Insight:** For enterprises with strict data sovereignty, compliance requirements, or need for open-source LLMs, Azure AI Agent Service is the production-ready path. Azure OpenAI Assistants API is better for rapid prototyping with GPT models only.

---

## 4. Azure AI Foundry — The Platform

Azure AI Agent Service lives inside **Azure AI Foundry** (previously Azure AI Studio). Understanding the platform is essential.

### Azure AI Foundry Architecture

```mermaid
flowchart TD
    User["👤 Developer / Enterprise"]

    subgraph Foundry ["Azure AI Foundry"]
        Hub["AI Hub\n(Shared infrastructure,\nconnections, security)"]
        Project["AI Project\n(Workspace for agents,\ndeployments, experiments)"]
        ModelCatalog["Model Catalog\n(GPT-4o, Llama 3,\nMistral, Cohere, Phi-3)"]
        AgentService["Azure AI Agent Service\n(Agent runtime,\nthreads, tools)"]
        AISearch["Azure AI Search\nIntegration"]
        Bing["Grounding with Bing"]
        Fabric["Microsoft Fabric\nConnector"]
        SharePoint["SharePoint\nConnector"]
    end

    subgraph SDK ["SDK Layer"]
        PythonSDK["azure-ai-projects\n(Python)"]
        DotNetSDK["Azure.AI.Projects\n(.NET)"]
    end

    User --> SDK
    PythonSDK --> Project
    DotNetSDK --> Project
    Project --> Hub
    Project --> ModelCatalog
    Project --> AgentService
    AgentService --> Bing
    AgentService --> AISearch
    AgentService --> Fabric
    AgentService --> SharePoint

    style Foundry fill:#EFF6FC,stroke:#0078D4
    style AgentService fill:#0078D4,color:#fff
    style Hub fill:#5C2D91,color:#fff
    style User fill:#107C10,color:#fff
```

### Supported Models in Azure AI Foundry Model Catalog

| Model | Provider | Use Case |
| --- | --- | --- |
| GPT-4o | OpenAI | General purpose, multimodal |
| GPT-4 Turbo | OpenAI | Long context, complex reasoning |
| Llama 3.1-70B-Instruct | Meta | Open source, cost-effective |
| Mistral-large-2407 | Mistral AI | Multilingual, instruction following |
| Cohere Command R+ | Cohere | RAG-optimized, enterprise search |
| Phi-3-mini | Microsoft | Edge/lightweight scenarios |

### Supported Regions (Public Preview)

Azure AI Agent Service in Public Preview is available in specific Azure regions. Always check the latest Azure documentation for current region availability, as this expands over time. Typical early regions include East US, West US, West Europe, and North Europe.

---

## 5. Getting Started — SDK Setup

### Prerequisites

1. Azure subscription with Azure AI Foundry Hub + Project created
2. Azure AI Agent Service enabled in your project
3. A model deployed (GPT-4o recommended for getting started)
4. Python 3.8+ or .NET 8+

### Recommended: Use the Azure Quickstart Template

Deploy the full infrastructure (Hub, Project, Storage, AI Services) using the official ARM template:

```
https://portal.azure.com/#create/Microsoft.Template/uri/https%3A%2F%2Fraw.githubusercontent.com%2FAzure%2Fazure-quickstart-templates%2Frefs%2Fheads%2Fmaster%2Fquickstarts%2Fmicrosoft.azure-ai-agent-service%2Fstandard-agent%2Fazuredeploy.json
```

This template provisions:

- Azure AI Hub
- Azure AI Project
- Azure Storage Account (for thread/file storage)
- Azure AI Services resource
- Managed identity + RBAC assignments

### Python SDK Installation

```bash
pip install azure-ai-projects
pip install azure-identity
```

### .NET SDK Installation

```bash
dotnet add package Azure.AI.Projects --version 1.0.0-beta.1
```

### Authentication Setup (Python)

```python
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

# Use DefaultAzureCredential for managed identity / local dev
client = AIProjectClient.from_connection_string(
    credential=DefaultAzureCredential(),
    conn_str="<your-project-connection-string>"  # From AI Foundry portal
)
```

### Connection String

Find your project connection string in Azure AI Foundry portal: `Settings → Project details → Connection string`

Format: `<region>.api.azureml.ms;<subscription-id>;<resource-group>;<project-name>`

---

## 6. Use Case: Blog Writing Multi-Agent System

The blog demonstrates a **3-agent pipeline** for automated blog post creation:

```mermaid
flowchart LR
    Topic["📝 Blog Topic\n(User Input)"]

    subgraph Agents ["Multi-Agent Pipeline"]
        CA["🔍 Content Collection Agent\nBing Search + Grounding\nGathers research data"]
        WA["📖 Writer Agent\nLLM-powered\nComposes blog content"]
        SA["🛠️ Save Agent\nCode Interpreter\nPersists final output"]
    end

    Output["📄 Final Blog Post\n(Saved File)"]

    Topic --> CA
    CA -->|"Research data"| WA
    WA -->|"Draft content"| SA
    SA --> Output

    style Topic fill:#0078D4,color:#fff
    style CA fill:#5C2D91,color:#fff
    style WA fill:#107C10,color:#fff
    style SA fill:#D83B01,color:#fff
    style Output fill:#107C10,color:#fff
```

### Why This Pattern?

Each agent has a **single responsibility** (SRP applied to AI agents):

- **Content Collection**: Specializes in web search/retrieval — doesn't write, just gathers
- **Writer**: Specializes in synthesis/composition — doesn't search or save, just writes
- **Save**: Specializes in persistence — doesn't write content, just handles I/O

This separation makes each agent easier to test, replace, and scale independently.

---

## 7. Single Agent Definitions

### 🔍 Content Collection Agent

**Purpose:** Search the web for content related to a given blog outline/topic, returning structured research data.

**Tool used:** [Grounding with Bing](https://learn.microsoft.com/en-us/azure/ai-services/agents/how-to/tools/bing-grounding) — a built-in Azure AI Agent Service tool that connects the agent to real-time Bing search results.

**How Grounding with Bing works:**

1. Agent receives a topic/outline
2. Agent service sends search query to Bing Search API (managed by Azure)
3. Bing returns ranked web results with citations
4. LLM synthesizes the search results into structured content
5. Response includes source citations for verification

**Why Grounding with Bing vs raw Bing API?**

- No API key management — connection managed by Azure AI Agent Service
- Citations automatically included in response
- Search results are grounded to the model's response (reduces hallucination)
- Respects Bing's SafeSearch and content policies

**Sample notebooks:**

- Python: `github.com/kinfey/MultiAIAgent/blob/main/03.AzureAIAgentWithAutoGen01.ipynb`
- C#: `github.com/kinfey/MultiAIAgent/blob/main/08.AzureAIAgentWithSK01.ipynb`

**Defining the Content Collection Agent (Python):**

```python
from azure.ai.projects.models import BingGroundingTool

# Create Bing connection
bing_connection = client.connections.get(connection_name="<bing-connection-name>")
bing_tool = BingGroundingTool(connection_id=bing_connection.id)

# Create the Content Collection Agent
content_agent = client.agents.create_agent(
    model="gpt-4o",
    name="content-collection-agent",
    instructions="""You are a research assistant. Given a blog topic or outline,
    search the web to find relevant, accurate, and recent information.
    Return structured research notes with key facts and source citations.""",
    tools=bing_tool.definitions,
    tool_resources=bing_tool.resources,
)
```

---

### 📖 Writer Agent

**Purpose:** Take the research data from the Content Collection Agent and compose a well-structured, engaging blog post.

**Tool used:** LLM capabilities only — no external tools needed. The Writer Agent's value is in its **instruction tuning** and **prompt engineering**.

**Key design decisions for the Writer Agent:**

- Receives structured research as input (from Content Collection Agent output)
- Has strong writing-style instructions (tone, structure, length)
- Outputs Markdown-formatted content for easy storage and rendering
- Can be given a specific persona (technical blogger, beginner-friendly explainer, etc.)

**Defining the Writer Agent (Python):**

```python
# Create the Writer Agent (no external tools — LLM only)
writer_agent = client.agents.create_agent(
    model="gpt-4o",
    name="writer-agent",
    instructions="""You are a professional technical blog writer. 
    Given research notes, write a comprehensive, engaging blog post with:
    - Clear introduction with a hook
    - Well-structured sections with headings
    - Code examples where appropriate
    - Conclusion with key takeaways
    Format your output in Markdown.""",
)
```

---

### 🛠️ Save Agent

**Purpose:** Take the final blog post content and persist it to a file using the Code Interpreter tool.

**Tool used:** [Code Interpreter](https://learn.microsoft.com/en-us/azure/ai-services/agents/how-to/tools/code-interpreter) — the agent executes Python code in a sandboxed environment to write files.

**How Code Interpreter works:**

1. Agent generates Python code to perform the file operation
2. Code runs in a secure, sandboxed container managed by Azure
3. Output files are stored as agent artifacts (accessible via the Files API)
4. Files can be downloaded by the client application

**Important:** Code Interpreter files are stored within the agent's session context. The client application must explicitly download them using the Files API to persist them outside the agent service.

**Sample notebooks:**

- Python: `github.com/kinfey/MultiAIAgent/blob/main/01.AzureAIAgentCode.ipynb`
- C#: `github.com/kinfey/MultiAIAgent/blob/main/05.AzureAIAgentCodedotNET.ipynb`

**Defining the Save Agent (Python):**

```python
from azure.ai.projects.models import CodeInterpreterTool

code_tool = CodeInterpreterTool()

# Create the Save Agent
save_agent = client.agents.create_agent(
    model="gpt-4o",
    name="save-agent",
    instructions="""You are a file management agent. 
    Given content, save it to a file with an appropriate name.
    Use Python's file I/O to write the content to a .md file.
    Return the filename and confirm the save was successful.""",
    tools=code_tool.definitions,
    tool_resources=code_tool.resources,
)
```

---

## 8. Multi-Agent Orchestration with AutoGen

### What is AutoGen?

[AutoGen](https://microsoft.github.io/autogen/dev/) is Microsoft's open-source framework for building **multi-agent conversational systems**. It enables multiple agents to collaborate through structured conversations, with a human-in-the-loop optional at any step.

AutoGen core concepts:

- **ConversableAgent**: Base class — any agent that can send/receive messages
- **AssistantAgent**: An AI-powered agent (backed by LLM)
- **UserProxyAgent**: Represents a human or executes code on their behalf
- **GroupChat**: Manages multi-agent conversations with turn-taking strategies
- **GroupChatManager**: The LLM-based orchestrator that decides which agent speaks next

### How AutoGen Wraps Azure AI Agent Service

AutoGen integrates with Azure AI Agent Service through **AzureAIAgent** — a specialized AutoGen agent class that wraps an Azure AI Agent Service agent. This allows:

1. Each Azure AI Agent Service agent (with its tools) to become an AutoGen agent
2. AutoGen's GroupChat to orchestrate the conversation between them
3. Tool execution happening within Azure AI Agent Service (managed, secure)
4. AutoGen handling the turn-taking and message routing logic

### AutoGen Multi-Agent Architecture

```mermaid
flowchart TD
    User["👤 User Input\n(Blog Topic)"]

    subgraph AutoGen ["AutoGen Orchestration Layer"]
        Manager["GroupChatManager\n(LLM decides next speaker)"]
        
        subgraph Agents ["AutoGen Agent Wrappers"]
            AGContent["AzureAIAgent\ncontent-collection-agent\n[wraps Azure AI Agent]"]
            AGWriter["AzureAIAgent\nwriter-agent\n[wraps Azure AI Agent]"]
            AGSave["AzureAIAgent\nsave-agent\n[wraps Azure AI Agent]"]
        end
        
        Chat["GroupChat\n(shared message history)"]
    end

    subgraph AzureService ["Azure AI Agent Service"]
        ContentBackend["Content Collection Agent\n+ Bing Tool"]
        WriterBackend["Writer Agent\n+ LLM"]
        SaveBackend["Save Agent\n+ Code Interpreter"]
    end

    User --> Manager
    Manager --> Chat
    Chat --> AGContent & AGWriter & AGSave
    AGContent --> ContentBackend
    AGWriter --> WriterBackend
    AGSave --> SaveBackend

    style AutoGen fill:#EFF6FC,stroke:#0078D4
    style AzureService fill:#FFF4CE,stroke:#D83B01
    style Manager fill:#0078D4,color:#fff
    style ContentBackend fill:#5C2D91,color:#fff
    style WriterBackend fill:#107C10,color:#fff
    style SaveBackend fill:#D83B01,color:#fff
```

### AutoGen Orchestration Code Pattern (Python)

```python
import asyncio
from autogen_ext.agents.azure import AzureAIAgent
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination

async def run_blog_pipeline(topic: str):
    # Wrap Azure AI Agent Service agents as AutoGen agents
    content_autogen_agent = AzureAIAgent(
        name="ContentCollectionAgent",
        description="Searches the web for research on a given blog topic",
        project_client=client,
        agent_id=content_agent.id,
    )
    
    writer_autogen_agent = AzureAIAgent(
        name="WriterAgent",
        description="Writes a blog post from research notes",
        project_client=client,
        agent_id=writer_agent.id,
    )
    
    save_autogen_agent = AzureAIAgent(
        name="SaveAgent",
        description="Saves the final blog post content to a file",
        project_client=client,
        agent_id=save_agent.id,
    )
    
    # Define termination condition
    termination = TextMentionTermination("BLOG_SAVED")
    
    # Create a round-robin group chat (sequential execution)
    team = RoundRobinGroupChat(
        participants=[content_autogen_agent, writer_autogen_agent, save_autogen_agent],
        termination_condition=termination
    )
    
    # Run the pipeline
    result = await team.run(task=f"Create a blog post about: {topic}")
    return result

# Execute
asyncio.run(run_blog_pipeline("Azure AI Agent Service Multi-Agent Architecture"))
```

### AutoGen Turn-Taking Strategies

| Strategy | Class | When to Use |
| --- | --- | --- |
| **Round Robin** | `RoundRobinGroupChat` | Sequential pipelines (A → B → C) |
| **Selector** | `SelectorGroupChat` | LLM decides next speaker dynamically |
| **Swarm** | `Swarm` | Each agent hands off to the next explicitly |
| **Magentic-One** | `MagenticOneGroupChat` | Complex planning + execution scenarios |

### Sample Notebook

Full working example: `github.com/kinfey/MultiAIAgent/blob/main/04.AzureAIAgentWithAutoGen02.ipynb`

---

## 9. Multi-Agent Orchestration with Semantic Kernel

### What is Semantic Kernel?

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) is Microsoft's open-source SDK for integrating LLMs into applications. It provides:

- **Kernel**: The central orchestrator that manages plugins, services, and memory
- **Plugin**: A collection of functions the AI can invoke (like tools, but organized)
- **KernelFunction**: A single callable function (Python function or prompt template)
- **Planner**: Automatic plan generation and execution from a high-level goal
- **AgentGroupChat**: Multi-agent conversation management

### How Semantic Kernel Wraps Azure AI Agent Service

Semantic Kernel uses **AzureAIAgent** (SK version) to wrap Azure AI Agent Service agents as SK agents. Orchestration is done via:

- **KernelFunction / Plugin**: Azure AI Agent invocation exposed as an SK function
- **AgentGroupChat**: SK's built-in group chat that manages agent turns
- **SelectionStrategy**: Determines which agent speaks next (sequential, LLM-based, custom)

### Semantic Kernel Multi-Agent Architecture

```mermaid
flowchart TD
    User["👤 User Input\n(Blog Topic)"]

    subgraph SK ["Semantic Kernel Orchestration Layer"]
        Kernel["SK Kernel\n(Central orchestrator)"]
        
        subgraph GroupChat ["AgentGroupChat"]
            SKContent["AzureAIAgent\ncontent-collection-agent"]
            SKWriter["AzureAIAgent\nwriter-agent"]
            SKSave["AzureAIAgent\nsave-agent"]
        end
        
        Strategy["SequentialSelectionStrategy\nor KernelFunctionSelectionStrategy"]
        Termination["KernelFunctionTerminationStrategy\nor RegexTerminationStrategy"]
    end

    subgraph AzureService ["Azure AI Agent Service"]
        ContentBackend["Content Collection Agent\n+ Bing Tool"]
        WriterBackend["Writer Agent\n+ LLM"]
        SaveBackend["Save Agent\n+ Code Interpreter"]
    end

    User --> Kernel
    Kernel --> GroupChat
    GroupChat --> Strategy
    Strategy --> SKContent & SKWriter & SKSave
    GroupChat --> Termination
    SKContent --> ContentBackend
    SKWriter --> WriterBackend
    SKSave --> SaveBackend

    style SK fill:#EFF6FC,stroke:#5C2D91
    style AzureService fill:#FFF4CE,stroke:#D83B01
    style Kernel fill:#5C2D91,color:#fff
    style Strategy fill:#0078D4,color:#fff
    style Termination fill:#D83B01,color:#fff
```

### Semantic Kernel Orchestration Code Pattern (Python)

```python
from semantic_kernel import Kernel
from semantic_kernel.agents import AzureAIAgent, AgentGroupChat
from semantic_kernel.agents.strategies import SequentialSelectionStrategy, RegexTerminationStrategy

async def run_blog_pipeline_sk(topic: str):
    kernel = Kernel()
    
    # Create SK wrappers around Azure AI Agent Service agents
    sk_content_agent = AzureAIAgent(
        client=client,
        definition=content_agent,  # Azure AI Agent Service agent definition
    )
    
    sk_writer_agent = AzureAIAgent(
        client=client,
        definition=writer_agent,
    )
    
    sk_save_agent = AzureAIAgent(
        client=client,
        definition=save_agent,
    )
    
    # Create group chat with sequential selection
    group_chat = AgentGroupChat(
        agents=[sk_content_agent, sk_writer_agent, sk_save_agent],
        selection_strategy=SequentialSelectionStrategy(),  # Content → Writer → Save
        termination_strategy=RegexTerminationStrategy(
            pattern="BLOG_SAVED",
            agents=[sk_save_agent],
            maximum_iterations=10
        )
    )
    
    # Add the user message and run
    await group_chat.add_chat_message(
        message=f"Create a blog post about: {topic}"
    )
    
    async for response in group_chat.invoke():
        print(f"[{response.name}]: {response.content}")

# .NET version pattern
# var kernel = Kernel.CreateBuilder().Build();
# var contentAgent = await AzureAIAgent.CreateAsync(client, contentAgentDef, kernel);
# var groupChat = new AgentGroupChat(contentAgent, writerAgent, saveAgent);
```

### Sample Notebook

Full working example: `github.com/kinfey/MultiAIAgent/blob/main/09.AzureAIAgentWithSK02.ipynb`

---

## 10. AutoGen vs Semantic Kernel — Comparison

| Dimension | AutoGen | Semantic Kernel |
| --- | --- | --- |
| **Primary Focus** | Multi-agent conversations & coordination | LLM orchestration + plugin ecosystem |
| **Learning Curve** | Moderate — agent-centric mental model | Steeper — kernel, plugins, planners, memory |
| **Multi-Agent API** | `GroupChat`, `RoundRobin`, `Swarm`, `Magentic-One` | `AgentGroupChat` + selection/termination strategies |
| **Planning** | Human-defined turn-taking or LLM-selected | Built-in `FunctionChoiceBehavior`, Stepwise Planner |
| **Plugin/Tool System** | Function calling via agent tools | `KernelPlugin` + `KernelFunction` decorators |
| **Memory** | External (bring your own) | Built-in memory connectors (volatile, Redis, etc.) |
| **Language Support** | Python (primary), .NET (preview) | Python + .NET (equal support) |
| **Best For** | Research, complex agentic workflows | Enterprise app integration, RAG pipelines |
| **Azure AI Agent Integration** | `AzureAIAgent` in `autogen_ext.agents.azure` | `AzureAIAgent` in `semantic_kernel.agents` |
| **Human-in-the-Loop** | Native `UserProxyAgent` support | Via custom termination strategy |
| **Code Execution** | Built-in Docker/local executor | Delegates to Azure AI Agent Code Interpreter |

### When to Choose AutoGen

- You need **dynamic agent-to-agent conversations** (not just sequential pipelines)
- You're building **research agents** that need to explore and backtrack
- You want **human-in-the-loop** at natural checkpoints
- Your team prefers a **conversation-first** mental model

### When to Choose Semantic Kernel

- You're integrating agents into an **existing .NET enterprise application**
- You need rich **plugin ecosystem** (auth, email, calendar, databases)
- You want **automatic planning** from natural language goals
- You're building **RAG pipelines** alongside agents

---

## 11. Agent Tools Deep Dive

### Grounding with Bing

```mermaid
sequenceDiagram
    participant Client
    participant AgentService as "Azure AI Agent Service"
    participant LLM as "LLM (GPT-4o)"
    participant Bing as "Bing Search API"

    Client->>AgentService: CreateRun (topic: "AI in healthcare")
    AgentService->>LLM: Process instructions + message
    LLM->>AgentService: ToolCall: bing_search(query="AI healthcare trends 2024")
    AgentService->>Bing: Execute search
    Bing->>AgentService: Results with URLs and snippets
    AgentService->>LLM: Tool result (search data + citations)
    LLM->>AgentService: Final response with grounded content
    AgentService->>Client: Message with citations
```

**Setup:**

1. Create a Bing Search resource in Azure
2. Add the Bing connection in Azure AI Foundry (Settings → Connections)
3. Reference the connection name when creating the agent

### Code Interpreter

```mermaid
sequenceDiagram
    participant Client
    participant AgentService as "Azure AI Agent Service"
    participant LLM as "LLM (GPT-4o)"
    participant Sandbox as "Sandboxed Python"

    Client->>AgentService: CreateRun (content: "Save this blog post...")
    AgentService->>LLM: Process instructions
    LLM->>AgentService: ToolCall: code_interpreter(code="with open('blog.md','w')...")
    AgentService->>Sandbox: Execute Python code
    Sandbox->>AgentService: Output + file artifact created
    AgentService->>LLM: Code execution result
    LLM->>AgentService: "File saved as blog.md"
    AgentService->>Client: Message + file_id reference
    Client->>AgentService: DownloadFile(file_id)
    AgentService->>Client: File bytes (blog.md)
```

### Function Calling (Custom Tools)

Function calling allows agents to call your own business logic:

```python
from azure.ai.projects.models import FunctionTool

# Define your custom function
def get_company_data(company_name: str) -> str:
    """Fetch internal company data from CRM"""
    # Your business logic here
    return f"Revenue: $10M, Employees: 500, Founded: 2015"

# Register it as a tool
function_tool = FunctionTool(functions={get_company_data})

agent = client.agents.create_agent(
    model="gpt-4o",
    name="data-agent",
    instructions="Fetch and analyze company data when asked.",
    tools=function_tool.definitions,
)
```

### Azure AI Search Integration

```python
from azure.ai.projects.models import AzureAISearchTool

# Connect to your AI Search index
search_tool = AzureAISearchTool(
    index_connection_id="<ai-search-connection-id>",
    index_name="your-knowledge-base-index"
)

agent = client.agents.create_agent(
    model="gpt-4o",
    name="knowledge-agent",
    instructions="Answer questions using the knowledge base.",
    tools=search_tool.definitions,
    tool_resources=search_tool.resources,
)
```

---

## 12. Architecture Diagrams

### Complete Multi-Agent System Architecture

```mermaid
flowchart TD
    User["👤 Enterprise User"]
    
    subgraph Orchestration ["Orchestration Layer (AutoGen OR Semantic Kernel)"]
        Orch["Orchestrator\n(GroupChat / AgentGroupChat)"]
        Wrapper1["Agent Wrapper 1\n(Content Collection)"]
        Wrapper2["Agent Wrapper 2\n(Writer)"]
        Wrapper3["Agent Wrapper 3\n(Save)"]
    end

    subgraph AAAS ["Azure AI Agent Service"]
        direction LR
        Agent1["Content Agent\nModel: GPT-4o"]
        Agent2["Writer Agent\nModel: GPT-4o / Llama 3"]
        Agent3["Save Agent\nModel: GPT-4o"]
        Thread1["Thread 1"]
        Thread2["Thread 2"]
        Thread3["Thread 3"]
    end

    subgraph Tools ["Built-in Tools"]
        Bing["Grounding\nwith Bing"]
        CodeInt["Code\nInterpreter"]
    end

    subgraph Storage ["Azure Storage"]
        Files["Agent Files\n(code interpreter output)"]
        Threads["Thread History\n(persistent messages)"]
    end

    User --> Orch
    Orch --> Wrapper1 & Wrapper2 & Wrapper3
    Wrapper1 --> Agent1
    Wrapper2 --> Agent2
    Wrapper3 --> Agent3
    Agent1 --> Thread1
    Agent2 --> Thread2
    Agent3 --> Thread3
    Agent1 --> Bing
    Agent3 --> CodeInt
    CodeInt --> Files
    Thread1 & Thread2 & Thread3 --> Threads

    style Orchestration fill:#EFF6FC,stroke:#0078D4
    style AAAS fill:#FFF4CE,stroke:#D83B01
    style Tools fill:#DFF6DD,stroke:#107C10
    style Storage fill:#F3F2F1,stroke:#605E5C
    style Orch fill:#0078D4,color:#fff
    style User fill:#107C10,color:#fff
```

---

## 13. Code Examples

### Complete Agent Lifecycle (Python)

```python
import time
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from azure.ai.projects.models import (
    BingGroundingTool,
    CodeInterpreterTool,
    RunStatus
)

# Initialize client
client = AIProjectClient.from_connection_string(
    credential=DefaultAzureCredential(),
    conn_str="<connection-string>"
)

# ──────────────────────────────────────
# Step 1: Create agents
# ──────────────────────────────────────

# Content Collection Agent
bing_connection = client.connections.get(connection_name="bing-search")
bing_tool = BingGroundingTool(connection_id=bing_connection.id)

content_agent = client.agents.create_agent(
    model="gpt-4o",
    name="content-collection-agent",
    instructions="Search the web and return research for the given blog topic.",
    tools=bing_tool.definitions,
    tool_resources=bing_tool.resources,
)

# Writer Agent
writer_agent = client.agents.create_agent(
    model="gpt-4o",
    name="writer-agent",
    instructions="Write a structured Markdown blog post from the given research.",
)

# Save Agent
code_tool = CodeInterpreterTool()
save_agent = client.agents.create_agent(
    model="gpt-4o",
    name="save-agent",
    instructions="Save the provided blog content to a .md file using Python.",
    tools=code_tool.definitions,
    tool_resources=code_tool.resources,
)

# ──────────────────────────────────────
# Step 2: Run each agent sequentially
# ──────────────────────────────────────

def run_agent(agent, user_message: str) -> str:
    """Create a thread, add a message, run the agent, return the response."""
    thread = client.agents.create_thread()
    
    client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content=user_message
    )
    
    run = client.agents.create_run(
        thread_id=thread.id,
        agent_id=agent.id
    )
    
    # Poll until complete
    while run.status in [RunStatus.QUEUED, RunStatus.IN_PROGRESS, RunStatus.REQUIRES_ACTION]:
        time.sleep(2)
        run = client.agents.get_run(thread_id=thread.id, run_id=run.id)
    
    if run.status == RunStatus.FAILED:
        raise Exception(f"Run failed: {run.last_error}")
    
    # Get the last assistant message
    messages = client.agents.list_messages(thread_id=thread.id)
    for msg in messages.data:
        if msg.role == "assistant":
            return msg.content[0].text.value
    
    return ""

# Execute pipeline
topic = "Building Multi-Agent Systems with Azure AI"

print("Step 1: Collecting research...")
research = run_agent(content_agent, f"Research this blog topic: {topic}")

print("Step 2: Writing blog post...")
blog_content = run_agent(writer_agent, f"Write a blog post using this research:\n{research}")

print("Step 3: Saving blog post...")
save_result = run_agent(save_agent, f"Save this blog post:\n{blog_content}")

print(f"Done! {save_result}")

# ──────────────────────────────────────
# Step 3: Cleanup (optional)
# ──────────────────────────────────────
client.agents.delete_agent(content_agent.id)
client.agents.delete_agent(writer_agent.id)
client.agents.delete_agent(save_agent.id)
```

### .NET Version (C#)

```csharp
using Azure.AI.Projects;
using Azure.Identity;

// Initialize client
var connectionString = "<connection-string>";
var client = new AIProjectClient(connectionString, new DefaultAzureCredential());
var agentsClient = client.GetAgentsClient();

// Create agent
var agentResponse = await agentsClient.CreateAgentAsync(
    model: "gpt-4o",
    name: "writer-agent",
    instructions: "Write comprehensive blog posts in Markdown format."
);
var agent = agentResponse.Value;

// Create thread and run
var threadResponse = await agentsClient.CreateThreadAsync();
var thread = threadResponse.Value;

await agentsClient.CreateMessageAsync(
    thread.Id,
    MessageRole.User,
    "Write a blog post about Azure AI Agent Service."
);

var runResponse = await agentsClient.CreateRunAsync(thread.Id, agent.Id);
var run = runResponse.Value;

// Poll for completion
do {
    await Task.Delay(TimeSpan.FromSeconds(2));
    runResponse = await agentsClient.GetRunAsync(thread.Id, run.Id);
    run = runResponse.Value;
} while (run.Status == RunStatus.Queued || run.Status == RunStatus.InProgress);

// Get response
var messages = agentsClient.GetMessages(thread.Id);
await foreach (var message in messages) {
    if (message.Role == MessageRole.Agent) {
        Console.WriteLine(message.ContentItems[0].As<MessageTextContent>().Text);
        break;
    }
}
```

---

## 14. Best Practices

### Agent Design

- ✅ **Single Responsibility**: Each agent should do one thing well — don't overload agents with multiple concerns
- ✅ **Clear instructions**: Write precise system prompts with expected input/output formats
- ✅ **Explicit output format**: Tell the agent exactly how to format its response (Markdown, JSON, plain text)
- ❌ **Avoid mega-agents**: One agent trying to search, write, AND save creates unpredictable behavior
- ❌ **Don't skip tool setup**: Verify connections (Bing, AI Search) are correctly configured before deploying

### Thread Management

- ✅ **Reuse threads** for ongoing conversations with the same user/session
- ✅ **New thread per pipeline run** for isolated, reproducible workflows
- ✅ **Clean up threads** after use to avoid storage accumulation
- ❌ **Don't share threads** across different agent pipelines — messages from one run can confuse subsequent runs

### Orchestration

- ✅ **Sequential for pipelines**: Use `RoundRobinGroupChat` (AutoGen) or `SequentialSelectionStrategy` (SK) for deterministic A→B→C flows
- ✅ **LLM-based selection for dynamic tasks**: Let the orchestrator's LLM decide which agent runs next when task flow is unpredictable
- ✅ **Define clear termination conditions**: Always set a termination condition to prevent infinite loops
- ❌ **Don't rely on message length** as a termination signal — use explicit keywords or structured output flags

### Model Selection

- ✅ Use **GPT-4o** for complex reasoning, writing, and multi-step planning
- ✅ Use **Llama 3.1-70B** for cost-sensitive scenarios with good instruction following
- ✅ Use **Cohere Command R+** for RAG-heavy workflows (optimized for retrieval)
- ❌ Don't use lightweight models (Phi-3-mini) for complex orchestration — they struggle with precise tool calling

### Security

- ✅ Use **Managed Identity** (`DefaultAzureCredential`) instead of API keys
- ✅ Store the connection string in **Azure Key Vault** or environment variables, never in code
- ✅ Apply **RBAC** — give agents only the permissions they need (principle of least privilege)
- ❌ Never hard-code credentials in notebooks or source files

---

## 15. Interview Talking Points

### "What is Azure AI Agent Service and how does it differ from the Assistants API?"

> Azure AI Agent Service is Microsoft's managed agent runtime within Azure AI Foundry. It follows the same Assistants API pattern (Agents, Threads, Runs, Tools) but adds enterprise-critical capabilities: support for open-source LLMs like Llama 3 and Mistral, enterprise connectors to SharePoint and Microsoft Fabric, data storage within your own Azure tenant (not OpenAI's), and Azure-native security with RBAC and private endpoints. The Assistants API is faster to start with but limited to OpenAI models and infrastructure.

### "How do AutoGen and Semantic Kernel complement Azure AI Agent Service?"

> Azure AI Agent Service defines and executes individual agents with tools. AutoGen and Semantic Kernel operate at a higher level — they orchestrate multiple agents into collaborative workflows. AutoGen wraps Azure AI agents as `AzureAIAgent` instances in a `GroupChat`, managing turn-taking and agent-to-agent communication. Semantic Kernel does the same via `AgentGroupChat` with pluggable selection strategies. Neither replaces the other; Azure AI Agent Service is the execution layer, AutoGen/SK is the coordination layer.

### "Walk me through the blog writing multi-agent pipeline."

> Three agents are defined in Azure AI Agent Service: a Content Collection agent with Grounding with Bing (real-time web search), a Writer agent powered purely by LLM, and a Save agent with Code Interpreter. AutoGen or Semantic Kernel wraps these as orchestrated agents. When given a topic, the Content agent searches the web and returns research, the Writer agent synthesizes a blog post from that research, and the Save agent uses Python's file I/O (via Code Interpreter) to persist the Markdown file. Each agent has a single responsibility, making the system modular and testable.

### "What is Grounding with Bing and why does it matter for agents?"

> Grounding with Bing is a built-in Azure AI Agent Service tool that connects agents to real-time Bing search results. It matters because LLMs have a knowledge cutoff and cannot access current information. With Grounding with Bing, an agent can search the web mid-conversation, retrieve current facts and citations, and include them in responses. This dramatically reduces hallucination on time-sensitive topics. The connection is managed by Azure — no separate Bing API key is needed in the agent code.

### "When would you choose AutoGen over Semantic Kernel for multi-agent orchestration?"

> Choose AutoGen when your workflow is conversation-driven, requires dynamic agent-to-agent negotiation, or benefits from human-in-the-loop at checkpoints. AutoGen's mental model (agents conversing) is natural for research and planning tasks. Choose Semantic Kernel when integrating agents into an existing enterprise .NET application, when you need the rich plugin ecosystem (databases, calendars, email), or when you want automatic planning from high-level goals. Semantic Kernel's equal Python and .NET support is also a major advantage in .NET shops.

### "How does Code Interpreter work within an agent?"

> Code Interpreter is a built-in Azure AI Agent Service tool that gives an agent access to a sandboxed Python runtime. When the agent needs to process data, generate visualizations, or save files, it writes Python code, and the agent service executes it in an isolated container. The output — including generated files — is stored as agent artifacts and retrieved by the client via the Files API. It's particularly useful for the Save Agent pattern: instead of building custom file persistence logic, the agent simply writes Python `open()` calls, and Code Interpreter handles the execution.

---

## 16. Learning Resources

| Resource | URL | Type |
| --- | --- | --- |
| Azure AI Agent Service Quickstart | https://learn.microsoft.com/en-us/azure/ai-services/agents/quickstart | Official Docs |
| Azure AI Agent Service Overview | https://learn.microsoft.com/en-us/azure/ai-services/agents/ | Official Docs |
| Microsoft AutoGen Documentation | https://microsoft.github.io/autogen/dev/ | Official Docs |
| Semantic Kernel GitHub | https://github.com/microsoft/semantic-kernel | GitHub |
| Grounding with Bing Guide | https://learn.microsoft.com/en-us/azure/ai-services/agents/how-to/tools/bing-grounding | Official Docs |
| Code Interpreter Guide | https://learn.microsoft.com/en-us/azure/ai-services/agents/how-to/tools/code-interpreter | Official Docs |
| MultiAIAgent Sample Repo | https://github.com/kinfey/MultiAIAgent | GitHub Samples |
| AutoGen + Azure AI (Python) | https://github.com/kinfey/MultiAIAgent/blob/main/04.AzureAIAgentWithAutoGen02.ipynb | Notebook |
| Semantic Kernel + Azure AI (Python) | https://github.com/kinfey/MultiAIAgent/blob/main/09.AzureAIAgentWithSK02.ipynb | Notebook |
| Azure AI Foundry Portal | https://ai.azure.com | Portal |
| Quickstart ARM Template | https://portal.azure.com/#create/Microsoft.Template/uri/... | ARM Template |

---

*Last Updated: June 2026 | Source: Microsoft Tech Community — Educator Developer Blog*

---

## Source: `deduplication_original_backup_20260705_012106\Azure-AI-Foundry-Agents-Hands-On.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Build AI Agents Using Azure AI Foundry — Hands-On Tutorial

> **Source:** [YouTube — Build AI Agents Using Azure AI Foundry | Azure AI Foundry Hands-On Tutorial | K21Academy](https://www.youtube.com/watch?v=iFKFfOQVxF8)\
****Channel:** K21Academy\
****Topic:** Azure AI Foundry Agent Service — concepts, architecture, and hands-on code\
****Related Certification:** AI-103: Design and Implement a Microsoft Azure AI Solution

---

## Table of Contents

 1. [What Is an AI Agent?](#1-what-is-an-ai-agent)
 2. [What Is Microsoft Foundry Agent Service?](#2-what-is-microsoft-foundry-agent-service)
 3. [Agent Types](#3-agent-types)
 4. [Core Components of an Agent](#4-core-components-of-an-agent)
 5. [Agent Service at a Glance](#5-agent-service-at-a-glance)
 6. [Tools Available to Agents](#6-tools-available-to-agents)
 7. [Agent Development Lifecycle](#7-agent-development-lifecycle)
 8. [Hands-On: Create an Agent via Portal](#8-hands-on-create-an-agent-via-portal)
 9. [Hands-On: Create an Agent via Python SDK](#9-hands-on-create-an-agent-via-python-sdk)
10. [Hands-On: Create an Agent via C# SDK](#10-hands-on-create-an-agent-via-c-sdk)
11. [Hands-On: Create an Agent via TypeScript SDK](#11-hands-on-create-an-agent-via-typescript-sdk)
12. [Hands-On: Create an Agent via REST API](#12-hands-on-create-an-agent-via-rest-api)
13. [Architecture Diagram](#13-architecture-diagram)
14. [Enterprise Capabilities](#14-enterprise-capabilities)
15. [Security & Identity](#15-security--identity)
16. [Publishing & Sharing Agents](#16-publishing--sharing-agents)
17. [Interview Talking Points](#17-interview-talking-points)
18. [Learning Resources](#18-learning-resources)

---

## 1. What Is an AI Agent?

An **AI agent** is an AI application that uses a model from the Foundry model catalog to **reason about user requests and take autonomous actions** to fulfill them.

Unlike a simple chatbot that only generates text, an agent can:

- **Call tools** (web search, code execution, file access)
- **Access external data** (SharePoint, Blob Storage, databases)
- **Make decisions across multiple steps** to complete a task
- **Act without a chat interface** — working autonomously in the background, triggered by system events

### The Three Core Components of Every Agent

```mermaid
flowchart LR
    M["🧠 Model\n(Reasoning & Language)"]
    I["📋 Instructions\n(Goals, constraints, behavior)"]
    T["🔧 Tools\n(Search, files, APIs, code)"]

    Agent["🤖 AI Agent"] --- M
    Agent --- I
    Agent --- T

    style Agent fill:#0078D4,color:#fff,stroke:none
    style M fill:#5C2D91,color:#fff,stroke:none
    style I fill:#D83B01,color:#fff,stroke:none
    style T fill:#107C10,color:#fff,stroke:none
```

---

## 2. What Is Microsoft Foundry Agent Service?

**Foundry Agent Service** is a managed platform for **building, deploying, and scaling AI agents**. It supports any framework, any model from the Foundry model catalog, and uses the **Responses API** as a single entry point.

### Key Value Proposition

| You Choose | What You Get |
| --- | --- |
| **Prompt agents** | No code to maintain, no compute to pay for — Foundry runs it for you |
| **Hosted agents** | Bring your own code/container; Foundry adds managed endpoint, scaling, identity, observability |
| **Responses API only** | Call from existing code — get Foundry models and tools without migrating |

> **Portal:** [ai.azure.com](https://ai.azure.com)\
****Endpoint format:** `https://<AIFoundryResourceName>.services.ai.azure.com/api/projects/<ProjectName>`

---

## 3. Agent Types

### Prompt Agents

Defined entirely through **configuration** — instructions, model selection, and tools. No application code to maintain.

- Author in **Foundry portal** (portal-first) or via **SDK/REST** (code-first)
- Foundry handles runtime, scaling, monitoring
- Best for: fast start, internal tools, production agents without custom orchestration

### Hosted Agents *(Preview)*

**Code-based agents** packaged as a container or zip of source code, run by Foundry with:

- Managed endpoint + autoscaling
- Dedicated Microsoft Entra identity per agent
- Session-level state persistence
- End-to-end observability

Supported frameworks:

- Agent Framework
- LangGraph
- OpenAI Agents SDK
- Anthropic Agent SDK
- GitHub Copilot SDK
- Custom code

Best for: agents that call into custom code; custom orchestration logic; multi-agent systems.

### Comparison

| Dimension | Prompt Agents | Hosted Agents (Preview) |
| --- | --- | --- |
| **Authoring** | Portal, SDK, or REST | Agent Framework, LangGraph, OpenAI SDK, custom code |
| **Runtime code** | None — fully managed | Yes — your agent logic |
| **Compute** | None — Foundry-managed | Container compute, Foundry-managed |
| **Managed endpoint** | Yes | Yes |
| **Autoscale** | Automatic | Automatic (per session + request volume) |
| **Agent identity (Entra)** | Yes | Automatic, dedicated per agent |
| **Best for** | Fast start, production agents | Custom orchestration, multi-agent systems |

---

## 4. Core Components of an Agent

Every agent in Foundry Agent Service consists of:

| Component | Description |
| --- | --- |
| **Model** | A model from the Foundry catalog (GPT-4o, Llama, DeepSeek, etc.) providing reasoning |
| **Instructions** | Natural language goals, constraints, behavior definition (the system prompt) |
| **Tools** | Capabilities the agent can invoke — search, code interpreter, file access, custom APIs |
| **Thread** | A conversation session between the agent and a user (maintains context) |
| **Run** | A single execution of the agent against a thread — processes messages and executes tools |
| **Messages** | The conversation history within a thread (user + assistant turns) |

---

## 5. Agent Service at a Glance

| Component | What It Does |
| --- | --- |
| **Responses API** | Single entry point for every agent type. Gives any framework access to Foundry models + platform tools |
| **Agent Runtime** | Hosts and scales prompt agents and hosted agents. Manages conversations, tool calls, and lifecycle |
| **Tools** | Built-in: web search, file search, memory, code interpreter, MCP servers, custom functions |
| **Models** | Works with GPT-4o, Llama, DeepSeek, and more from the Foundry model catalog |
| **Observability** | End-to-end tracing, metrics, Application Insights integration |
| **Identity & Security** | Microsoft Entra, RBAC, content filters, virtual network isolation |
| **Publishing** | Version agents, stable endpoints, share via Teams, Microsoft 365 Copilot, Entra Agent Registry |

---

## 6. Tools Available to Agents

```mermaid
flowchart TD
    Agent["🤖 AI Agent"]

    subgraph BuiltIn ["Built-in Platform Tools"]
        WS["🌐 Web Search"]
        FS["📁 File Search"]
        CI["💻 Code Interpreter"]
        MEM["🧠 Memory"]
        MCP["🔌 MCP Servers"]
        CF["⚙️ Custom Functions"]
    end

    subgraph Foundry ["Foundry-Exclusive Tools"]
        SP["📂 SharePoint"]
        WQ["📊 WorkIQ"]
        FQ["🏭 Fabric IQ"]
    end

    Agent --> BuiltIn
    Agent --> Foundry

    style Agent fill:#0078D4,color:#fff,stroke:none
    style BuiltIn fill:#EFF6FC,stroke:#0078D4
    style Foundry fill:#FFF4CE,stroke:#D83B01
```

### Tool Descriptions

| Tool | Purpose |
| --- | --- |
| **Web Search** | Search the internet for real-time information |
| **File Search** | Search uploaded documents and files (PDFs, DOCX, etc.) |
| **Code Interpreter** | Write and execute Python code, generate charts, do math |
| **Memory** | Persist information across sessions for personalization |
| **MCP Servers** | Connect to any MCP-compatible data service or API |
| **Custom Functions** | Call your own APIs and business logic |
| **SharePoint** | Access Microsoft 365 / SharePoint content |
| **WorkIQ / Fabric IQ** | Access Microsoft Fabric data and analytics |

### MCP (Model Context Protocol) Support

Foundry supports **remote MCP servers** directly from the **Add Tools** catalog in the portal. Supported authentication:

- Key-based access
- Microsoft Entra (managed identity or project identity)
- OAuth identity passthrough (On-Behalf-Of)

### Toolbox *(Preview)*

**Toolbox** lets you define a curated set of tools once, manage them centrally, and expose them through a single MCP-compatible endpoint. Supports versioning — create, test, and promote new versions without breaking existing agents.

---

## 7. Agent Development Lifecycle

```mermaid
flowchart LR
    C["1️⃣ Create\nPortal or SDK"] -->
    T["2️⃣ Test\nAgent Playground"] -->
    TR["3️⃣ Trace\nModel + tool calls"] -->
    E["4️⃣ Evaluate\nQuality + regressions"] -->
    O["5️⃣ Optimize\nAgent optimizer"] -->
    P["6️⃣ Publish\nManaged endpoint"] -->
    M["7️⃣ Monitor\nMetrics + dashboards"]

    style C fill:#0078D4,color:#fff,stroke:none
    style T fill:#5C2D91,color:#fff,stroke:none
    style TR fill:#D83B01,color:#fff,stroke:none
    style E fill:#107C10,color:#fff,stroke:none
    style O fill:#D83B01,color:#fff,stroke:none
    style P fill:#0078D4,color:#fff,stroke:none
    style M fill:#5C2D91,color:#fff,stroke:none
```

| Stage | What Happens |
| --- | --- |
| **Create** | Define a prompt agent in portal or SDK; or write a hosted agent calling the Responses API |
| **Test** | Chat with your agent in the agents playground or run locally |
| **Trace** | Inspect every model call, tool invocation, and decision with agent tracing |
| **Evaluate** | Run evaluations to measure quality and catch regressions |
| **Optimize** | Automatically improve hosted agent instructions using the agent optimizer |
| **Publish** | Promote to a managed resource with a stable endpoint |
| **Monitor** | Track performance and reliability with service metrics and dashboards |

---

## 8. Hands-On: Create an Agent via Portal

### Prerequisites

- Azure subscription ([create free](https://azure.microsoft.com/pricing/purchase-options/azure-account))
- **Foundry Account Owner** role at subscription scope (to create projects)
- **Foundry User** role at project scope (to create agents)

### Steps

1. Navigate to [ai.azure.com](https://ai.azure.com)

2. Click **Create an agent** on the home page

3. Enter a project name → optionally configure **Advanced options**

4. Click **Create** and wait for resources to provision:

   - A Foundry account + project are created
   - `gpt-4o` model is auto-deployed
   - A default agent is created

5. You land in the **Agent Playground** — give your agent instructions:

   ```
   You are a helpful agent that can answer questions about geography.
   ```

6. Start chatting with your agent immediately

> **Tip:** To find models, go to **Models + Endpoints** in the left navigation. The endpoint string is under **Libraries &gt; Foundry** in the project overview.

---

## 9. Hands-On: Create an Agent via Python SDK

### Install Packages

```bash
pip install azure-ai-projects
pip install azure-identity
az login
```

### Environment Variables

```bash
export PROJECT_ENDPOINT="https://<AIFoundryResourceName>.services.ai.azure.com/api/projects/<ProjectName>"
export MODEL_DEPLOYMENT_NAME="gpt-4o"
```

### Create and Run an Agent

```python
import os
from pathlib import Path
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from azure.ai.agents.models import CodeInterpreterTool

project_client = AIProjectClient(
    endpoint=os.getenv("PROJECT_ENDPOINT"),
    credential=DefaultAzureCredential(),
)

with project_client:
    code_interpreter = CodeInterpreterTool()

    # 1. Create the agent
    agent = project_client.agents.create_agent(
        model=os.getenv("MODEL_DEPLOYMENT_NAME"),
        name="my-agent",
        instructions="You politely help with math questions. Use the Code Interpreter tool when asked to visualize numbers.",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    print(f"Created agent, ID: {agent.id}")

    # 2. Create a conversation thread
    thread = project_client.agents.threads.create()
    print(f"Created thread, ID: {thread.id}")

    # 3. Add a user message
    message = project_client.agents.messages.create(
        thread_id=thread.id,
        role="user",
        content="Draw a graph for a line with a slope of 4 and y-intercept of 9.",
    )

    # 4. Run the agent (polls until complete)
    run = project_client.agents.runs.create_and_process(
        thread_id=thread.id,
        agent_id=agent.id,
        additional_instructions="Please address the user as Jane Doe. The user has a premium account.",
    )

    print(f"Run status: {run.status}")

    # 5. Retrieve messages
    messages = project_client.agents.messages.list(thread_id=thread.id)
    for message in messages:
        print(f"Role: {message.role}")
        for content in message.content:
            print(f"  Content: {content}")

    # Cleanup (optional)
    # project_client.agents.delete_agent(agent.id)
```

### Thread + Run Lifecycle

```mermaid
sequenceDiagram
    participant App
    participant Foundry as Foundry Agent Service
    participant Model as LLM (GPT-4o)
    participant Tool as Code Interpreter

    App->>Foundry: create_agent(model, instructions, tools)
    App->>Foundry: threads.create()
    App->>Foundry: messages.create(thread_id, "user", content)
    App->>Foundry: runs.create_and_process(thread_id, agent_id)
    Foundry->>Model: Send messages + instructions
    Model-->>Foundry: Request tool call
    Foundry->>Tool: Execute code interpreter
    Tool-->>Foundry: Return result (image/output)
    Foundry->>Model: Return tool results
    Model-->>Foundry: Final response
    Foundry-->>App: Run complete
    App->>Foundry: messages.list(thread_id)
    Foundry-->>App: Full conversation with assistant reply
```

---

## 10. Hands-On: Create an Agent via C# SDK

### Install Packages

```bash
dotnet new console
dotnet add package Azure.AI.Agents.Persistent
dotnet add package Azure.Identity
az login
```

### Environment Variables

```bash
export ProjectEndpoint="https://<AIFoundryResourceName>.services.ai.azure.com/api/projects/<ProjectName>"
export ModelDeploymentName="gpt-4o"
```

### C# Code

```csharp
using Azure.AI.Agents.Persistent;
using Azure.Identity;

var projectEndpoint = Environment.GetEnvironmentVariable("ProjectEndpoint");
var modelDeploymentName = Environment.GetEnvironmentVariable("ModelDeploymentName");

// 1. Initialize client
PersistentAgentsClient client = new(projectEndpoint, new DefaultAzureCredential());

// 2. Create agent with Code Interpreter tool
PersistentAgent agent = client.Administration.CreateAgent(
    model: modelDeploymentName,
    name: "My Test Agent",
    instructions: "You politely help with math questions. Use the code interpreter tool when asked to visualize numbers.",
    tools: [new CodeInterpreterToolDefinition()]
);

// 3. Create thread and send message
PersistentAgentThread thread = client.Threads.CreateThread();
client.Messages.CreateMessage(
    thread.Id,
    MessageRole.User,
    "Draw a graph for a line with a slope of 4 and y-intercept of 9."
);

// 4. Create and poll run
ThreadRun run = client.Runs.CreateRun(
    thread.Id,
    agent.Id,
    additionalInstructions: "Please address the user as Jane Doe. The user has a premium account."
);

do {
    Thread.Sleep(500);
    run = client.Runs.GetRun(thread.Id, run.Id);
} while (run.Status == RunStatus.Queued || run.Status == RunStatus.InProgress);

// 5. Read messages
foreach (var message in client.Messages.GetMessages(thread.Id, order: ListSortOrder.Ascending))
{
    foreach (var content in message.ContentItems)
    {
        if (content is MessageTextContent text)
            Console.WriteLine($"[{message.Role}]: {text.Text}");
    }
}

// Cleanup
// client.Threads.DeleteThread(thread.Id);
// client.Administration.DeleteAgent(agent.Id);
```

---

## 11. Hands-On: Create an Agent via TypeScript SDK

### Install Packages

```bash
npm init -y
npm pkg set type="module"
npm install @azure/ai-agents @azure/identity
npm install @types/node typescript --save-dev
az login
```

### TypeScript Code

```typescript
import { AgentsClient } from "@azure/ai-agents";
import { DefaultAzureCredential } from "@azure/identity";

const projectEndpoint = process.env["PROJECT_ENDPOINT"]!;
const modelDeploymentName = process.env["MODEL_DEPLOYMENT_NAME"] ?? "gpt-4o";

const client = new AgentsClient(projectEndpoint, new DefaultAzureCredential());

// 1. Create agent
const agent = await client.createAgent(modelDeploymentName, {
  name: "my-agent",
  instructions: "You are a helpful agent specialized in math.",
});

// 2. Create thread and message
const thread = await client.threads.create();
await client.messages.create(thread.id, "user",
  "I need to solve the equation `3x + 11 = 14`. Can you help me?"
);

// 3. Run (with polling)
const run = await client.runs.createAndPoll(thread.id, agent.id, {
  pollingOptions: { intervalInMs: 2000 },
});
console.log(`Run status: ${run.status}`);

// 4. Display conversation
const messages = [];
for await (const m of client.messages.list(thread.id)) {
  messages.push(m);
}
messages.reverse();

for (const m of messages) {
  const text = Array.isArray(m.content) && m.content[0]?.type === "text"
    ? (m.content[0] as any).text.value
    : JSON.stringify(m.content);
  console.log(`[${m.role.toUpperCase()}]: ${text}`);
}

// Cleanup
await client.threads.delete(thread.id);
await client.deleteAgent(agent.id);
```

---

## 12. Hands-On: Create an Agent via REST API

### Setup

```bash
az login

# Get bearer token
export AGENT_TOKEN=$(az account get-access-token --resource 'https://ai.azure.com' | jq -r .accessToken)
export AZURE_AI_FOUNDRY_PROJECT_ENDPOINT="https://<service>.services.ai.azure.com/api/projects/<project>"
export API_VERSION="2025-05-01"
```

### Step 1 — Create Agent

```bash
curl --request POST \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/assistants?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "instructions": "You are a helpful agent.",
    "name": "my-agent",
    "tools": [{"type": "code_interpreter"}],
    "model": "gpt-4o-mini"
  }'
```

### Step 2 — Create Thread

```bash
curl --request POST \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN" \
  -H "Content-Type: application/json" \
  -d ''
```

### Step 3 — Add User Message

```bash
curl --request POST \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads/{thread_id}/messages?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "user",
    "content": "I need to solve the equation 3x + 11 = 14. Can you help me?"
  }'
```

### Step 4 — Run the Thread

```bash
curl --request POST \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads/{thread_id}/runs?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"assistant_id": "{agent_id}"}'
```

### Step 5 — Poll Run Status

```bash
curl --request GET \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads/{thread_id}/runs/{run_id}?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN"
```

### Step 6 — Retrieve Response

```bash
curl --request GET \
  --url "$AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads/{thread_id}/messages?api-version=$API_VERSION" \
  -H "Authorization: Bearer $AGENT_TOKEN"
```

---

## 13. Architecture Diagram

```mermaid
flowchart TD
    subgraph App ["🖥️ Your Application"]
        Code["App Code / Agent Framework\n(Python, C#, TypeScript, REST)"]
    end

    subgraph Foundry ["☁️ Microsoft Foundry Agent Service"]
        RA["Responses API\n(single entry point)"]
        AR["Agent Runtime\n(manages threads, runs, tool calls)"]

        subgraph Tools ["🔧 Platform Tools"]
            WS["🌐 Web Search"]
            FS["📁 File Search"]
            CI["💻 Code Interpreter"]
            MCP["🔌 MCP Servers"]
            MEM["🧠 Memory"]
        end

        subgraph Security ["🔐 Security Layer"]
            EntraID["Microsoft Entra Identity"]
            RBAC["RBAC Roles"]
            CF["Content Filters"]
            VNet["Virtual Network Isolation"]
        end
    end

    subgraph Models ["🧠 Foundry Model Catalog"]
        GPT["GPT-4o / GPT-4o-mini"]
        Llama["Meta Llama"]
        DS["DeepSeek"]
    end

    subgraph Publish ["📢 Publishing"]
        Teams["Microsoft Teams"]
        M365["Microsoft 365 Copilot"]
        A2A["Agent-to-Agent (A2A Protocol)"]
    end

    Code -->|"SDK / REST"| RA
    RA --> AR
    AR --> Tools
    AR <-->|"inference"| Models
    AR --> Security
    AR --> Publish

    style App fill:#EFF6FC,stroke:#0078D4
    style Foundry fill:#FFF4CE,stroke:#D83B01
    style Models fill:#F3F2F1,stroke:#5C2D91
    style Publish fill:#DFF6DD,stroke:#107C10
    style RA fill:#0078D4,color:#fff,stroke:none
    style AR fill:#5C2D91,color:#fff,stroke:none
```

---

## 14. Enterprise Capabilities

### Identity

Each hosted agent gets a **dedicated Microsoft Entra identity**, enabling:

- Scoped access to resources and APIs without sharing credentials
- Authentication to external MCP servers
- OAuth On-Behalf-Of (OBO) passthrough when configured

### Private Networking

- **Prompt agents** — run within your Azure virtual network
- **Hosted agents** — support BYO VNet; each session runs in a VM-isolated sandbox connected to your VNet

### RBAC Roles

| Role | Scope | Capabilities |
| --- | --- | --- |
| **Foundry Account Owner** | Subscription | Create accounts and projects |
| **Foundry Owner** | Project | Full control of project resources |
| **Foundry User** | Project | Create and invoke agents (`agents/*/read`, `agents/*/action`, `agents/*/delete`) |
| **Foundry Project Manager** | Project | Manage project settings and team |

> **Note:** These roles were previously named Azure AI User/Owner/Account Owner/Project Manager. Role IDs and permissions are unchanged.

### Content Safety

Integrated **content filters** help:

- Mitigate prompt injection risks (including cross-prompt injection attacks / XPIA)
- Prevent unsafe outputs
- Enforce responsible AI policies

---

## 15. Security & Identity

```mermaid
flowchart TD
    User["👤 User / App"]
    Entra["🔐 Microsoft Entra ID\n(Authentication)"]
    RBAC["📋 RBAC\n(Authorization)"]
    Agent["🤖 Foundry Agent"]
    Resources["☁️ Azure Resources\n(Storage, Search, Cosmos DB)"]

    User -->|"az login / SDK"| Entra
    Entra -->|"token"| RBAC
    RBAC -->|"authorized"| Agent
    Agent -->|"managed identity"| Resources

    style Entra fill:#D83B01,color:#fff,stroke:none
    style RBAC fill:#5C2D91,color:#fff,stroke:none
    style Agent fill:#0078D4,color:#fff,stroke:none
```

### Best Practices

- Use `DefaultAzureCredential()` — supports local (`az login`) and production (Managed Identity) without code changes
- Never hardcode API keys — use environment variables or Azure Key Vault
- Never commit `.env` files — add to `.gitignore`
- Use **private endpoints** to keep traffic inside your VNet
- Enable **Application Insights** for end-to-end tracing in production

---

## 16. Publishing & Sharing Agents

### Versioning

- As you iterate, Foundry **automatically snapshots versions**
- Roll back to any previous version or compare changes

### Publishing Channels

| Channel | Protocol |
| --- | --- |
| **Microsoft 365 Copilot & Teams** | OpenResponses + Activity Protocols |
| **Custom Apps** | Invocations protocol |
| **Agent-to-Agent (A2A)** | A2A Protocol (Preview) |
| **Entra Agent Registry** | Register and discover agents across your org |

### Bring Your Own Resources

You can use your own Azure resources for compliance:

- Azure Blob Storage (files)
- Azure AI Search (knowledge)
- Azure Cosmos DB (conversation state)

---

## 17. Interview Talking Points

### "What is the difference between a Prompt Agent and a Hosted Agent in Azure AI Foundry?"

> A Prompt Agent is defined entirely through configuration — instructions, model, and tools — and Foundry runs it without any application code to write or maintain. A Hosted Agent is code you write (using LangGraph, OpenAI Agents SDK, or your own framework), packaged as a container, and run by Foundry with a managed endpoint, autoscaling, and dedicated Entra identity. You choose Prompt Agents for fast starts and production agents without custom logic; Hosted Agents when you need full control over orchestration or need to call your own custom code.

### "What are Threads and Runs in Foundry Agent Service?"

> A Thread represents a conversation session between an agent and a user — it holds the message history. A Run is a single execution of the agent against a thread: the agent reads the messages, reasons about them, optionally calls tools (like Code Interpreter or Web Search), and produces a reply. Runs go through states: queued → in_progress → completed (or failed). You poll for completion, then retrieve the messages to get the agent's response.

### "How does authentication work for Foundry agents?"

> The recommended approach is `DefaultAzureCredential()` from the Azure Identity SDK. Locally, it picks up `az login` credentials; in production, it automatically uses Managed Identity — no code changes required. Each Hosted Agent gets a dedicated Microsoft Entra identity, so it can access Azure resources (Storage, Search, Cosmos DB) without sharing credentials. RBAC roles control who can create and invoke agents at the project level.

### "What tools can an Azure AI Foundry agent use?"

> Agents have access to built-in platform tools including Web Search (real-time internet), File Search (uploaded documents), Code Interpreter (executes Python, generates charts), Memory (cross-session persistence), and MCP Servers (any MCP-compatible API). Foundry-exclusive tools include SharePoint, WorkIQ, and Fabric IQ. You can also register custom functions (your own APIs) or connect remote MCP servers authenticated via Entra managed identity or OAuth OBO.

### "What is the Responses API?"

> The Responses API is the single entry point behind every agent type in Foundry. It gives any framework — whether a Prompt Agent, Hosted Agent, or external application — access to Foundry models and platform tools. You can call it directly from existing code without creating a Foundry agent resource, making it easy to add Foundry capabilities incrementally. It replaces the older connection-string based approach (changed in May 2025 to project endpoint format).

---

## 18. Learning Resources

| Resource | Link | Type |
| --- | --- | --- |
| Foundry Agent Service Overview | [learn.microsoft.com/azure/ai-foundry/agents/overview](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/overview) | Official Docs |
| Quickstart — Create an Agent | [learn.microsoft.com/azure/ai-foundry/agents/quickstart](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/quickstart) | Tutorial |
| Develop AI Agents on Azure (Learning Path) | [learn.microsoft.com/training/paths/develop-ai-agents-azure](https://learn.microsoft.com/en-us/training/paths/develop-ai-agents-azure/) | Microsoft Learn |
| Agent Framework (GitHub) | [github.com/microsoft/agent-framework](https://github.com/microsoft/agent-framework) | Code |
| AI Agents for Beginners (12 Lessons) | [github.com/microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | Course |
| Python SDK Samples | [github.com/Azure-Samples/azure-search-python-samples](https://github.com/Azure-Samples/azure-search-python-samples) | Code Samples |
| K21Academy AI-103 Labs Guide | [k21academy.com/azure-aiml/ai-103-labs](https://k21academy.com/azure-aiml/ai-103-labs-build-ai-apps-agents/) | Labs |
| Azure AI Foundry Portal | [ai.azure.com](https://ai.azure.com) | Platform |
| YouTube Tutorial (this video) | [youtube.com/watch?v=iFKFfOQVxF8](https://www.youtube.com/watch?v=iFKFfOQVxF8) | Video |

---

*Last Updated: June 2026 | Source: K21Academy — Build AI Agents Using Azure AI Foundry Hands-On Tutorial*

---

## Source: `deduplication_original_backup_20260705_012106\Microsoft-Agent-Framework-Complete-Guide.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Microsoft Agent Framework — Open-Source Engine for Agentic AI

> **Sources:** [Microsoft Foundry Blog — Introducing Microsoft Agent Framework](https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/)**Authors:** Takuto Higuchi, Shawn Henry, Elijah Straight **Last Updated:** June 2026

---

## Table of Contents

 1. [What is Microsoft Agent Framework?](#1-what-is-microsoft-agent-framework)
 2. [Core Architecture — Four Pillars](#2-core-architecture--four-pillars)
 3. [Key Components and Services](#3-key-components-and-services)
 4. [How It Works — Technical Deep Dive](#4-how-it-works--technical-deep-dive)
 5. [Orchestration Patterns](#5-orchestration-patterns)
 6. [Classic vs New — SK & AutoGen vs Agent Framework](#6-classic-vs-new--sk--autogen-vs-agent-framework)
 7. [Migration Paths](#7-migration-paths)
 8. [Security and Governance](#8-security-and-governance)
 9. [Getting Started](#9-getting-started)
10. [Enterprise Adoption](#10-enterprise-adoption)
11. [Interview Q&A Cheatsheet](#11-interview-qa-cheatsheet)

---

## 1. What is Microsoft Agent Framework?

Microsoft Agent Framework is a **unified open-source SDK and runtime** that consolidates capabilities from Semantic Kernel and AutoGen into a single, production-ready platform for building multi-agent AI systems. Announced in October 2025 by the Azure AI Foundry team, it bridges the gap between AI research prototyping and enterprise production deployment.

The framework addresses three core pain points that previously blocked production adoption:

- **API fragmentation** — incompatible interfaces across open-source agent frameworks
- **Dev-to-cloud gap** — local prototypes did not map cleanly to cloud deployments
- **Missing enterprise features** — observability, compliance, durability, and security were afterthoughts

Agent Framework is not a replacement for Semantic Kernel or AutoGen — both projects remain active — but it is now the primary investment focal point, unifying their strengths into a single coherent platform.

### Key Value Propositions

| Feature | Description |
| --- | --- |
| **Unified SDK** | Combines SK enterprise connectors + AutoGen multi-agent research patterns |
| **Protocol-first** | Native MCP, A2A, and OpenAPI support out of the box |
| **Cloud-agnostic** | Deploy to containers, on-premises, Azure, AWS, or multi-cloud |
| **Production-ready** | Durability, checkpointing, human-in-the-loop, CI/CD pipelines |
| **Declarative definitions** | YAML/JSON agent specs for version control and team templates |
| **Enterprise security** | Entra ID, RBAC, Content Safety, VNet integration |

---

## 2. Core Architecture — Four Pillars

```mermaid
flowchart TD
    User(["Developer / Enterprise App"])

    subgraph Pillar1["Pillar 1 — Open Standards"]
        MCP["MCP\nModel Context Protocol\nTool Discovery"]
        A2A["A2A\nAgent-to-Agent\nCross-Runtime Messaging"]
        OA["OpenAPI-First\nREST Integration\nNo Custom Wrappers"]
        CloudAgnostic["Cloud-Agnostic Runtime\nContainer / On-Prem / Multi-Cloud"]
    end

    subgraph Pillar2["Pillar 2 — Research-to-Production"]
        Sequential["Sequential\nOrchestration"]
        Concurrent["Concurrent\nOrchestration"]
        GroupChat["Group Chat\nOrchestration"]
        Handoff["Handoff\nOrchestration"]
        Dynamic["Dynamic Task Ledger\nAgentic Orchestration"]
    end

    subgraph Pillar3["Pillar 3 — Extensible by Design"]
        Connectors["Built-in Connectors\nAzure AI Foundry, Graph,\nFabric, SharePoint, MongoDB"]
        Memory["Pluggable Memory\nRedis, Pinecone, Qdrant,\nWeaviate, PostgreSQL"]
        Declarative["Declarative Specs\nYAML / JSON\nVersion-Controlled"]
    end

    subgraph Pillar4["Pillar 4 — Production Ready"]
        OTel["OpenTelemetry\nObservability"]
        Security["VNet + Entra ID\nRBAC + Content Safety"]
        Durability["Checkpointing\nPause / Resume\nError Recovery"]
        HITL["Human-in-the-Loop\nApproval Workflows"]
        CICD["CI/CD\nGitHub Actions\nAzure DevOps"]
    end

    Output(["Production Multi-Agent App"])

    User --> Pillar1
    Pillar1 --> Pillar2
    Pillar2 --> Pillar3
    Pillar3 --> Pillar4
    Pillar4 --> Output

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef p1Node      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef p2Node      fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef p3Node      fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef p4Node      fill:#00B294,stroke:#007D68,color:#fff
    classDef outputNode  fill:#605E5C,stroke:#3B3A39,color:#fff

    class User userNode
    class MCP,A2A,OA,CloudAgnostic p1Node
    class Sequential,Concurrent,GroupChat,Handoff,Dynamic p2Node
    class Connectors,Memory,Declarative p3Node
    class OTel,Security,Durability,HITL,CICD p4Node
    class Output outputNode
```

### Pillar 1: Open Standards & Interoperability

- **MCP (Model Context Protocol):** Dynamic tool discovery and invocation — agents find and call tools without hardcoded bindings
- **Agent-to-Agent (A2A):** Cross-runtime collaboration via structured async messaging; agents from different runtimes can hand off tasks
- **OpenAPI-first:** Any REST API becomes an agent tool automatically through OpenAPI spec import — no custom wrapper code
- **Cloud-agnostic runtime:** Same binary runs in a Docker container locally, in Azure Container Apps, on-premises, or across clouds

### Pillar 2: Research-to-Production Pipeline

Supports five orchestration topologies, allowing developers to choose the right pattern per use case without rewriting agent logic:

- **Sequential:** Steps execute in order; output of one agent feeds the next
- **Concurrent:** Fan-out parallel execution; results merged via aggregator
- **Group Chat:** LLM-moderated multi-turn discussion between specialized agents
- **Handoff:** One agent transfers control with context to another based on topic/capability
- **Dynamic Task Ledger:** Orchestrator generates and tracks a dynamic work queue, routing tasks as they emerge

### Pillar 3: Extensible by Design

**Built-in Connectors:**

| Category | Services |
| --- | --- |
| Microsoft | Azure AI Foundry, Microsoft Graph, Microsoft Fabric, SharePoint, Azure Logic Apps |
| Third-party | Oracle, Amazon Bedrock, MongoDB, Elastic |
| SaaS | Thousands via Azure Logic Apps connectors |

**Memory Backends (Pluggable):**

- **Vector stores:** Redis, Pinecone, Qdrant, Weaviate, Elasticsearch
- **Relational:** PostgreSQL with pgvector extension
- **Custom:** Implement `IMemoryStore` interface for any backend

**Declarative Agent Specs:**

```yaml
name: ResearchAgent
description: Searches and summarizes technical documents
model: gpt-4o
tools:
  - type: web_search
  - type: file_search
    index: my-azure-ai-search-index
memory:
  backend: qdrant
  collection: agent-memory
instructions: |
  You are a technical research specialist. Always cite sources.
```

### Pillar 4: Production Readiness

- **OpenTelemetry:** Every agent call emits traces, spans, and metrics to Azure Monitor, Grafana, or any OTel-compatible backend
- **Durability:** Checkpointing saves agent state to durable storage — resume after failure or planned pause without replay
- **Human-in-the-Loop:** Define approval gates; agents pause and surface decisions to human reviewers before proceeding
- **CI/CD Integration:** Agent definitions are declarative files — branch, PR, test, and deploy agents just like application code

---

## 3. Key Components and Services

| Component | Layer | Role |
| --- | --- | --- |
| **Agent** | Core | Stateful unit with tools, memory, instructions, and an LLM backbone |
| **Tool** | Core | Callable function — built-in (web search, code interpreter) or custom via MCP/OpenAPI |
| **Workflow** | Orchestration | Graph-based multi-agent topology with typed edges and checkpointing |
| **ChatAgent** | Specialization | Multi-turn conversation agent (replaces AutoGen's AssistantAgent) |
| **Memory Store** | State | Pluggable vector/relational backend for episodic and semantic memory |
| **Task Ledger** | Orchestration | Dynamic work queue managed by the orchestrator in agentic patterns |
| **@ai_function** | Python API | Decorator auto-inferring tool schema from type hints — no manual JSON schema |
| **ChatMessage** | Messaging | Unified message type replacing AutoGen's multiple message classes |
| **IMemoryStore** | Extensibility | Interface for custom memory backend plugins |
| **OTel Instrumentation** | Observability | Auto-emitted traces + spans for every agent call and tool use |

---

## 4. How It Works — Technical Deep Dive

```mermaid
flowchart LR
    DevReq(["Developer\nRequest"])

    subgraph Local["Local Development"]
        AgentDef["Agent Definition\nYAML / Code"]
        LocalRuntime["Local Runtime\nSame binary as prod"]
        LocalOTel["Local Telemetry\nConsole / Aspire"]
    end

    subgraph Protocol["Protocol Layer"]
        MCPServer["MCP Server\nTool Discovery"]
        A2AHub["A2A Hub\nAgent Messaging Bus"]
        OApiGW["OpenAPI Gateway\nREST Tool Import"]
    end

    subgraph Agents["Agent Layer"]
        Orch(["Orchestrator Agent\nTask Ledger"])
        AgentA["Agent A\nSpecialist 1"]
        AgentB["Agent B\nSpecialist 2"]
        AgentC["Agent C\nSpecialist 3"]
    end

    subgraph Memory["Memory Layer"]
        VectorDB["Vector Store\nSemantic Memory"]
        RelDB["Relational DB\nEpisodic Memory"]
        Checkpoint["Checkpoint Store\nDurable State"]
    end

    subgraph Cloud["Cloud / Production"]
        AzureFoundry["Azure AI\nFoundry Agent Service"]
        ACA["Azure Container\nApps Runtime"]
        Monitor["Azure Monitor\nOTel Traces"]
        ContentSafety["Azure AI\nContent Safety"]
    end

    Output(["Final Response\nto User"])

    DevReq --> AgentDef --> LocalRuntime --> A2AHub
    A2AHub --> MCPServer --> AgentA
    A2AHub --> OApiGW --> AgentB
    Orch --> A2AHub
    AgentA --> VectorDB
    AgentB --> RelDB
    Orch --> Checkpoint
    LocalRuntime -.->|"same code"| ACA
    ACA --> AzureFoundry
    ACA --> Monitor
    AgentA --> ContentSafety
    AgentC --> Output

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff

    class DevReq userNode
    class AgentDef,LocalRuntime,LocalOTel processNode
    class MCPServer,A2AHub,OApiGW infraNode
    class Orch,AgentA,AgentB,AgentC aiNode
    class VectorDB,RelDB,Checkpoint dataNode
    class AzureFoundry,ACA,Monitor,ContentSafety infraNode
    class Output outputNode
```

**Step-by-step execution flow:**

1. **Developer defines the agent** — using YAML declarative spec or Python/C# code with `@ai_function` decorators on tools
2. **Local runtime starts** — identical binary to production; telemetry emits to local console or .NET Aspire dashboard
3. **Orchestrator receives task** — creates a task ledger, plans sub-tasks, assigns to specialist agents
4. **Protocol negotiation** — agents discover tools via MCP, communicate via A2A structured messages, call REST APIs via OpenAPI gateway
5. **Specialist agents execute** — each agent queries memory (vector/relational), calls tools, generates partial results
6. **State checkpoint saved** — at each milestone, state is serialized to durable store; failure at any step triggers resume, not full replay
7. **Human-in-the-loop gate** — if an approval workflow is defined, agent pauses and surfaces decision to reviewer
8. **Results aggregated** — orchestrator collects outputs, synthesizes final response, emits OTel spans
9. **Same code deploys to cloud** — `az containerapp up` deploys the same runtime image to Azure; zero code rewrites needed

---

## 5. Orchestration Patterns

```mermaid
flowchart TD
    Input(["User Task"])

    subgraph Sequential["Sequential Orchestration"]
        S1["Agent 1\nData Fetch"] --> S2["Agent 2\nAnalysis"] --> S3["Agent 3\nReport"]
    end

    subgraph Concurrent["Concurrent Orchestration"]
        C0["Splitter"] --> C1["Agent A\nPath 1"]
        C0 --> C2["Agent B\nPath 2"]
        C0 --> C3["Agent C\nPath 3"]
        C1 --> Agg["Aggregator"]
        C2 --> Agg
        C3 --> Agg
    end

    subgraph GroupChat["Group Chat Orchestration"]
        Mod["LLM Moderator"] --> GA["Domain Expert A"]
        Mod --> GB["Domain Expert B"]
        GA --> Mod
        GB --> Mod
    end

    subgraph Handoff["Handoff Orchestration"]
        H1["Triage Agent"] -->|"topic: billing"| H2["Billing Agent"]
        H1 -->|"topic: tech"| H3["Tech Support Agent"]
    end

    subgraph Dynamic["Dynamic Task Ledger"]
        DOrch["Orchestrator\nTask Ledger"] -->|"creates tasks"| DT1["Task 1"]
        DOrch --> DT2["Task 2"]
        DT1 -->|"spawns"| DT3["Task 3"]
        DT2 --> DOrch
    end

    Input --> Sequential
    Input --> Concurrent
    Input --> GroupChat
    Input --> Handoff
    Input --> Dynamic

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff

    class Input userNode
    class S1,S2,S3 aiNode
    class C0,Agg processNode
    class C1,C2,C3 aiNode
    class Mod,GA,GB aiNode
    class H1,H2,H3 aiNode
    class DOrch processNode
    class DT1,DT2,DT3 dataNode
```

| Pattern | When to Use | Latency | Complexity |
| --- | --- | --- | --- |
| **Sequential** | Dependent pipeline steps; audit trails | Highest | Low |
| **Concurrent** | Independent parallel subtasks | Lowest | Medium |
| **Group Chat** | Debate, peer review, consensus building | Medium | Medium |
| **Handoff** | Customer service routing; topic-based delegation | Low | Low |
| **Dynamic Task Ledger** | Unknown task scope at start; emergent planning | Variable | High |

---

## 6. Classic vs New — SK & AutoGen vs Agent Framework

| Dimension | Semantic Kernel (Classic) | AutoGen (Classic) | Agent Framework (New) |
| --- | --- | --- | --- |
| **Primary Focus** | Enterprise SDK with connectors and plugins | Research-grade multi-agent orchestration | Unified: SK stability + AutoGen innovation |
| **Interoperability** | Plugins, MCP (partial), OpenAPI | Limited tool integration, no A2A | Native MCP + A2A + OpenAPI, cloud-agnostic |
| **Memory** | Multiple vector store connectors | In-memory buffer + optional external | Pluggable across all stores, persistent + adaptive |
| **Orchestration** | Deterministic + some dynamic | LLM-driven dynamic (GroupChat) | Both: deterministic, dynamic, graph-based Workflow API |
| **Enterprise Readiness** | Telemetry + observability | Minimal; research-first | Full: approvals, CI/CD, durability, VNet |
| **API Surface (Python)** | `kernel.add_plugin()`, `@kernel_function` | `AssistantAgent`, `GroupChat`, `FunctionTool` | `Agent`, `@ai_function`, `ChatMessage`, `Workflow` |
| **API Surface (.NET)** | `Microsoft.SemanticKernel.*` | Limited .NET support | `Microsoft.Extensions.AI.*` |
| **Durability** | No built-in checkpointing | No built-in checkpointing | Checkpoint store; pause/resume; error recovery |
| **Human-in-the-Loop** | Manual implementation required | Manual implementation required | Built-in approval workflow primitive |
| **Dev-to-Prod Gap** | Moderate — some rewrites for cloud | High — local ≠ cloud runtime | Zero — same binary runs locally and in production |
| **Protocol Standard** | Partial MCP support | Not supported | Full MCP + A2A specification compliance |
| **Declarative Config** | Partial (prompt templates) | None | Full YAML/JSON agent specs with version control |
| **Primary Investment** | Maintained, not primary | Maintained, not primary | Primary Microsoft investment focal point |

**Use Agent Framework when:**

- Building multi-agent systems targeting production Azure or multi-cloud
- You need human-in-the-loop approvals, durable long-running agents, or CI/CD pipelines for agents
- You want protocol-standard interoperability (MCP/A2A) with external ecosystems
- Starting a new project — the unified SDK is the recommended path

**Use Semantic Kernel directly when:**

- You have deep existing SK codebase investment with heavy kernel/plugin patterns
- Your use case is primarily .NET and uses SK-specific orchestration that isn't yet in Agent Framework

**Use AutoGen directly when:**

- Research-grade multi-agent experiments where production deployment is not the goal
- You rely on specific AutoGen research features (debate patterns, emergent orchestration) not yet ported

---

## 7. Migration Paths

### From Semantic Kernel to Agent Framework

```python
# BEFORE — Semantic Kernel
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion

kernel = Kernel()
kernel.add_service(AzureChatCompletion(deployment_name="gpt-4o", ...))
kernel.add_plugin(MyPlugin(), plugin_name="my_plugin")
result = await kernel.invoke("my_plugin", "my_function", input="query")
```

```python
# AFTER — Agent Framework
from agent_framework import Agent
from agent_framework.azure_ai import AzureAIFoundryConnection

agent = Agent(
    name="MyAgent",
    model="gpt-4o",
    connection=AzureAIFoundryConnection(...),
    tools=[my_tool],  # @ai_function decorated functions
)
result = await agent.run("query")
```

**Migration checklist (SK → Agent Framework):**

- `Kernel` → `Agent` (stateful, with built-in memory)
- `KernelPlugin` → `Tool` (auto-schema via `@ai_function`)
- `@kernel_function` → `@ai_function` decorator
- `Microsoft.SemanticKernel.*` → `Microsoft.Extensions.AI.*` (.NET)
- Thread management → built-in multi-turn `ChatAgent`
- External memory wiring → `memory.backend` in agent spec

### From AutoGen to Agent Framework

```python
# BEFORE — AutoGen
from autogen import AssistantAgent, UserProxyAgent, GroupChat

assistant = AssistantAgent("assistant", llm_config={"model": "gpt-4o"})
user_proxy = UserProxyAgent("user_proxy", human_input_mode="NEVER")
group_chat = GroupChat(agents=[assistant, user_proxy], messages=[])
manager = GroupChatManager(groupchat=group_chat)
user_proxy.initiate_chat(manager, message="Analyze this data")
```

```python
# AFTER — Agent Framework
from agent_framework import ChatAgent, Workflow

analyst = ChatAgent(name="DataAnalyst", model="gpt-4o", tools=[data_tool])
reviewer = ChatAgent(name="Reviewer", model="gpt-4o")

workflow = Workflow()
workflow.add_agent(analyst)
workflow.add_agent(reviewer)
workflow.add_edge(analyst, reviewer, condition="draft_ready")

result = await workflow.run("Analyze this data")
```

**Migration checklist (AutoGen → Agent Framework):**

- `AssistantAgent` → `ChatAgent` (multi-turn by default)
- `FunctionTool` → `@ai_function` decorator with automatic schema inference
- `GroupChat` / `GraphFlow` → `Workflow` abstraction with typed graph edges
- Multiple message classes → unified `ChatMessage` type
- Event-driven pattern → typed, graph-based Workflow API with checkpointing

---

## 8. Security and Governance

```mermaid
flowchart TD
    UserRequest(["User / App Request"])

    subgraph AuthZ["Authentication & Authorization"]
        EntraID["Entra ID\nOAuth 2.0 / OIDC"]
        RBAC["Azure RBAC\nRole-Based Access\nper Agent / Tool"]
        ManagedID["Managed Identity\nNo Credential Storage"]
    end

    subgraph Network["Network Security"]
        VNet["Virtual Network\nPrivate Endpoints"]
        PrivateDNS["Private DNS\nNo Public Exposure"]
        TLS["TLS 1.3\nIn-Transit Encryption"]
    end

    subgraph Safety["AI Safety Controls"]
        ContentSafety["Azure AI Content Safety\nInput + Output Filtering"]
        GroundednessChk["Groundedness Check\nHallucination Detection"]
        HITL["Human-in-the-Loop\nApproval Gates"]
    end

    subgraph DataSec["Data Security"]
        CMK["Customer-Managed Keys\nCMK for Memory Stores"]
        LogAudit["Audit Logging\nEvery Tool Call + Decision"]
        DataSov["Data Sovereignty\nRegion-Pinned Deployment"]
    end

    subgraph Compliance["Compliance"]
        OTelTrace["OpenTelemetry Traces\nFull Decision Audit Trail"]
        CICD["Policy-as-Code\nCI/CD Gate Enforcement"]
        Policies["Azure Policy\nCompliance Guardrails"]
    end

    UserRequest --> EntraID --> RBAC --> VNet
    VNet --> ContentSafety --> HITL
    ManagedID --> PrivateDNS
    ContentSafety --> GroundednessChk
    HITL --> LogAudit --> OTelTrace

    classDef userNode    fill:#0078D4,stroke:#005A9E,color:#fff
    classDef aiNode      fill:#7719AA,stroke:#5A0E80,color:#fff
    classDef processNode fill:#FF8C00,stroke:#CC7000,color:#fff
    classDef errorNode   fill:#E81123,stroke:#B30D1A,color:#fff
    classDef dataNode    fill:#107C10,stroke:#0A5C0A,color:#fff
    classDef outputNode  fill:#00B294,stroke:#007D68,color:#fff
    classDef infraNode   fill:#605E5C,stroke:#3B3A39,color:#fff

    class UserRequest userNode
    class EntraID,RBAC,ManagedID aiNode
    class VNet,PrivateDNS,TLS infraNode
    class ContentSafety,GroundednessChk,HITL errorNode
    class CMK,LogAudit,DataSov dataNode
    class OTelTrace,CICD,Policies outputNode
```

### Authentication & Identity

- **Entra ID:** OAuth 2.0 / OIDC authentication for all agent endpoints and tool access
- **Managed Identity:** Agents authenticate to Azure services without storing credentials — no secrets in config
- **RBAC:** Fine-grained roles per agent definition, per tool, per memory store — principle of least privilege

### Network Security

- **VNet Integration:** Deploy agents into private virtual networks with private endpoints for all Azure service calls
- **No public exposure:** Agent-to-agent A2A messaging routes through private network fabric
- **TLS 1.3:** All in-transit communication encrypted; no plaintext protocol support

### AI Safety Controls

| Control | Description |
| --- | --- |
| **Azure AI Content Safety** | Scans both user inputs and agent outputs for harmful content, jailbreaks, and policy violations |
| **Groundedness Check** | Validates agent responses against retrieved context to detect hallucinations before delivery |
| **Prompt Shield** | Detects and blocks prompt injection attacks in user-provided tool inputs |
| **Human-in-the-Loop** | Declarative approval gates — agent pauses, surfaces decision, waits for human confirmation |

### Data Security

- **Customer-Managed Keys (CMK):** Memory stores and checkpoint storage support CMK via Azure Key Vault
- **Audit logging:** Every tool call, agent decision, and A2A message is logged with full context for audit trails
- **Data residency:** Deploy to specific Azure regions to satisfy data sovereignty requirements
- **No training data leakage:** Agent memory and conversation history never used for model training

### Compliance

- **OpenTelemetry traces:** Every agent reasoning step emits structured spans — supports full decision audit trail for regulated industries
- **Azure Policy:** Enforce agent deployment guardrails (allowed regions, required tags, network restrictions) via policy-as-code
- **CI/CD gate enforcement:** Automated compliance checks run in GitHub Actions / Azure DevOps before agent definitions deploy to production

---

## 9. Getting Started

### Option 1: Python SDK Quickstart

```bash
# Install Agent Framework
pip install agent-framework
pip install agent-framework-azure-ai  # Azure AI Foundry connector

# Or install specific components
pip install agent-framework-memory-qdrant
pip install agent-framework-tools-web-search
```

```python
import asyncio
from agent_framework import Agent
from agent_framework.azure_ai import AzureAIFoundryConnection
from agent_framework.tools import web_search

# Define a tool using @ai_function
from agent_framework import ai_function

@ai_function
async def get_stock_price(ticker: str) -> str:
    """Fetch the current stock price for a given ticker symbol."""
    # tool implementation
    return f"Price for {ticker}: $150.00"

# Create an agent
agent = Agent(
    name="FinanceAssistant",
    description="Financial analysis agent with market data access",
    model="gpt-4o",
    connection=AzureAIFoundryConnection(
        endpoint="https://YOUR-PROJECT.services.ai.azure.com",
        credential="DefaultAzureCredential",
    ),
    tools=[get_stock_price, web_search],
    instructions="You are a financial analyst. Always cite data sources.",
    memory={"backend": "qdrant", "collection": "finance-agent"},
)

async def main():
    result = await agent.run("What is the current state of MSFT stock?")
    print(result.content)

asyncio.run(main())
```

### Option 2: Multi-Agent Workflow

```python
from agent_framework import ChatAgent, Workflow

# Define specialized agents
researcher = ChatAgent(
    name="Researcher",
    model="gpt-4o",
    tools=[web_search],
    instructions="Research the topic thoroughly and return structured findings.",
)

analyst = ChatAgent(
    name="Analyst",
    model="gpt-4o",
    instructions="Analyze research findings and produce recommendations.",
)

writer = ChatAgent(
    name="Writer",
    model="gpt-4o",
    instructions="Transform analysis into a professional report.",
)

# Wire into a workflow
workflow = Workflow(name="ResearchWorkflow")
workflow.add_agent(researcher)
workflow.add_agent(analyst)
workflow.add_agent(writer)
workflow.add_edge(researcher, analyst)
workflow.add_edge(analyst, writer)

# Run with checkpointing
result = await workflow.run(
    task="Analyze the competitive landscape of enterprise AI platforms",
    checkpoint_store="azure://my-storage-account/checkpoints",
)
print(result.final_output)
```

### Option 3: Declarative YAML Agent

```yaml
# agent.yaml
name: CustomerSupportAgent
description: Handles billing, technical, and general customer queries
model: gpt-4o
connection:
  type: azure_ai_foundry
  endpoint: https://YOUR-PROJECT.services.ai.azure.com

tools:
  - type: web_search
  - type: file_search
    index: customer-docs-index
  - type: custom
    function: lookup_customer_account

memory:
  backend: redis
  ttl_hours: 24

safety:
  content_safety: enabled
  groundedness_check: enabled

human_in_the_loop:
  triggers:
    - condition: "refund_amount > 500"
      reviewer_group: billing-supervisors

observability:
  otel_endpoint: https://YOUR-MONITOR.monitor.azure.com
  trace_level: detailed
```

```bash
# Deploy from YAML
agent-framework deploy --file agent.yaml --target azure-container-apps
```

### Option 4: CLI Quick Deploy

```bash
# Install CLI
pip install agent-framework-cli

# Initialize project
af init my-agent-project
cd my-agent-project

# Test locally
af run --agent agent.yaml --input "Hello, I need help with my account"

# Deploy to Azure
az login
af deploy --target aca --resource-group my-rg --env production
```

### Learning Resources

| Type | Resource |
| --- | --- |
| **SDK Docs** | aka.ms/AgentFramework/Docs |
| **SDK Repo** | aka.ms/AgentFramework |
| **Video** | AI Show — Microsoft Agent Framework deep dive |
| **Video** | Open at Microsoft — Agentic AI patterns |
| **Course** | Microsoft Learn — "AI Agents for Beginners" |
| **Community** | Azure AI Foundry Discord |
| **Demos** | GitHub Azure-Samples / agent-framework-samples |

---

## 10. Enterprise Adoption

Early production deployments as of October 2025:

| Organization | Use Case | Agent Pattern |
| --- | --- | --- |
| **KPMG** | Clara AI — automated audit testing and documentation | Sequential + HITL approval |
| **Commerzbank** | Avatar-driven customer support | Handoff orchestration |
| **BMW** | Real-time vehicle telemetry analysis at scale | Concurrent fan-out |
| **Fujitsu** | Safe advanced orchestration (group chat, debate patterns) | Group chat |
| **Citrix** | VDI-integrated agentic AI | Dynamic task ledger |
| **TCS** | Multi-agent practice for finance, IT ops, retail | Workflow graph |
| **TeamViewer** | Real-time diagnostics in IT support | Sequential + tool calling |
| **MTech Systems** | Transactional anomaly detection with approvals | Dynamic + HITL |
| **Elastic** | Native Elasticsearch connector integration | Memory-augmented agents |
| **Weights & Biases** | Training and operationalization at scale | Concurrent + observability |

---

## 11. Interview Q&A Cheatsheet

**Q: What is Microsoft Agent Framework and how does it differ from Semantic Kernel and AutoGen?**

> Microsoft Agent Framework is a unified open-source SDK and runtime that consolidates Semantic Kernel's enterprise connector ecosystem with AutoGen's multi-agent orchestration research. The key differentiators are: (1) cloud-agnostic runtime — same binary runs locally and in production, (2) native MCP and A2A protocol support for cross-framework interoperability, (3) built-in production features like durable checkpointing, human-in-the-loop approvals, and CI/CD integration that were manual implementations in both predecessors. Both SK and AutoGen remain supported, but Agent Framework is now Microsoft's primary investment target.

**Q: Explain the five orchestration patterns supported by Agent Framework.**

> The five patterns are: (1) **Sequential** — agents execute in a fixed chain where each output feeds the next, ideal for audit-traced pipelines; (2) **Concurrent** — task is fanned out to multiple agents in parallel with an aggregator, minimizing latency for independent subtasks; (3) **Group Chat** — an LLM moderator facilitates multi-turn debate between specialist agents, useful for peer review or consensus; (4) **Handoff** — a triage agent routes the task to the appropriate specialist based on topic or capability; (5) **Dynamic Task Ledger** — an orchestrator generates and tracks a work queue dynamically, spawning tasks as they emerge — best for open-ended complex goals where scope is unknown upfront.

**Q: How does Agent Framework achieve zero dev-to-production gap?**

> The runtime binary is identical in local development and cloud deployment — the same container image runs on a developer's machine via Docker and in Azure Container Apps or any Kubernetes cluster. Observability also spans both environments: locally, OpenTelemetry traces emit to console or .NET Aspire dashboard; in production, the same traces flow to Azure Monitor or any OTel-compatible backend. Declarative YAML/JSON agent definitions are version-controlled files deployed via standard CI/CD pipelines, so there is no environment-specific rewrite or configuration drift.

**Q: What protocols does Agent Framework use for agent interoperability, and why does this matter?**

> Agent Framework natively implements MCP (Model Context Protocol) for dynamic tool discovery and invocation, and A2A (Agent-to-Agent) for cross-runtime agent messaging. MCP matters because agents can discover and call tools without hardcoded bindings — any MCP server (local or remote) becomes available automatically. A2A matters because it enables agents built on different frameworks or runtimes to collaborate via a standard structured message format, breaking vendor lock-in at the agent orchestration layer. OpenAPI-first integration means any REST API becomes an agent tool by importing its spec — zero wrapper code required.

**Q: How does Agent Framework handle long-running agent durability?**

> The framework includes a built-in checkpointing system that serializes agent state — including task ledger state, conversation history, tool call results, and memory references — to a durable storage backend (Azure Blob, Redis, or any pluggable store) at defined milestone points. If a long-running agent fails mid-execution due to an error, timeout, or infrastructure issue, it resumes from the last checkpoint rather than replaying from the beginning. Human-in-the-loop approval gates also leverage this mechanism — the agent checkpoints before a high-stakes decision, waits for human approval, and resumes only after confirmation.

**Q: Describe the security model for enterprise Agent Framework deployments.**

> The security model operates at four layers: (1) **Identity** — Entra ID for authentication, Managed Identity to eliminate credential storage, Azure RBAC per agent/tool/memory-store at the principal-of-least-privilege level; (2) **Network** — VNet integration with private endpoints routes all Azure service calls through private network fabric, no public internet exposure for agent-to-agent or agent-to-tool communication; (3) **AI Safety** — Azure AI Content Safety scans inputs and outputs, Groundedness Check detects hallucinations, Prompt Shield blocks injection attacks, and human-in-the-loop gates enforce human oversight for high-stakes decisions; (4) **Data** — Customer-Managed Keys for memory stores and checkpoint storage, full audit logging of every tool call and agent decision, and region-pinned deployment for data sovereignty compliance.

**Q: How do you migrate from AutoGen's GroupChat to Agent Framework's Workflow?**

> The conceptual mapping is: `AssistantAgent` → `ChatAgent` (which is multi-turn by default), `FunctionTool` → `@ai_function` decorator (which auto-infers JSON schema from Python type hints), `GroupChat` → `Workflow` with typed graph edges between agents, and multiple AutoGen message classes → unified `ChatMessage` type. The Workflow API adds capabilities AutoGen lacked: typed edges with conditions, checkpointing at each edge transition, and human-in-the-loop gates as first-class primitives. The event-driven paradigm of AutoGen's event bus becomes explicit, inspectable graph topology in Workflow.

**Q: What observability does Agent Framework provide and how does it support regulated industries?**

> Agent Framework auto-instruments every agent call, tool invocation, memory read/write, and A2A message with OpenTelemetry traces and spans — no manual instrumentation required. These traces emit to Azure Monitor, Grafana, Jaeger, or any OTel-compatible backend. For regulated industries, this provides a full, structured decision audit trail: every reasoning step is a traceable span with inputs, outputs, latency, and model metadata. Combined with Azure Policy enforcement (guardrails on allowed regions, required tags, network restrictions) and policy-as-code in CI/CD pipelines, the framework satisfies audit requirements for financial services (KPMG, Commerzbank), automotive (BMW), and enterprise IT (TCS, TeamViewer).

---

*Sources: [Microsoft Foundry Blog — Introducing Microsoft Agent Framework](https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/) + domain knowledge enrichment | Last Updated: June 2026*

---

## Source: `deduplication_original_backup_20260705_012106\Microsoft-Foundry-Agent-Guide.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Building Azure AI Agents in Microsoft Foundry Portal

> **Source:** [YouTube — Build a Gift Tracker Agent in Microsoft Foundry (20 min)](https://www.youtube.com/watch?v=zKqyLB8qHeM)\
****Presenter:** Frankie — Microsoft Azure MVP\
****Extracted & Structured:** End-to-end walkthrough of the Microsoft Foundry portal, agent creation, file search, web search, memory, code interpreter, and deployment.

---

## Table of Contents

 1. [What Is Microsoft Foundry Portal?](#1-what-is-microsoft-foundry-portal)
 2. [Foundry Portal Navigation Overview](#2-foundry-portal-navigation-overview)
 3. [Creating a New Project from Scratch](#3-creating-a-new-project-from-scratch)
 4. [The Gift Tracker Agent — Concept](#4-the-gift-tracker-agent--concept)
 5. [Agent Tools Overview](#5-agent-tools-overview)
 6. [Building the Agent — Step by Step](#6-building-the-agent--step-by-step)
    - [Step 1 — System Prompt (Instructions)](#step-1--system-prompt-instructions)
    - [Step 2 — File Search (Knowledge)](#step-2--file-search-knowledge)
    - [Step 3 — Web Search Tool](#step-3--web-search-tool)
    - [Step 4 — Code Interpreter](#step-4--code-interpreter)
    - [Step 5 — Memory Store](#step-5--memory-store)
 7. [Testing the Agent](#7-testing-the-agent)
 8. [Operate Tab — Monitoring](#8-operate-tab--monitoring)
 9. [Docs Tab & Built-in AI Chatbot](#9-docs-tab--built-in-ai-chatbot)
10. [Deployment Options](#10-deployment-options)
11. [Architecture Diagram](#11-architecture-diagram)
12. [Interview Quick Reference](#12-interview-quick-reference)

---

## 1. What Is Microsoft Foundry Portal?

**Microsoft Foundry** (accessed at [ai.azure.com](https://ai.azure.com)) is the **unified enterprise portal** for building, deploying, and monitoring Azure AI agents and AI applications. It is the successor/evolution of the Azure AI Studio interface.

```mermaid
flowchart LR
    Dev["👩‍💻 Developer"] --> Portal["ai.azure.com\n(Microsoft Foundry Portal)"]
    Portal --> Proj["📁 Projects"]
    Proj --> Agent["🤖 AI Agents\n(Build tab)"]
    Proj --> Models["🧠 Models\n(Model Catalog)"]
    Proj --> Operate["📊 Operate tab\n(Monitoring)"]
    Proj --> Docs["📖 Docs tab\n(Built-in Help)"]

    style Portal fill:#0f172a,color:#fff
    style Agent fill:#1e40af,color:#fff
    style Operate fill:#7c3aed,color:#fff
```

### Key Characteristics

- **Single hub** — discover models, build agents, monitor performance
- **Project-based** — each project scopes its models, agents, and resources
- **Backed by Azure** — all resources live in a linked Azure Resource Group
- **AI chatbot built-in** — ask Foundry questions about the portal itself

---

## 2. Foundry Portal Navigation Overview

```mermaid
graph TB
    subgraph Foundry["🏗️ Microsoft Foundry Portal (ai.azure.com)"]
        direction TB
        Home["🏠 Home / Projects"]

        subgraph Build["🔨 Build Tab"]
            Agents["Agents\n(Create + manage)"]
            Playground["Playground\n(Test models directly)"]
            Models2["Model Deployments"]
        end

        subgraph Operate["📊 Operate Tab"]
            AgentList["Registered Agents"]
            Metrics["Performance Metrics"]
            Register["Register External Agent"]
        end

        Docs["📖 Docs Tab\n(Documentation + AI chatbot)"]
    end

    Home --> Build
    Home --> Operate
    Home --> Docs

    style Build fill:#1e40af,color:#fff
    style Operate fill:#7c3aed,color:#fff
    style Docs fill:#059669,color:#fff
```

| Tab | Purpose |
| --- | --- |
| **Build** | Create and configure agents, add tools, set instructions |
| **Operate** | Monitor running agents, register existing agents, view metrics |
| **Docs** | Access Microsoft Foundry documentation + ask the built-in AI chatbot |

---

## 3. Creating a New Project from Scratch

### Prerequisites

- An Azure subscription
- A resource group (e.g., `rg-ais-eus2-demo-gift-tracker`)

### Steps

```mermaid
flowchart LR
    A(["🌐 ai.azure.com"]) --> B["Click Projects\n→ New Project"]
    B --> C["Enter Project Name\n(e.g. gift-tracker)"]
    C --> D["Link Azure\nResource Group"]
    D --> E["Select Region\n(e.g. East US 2)"]
    E --> F["Create Project"]
    F --> G(["✅ Project Created\nwith auto-deployed models"])

    style G fill:#059669,color:#fff
    style D fill:#1e40af,color:#fff
```

### What Gets Auto-Deployed in a New Project

When you create a new project, Microsoft Foundry **automatically deploys**:

| Resource | Purpose |
| --- | --- |
| **GPT-4.1** | Default LLM for your agents |
| **text-embedding-3-small** | Embedding model for vector search / file search |
| **Azure AI Search** (Microsoft-managed) | Powers file search tool for agents |

> **Note:** These auto-deployed resources are **Microsoft-managed** — you don't pay for the compute separately; they are included through the project's resource allocation. For production or large-scale use, create your own dedicated resources.

---

## 4. The Gift Tracker Agent — Concept

The demo builds a **Gift Tracker Agent** — a personal AI assistant that helps a user:

```mermaid
mindmap
  root(("🎁 Gift Tracker\nAgent"))
    Track Past Gifts
      What was given last year
      Avoid repeating gifts
      Per-family-member history
    Budget Planning
      Calculate total spend
      Set per-person budgets
      Math via code interpreter
    Gift Ideas
      Personalized to each person
      Based on interests and dislikes
      Web search for current ideas
    Memory
      Remember past conversations
      Store preferences
      Cross-session continuity
    Family Profiles
      Children, spouse, etc.
      Individual interests
      Upcoming birthdays/holidays
```

### Use Case Summary

> *"Imagine you want to plan gifts for your children ahead of time — you don't want to repeat gifts, you want to stay on budget, find things they'll love, and not be surprised when holidays arrive."*

---

## 5. Agent Tools Overview

An Azure AI Agent in Foundry can be equipped with **four types of tools**:

```mermaid
flowchart TD
    AGENT["🤖 Azure AI Agent\n(GPT-4.1 core)"]

    FS["📂 File Search\n(RAG over uploaded files)\nUses: Azure AI Search\n(Microsoft-managed)"]
    WS["🌐 Web Search\n(Real-time internet queries)\nUses: Bing Search API"]
    CI["🐍 Code Interpreter\n(Python execution sandbox)\nUses: Sandboxed container"]
    MEM["🧠 Memory\n(Cross-session recall)\nUses: Memory store\n(Auto-created vector store)"]

    AGENT --> FS
    AGENT --> WS
    AGENT --> CI
    AGENT --> MEM

    style AGENT fill:#0f172a,color:#fff
    style FS fill:#1e40af,color:#fff
    style WS fill:#059669,color:#fff
    style CI fill:#7c3aed,color:#fff
    style MEM fill:#dc2626,color:#fff
```

| Tool | What It Does | Best For |
| --- | --- | --- |
| **File Search** | RAG over documents you upload (JSON, PDF, DOCX, TXT) | Private knowledge base |
| **Web Search** | Real-time Bing web search | Current events, live data, product research |
| **Code Interpreter** | Executes Python in a sandbox | Math, data analysis, charting, computation |
| **Memory** | Stores chat summaries for cross-session recall | Personalization, conversation continuity |

---

## 6. Building the Agent — Step by Step

### Step 1 — System Prompt (Instructions)

The **system prompt** defines the agent's personality, scope, and behavior rules.

```mermaid
flowchart LR
    Foundry["Foundry\nBuild Tab"] --> NewAgent["Create New Agent"]
    NewAgent --> Name["Set Agent Name\n(e.g. 'Gift Tracker Agent')"]
    Name --> Model["Select Model\n(GPT-4.1 default)"]
    Model --> Prompt["Add System Instructions\n(Paste system prompt)"]
    Prompt --> Save["💾 Save Agent\n(creates a version)"]

    style Prompt fill:#7c3aed,color:#fff
    style Save fill:#059669,color:#fff
```

**Example System Prompt for the Gift Tracker Agent:**

```
You are a specialized Gift Tracker assistant. Your purpose is to help users:
- Track gifts given to family members across all occasions (birthdays, Christmas, etc.)
- Plan and budget future gifts based on the family member's profile and preferences
- Suggest personalized gift ideas using their interests and past gift history
- Remember past conversations and user preferences
- Use web search to find current, up-to-date gift ideas

Only answer questions related to gift tracking, planning, and suggestions.
Always cite the source of information (file search, web search, or memory).
```

> **Best Practice:** Save the agent frequently — Foundry keeps **version history**, letting you roll back to any previous version if you make a mistake.

---

### Step 2 — File Search (Knowledge)

**File Search** is the simplest way to add a **private knowledge base** to your agent. It uses a Microsoft-managed Azure AI Search instance behind the scenes.

```mermaid
flowchart LR
    Files["📁 JSON / PDF / DOCX files\n(Family profiles, gift history)"]
    Upload["Drag & Drop Upload\nin Foundry Build tab"]
    MgdAIS["Microsoft-Managed\nAzure AI Search\n(auto-created)"]
    Embed["text-embedding-3-small\n(auto-vectorized)"]
    FileIdx["File Search Index"]
    Agent2["🤖 Agent uses File Search\nduring conversations"]

    Files --> Upload
    Upload --> Embed
    Embed --> MgdAIS
    MgdAIS --> FileIdx
    FileIdx --> Agent2

    style MgdAIS fill:#1e40af,color:#fff
    style Embed fill:#7c3aed,color:#fff
    style Agent2 fill:#059669,color:#fff
```

#### Files Used in the Demo

The demo uploads **JSON files** containing:

- **Family member profiles** (name, age, interests, dislikes)
- **Past gift history** (what was given on which occasion, year, cost)
- **Upcoming events** (birthday dates, holiday schedules)

#### When to Use File Search vs Azure AI Search

| Situation | Use File Search | Use Azure AI Search |
| --- | --- | --- |
| Quick demo / prototype | ✅ | ❌ |
| Small document set (&lt; few hundred files) | ✅ | ❌ |
| SQL Database, Cosmos DB, or Blob Storage source | ❌ | ✅ |
| Large enterprise knowledge base | ❌ | ✅ |
| Need custom indexing, filters, or hybrid search | ❌ | ✅ |

> **Quote from video:** *"File Search is quick and easy to show how you can upload information and then retrieve it quickly — we're using a Microsoft-managed Azure AI Search resource. This is a very simple and fast way to set up RAG for your Azure AI agents."*

---

### Step 3 — Web Search Tool

**Web Search** gives the agent access to **real-time Bing search** results — enabling it to find current product listings, prices, news, and more that aren't in the uploaded files.

```mermaid
sequenceDiagram
    participant User
    participant Agent as Gift Tracker Agent
    participant Files as File Search
    participant Web as Bing Web Search

    User->>Agent: "Find 2 more gift ideas for Adam based on his profile"
    Agent->>Files: Retrieve Adam's interests and dislikes
    Files-->>Agent: Adam: likes tech, dislikes sports
    Agent->>Web: Search "tech gifts for teens 2025 under $50"
    Web-->>Agent: Top web results with prices
    Agent-->>User: Here are 2 more ideas:\n1. Raspberry Pi kit — $35\n2. LED desk lamp — $29
```

**Behaviour observed in demo:**

- Agent automatically retrieved the profile from file search first
- Then used Adam's interests/dislikes as search query context for Bing
- Results included **real-time pricing** from web

---

### Step 4 — Code Interpreter

**Code Interpreter** runs a Python sandbox allowing the agent to perform **accurate mathematical calculations**, data analysis, and show its work.

```mermaid
flowchart LR
    UserQ["User: 'Do math on all gifts\ngiven to Adam last year\nusing Code Interpreter'"]
    CI2["🐍 Code Interpreter\n(Python sandbox)"]
    Data["Data pulled from\nFile Search\n(birthday + Christmas gifts)"]
    Code["Generated Python:\ngifts = [35, 29, 45, 80, 20]\nprint(f'Total: ${sum(gifts)}')"]
    Result["Result: Total = $209\n(showing work step by step)"]

    UserQ --> CI2
    CI2 --> Data
    Data --> Code
    Code --> Result

    style CI2 fill:#7c3aed,color:#fff
    style Result fill:#059669,color:#fff
```

**Key capability:** Code Interpreter ensures **mathematical accuracy** — rather than having the LLM estimate totals in its response, it actually executes Python code and returns the verified result.

**Demo example query:**

```
"Do math on all of the gifts that were given to Adam last year and add them all up 
using code interpreter. Include both birthday and Christmas gifts."
```

---

### Step 5 — Memory Store

**Memory** enables the agent to **remember past conversations** across separate sessions — unlike standard chat which has no memory between conversations.

```mermaid
flowchart TB
    Conv1["💬 Conversation 1\nUser discusses gift ideas for Adam's birthday\nAgent suggests 5 ideas"]
    Summary1["📝 Chat Summary Stored\nin Memory Store\n(vector store)"]

    Conv2["💬 Conversation 2 (new session)\nUser: 'Which child were we\ndiscussing gifts for?'"]
    MemSearch["🔍 Memory Search\n(semantic search over stored summaries)"]
    Recall["✅ Agent Recalls:\n'You were discussing Adam's birthday.\nHere were the ideas...'"]

    Conv1 --> Summary1
    Conv2 --> MemSearch
    Summary1 --> MemSearch
    MemSearch --> Recall

    style Summary1 fill:#1e40af,color:#fff
    style MemSearch fill:#7c3aed,color:#fff
    style Recall fill:#059669,color:#fff
```

#### How to Create a Memory Store

1. In the Foundry Build tab → scroll to **Memory** section
2. Click **Add Memory → Create Memory Store**
3. A default memory store is auto-created (backed by a vector store)
4. Click **Save Agent**

> **What gets stored:** At the end of each conversation, a **summary of the chat** is automatically written to the memory store. When the agent starts a new conversation, it semantically searches past summaries to recall relevant context.

---

## 7. Testing the Agent

### Test Queries Used in Demo

| Query | Tool Invoked | Result |
| --- | --- | --- |
| `"What can you do?"` | None | Describes its capabilities |
| `"Give me gift ideas for Adam for his birthday"` | File Search + Memory | Pulled Adam's profile from files, searched memory for past discussions |
| `"Search online for 2 more ideas based on Adam's preferences"` | Web Search + File Search | Combined profile data with live Bing results |
| `"Which child were we discussing?"` *(new session)* | Memory | Recalled "Adam" from previous session summary |
| `"Do math on all Adam's gifts last year using code interpreter"` | Code Interpreter + File Search | Pulled gift data from files, ran Python, showed calculation |

### Multi-Tool Behaviour

```mermaid
sequenceDiagram
    participant User
    participant Agent as Gift Tracker Agent
    participant FS2 as File Search
    participant Mem as Memory Store
    participant Web2 as Web Search
    participant CI3 as Code Interpreter

    Note over Agent: Each query may invoke multiple tools automatically

    User->>Agent: "Gift ideas for Adam's birthday"
    Agent->>FS2: Retrieve Adam's profile + gift history
    Agent->>Mem: Search past conversations about Adam
    FS2-->>Agent: Interests, past gifts
    Mem-->>Agent: Previous discussion context
    Agent-->>User: Personalised gift suggestions

    User->>Agent: "Find 2 more ideas online"
    Agent->>FS2: Re-fetch Adam's interests
    Agent->>Web2: Bing search with profile context
    Web2-->>Agent: Current products + prices
    Agent-->>User: 2 new ideas with real prices

    User->>Agent: "Calculate total gifts last year"
    Agent->>FS2: Fetch all gift records
    Agent->>CI3: Execute Python sum calculation
    CI3-->>Agent: Verified total
    Agent-->>User: Total = $209 (showing Python work)
```

---

## 8. Operate Tab — Monitoring

The **Operate tab** in Foundry is where you monitor and manage your deployed agents.

```mermaid
flowchart LR
    Op["📊 Operate Tab"] --> AL["Agent List\n(All agents in project)"]
    Op --> Metrics2["Performance Metrics\n(per agent)"]
    Op --> Register2["Register External Agent\n(containerized / hosted elsewhere)"]

    AL --> Filter["Filter by:\n- Project\n- All projects\n- Agent status"]
    Metrics2 --> Info["View:\n- Request counts\n- Latency\n- Tool usage"]

    style Op fill:#7c3aed,color:#fff
    style Register2 fill:#1e40af,color:#fff
```

### Key Features

| Feature | Description |
| --- | --- |
| **Agent Dashboard** | See all running agents, their status, and usage metrics |
| **Per-Project View** | Filter metrics to a single project or view all projects |
| **Register Agent** | Add an existing externally-hosted agent to the Foundry dashboard |
| **Containerize** | Wrap an existing agent in a container and register it for unified monitoring |

> **Use case for Register Agent:** If you already have an agent running on another platform or backend, you can register it in Foundry to see its performance on the same Foundry dashboard — without migrating the agent itself.

---

## 9. Docs Tab & Built-in AI Chatbot

The **Docs tab** provides documentation and a **built-in AI chatbot** that answers questions about Foundry itself.

```mermaid
flowchart LR
    User2["Developer"] --> DocTab["📖 Docs Tab"]
    DocTab --> Static["Static Documentation\n(Foundry guides)"]
    DocTab --> Chatbot["🤖 Built-in AI Chatbot\n(Ask questions about Foundry)"]

    Chatbot --> Q1["'What models are\navailable in my region?'"]
    Chatbot --> Q2["'How do I set up\nagentic RAG?'"]
    Chatbot --> Q3["'What is the difference\nbetween file search\nand Azure AI Search?'"]

    Q1 & Q2 & Q3 --> Ans["Real-time answers\nbased on Foundry docs"]

    style Chatbot fill:#059669,color:#fff
    style Ans fill:#0f172a,color:#fff
```

> **Practical tip:** If you're unsure where to go or what to do in Foundry, the built-in chatbot is a fast way to get contextual help — it searches the actual Foundry documentation to answer your questions.

---

## 10. Deployment Options

Once your agent is working in Foundry, you can deploy it through multiple channels:

```mermaid
flowchart TB
    Agent3["✅ Completed Agent\n(Gift Tracker)"]

    Pub1["📋 Copy API Endpoint\n+ Code Sample\n(Python / JS / C#)"]
    Pub2["🏢 Microsoft 365 Copilot\n(Publish as M365\nCopilot agent)"]
    Pub3["💬 Microsoft Teams\n(Publish as Teams bot)"]
    Pub4["🔗 Backend API\n(Integrate into\nyour own UI/app)"]
    Pub5["☁️ Azure App Service /\nAzure Container Apps\n(Host agent as API)"]

    Agent3 --> Pub1
    Agent3 --> Pub2
    Agent3 --> Pub3
    Agent3 --> Pub4
    Agent3 --> Pub5

    style Agent3 fill:#0f172a,color:#fff
    style Pub2 fill:#059669,color:#fff
    style Pub3 fill:#1e40af,color:#fff
```

| Deployment Path | How | Best For |
| --- | --- | --- |
| **M365 Copilot** | Foundry → Publish → M365 Copilot | Enterprise users already on Microsoft 365 |
| **Microsoft Teams** | Foundry → Publish → Teams | Internal team tool |
| **API Endpoint** | Use the auto-generated endpoint code | Custom web/mobile app |
| **Backend service** | Copy Python/JS/C# SDK code | Any custom backend |

---

## 11. Architecture Diagram

### Complete Gift Tracker Agent Architecture

```mermaid
flowchart TB
    User3["👤 User\n(Gift Planner)"]

    subgraph Foundry2["🏗️ Microsoft Foundry (ai.azure.com)"]
        Agent4["🤖 Gift Tracker Agent\n(GPT-4.1)"]
        SysPrompt["📋 System Instructions\n(Scope + behavior rules)"]
        Versioning["🔄 Version History"]
    end

    subgraph Tools["🛠️ Agent Tools"]
        FS3["📂 File Search\n(Family profiles, gift history\nin JSON files)"]
        WS3["🌐 Web Search\n(Bing — live gift ideas)"]
        CI4["🐍 Code Interpreter\n(Budget math, calculations)"]
        Mem3["🧠 Memory Store\n(Cross-session recall via\nchat summaries)"]
    end

    subgraph Azure["☁️ Azure Backend"]
        AIS3["Azure AI Search\n(Microsoft-managed)\n(Powers File Search)"]
        Embed2["text-embedding-3-small\n(Auto-vectorization)"]
        GPT4["GPT-4.1\n(Inference)"]
    end

    subgraph Deploy["🚀 Deployment"]
        M365["M365 Copilot"]
        Teams2["Microsoft Teams"]
        API2["API Endpoint\n(Python/JS/C#)"]
    end

    User3 <--> Agent4
    Agent4 --> SysPrompt
    Agent4 --> FS3
    Agent4 --> WS3
    Agent4 --> CI4
    Agent4 --> Mem3
    FS3 --> AIS3
    AIS3 --> Embed2
    Agent4 --> GPT4
    Agent4 --> Deploy

    style Agent4 fill:#0f172a,color:#fff
    style AIS3 fill:#1e40af,color:#fff
    style Embed2 fill:#7c3aed,color:#fff
    style GPT4 fill:#059669,color:#fff
    style Deploy fill:#374151,color:#fff
```

---

## 12. Interview Quick Reference

### Core Concepts from This Video

**Q: What is Microsoft Foundry and how does it differ from Azure AI Studio?**

> Microsoft Foundry (ai.azure.com) is the evolution of Azure AI Studio — the unified enterprise portal for building, testing, and monitoring Azure AI agents. It organises work into **projects**, each backed by an Azure Resource Group, and auto-provisions models like GPT-4.1 and `text-embedding-3-small` on project creation.

**Q: What is the difference between File Search and Azure AI Search for agents?**

> **File Search** is a simplified, Microsoft-managed RAG tool ideal for quickly uploading documents (PDF, JSON, DOCX) to give an agent a knowledge base. It uses a **Microsoft-managed Azure AI Search** resource behind the scenes. **Azure AI Search** (self-provisioned) should be used when your data lives in Blob Storage, SQL, or Cosmos DB; when you need large-scale indexing; or when you need custom hybrid search configurations.

**Q: How does Memory work in Azure AI Agents?**

> Memory stores **summaries of past conversations** in a vector store. When a new conversation starts, the agent semantically searches these summaries for relevant context. This enables **cross-session continuity** — the agent can remember which family member you discussed in a previous session without you repeating yourself.

**Q: What is Code Interpreter used for?**

> Code Interpreter runs a **Python sandbox** inside the agent's reasoning loop. It is used for any task requiring deterministic computation — budget calculations, data analysis, showing mathematical work step-by-step. This avoids LLM hallucination on math since the code is actually executed.

**Q: What are the four main tools available to an Azure AI Agent?**

| Tool | What It Does |
| --- | --- |
| **File Search** | RAG over uploaded documents via managed Azure AI Search |
| **Web Search** | Real-time Bing search for current information |
| **Code Interpreter** | Python execution sandbox for accurate computation |
| **Memory** | Cross-session vector-based recall of past conversations |

**Q: How do you deploy an Azure AI Agent built in Foundry?**

> From the Foundry Build tab, you can: (1) **Publish to M365 Copilot** as a Copilot agent, (2) **Publish to Microsoft Teams** as a bot, (3) **Copy the API endpoint** code (Python/JS/C#) for integration into any custom backend, or (4) **Register an external agent** in the Operate tab for unified monitoring.

**Q: What is the Operate tab for?**

> The Operate tab is the **monitoring dashboard** for your deployed agents. You can view performance metrics (request count, latency, tool usage), filter by project, and register externally-hosted agents so they appear in the same Foundry dashboard.

### Decision Guide — Which Tool to Add?

```mermaid
flowchart TD
    START(["🤖 Configure Your Agent"])

    NeedK{{"Agent needs\nprivate knowledge?"}}
    NeedRT{{"Need real-time\nor web data?"}}
    NeedMath{{"Agent needs to\ndo calculations?"}}
    NeedMem{{"Need to remember\npast conversations?"}}

    FS4["✅ Add File Search\n(or Azure AI Search for\nlarge-scale data)"]
    WS4["✅ Add Web Search\n(Bing API)"]
    CI5["✅ Add Code Interpreter\n(Python sandbox)"]
    Mem4["✅ Add Memory Store\n(vector summary store)"]

    START --> NeedK
    NeedK -->|Yes| FS4
    NeedK -->|No / Next| NeedRT
    NeedRT -->|Yes| WS4
    NeedRT -->|No / Next| NeedMath
    NeedMath -->|Yes| CI5
    NeedMath -->|No / Next| NeedMem
    NeedMem -->|Yes| Mem4

    style START fill:#0f172a,color:#fff
    style FS4 fill:#1e40af,color:#fff
    style WS4 fill:#059669,color:#fff
    style CI5 fill:#7c3aed,color:#fff
    style Mem4 fill:#dc2626,color:#fff
```

---

*Last updated: June 2026 | Microsoft Foundry Portal — ai.azure.com*

---

## Source: `deduplication_original_backup_20260705_012106\Semantic-Kernel-AI-Agent-Development.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Learn Live: Develop an AI Agent with Semantic Kernel

> **Source:** [YouTube – Learn Live: Develop an AI agent with Semantic Kernel](https://www.youtube.com/watch?v=ySsiPmYXUTY&t=261s)\
****Platform:** Microsoft Learn Live / Microsoft Reactor\
****Topic:** Building AI Agents using Azure AI Foundry + Semantic Kernel SDK\
****Languages Covered:** Python, C#, Java

---

## 📋 Table of Contents

 1. [Overview](#overview)
 2. [What Is Semantic Kernel?](#what-is-semantic-kernel)
 3. [Core Architecture](#core-architecture)
 4. [Key Components](#key-components)
    - [The Kernel](#1-the-kernel)
    - [AI Service Connectors](#2-ai-service-connectors)
    - [Plugins & Functions](#3-plugins--functions)
    - [Memory & Vector Storage](#4-memory--vector-storage)
    - [Prompt Templates](#5-prompt-templates)
 5. [Azure AI Agent Service](#azure-ai-agent-service)
 6. [Building Your First AI Agent](#building-your-first-ai-agent)
    - [Environment Setup](#environment-setup)
    - [Creating the Kernel](#creating-the-kernel)
    - [Creating an Agent](#creating-an-agent)
    - [Managing Threads & Conversations](#managing-threads--conversations)
 7. [Plugins & Tool Calling](#plugins--tool-calling)
 8. [Multi-Agent Collaboration](#multi-agent-collaboration)
 9. [Key Concepts Summary Table](#key-concepts-summary-table)
10. [Architecture Flow Diagram](#architecture-flow-diagram)
11. [Code Examples](#code-examples)
12. [Best Practices](#best-practices)
13. [Learning Resources](#learning-resources)

---

## Overview

This session is part of the **Microsoft Learn Live** series and covers how to build intelligent AI agents using the **Semantic Kernel SDK** integrated with **Azure AI Foundry** (formerly Azure AI Studio).

The session walks through:

- What Semantic Kernel is and why it matters for AI agent development
- Core building blocks: Kernel, Plugins, Memory, Connectors
- How to use **Azure AI Agent Service** to create and manage agents
- Managing multi-turn conversation threads
- Enabling multi-agent collaboration using `AgentGroupChat`
- Practical, hands-on coding demonstrations

---

## What Is Semantic Kernel?

**Semantic Kernel (SK)** is an **open-source, lightweight SDK** maintained by Microsoft that acts as an **orchestration middleware** between your application code and Large Language Models (LLMs).

### Why Semantic Kernel?

| Problem | How Semantic Kernel Solves It |
| --- | --- |
| Tight coupling to one AI provider | Model-agnostic connector system – swap OpenAI for Mistral without rewriting code |
| No structure for LLM tool use | First-class function/plugin system with automatic function calling |
| No memory or context management | Built-in memory connectors for RAG and persistent context |
| Complexity of multi-agent systems | `AgentGroupChat` orchestration for agent collaboration |
| Production readiness | Observability, telemetry, and enterprise security hooks |

### Core Philosophy

```mermaid
flowchart LR
    A["🖥️ Code"] --> K["⚙️ Semantic Kernel"]
    B["🤖 AI Models"] --> K
    C["🧠 Memory"] --> K
    D["🔧 Plugins"] --> K
    K --> E["✨ Intelligent Agent"]
```

Semantic Kernel treats AI as a **first-class citizen** in software development – not an afterthought.

---

## Core Architecture

```mermaid
flowchart TD
    App(["🖥️ Your Application"])
    SK["⚙️ Semantic Kernel\n(Orchestrator Core)"]
    P["🔧 Plugins\n(Tools)"]
    M["🧠 Memory\n(RAG)"]
    C["🔌 Connectors\n(AI / Data)"]
    AI["🤖 AI Models & Services\nAzure OpenAI · OpenAI · Mistral · Llama · Claude"]

    App --> SK
    SK --> P
    SK --> M
    SK --> C
    P --> AI
    M --> AI
    C --> AI

    style App fill:#0078D4,color:#fff,stroke:none
    style SK fill:#5C2D91,color:#fff,stroke:none
    style P fill:#107C10,color:#fff,stroke:none
    style M fill:#D83B01,color:#fff,stroke:none
    style C fill:#008575,color:#fff,stroke:none
    style AI fill:#1b1b2f,color:#fff,stroke:#0078D4,stroke-width:2px
```

---

## Key Components

### 1. The Kernel

The **Kernel** is the central hub – the dependency injection container of Semantic Kernel. Every interaction flows through it.

- Manages the lifecycle of AI services
- Routes requests to the appropriate model or plugin
- Handles context and invocation pipelines

```python
# Python Example
from semantic_kernel import Kernel

kernel = Kernel()
```

```csharp
// C# Example
var kernel = Kernel.CreateBuilder()
    .AddAzureOpenAIChatCompletion(
        deploymentName: "gpt-4o",
        endpoint: "https://<your-resource>.openai.azure.com/",
        apiKey: "<your-api-key>")
    .Build();
```

---

### 2. AI Service Connectors

Connectors provide a **unified interface** to various AI providers. You swap providers without changing your agent logic.

| Connector | Description |
| --- | --- |
| `AzureOpenAIChatCompletion` | Azure-hosted GPT-4o, GPT-4, etc. |
| `OpenAIChatCompletion` | Direct OpenAI models |
| `AzureAIInferenceChatCompletion` | Models via Azure AI Foundry inference |
| `OllamaChatCompletion` | Locally hosted models (Llama, Mistral) |
| `HuggingFaceChatCompletion` | Open-source models via HuggingFace |

---

### 3. Plugins & Functions

**Plugins** are collections of **functions** that extend what the AI can do. They are the "tools" an agent can call.

There are two types of functions:

| Type | Description | Example |
| --- | --- | --- |
| **Native Functions** | Regular code methods decorated as SK functions | Fetch weather, call a database, send email |
| **Semantic Functions** | Prompt templates that call an LLM | Summarize text, translate language, classify content |

#### How Function Calling Works

```mermaid
sequenceDiagram
    participant U as 👤 User
    participant K as ⚙️ Kernel
    participant P as 🔧 WeatherPlugin
    participant L as 🤖 LLM

    U->>K: "What's the weather in London?"
    K->>L: Analyze intent + available tools
    L-->>K: Tool call → GetWeather("London")
    K->>P: Execute GetWeather("London")
    P-->>K: "22°C, sunny"
    K->>L: Append result to context
    L-->>K: Final natural language response
    K-->>U: "The weather in London is 22°C and sunny!"
```

#### Defining a Native Function (Python)

```python
from semantic_kernel.functions import kernel_function

class WeatherPlugin:
    @kernel_function(
        name="GetWeather",
        description="Gets the current weather for a given city"
    )
    def get_weather(self, city: str) -> str:
        # Actual API call logic here
        return f"The weather in {city} is 22°C and sunny."
```

#### Defining a Native Function (C#)

```csharp
public class WeatherPlugin
{
    [KernelFunction("GetWeather")]
    [Description("Gets the current weather for a given city")]
    public string GetWeather(string city)
    {
        // API call logic
        return $"The weather in {city} is 22°C and sunny.";
    }
}
```

---

### 4. Memory & Vector Storage

**Memory connectors** allow agents to retrieve relevant information from a vector database — enabling **Retrieval-Augmented Generation (RAG)**.

```mermaid
flowchart LR
    Q(["❓ User Query"])
    E["📐 Embedding\nModel"]
    VS["🗄️ Vector Store\nAzure AI Search / Qdrant"]
    RC["📄 Relevant\nChunks"]
    CTX["📋 Context\nAssembly"]
    LLM["🤖 LLM"]
    R(["✅ Grounded Response"])

    Q --> E
    E -->|"similarity search"| VS
    VS --> RC
    RC --> CTX
    Q --> CTX
    CTX --> LLM
    LLM --> R

    style Q fill:#0078D4,color:#fff,stroke:none
    style R fill:#107C10,color:#fff,stroke:none
    style VS fill:#5C2D91,color:#fff,stroke:none
    style LLM fill:#D83B01,color:#fff,stroke:none
```

#### Supported Vector Stores

| Store | Use Case |
| --- | --- |
| **Azure AI Search** | Enterprise-scale semantic + keyword hybrid search |
| **Qdrant** | High-performance open-source vector DB |
| **Pinecone** | Managed cloud vector DB |
| **Chroma** | Local development and testing |
| **In-Memory** | Prototyping, testing |
| **Azure Cosmos DB** | Multi-model DB with vector support |

---

### 5. Prompt Templates

Semantic Kernel supports **parameterized prompt templates** with variable substitution and function calls embedded directly in the prompt.

```
You are a helpful assistant.

{{$history}}

User: {{$user_input}}

Available tools: {{$tools}}

Respond concisely and accurately.
```

---

## Azure AI Agent Service

**Azure AI Agent Service** is a fully managed, cloud-hosted service within **Azure AI Foundry** that runs stateful AI agents with built-in:

- 🔒 **Authentication** via Azure Identity (RBAC-based)
- 💾 **Thread Management** (persistent conversation history)
- 🔧 **Tool Integration** (Bing, Azure AI Search, code interpreter, custom functions)
- 📊 **Observability & Tracing**

### How It Relates to Semantic Kernel

```mermaid
flowchart TD
    subgraph Foundry ["☁️ Azure AI Foundry"]
        direction TB
        AIAS["🛡️ Azure AI Agent Service\n────────────────────\n• Manages agent state\n• Stores conversation threads\n• Executes tool runs\n• Auth & RBAC security"]
    end

    SK["⚙️ Semantic Kernel SDK\nAzureAIAgent class"]
    App(["🖥️ Your Application"])

    App -->|"invoke / send message"| SK
    SK <-->|"REST API"| AIAS

    style Foundry fill:#EFF6FC,stroke:#0078D4,stroke-width:2px
    style AIAS fill:#0078D4,color:#fff,stroke:none
    style SK fill:#5C2D91,color:#fff,stroke:none
    style App fill:#107C10,color:#fff,stroke:none
```

The `AzureAIAgent` class in Semantic Kernel **wraps** the Azure AI Agent Service REST API, giving you a Pythonic/C# developer experience.

---

## Building Your First AI Agent

### Environment Setup

#### Prerequisites

- Azure subscription with AI Foundry project created
- Python 3.10+ or .NET 8+
- Azure CLI authenticated (`az login`)

#### Python Setup

```bash
pip install semantic-kernel azure-identity
```

#### C# Setup

```bash
dotnet add package Microsoft.SemanticKernel
dotnet add package Microsoft.SemanticKernel.Agents.AzureAI
dotnet add package Azure.Identity
```

#### Configuration (`.env` or `appsettings.json`)

```env
AZURE_AI_FOUNDRY_ENDPOINT=https://<your-project>.services.ai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-4o
```

---

### Creating the Kernel

```python
# Python
import os
from azure.identity import DefaultAzureCredential
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.azure_ai_inference import AzureAIInferenceChatCompletion

kernel = Kernel()

kernel.add_service(
    AzureAIInferenceChatCompletion(
        ai_model_id="gpt-4o",
        endpoint=os.environ["AZURE_AI_FOUNDRY_ENDPOINT"],
        credential=DefaultAzureCredential()
    )
)
```

```csharp
// C#
var kernel = Kernel.CreateBuilder()
    .AddAzureOpenAIChatCompletion(
        deploymentName: "gpt-4o",
        endpoint: Environment.GetEnvironmentVariable("AZURE_AI_FOUNDRY_ENDPOINT"),
        credential: new DefaultAzureCredential())
    .Build();
```

---

### Creating an Agent

```python
# Python – Creating an Azure AI Agent
from semantic_kernel.agents import AzureAIAgent, AzureAIAgentSettings

async with (
    AzureAIAgent.create_client(credential=DefaultAzureCredential()) as client
):
    agent_definition = await client.agents.create(
        model="gpt-4o",
        name="TravelAgent",
        instructions="""
            You are a helpful travel assistant.
            Help users plan trips, book flights, and find hotels.
            Always ask for travel dates and budget.
        """
    )

    agent = AzureAIAgent(
        client=client,
        definition=agent_definition
    )
```

```csharp
// C#
AzureAIAgentSettings settings = new()
{
    Endpoint = new Uri(Environment.GetEnvironmentVariable("AZURE_AI_FOUNDRY_ENDPOINT")),
};

AzureAIAgent agent = await AzureAIAgent.CreateAsync(
    kernel: kernel,
    settings: settings,
    name: "TravelAgent",
    instructions: "You are a helpful travel assistant."
);
```

---

### Managing Threads & Conversations

**Threads** represent a single conversation session. They store the message history server-side in Azure AI Agent Service.

```python
# Python – Thread Management
async with AzureAIAgent.create_client(credential=DefaultAzureCredential()) as client:
    
    # Create a conversation thread
    thread = await client.agents.create_thread()
    
    try:
        # Send messages and get responses
        async for response in agent.invoke(
            thread_id=thread.id,
            messages="Plan a 5-day trip to Paris on a budget of $2000"
        ):
            print(response.content)
    finally:
        # Clean up thread when done
        await client.agents.delete_thread(thread.id)
```

#### Thread Lifecycle

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Created : create_thread()
    Created --> Active : send message
    Active --> ToolExecution : LLM requests tool
    ToolExecution --> Active : tool result returned
    Active --> Active : user sends next message
    Active --> Deleted : delete_thread()
    Deleted --> [*]

    note right of ToolExecution
        Plugins fire automatically
        Results appended to context
    end note
    note right of Created
        Thread ID stored
        server-side in
        Azure AI Agent Service
    end note
```

---

## Plugins & Tool Calling

### Registering Plugins with an Agent

```python
# Python – Adding Plugins to an Agent
from semantic_kernel.agents import AzureAIAgent

class ItineraryPlugin:
    @kernel_function(description="Creates a daily travel itinerary")
    def create_itinerary(self, destination: str, days: int, budget: float) -> str:
        return f"Day 1: Arrive in {destination}. Budget per day: ${budget/days:.0f}"
    
    @kernel_function(description="Finds hotels in a city within a budget")
    def find_hotels(self, city: str, max_price_per_night: float) -> str:
        return f"Found 3 hotels in {city} under ${max_price_per_night}/night"

# Register plugins on the kernel
kernel.add_plugin(ItineraryPlugin(), plugin_name="Itinerary")

# The agent will automatically call these functions when appropriate
```

### Automatic Function Calling Flow

```mermaid
sequenceDiagram
    participant U as 👤 User
    participant A as 🤖 Agent
    participant K as ⚙️ Kernel
    participant IP as 🔧 ItineraryPlugin

    U->>A: "Find hotels in Rome under $150/night"
    A->>K: Process intent with available plugins
    K->>A: Tool call → find_hotels(city="Rome", max_price=150)
    A->>IP: find_hotels(city="Rome", max_price_per_night=150)
    IP-->>A: "Found 3 hotels in Rome under $150/night"
    A->>K: Append tool result to context
    K-->>A: Generate final response
    A-->>U: "Great news! I found 3 hotels in Rome under $150/night. Here are your options..."
```

### Built-in Azure Tools Available

| Tool | Capability |
| --- | --- |
| **Bing Grounding** | Real-time web search within agent responses |
| **Azure AI Search** | Enterprise document retrieval |
| **Code Interpreter** | Execute Python code, generate charts |
| **File Search** | Search through uploaded documents |
| **Custom Functions** | Any native function you write |

---

## Multi-Agent Collaboration

### AgentGroupChat

`AgentGroupChat` enables multiple specialized agents to work together to solve a problem – each agent brings a different capability or perspective.

```mermaid
flowchart TD
    U(["👤 User Request"])
    GC["🗣️ AgentGroupChat\nOrchestrator"]
    TS["🛑 Termination Strategy\n(max turns · keyword · custom logic)"]

    subgraph Agents ["Specialized Agents"]
        PA["📋 Planner Agent"]
        RA["🔍 Researcher Agent"]
        WA["✍️ Writer Agent"]
    end

    R(["✅ Final Response to User"])

    U --> GC
    GC --> Agents
    PA <-->|"collaborate"| RA
    RA <-->|"collaborate"| WA
    WA <-->|"collaborate"| PA
    Agents --> TS
    TS -->|"not done yet"| GC
    TS -->|"done"| R

    style U fill:#0078D4,color:#fff,stroke:none
    style GC fill:#5C2D91,color:#fff,stroke:none
    style TS fill:#D83B01,color:#fff,stroke:none
    style R fill:#107C10,color:#fff,stroke:none
    style Agents fill:#EFF6FC,stroke:#5C2D91,stroke-width:2px
    style PA fill:#5C2D91,color:#fff,stroke:none
    style RA fill:#5C2D91,color:#fff,stroke:none
    style WA fill:#5C2D91,color:#fff,stroke:none
```

### Example Use Cases for Multi-Agent Systems

| Pattern | Agents Involved | Use Case |
| --- | --- | --- |
| **Writer + Critic** | ContentAgent + ReviewAgent | Generate and review marketing copy |
| **Planner + Executor** | PlanAgent + CodeAgent | Plan and implement software features |
| **Researcher + Synthesizer** | SearchAgent + SummaryAgent | Research topics and produce reports |
| **Debater pattern** | ExpertA + ExpertB + Moderator | Validate AI decisions by debate |

### Code: Setting Up AgentGroupChat (Python)

```python
from semantic_kernel.agents import AgentGroupChat, AzureAIAgent
from semantic_kernel.agents.strategies import TerminationStrategy

# Define termination: stop after 10 turns or when "DONE" is in the response
class SimpleTermination(TerminationStrategy):
    async def should_terminate(self, agent, history):
        return len(history) > 10 or "DONE" in history[-1].content

# Create agents
planner = AzureAIAgent(...)  # Planning agent
researcher = AzureAIAgent(...)  # Research agent

# Create group chat
group_chat = AgentGroupChat(
    agents=[planner, researcher],
    termination_strategy=SimpleTermination()
)

# Run the collaboration
async for message in group_chat.invoke(
    messages="Research and summarize the latest trends in quantum computing"
):
    print(f"[{message.author_name}]: {message.content}")
```

---

## Key Concepts Summary Table

| Concept | Description | Analogy |
| --- | --- | --- |
| **Kernel** | Central orchestrator managing all components | Like a DI container / application host |
| **Plugin** | A named collection of functions | Like a NuGet package / Python module |
| **Function** | An individual capability the AI can invoke | Like a REST API endpoint |
| **Connector** | Bridge to an AI service or data store | Like a database driver |
| **Thread** | A stateful conversation session | Like a chat history record |
| **Agent** | An AI entity with instructions and tools | Like a specialized employee |
| **AgentGroupChat** | Multiple agents collaborating together | Like a team meeting |
| **Memory** | Persistent context via vector search | Like a knowledge base |
| **Prompt Template** | Reusable, parameterized prompt | Like an HTML template |

---

## Architecture Flow Diagram

### Single Agent — Complete Lifecycle

```mermaid
flowchart TD
    U(["👤 User Input"])

    subgraph SK ["⚙️ Semantic Kernel"]
        direction TB
        S1["1️⃣ Parse user intent"]
        S2["2️⃣ Select plugins / tools"]
        S3["3️⃣ Auto function calling"]
        S4["4️⃣ Retrieve memory (RAG)"]
        S5["5️⃣ Build complete LLM context"]
        S6["6️⃣ Call Azure OpenAI / AI model"]
        S7["7️⃣ Return structured response"]
        S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7
    end

    subgraph AIAS ["☁️ Azure AI Agent Service"]
        direction TB
        T1["💾 Stores thread history"]
        T2["🔧 Manages tool execution"]
        T3["🔒 Handles auth & security"]
    end

    RES(["📤 Response to User"])

    U --> SK
    SK <-->|"thread state / tool runs"| AIAS
    SK --> RES

    style U fill:#0078D4,color:#fff,stroke:none
    style RES fill:#107C10,color:#fff,stroke:none
    style SK fill:#EFF6FC,stroke:#5C2D91,stroke-width:2px
    style AIAS fill:#FFF4CE,stroke:#D83B01,stroke-width:2px
    style S1 fill:#5C2D91,color:#fff,stroke:none
    style S2 fill:#5C2D91,color:#fff,stroke:none
    style S3 fill:#5C2D91,color:#fff,stroke:none
    style S4 fill:#5C2D91,color:#fff,stroke:none
    style S5 fill:#5C2D91,color:#fff,stroke:none
    style S6 fill:#5C2D91,color:#fff,stroke:none
    style S7 fill:#5C2D91,color:#fff,stroke:none
    style T1 fill:#D83B01,color:#fff,stroke:none
    style T2 fill:#D83B01,color:#fff,stroke:none
    style T3 fill:#D83B01,color:#fff,stroke:none
```

---

## Code Examples

### Complete End-to-End Agent (Python)

```python
import asyncio
import os
from azure.identity import DefaultAzureCredential
from semantic_kernel import Kernel
from semantic_kernel.agents import AzureAIAgent
from semantic_kernel.functions import kernel_function

# --- 1. Define a Plugin ---
class MathPlugin:
    @kernel_function(description="Adds two numbers together")
    def add(self, a: float, b: float) -> float:
        return a + b

    @kernel_function(description="Multiplies two numbers")
    def multiply(self, a: float, b: float) -> float:
        return a * b

# --- 2. Setup Kernel with Plugin ---
kernel = Kernel()
kernel.add_plugin(MathPlugin(), plugin_name="Math")

# --- 3. Create & Use Agent ---
async def main():
    async with AzureAIAgent.create_client(
        credential=DefaultAzureCredential()
    ) as client:
        
        # Create agent definition in Azure
        agent_definition = await client.agents.create(
            model="gpt-4o",
            name="MathAssistant",
            instructions="You are a math assistant. Use the available tools to solve math problems."
        )
        
        # Wrap with SK AzureAIAgent
        agent = AzureAIAgent(
            client=client,
            definition=agent_definition,
            kernel=kernel
        )
        
        # Create a conversation thread
        thread = await client.agents.create_thread()
        
        try:
            # Interact with the agent
            async for response in agent.invoke(
                thread_id=thread.id,
                messages="What is 42 multiplied by 7, then add 15?"
            ):
                print(f"Agent: {response.content}")
        finally:
            # Cleanup
            await client.agents.delete_thread(thread.id)
            await client.agents.delete(agent_definition.id)

asyncio.run(main())
```

### Complete End-to-End Agent (C#)

```csharp
using Azure.Identity;
using Microsoft.SemanticKernel;
using Microsoft.SemanticKernel.Agents;
using Microsoft.SemanticKernel.Agents.AzureAI;
using System.ComponentModel;

// 1. Define Plugin
public class MathPlugin
{
    [KernelFunction("Add")]
    [Description("Adds two numbers together")]
    public double Add(double a, double b) => a + b;

    [KernelFunction("Multiply")]
    [Description("Multiplies two numbers")]
    public double Multiply(double a, double b) => a * b;
}

// 2. Main program
var credential = new DefaultAzureCredential();
var endpoint = new Uri(Environment.GetEnvironmentVariable("AZURE_AI_FOUNDRY_ENDPOINT")!);

// Build kernel with plugin
var kernel = Kernel.CreateBuilder()
    .AddAzureOpenAIChatCompletion("gpt-4o", endpoint.ToString(), credential)
    .Build();
kernel.Plugins.AddFromType<MathPlugin>();

// 3. Create Agent
AzureAIAgentSettings settings = new() { Endpoint = endpoint };

AzureAIAgent agent = await AzureAIAgent.CreateAsync(
    kernel: kernel,
    settings: settings,
    name: "MathAssistant",
    instructions: "You are a math assistant. Use the available tools to solve problems."
);

// 4. Create Thread and Chat
AgentThread thread = await agent.CreateThreadAsync();

try
{
    await foreach (var response in agent.InvokeAsync(
        thread.Id,
        "What is 42 multiplied by 7, then add 15?"))
    {
        Console.WriteLine($"Agent: {response.Content}");
    }
}
finally
{
    await thread.DeleteAsync();
    await agent.DeleteAsync();
}
```

---

## Best Practices

### Agent Design

- ✅ Give agents **clear, specific instructions** – ambiguous instructions lead to unpredictable behavior
- ✅ Use **descriptive function names and descriptions** so the LLM can select the right tool
- ✅ **Limit agent scope** – specialized agents outperform generalist ones
- ✅ Always **clean up threads** after conversations end to avoid cost accumulation
- ❌ Don't put all capabilities in a single agent – use multi-agent patterns instead

### Plugin Development

- ✅ Keep function descriptions **concise but informative** (the LLM reads them)
- ✅ Functions should have **clear return types** – avoid unstructured text where possible
- ✅ **Validate inputs** inside functions – the LLM may call with unexpected arguments
- ✅ Make functions **idempotent** where possible for reliability

### Production Readiness

- ✅ Use `DefaultAzureCredential` for authentication – never hardcode API keys
- ✅ Enable **telemetry** with Application Insights for agent observability
- ✅ Implement **retry logic** – LLM calls can fail transiently
- ✅ Set **max token limits** to control cost
- ✅ Use **structured logging** to trace agent decisions

### Cost Optimization

- ✅ Use `gpt-4o-mini` for simple classification/extraction tasks
- ✅ Reserve `gpt-4o` for complex reasoning
- ✅ Cache frequently used plugin results
- ✅ Keep conversation threads short – long history = higher token cost

---

## Learning Resources

| Resource | Link | Type |
| --- | --- | --- |
| Semantic Kernel Overview | [learn.microsoft.com/semantic-kernel](https://learn.microsoft.com/en-us/semantic-kernel/overview/) | Official Docs |
| Azure AI Agent Service Docs | [learn.microsoft.com/azure/ai-services/agents](https://learn.microsoft.com/en-us/azure/ai-services/agents/overview) | Official Docs |
| Semantic Kernel GitHub | [github.com/microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) | Code Samples |
| SK Cookbook | [github.com/microsoft/SemanticKernelCookBook](https://github.com/microsoft/SemanticKernelCookBook) | Tutorials |
| Azure AI Foundry Portal | [ai.azure.com](https://ai.azure.com) | Platform |
| Microsoft Reactor Sessions | [developer.microsoft.com/reactor](https://developer.microsoft.com/en-us/reactor/) | Live Training |

---

## Interview-Ready Talking Points

### "What is Semantic Kernel and how does it differ from LangChain?"

> Semantic Kernel is Microsoft's open-source SDK for orchestrating LLMs with application code. Like LangChain, it provides abstractions for prompts, memory, and tools — but SK has stronger first-class support for Microsoft Azure services, a more mature C# SDK, built-in enterprise security patterns, and tighter integration with Azure AI Foundry for managed agent hosting.

### "How does automatic function calling work?"

> When you register plugins with a kernel, Semantic Kernel exposes the function signatures and descriptions to the LLM. When the LLM determines a function is needed to answer a question, it emits a structured "tool call" in its response. Semantic Kernel intercepts this, executes the actual function, appends the result to the conversation, and calls the LLM again — all transparently.

### "What problem does AgentGroupChat solve?"

> Complex workflows often require different types of expertise. AgentGroupChat lets you define specialized agents (e.g., a researcher, a coder, a reviewer) and orchestrate them to collaborate on a task. Each agent can see what the others said and respond accordingly, with a termination strategy deciding when the group has reached a satisfactory result.

### "How are Azure AI Agent Service threads different from just storing chat history yourself?"

> Azure AI Agent Service manages threads server-side — they persist between calls, support file attachments, handle tool-run lifecycle (including retry and failure tracking), and store results securely in your Azure tenant. You don't need to implement your own history store, serialization, or concurrency handling.

---

*Last Updated: June 2026 | Based on Learn Live: Develop an AI agent with Semantic Kernel*

---

## Source: `Defense-in-Depth-AI-Agents-Guardrails.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Defense in Depth for AI Agents — Layered Guardrails Architecture

> **Source:** [YouTube — Defense in Depth for AI Agents Explained | Layered Guardrails Architecture in 3 Minutes](https://www.youtube.com/watch?v=bp6WYplc-Ew)**Reference:** [Microsoft Security Blog — Defense in depth for autonomous AI agents (May 2026)](https://www.microsoft.com/en-us/security/blog/2026/05/14/defense-in-depth-autonomous-ai-agents/)**Topic:** AI Security, Agentic AI, Guardrails, Zero Trust, HITL, Least Privilege, Agent Identity **Key Claim:** "Secure agentic AI is not a model property — it is an architecture choice."

---

## Table of Contents

 1. [Overview](#1-overview)
 2. [Problem Statement](#2-problem-statement)
 3. [Core Concepts](#3-core-concepts)
 4. [Architecture — Four-Layer Security Model](#4-architecture--four-layer-security-model)
 5. [Key Components](#5-key-components)
 6. [How It Works — Step by Step](#6-how-it-works--step-by-step)
 7. [Comparison Table](#7-comparison-table)
 8. [Code Examples](#8-code-examples)
 9. [Threat Model Reference](#9-threat-model-reference)
10. [Best Practices](#10-best-practices)
11. [Interview Talking Points](#11-interview-talking-points)
12. [Learning Resources](#12-learning-resources)

---

## 1. Overview

Defense in Depth for AI Agents is a layered security architecture that protects autonomous AI systems across four independent planes: the model itself, runtime safety systems, the application design, and user-facing transparency. Unlike traditional software security, agentic AI systems introduce new threat classes — agent hijacking, intent breaking, and supply chain compromise — that require overlapping controls at every level. The core insight is that a capable model is not a safe agent; safety is an architectural decision made by builders, not a property inherited from the model. The teams shipping production agents in 2026 are not those with the smartest models but those whose agents structurally cannot take the wrong action even when instructed to.

---

## 2. Problem Statement

Agentic AI systems move beyond content generation to invoke tools, modify data, trigger workflows, and operate with increasing autonomy across enterprise systems. This autonomy fundamentally changes the threat surface.

### Why Traditional Software Security Is Insufficient

| Problem | Agentic Amplification |
| --- | --- |
| Over-permissioned service accounts | Agent inherits permissions → single prompt hijack = full blast radius |
| SQL injection / command injection | Prompt injection achieves same effect with natural language |
| Missing audit trails | Agents take multi-step autonomous actions across systems — hard to trace |
| Privilege escalation | Agent can be instructed to request broader permissions at runtime |
| Third-party library risks | Agent tools are third-party code executed with agent's identity |

> **Key Insight:** "Any weakness in permissions, data protection, or access control that exists today is amplified when an agent is added to the system."

### Five New Threat Classes Specific to Agentic AI

| Threat | Description |
| --- | --- |
| **Agent Hijacking** | Adversarial prompts redirect agent to attacker-controlled goals |
| **Intent Breaking** | Model reasons its way out of required constraints or oversight |
| **Sensitive Data Leakage** | Agent exfiltrates data through tool calls or generated outputs |
| **Supply Chain Compromise** | Malicious instructions embedded in tools, APIs, or retrieved documents |
| **Inappropriate Reliance** | Users or systems over-trust agent outputs without verification |

---

## 3. Core Concepts

### Defense in Depth

A security strategy using multiple independent, overlapping layers of protection so that failure of any single layer does not result in a system compromise. Applied to AI agents: each layer assumes the previous one may be breached and still holds independently.

### Agentic AI

AI systems that autonomously invoke tools, modify external state, trigger workflows, and chain multi-step reasoning without explicit human instruction at each step.

### Guardrails

Deterministic or semi-deterministic controls placed around an AI model to enforce behavioral constraints — covering input validation, output filtering, tool-use restrictions, and escalation triggers.

### Human-in-the-Loop (HITL)

A structural design pattern where specific agent actions or decisions are deterministically routed to human review before execution. Critically, HITL must be enforced by the application layer (code), not delegated to the model's probabilistic reasoning.

### Least Privilege

A zero-trust principle applied to agents: no actions are permitted by default. Every tool call, data access, and system integration requires deliberate, scoped authorization. Prefer task-bound permissions over persistent broad grants.

### Agent Identity

A unique, verifiable identity assigned to each agent instance — separate from the user's identity — enabling permission scoping, lifecycle management, accountability logging, and meaningful observability at the agent level.

### Probabilistic vs. Deterministic Controls

| Type | Examples | Limitation |
| --- | --- | --- |
| Probabilistic | Model refusals, RLHF alignment, LLM-based semantic judges | Can be bypassed by adversarial prompts |
| Deterministic | Code-enforced HITL, allowlists, IAM policies, schema validation | Cannot reason — must be explicitly coded |

The application layer is the only fully deterministic layer that builders control.

---

## 4. Architecture — Four-Layer Security Model

```mermaid
flowchart TD
    User(["👤 User / External System"])
    
    subgraph L4 ["Layer 4 — Positioning Layer"]
        POS["Transparency Documentation\nUI/UX Disclosure\nCapability Scope Communication"]
    end

    subgraph L3 ["Layer 3 — Application Layer (Decisive)"]
        APP1["Agent Microservice Design\n(Isolated Permissions + Narrow Scope)"]
        APP2["Least Privilege Enforcement\n(Zero-Trust Tool Authorization)"]
        APP3["Deterministic HITL\n(Code-enforced Escalation Triggers)"]
        APP4["Agent Identity Management\n(Unique Identity per Agent Instance)"]
        APP1 & APP2 & APP3 & APP4
    end

    subgraph L2 ["Layer 2 — Safety System Layer"]
        SS1["Input Validation & Sanitization"]
        SS2["Output Filtering & Content Moderation"]
        SS3["Tool-Use Guardrails"]
        SS4["Logging & Observability"]
        SS1 & SS2 & SS3 & SS4
    end

    subgraph L1 ["Layer 1 — Model Layer"]
        MOD["RLHF / Constitutional AI Alignment\nAdversarial Training\nRefusal Behaviors\nFine-tuning Constraints"]
    end

    User --> L4 --> L3 --> L2 --> L1

    classDef decisive fill:#0078D4,color:#fff,stroke:none
    classDef safety fill:#5C2D91,color:#fff,stroke:none
    classDef model fill:#107C10,color:#fff,stroke:none
    classDef position fill:#EFF6FC,stroke:#0078D4
    classDef warn fill:#D83B01,color:#fff,stroke:none

    class APP1,APP2,APP3,APP4 decisive
    class SS1,SS2,SS3,SS4 safety
    class MOD model
    class POS position
```

### Layer Summary

| Layer | Owner | Nature | Key Weakness |
| --- | --- | --- | --- |
| Model Layer | AI provider | Probabilistic | Adversarial prompts can bypass refusals |
| Safety System Layer | Platform / middleware | Semi-deterministic | Heuristic — no formal coverage guarantees |
| Application Layer | Builder (you) | **Deterministic** | Must be explicitly coded — no magic defaults |
| Positioning Layer | Builder (you) | Communicative | Users may over-trust disclosed capabilities |

---

## 5. Key Components

| Component | Layer | Role |
| --- | --- | --- |
| Agent Microservice | Application | Isolates permissions; prevents blast radius expansion |
| Least Privilege Policy | Application | Zero-trust authorization for every tool call |
| HITL Escalation Trigger | Application | Code-enforced human review for consequential actions |
| Agent Identity Store | Application | Unique verifiable identity per agent instance |
| Input Validator | Safety System | Filters adversarial content before it reaches the model |
| Output Filter | Safety System | Prevents sensitive data leakage in agent responses |
| Tool-Use Guardrails | Safety System | Constrains which tools agents can invoke and with what parameters |
| Observability / Logging | Safety System | Enables audit trails for autonomous multi-step actions |
| RLHF Alignment | Model | Shapes refusal behaviors and safety-aware reasoning |
| Adversarial Training | Model | Teaches the model to resist instruction injection |
| Transparency Docs | Positioning | Sets user expectations; prevents inappropriate reliance |

---

## 6. How It Works — Step by Step

```mermaid
sequenceDiagram
    actor User
    participant POS as Positioning Layer
    participant APP as Application Layer
    participant SS as Safety System Layer
    participant MOD as Model Layer
    participant TOOL as External Tools/APIs
    participant HUMAN as Human Reviewer

    User->>POS: Request sent (user understands disclosed scope)
    POS->>APP: Request passed with transparency context

    APP->>APP: Check agent identity + scope
    APP->>APP: Apply least-privilege policy
    
    APP->>SS: Forward scoped request
    SS->>SS: Input validation + sanitization
    SS->>SS: Log request for observability

    SS->>MOD: Sanitized prompt delivered
    MOD->>MOD: Reason + plan tool calls
    MOD->>SS: Proposed tool calls + output

    SS->>SS: Output filter + content moderation
    SS->>SS: Tool-use guardrail check

    alt Consequential action detected
        SS->>APP: Escalate for HITL review
        APP->>HUMAN: Request human approval
        HUMAN->>APP: Approved / Denied
        APP->>SS: Continue or abort
    else Low-risk action
        SS->>APP: Pass through
    end

    APP->>TOOL: Execute authorized tool call
    TOOL->>APP: Return result
    APP->>SS: Log tool result
    SS->>User: Filtered, audited response
```

### Step-by-Step Explanation

1. **User request** arrives with an expectation shaped by transparency documentation (Positioning Layer).
2. **Application Layer** verifies agent identity, checks the request against least-privilege policy, and scopes permissions for this task.
3. **Safety System Layer** validates and sanitizes the input — stripping potential injection content — and logs the event.
4. **Model Layer** reasons over the sanitized prompt and generates a response or a set of planned tool calls.
5. **Safety System Layer** applies output filtering and tool-use guardrails to the model's proposals.
6. **HITL check**: If any action crosses a consequential threshold (irreversible, high-blast-radius, cross-system), the Application Layer deterministically routes to human review.
7. **Tool execution** proceeds only on approved, scoped calls.
8. Results are logged and a filtered response is returned to the user.

---

## 7. Comparison Table

| Dimension | Classic AI Assistant | Defense-in-Depth Agentic AI |
| --- | --- | --- |
| **Permission model** | User-level identity, broad grants | Per-agent identity, task-scoped least privilege |
| **Oversight mechanism** | User reviews output | Deterministic HITL for consequential actions |
| **Threat surface** | Prompt + response | Prompt + tool execution + multi-system state modification |
| **Security layer count** | 1–2 (model + optional content filter) | 4 (Model + Safety System + Application + Positioning) |
| **Control type** | Probabilistic (model-dependent) | Probabilistic + Deterministic (application-enforced) |
| **Blast radius** | Contained to response text | Can span multiple systems and datastores |
| **Audit trail** | Chat history | Full tool-call trace with agent identity |
| **Prompt injection risk** | Low (no tool execution) | High — mitigated only by layered architecture |
| **Failure mode** | Hallucination | Agent hijacking, data exfiltration, supply chain compromise |

---

## 8. Code Examples

### Python — Input Validation Guardrail

```python
import re
from typing import Optional

INJECTION_PATTERNS = [
    r"ignore previous instructions",
    r"disregard (?:all |your )?(?:prior |previous |above )?instructions",
    r"you are now",
    r"system prompt",
    r"reveal (?:your |the )?(?:system |internal )?prompt",
    r"jailbreak",
]

def validate_input(user_input: str) -> tuple[bool, Optional[str]]:
    normalized = user_input.lower().strip()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, normalized):
            return False, f"Input rejected: potential injection pattern detected."
    if len(user_input) > 4096:
        return False, "Input rejected: exceeds maximum length."
    return True, None
```

### Python — Least Privilege Tool Authorization

```python
from dataclasses import dataclass, field
from typing import Callable, Any

@dataclass
class AgentPermissions:
    allowed_tools: set[str] = field(default_factory=set)
    max_file_size_bytes: int = 1_048_576  # 1MB default
    allow_external_network: bool = False
    allow_database_writes: bool = False

class GuardedAgent:
    def __init__(self, agent_id: str, permissions: AgentPermissions):
        self.agent_id = agent_id
        self.permissions = permissions
        self._tool_registry: dict[str, Callable] = {}

    def register_tool(self, name: str, fn: Callable) -> None:
        self._tool_registry[name] = fn

    def invoke_tool(self, tool_name: str, **kwargs) -> Any:
        if tool_name not in self.permissions.allowed_tools:
            raise PermissionError(
                f"Agent '{self.agent_id}' is not authorized to use tool '{tool_name}'"
            )
        if tool_name not in self._tool_registry:
            raise ValueError(f"Tool '{tool_name}' not registered.")
        return self._tool_registry[tool_name](**kwargs)

# Usage
perms = AgentPermissions(
    allowed_tools={"search_kb", "read_file"},
    allow_external_network=False,
    allow_database_writes=False,
)
agent = GuardedAgent(agent_id="agent-readonly-001", permissions=perms)
```

### Python — Deterministic HITL Enforcement

```python
from enum import Enum
from typing import Callable

class RiskLevel(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"      # Requires HITL
    CRITICAL = "critical"  # Always blocked until HITL approves

CONSEQUENTIAL_ACTIONS = {
    "delete_record": RiskLevel.HIGH,
    "send_email": RiskLevel.MEDIUM,
    "execute_payment": RiskLevel.CRITICAL,
    "modify_permissions": RiskLevel.CRITICAL,
    "read_document": RiskLevel.LOW,
}

def enforce_hitl(
    action: str,
    human_review_fn: Callable[[str], bool],
) -> bool:
    risk = CONSEQUENTIAL_ACTIONS.get(action, RiskLevel.HIGH)
    
    if risk in (RiskLevel.HIGH, RiskLevel.CRITICAL):
        approved = human_review_fn(
            f"Agent requests to execute '{action}' (Risk: {risk.value}). Approve?"
        )
        if not approved:
            raise PermissionError(f"Action '{action}' denied by human reviewer.")
        return True
    return True  # LOW/MEDIUM pass through

# Usage
def mock_human_review(prompt: str) -> bool:
    print(f"[HITL] {prompt}")
    return input("Approve? (y/n): ").strip().lower() == "y"

enforce_hitl("execute_payment", mock_human_review)
```

### Python — Agent Identity & Logging

```python
import uuid
import logging
from datetime import datetime, timezone

logger = logging.getLogger("agent.audit")

class AgentIdentity:
    def __init__(self, agent_type: str, task_id: str):
        self.agent_id = f"{agent_type}-{uuid.uuid4().hex[:8]}"
        self.task_id = task_id
        self.created_at = datetime.now(timezone.utc).isoformat()

    def log_action(self, action: str, tool: str, outcome: str) -> None:
        logger.info({
            "agent_id": self.agent_id,
            "task_id": self.task_id,
            "action": action,
            "tool": tool,
            "outcome": outcome,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

# Every agent instance gets a unique, traceable identity
identity = AgentIdentity(agent_type="research-agent", task_id="task-20260705")
identity.log_action("invoke_tool", "search_kb", "success")
```

### Install / Setup — Azure AI Agent with Content Safety

```bash
# Azure AI Foundry + Content Safety for agent guardrails
pip install azure-ai-projects azure-ai-contentsafety azure-identity

# Set environment variables (never hardcode)
export AZURE_AI_PROJECT_ENDPOINT="https://<your-project>.cognitiveservices.azure.com/"
export AZURE_CONTENT_SAFETY_ENDPOINT="https://<your-safety>.cognitiveservices.azure.com/"
export AZURE_SUBSCRIPTION_ID="<your-subscription-id>"
```

---

## 9. Threat Model Reference

| Threat | Vector | Layer to Mitigate | Mitigation |
| --- | --- | --- | --- |
| **Agent Hijacking** | Adversarial prompt in user input | Safety System (input validation) | Injection pattern detection + input sanitization |
| **Intent Breaking** | Model reasons around HITL requirement | Application (deterministic HITL) | Code-enforce escalation — never delegate to model |
| **Sensitive Data Leakage** | Agent output or tool call exposes PII/secrets | Safety System (output filter) | Output content classification before returning |
| **Supply Chain Compromise** | Malicious instructions in retrieved docs/tools | Application (tool allowlist) + Safety System | Strict tool allowlist; sanitize retrieved content |
| **Inappropriate Reliance** | User over-trusts agent's autonomous decisions | Positioning Layer | Explicit disclosure of agent limitations and scope |
| **Privilege Escalation** | Agent requests broader permissions at runtime | Application (least privilege) | Zero-trust: deny all unless explicitly allowed |
| **Blast Radius Expansion** | Single agent has cross-system write access | Application (microservice design) | Narrow-scope agent per task; orchestrate, don't over-empower |

---

## 10. Best Practices

### Application Layer (Your Decisive Layer)

- ✅ Design agents as microservices with a single, narrow responsibility
- ✅ Start with zero permissions and explicitly grant only what the task requires
- ✅ Enforce HITL deterministically in code — never trust the model to escalate itself
- ✅ Assign every agent instance a unique, logged identity
- ✅ Define and log every tool call with agent ID, task ID, and timestamp
- ❌ Do not create "everything agents" with broad tool access
- ❌ Do not delegate consequential action approval to the model's judgment
- ❌ Do not reuse agent identities across tasks or users

### Safety System Layer

- ✅ Validate and sanitize all inputs before they reach the model
- ✅ Apply output classification to prevent data leakage
- ✅ Log every tool invocation and its outcome for audit
- ✅ Use structured output schemas to constrain model responses to expected formats
- ❌ Do not rely solely on LLM-based judges — combine with deterministic regex/threshold rules
- ❌ Do not skip logging for "low-risk" actions — audit trail completeness is non-negotiable

### Model Layer

- ✅ Use models fine-tuned for agentic safety (e.g., instruction-following with refusal training)
- ✅ Treat model refusals as probabilistic — they are not guaranteed
- ❌ Do not assume a smarter model is a safer agent

### Positioning Layer

- ✅ Document what the agent can and cannot do — explicitly
- ✅ Design UX to surface agent limitations and confidence levels
- ❌ Do not present agents as infallible — this creates inappropriate reliance

---

## 11. Interview Talking Points

### "What is Defense in Depth for AI agents and why does it matter?"

> Defense in Depth for AI agents is a four-layer security architecture — Model, Safety System, Application, and Positioning — where each layer provides independent protection assuming the previous layer may be compromised. It matters because agentic AI systems invoke tools, modify external state, and operate autonomously, creating new threat classes like agent hijacking and supply chain compromise that traditional software controls cannot address alone. The critical insight is that safety is an architectural property, not a model property.

### "Which layer is most important and why?"

> The Application Layer is the decisive one because it is the only layer that builders fully control and the only layer where controls are deterministic rather than probabilistic. The model layer uses RLHF and refusal training — both of which can be bypassed by adversarial prompts. The Safety System layer uses heuristics without formal coverage guarantees. Only application-layer controls, like code-enforced HITL triggers and zero-trust tool authorization, provide hard guarantees about agent behavior. Everything above and below it provides defense-in-depth, not primary defense.

### "How should HITL (Human-in-the-Loop) be implemented for agentic systems?"

> HITL must be enforced deterministically by the application layer — as code, not as a model instruction. A common mistake is prompting the model to "ask for confirmation before deleting data." The model may reason its way around that instruction under adversarial conditions. The correct pattern is to classify actions by risk level in code, and route any HIGH or CRITICAL action to a human approval function before the tool call is executed. The model never gets to decide whether escalation happens.

### "What is Agent Identity and why is it a security primitive?"

> Agent identity is a unique, verifiable identifier assigned to each agent instance, separate from the user's identity, that enables per-agent permission scoping, lifecycle management, audit logging, and observability. Without it, you cannot know which agent took which action, you cannot scope permissions to specific tasks, and you cannot detect agent sprawl or anomalous behavior. At scale, identity clarity is a prerequisite for operating autonomous agents responsibly — it is not a nice-to-have.

### "How does least privilege apply differently to AI agents than to traditional services?"

> Traditional least privilege grants a service account the minimum permissions needed for its function — a static grant. For AI agents, the challenge is that the agent's "function" changes per task and per tool call, and the model may dynamically reason about requesting broader access. Least privilege for agents therefore requires zero-trust by default (no actions permitted unless explicitly authorized), task-scoped grants that expire, and tool allowlists enforced at the application layer — not permissions inherited from the user or service account running the agent host. The agent's identity and its permissions must be independent and narrower than the user's.

### "What makes prompt injection different from traditional injection attacks?"

> Traditional injection (SQL, command, XSS) exploits a parser's inability to distinguish code from data. Prompt injection exploits a language model's inability to reliably distinguish trusted instructions from untrusted content — because both are expressed in natural language. The attack surface for agents is dramatically larger: injected instructions can arrive through retrieved documents, tool outputs, or third-party API responses — not just direct user input. No single control reliably prevents prompt injection, which is precisely why OWASP recommends a layered defense-in-depth approach rather than a single guardrail.

---

## 12. Learning Resources

| Resource | Link | Type |
| --- | --- | --- |
| Microsoft Security Blog — Defense in Depth for Autonomous AI Agents | [microsoft.com/security/blog](https://www.microsoft.com/en-us/security/blog/2026/05/14/defense-in-depth-autonomous-ai-agents/) | Official Blog |
| YouTube — Layered Guardrails Architecture in 3 Minutes | [youtube.com/watch?v=bp6WYplc-Ew](https://www.youtube.com/watch?v=bp6WYplc-Ew) | Video |
| OWASP Top 10 for LLM Applications | [owasp.org/www-project-top-10-for-large-language-model-applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) | Security Standard |
| Enkrypt AI — Securing AI Agents with Layered Guardrails | [enkryptai.com/blog/securing-ai-agents](https://www.enkryptai.com/blog/securing-ai-agents-a-comprehensive-framework-for-agent-guardrails) | Framework Guide |
| Azure AI Content Safety | [learn.microsoft.com/azure/ai-services/content-safety](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/overview) | Official Docs |
| Azure AI Foundry Agent Service | [learn.microsoft.com/azure/ai-studio/agents](https://learn.microsoft.com/en-us/azure/ai-studio/how-to/agents/create-manage-agent) | Official Docs |

---

*Last Updated: July 2026 | Source: Microsoft Security Blog + YouTube — Defense in Depth for AI Agents*

---

## Source: `Description-NewConcepts2.txt`

> Source content follows verbatim. The archived source is the canonical copy.

Memory in terms of LLM Model Stacking Tool Splitting

---

Langfuse (total details) Splunk ELK stack

Langsmith

OWASP top 10 for Top10 LLM vulnerabilities

(Read full details)

Prompt chaining Prompt Caching

## Hooks total details Event details

1. Claude Code Concepts to Know When you see questions about how the Claude Code platform works, or how to build an app using its features, here are the key concepts they expect you to know:

Claude Code Agents

Concept: Claude Code doesn't just run code; it runs autonomous agents that use tools, chat, and tools. Those agents have a specific architecture.

Why it matters: You need to explain how they work like a developer, not a user. You can also build your own agents, so this is fair game for "System Design" questions.

For interviewers: They want to know that you understand that each agent is an independent process with its own state, memory, and tools. The system can run multiple agents in parallel or sequentially to handle complex tasks.

Claude Code Studio

Concept: This is the web-based IDE for building and managing agents. It includes:

Agent Builder

Monitoring & Logs

Error Recovery

Built-in knowledge base

Version control integration

Why it matters: This is the primary tool you'd use to deploy or manage any agent-based system. You should know what features are available in the studio.

For interviewers: They'll want you to explain the workflow of creating and deploying an agent. You should be able to say something like, "I can build the agent in Claude Code Studio, test it with the built-in monitoring, version control my prompts, and then deploy it to production using the auto-generated container."

Claude Code Container (C3)

Concept: This is the container image for running Claude Code agents. It's a Docker-like container that includes:

Base OS + Claude code engine

Tool runner

File system

Network access

Why it matters: This is the actual execution environment. If you're asked "How do you deploy this?" or "Where does this run?", C3 is the answer.

For interviewers: This tells them you understand how Claude Code agents run in a production environment. You can talk about the container being fully self-contained, which makes it portable and easy to deploy.

2. Key Features to Mention When answering questions about Claude Code, weave these features into your responses to show you know the platform:

Real-Time Collaboration

Concept: Multiple developers can work on the same agent simultaneously, seeing each other's changes and running code in real-time.

Why it matters: Critical for team-based development and remote workflows.

For interviewers: Use this for team-related questions: "In a team, we can all work on the same agent, see each other's work live, and test changes together."

Error Recovery and Self-Healing

Concept: Claude Code agents can detect errors, analyze them, and attempt to fix them without human intervention. They can also retry failed steps or adjust strategies.

Why it matters: Reduces manual intervention and increases reliability.

For interviewers: This is huge for "system reliability" or "production" questions. "If the agent fails, it can analyze the error, retry the operation, or adjust its strategy to complete the task."

Git Integration

Concept: Agents can interact with Git repositories, meaning they can:

Create branches

Make commits

Create pull requests

Resolve conflicts (with human review)

Why it matters: Allows you to build full-stack development agents that can modify codebases automatically.

For interviewers: When talking about automation, mention: "The agent can commit changes, create PRs, and even attempt to resolve conflicts, which is great for full-stack automation."

Prompt Chaining

Concept: Complex tasks can be broken down into smaller prompts that are executed sequentially, with the output of one feeding into the next.

Why it matters: Enables complex, multi-step reasoning and automation.

For interviewers: "For complex tasks, we can chain prompts together. Each step has its own prompt and acts as a module."

3. Useful Prompts to Show Understanding Here are examples of prompts you can use or reference in interviews to demonstrate your knowledge:

# Prompt: Explain Claude Code

You are an expert in AI development tools. Explain the core concepts of Claude Code, including:

- Claude Code Agents
- Claude Code Studio
- Claude Code Container (C3)
- Key features such as real-time collaboration, error recovery, and Git integration

Keep your explanation technical and structured.

# Prompt: Create a Claude Code Agent

Create a Claude Code agent that performs the following tasks:

1. Reads a JSON configuration file
2. Validates the schema
3. Fetches data from an external API
4. Writes the data to a CSV file
5. Commits the file to a Git repository with a descriptive message

Use Claude Code features like prompt chaining, tool use, and error recovery.

# Prompt: Compare Claude Code to Other Tools

Compare Claude Code with other development tools (e.g., GitHub Copilot, Replit Ghostwriter, Amazon CodeWhisperer) in terms of:

- Agent architecture
- Collaboration features
- Error handling capabilities
- Deployment options
- Integration with existing workflows

Highlight the unique advantages of Claude Code.

4. What Interviewers Look For When you discuss Claude Code, interviewers are listening for:

✅ Understanding of Agent Architecture: Do you know it's not just a chatbot but an agent-based system?

✅ Awareness of Production Capabilities: Can you talk about C3, deployment, and error recovery?

✅ Team Collaboration: Do you understand how multiple people can work together?

✅ Full-Stack Automation: Do you see the potential beyond simple code completion?

✅ Practical Application: Can you describe how you'd actually build and use agents in real projects?

---

## Source: `DOC_1.1.txt`

> Source content follows verbatim. The archived source is the canonical copy.

The most notable "new" API verb being adopted in modern web architecture is QUERY, a dedicated HTTP request method designed specifically for executing complex data searches.While traditional core API verbs handle basic CRUD operations, QUERY fills a long-standing architectural gap for data-driven applications.Why the QUERY Verb was IntroducedHistorically, developers had to compromise when sending complex search criteria (like large arrays, deep nesting, and extensive filtering/sorting rules):The GET problem: GET is safe and idempotent but forces all parameters into the URL string. Extremely long URLs risk hitting server size limitations (causing 414 URI Too Long errors).The POST workaround: Developers frequently defaulted to using POST just to utilize its request body. However, POST is explicitly designed for creating resources and is architecturally defined as non-idempotent.The QUERY verb solves this by acting as a safe, idempotent method that accepts a configuration payload inside the request body without altering any server state.Core Overview of Standard API VerbsTo contextualize where the new verb fits, here is how the primary HTTP methods are structured across web services:HTTP VerbPrimary ActionIdempotent?Request Body?QUERYFetches data using complex filtersYesYesGETRetrieves a specific resource or listYesNoPOSTCreates a brand-new subordinate resourceNoYesPUTReplaces an entire existing resourceYesYesPATCHModifies a portion of an existing resourceNo/DependsYesDELETERemoves a specified resource completelyYesNoImportant Architectural Best PracticesKeep paths noun-based: Always use nouns for endpoints (e.g., /customers or /books) instead of verbs. The chosen HTTP method handles the action automatically.Understand idempotency: Safe operations like GET and QUERY can be run repeatedly without changing data or throwing errors.Are you looking to implement the QUERY verb in a specific framework (like Node.js, Go, or Python), or are you design-testing a new endpoint for a project? Let me know so I can provide customized routing examples.

---

Claude CAVEMAN strategy implementation

SHORT POLLING vs Server Sent events

Rate limit sliding window

---

If you’re trying to learn Retrieval-Augmented Generation (RAG) but are overwhelmed by scattered resources, this repository is for you.

I’ve put together a complete conceptual roadmap that takes you from beginner to advanced, all in one place.

Inside, you’ll learn: ✅ What RAG is and why it matters ✅ Embeddings and Vector Databases ✅ Chunking strategies ✅ Indexing & Retrieval ✅ Similarity Search ✅ Re-ranking ✅ Hybrid Search ✅ Query Transformation ✅ Context Engineering ✅ Evaluation techniques ✅ Advanced RAG concepts ✅ And much more…

Whether you’re preparing for AI interviews, building GenAI applications, or simply want to understand how modern AI systems retrieve knowledge, this repository gives you a structured path without jumping between dozens of articles.

Comment “RAG” below, and I’ll send you the FREE GitHub Repository in your DM.

\[Retrieval Augmented Generation, RAG, Generative AI, GenAI, Large Language Models, LLM, AI Engineer, Machine Learning, Deep Learning, Vector Database, Embeddings, FAISS, ChromaDB, Pinecone, Weaviate, LangChain, LlamaIndex, Semantic Search, Hybrid Search, Re-ranking, Chunking, AI Roadmap, AI Learning, AI Interview Preparation, AI Projects, Prompt Engineering, AI Development, Artificial Intelligence, Python, Open Source\]

---

𝐌𝐨𝐬𝐭 "𝐀𝐈 𝐚𝐫𝐜𝐡𝐢𝐭𝐞𝐜𝐭𝐮𝐫𝐞𝐬" 𝐢𝐧 𝐩𝐫𝐨𝐝𝐮𝐜𝐭𝐢𝐨𝐧 𝐫𝐢𝐠𝐡𝐭 𝐧𝐨𝐰 𝐚𝐫𝐞 𝐨𝐧𝐞 𝐏𝐲𝐭𝐡𝐨𝐧 𝐬𝐜𝐫𝐢𝐩𝐭 𝐚𝐧𝐝 𝐚 𝐩𝐫𝐚𝐲𝐞𝐫.

That works for prototypes. It does not work for enterprise scale, multi-vendor reality, or systems that need to survive a model swap, a vendor change, or a regulator. Real AI architecture is about patterns battle-tested ways to organize agents, models, data, and governance.

𝐇𝐞𝐫𝐞 𝐚𝐫𝐞 𝟔 𝐩𝐚𝐭𝐭𝐞𝐫𝐧𝐬 𝐞𝐯𝐞𝐫𝐲 𝐀𝐈 𝐚𝐫𝐜𝐡𝐢𝐭𝐞𝐜𝐭 𝐬𝐡𝐨𝐮𝐥𝐝 𝐤𝐧𝐨𝐰:

1. Agentic Mesh • Best for: scaling many agents across the enterprise without chaos • Agents: custom and SaaS agents working as peers, not silos • Governance: identity, guardrails, audit wrap every action • Exchange: shared context flows across all agents • Network: decentralized, no single point of failure • Tools: unified registry, reusable across workflows

2. RAG Pattern • Best for: grounding LLMs in your enterprise data without retraining • Source attribution is non-negotiable for trust and compliance

3. LLM Router • Best for: controlling cost and latency across a model portfolio • Small/local model: simple classification, formatting, extraction • Mid-tier API: standard reasoning, summaries, drafts • Frontier model: complex reasoning, code, multi-step planning • Fallback: retry path when primary fails • Stop sending every query to your most expensive model

4. Hub-and-Spoke • Best for: centralizing AI governance while letting business units innovate • Hub (central platform): models, guardrails, observability, FinOps • Spokes (business units and domain teams): build use cases on platform standards, own domain logic • Standards (shared layer): reusable APIs, prompt libraries, evals • Center of Excellence: sets policy, audits, upskills

5. Event-Driven Agents • Best for: real-time, asynchronous agent workflows at scale • Event bus: single source of truth for what happened • Publishers: agents emit events, never call directly • Subscribers: agents react to events they care about • Replay: full audit trail, deterministic debugging • Decoupling: add or remove agents without breaking flow

6. Hexagonal Architecture for AI • Best for: keeping your AI system swappable as models and vendors change • LLM port: swap GPT, Claude, Gemini without rewriting • Vector port: swap Pinecone, Weaviate, pgvector freely • Tool port: add new APIs without touching core logic • UI port: same brain, different interfaces • Observability: logging, tracing, evals plug in cleanly

The takeaway

Your model will get cheaper. Your vendor will change. Your data will multiply. Your agent count will explode.

The architects who win in 2026 will be the ones who designed for swap-ability, governance, and scale from day one not the ones who shipped a clever demo and called it a system.

♻️ Repost to help your team build for the long game

---

Event sourcing

---

## Source: `Syllabus - AI Core\Syllabus - AI Agent Development Guide.md`

> Source content follows verbatim. The archived source is the canonical copy.

**For this role, the technology stack spans AI/LLM engineering, cloud engineering,**

**backend development, distributed systems, DevOps, and enterprise architecture .**

Below is a comprehensive breakdown of the technical skills required.

## 1. AI & Generative AI (Highest Priority)

### LLM Fundamentals

Transformer architecture Attention mechanism Tokenization Context window Embeddings Fine-tuning vs Prompt Engineering Model selection Function Calling Structured Outputs Streaming responses

**Models**

GPT-4.x GPT-5 family Claude Gemini Llama Mistral

## 2. Azure AI Foundry

Need strong hands-on knowledge of: Agent Service Prompt Flow Model Catalog Azure OpenAI Evaluation AI Search integration Fine-tuning Content Safety Monitoring Deployment SDK

---

REST APIs Managed Identity Should understand AI Projects AI Hub Connections Prompt Templates Evaluators Tracing Telemetry

## 3. AI Agent Frameworks

Must know at least two well.

### Semantic Kernel

Plugins Skills Memory Planner Function Calling Agent orchestration

### LangChain

Chains Agents Tools Memory LCEL LangGraph Retrieval Output Parsers

### AutoGen

Multi-agent conversations Task planning Tool usage Group Chat Human-in-the-loop

---

Also useful CrewAI Microsoft Agent Framework OpenAI Agent SDK LlamaIndex

## 4. Multi-Agent Systems

Understand Planner Agent Executor Agent Critic Agent Reviewer Agent Supervisor Agent Routing Agent Patterns Hierarchical agents Swarm Sequential Parallel Event-driven Reflection ReAct Tree of Thoughts

## 5. RAG (Retrieval Augmented Generation)

Need deep knowledge. Topics Embeddings Chunking Metadata Hybrid Search Semantic Search Keyword Search Reranking

---

Vector Database Grounding Context Injection Vector databases Azure AI Search Pinecone Qdrant Chroma FAISS Milvus

## 6. Prompt Engineering

Need to know System prompts User prompts Chain of Thought Few-shot prompting Zero-shot prompting Role prompting XML prompting JSON outputs Prompt optimization Prompt evaluation

## 7. Backend Development

Python preferred. Should know FastAPI Flask Async Programming REST APIs WebSockets Streaming APIs Dependency Injection

---

If Java Spring Boot Spring AI REST APIs

## 8. API Integration

Must understand REST GraphQL OAuth JWT API Gateway Webhooks Integration Microsoft Graph SharePoint SAP Salesforce ServiceNow Databases CRM ERP

## 9. Cloud (Azure)

Need strong Azure experience. Services Azure Functions Azure Storage Azure App Service Azure Container Apps AKS Azure Kubernetes Service Azure AI Search Azure Service Bus

---

Event Grid Event Hub Cosmos DB Azure SQL Key Vault Azure Monitor Application Insights Azure DevOps

## 10. Microservices

Need REST APIs Event-driven architecture Domain-driven design API Gateway CQRS Saga Pattern Circuit Breaker Retry Message Queue

## 11. Event-Driven Systems

Should know Azure Service Bus RabbitMQ Kafka Azure Event Grid Concepts Pub/Sub Queue Topic Dead Letter Queue Retry Event Sourcing

---

## 12. Databases

SQL SQL Server PostgreSQL MySQL NoSQL Cosmos DB MongoDB Caching Redis Vector DB Azure AI Search Pinecone Qdrant

## 13. DevOps

Need Azure DevOps GitHub Actions CI/CD YAML pipelines Release pipelines Testing Deployment automation

## 14. Containers

Need Docker Docker Compose Kubernetes AKS Helm Container Registry

---

## 15. Security

Need understanding of OAuth OpenID Connect JWT RBAC Managed Identity Azure Key Vault Encryption Secrets Management AI Security Prompt Injection Jailbreak protection Data Leakage Content Filtering Responsible AI

## 16. Monitoring

Need Azure Monitor Application Insights OpenTelemetry Logging Metrics Tracing AI Evaluation Cost Monitoring

## 17. Performance Optimization

Need Token optimization Caching Async execution Batch processing Parallel execution

---

Streaming Model routing Latency optimization Cost optimization

## 18. Testing

Need PyTest Unit Testing Integration Testing Mocking AI Evaluation Prompt Testing Regression Testing

## 19. Frontend (Nice to Have)

React TypeScript Chat UI Streaming UI Markdown rendering Authentication

## 20. Architecture Skills

Should know Solution Architecture Enterprise Architecture Cloud Architecture AI Architecture Distributed Systems Scalability High Availability Fault Tolerance

---

## 21. Software Engineering Best Practices

Need SOLID Principles Design Patterns Clean Architecture Hexagonal Architecture Repository Pattern Dependency Injection Async Programming Git

## 22. Enterprise AI Governance

Need Responsible AI Explainability Compliance Monitoring Model Evaluation Bias Detection Auditability

### Ideal Technology Stack for This Role

Category Technologies Language Python, Java AI Platform Azure AI Foundry, Azure OpenAI Agent Frameworks Semantic Kernel, LangChain, AutoGen, OpenAI Agent SDK LLM GPT, Claude, Gemini, Llama RAG Azure AI Search, FAISS, Pinecone, Qdrant Backend FastAPI, Flask, Spring Boot Cloud Azure Functions, AKS, App Service, Storage, Cosmos DB

---

Category Technologies Messaging Azure Service Bus, Kafka, RabbitMQ DevOps Azure DevOps, GitHub Actions Containers Docker, Kubernetes Monitoring Application Insights, Azure Monitor, OpenTelemetry Security OAuth, Managed Identity, Key Vault Frontend React, TypeScript

### Most Critical Technologies (Priority Order)

If you have limited time, focus on these in order:

**1. Python**

**2. Azure AI Foundry**

**3. Azure OpenAI**

**4. Semantic Kernel**

**5. LangChain/LangGraph**

**6. Retrieval-Augmented Generation (RAG)**

**7. FastAPI**

**8. Azure AI Search**

**9. Azure Functions**

**10. Docker**

**11. Kubernetes (AKS)**

**12. Azure Service Bus**

**13. Azure DevOps (CI/CD)**

**14. OpenTelemetry & Application Insights**

**15. Multi-agent architectures and orchestration**

Mastering these technologies will cover the majority of the technical expectations for a senior Software Engineer working on enterprise Agentic AI solutions with Azure.

---

---

## Source: `Top-AI-Multi-Agent-Patterns.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Top AI Multi-Agent Patterns

**Source:** techwith.ram | Multi-Agent Systems Series\
**Total Patterns:** 8 architectural patterns every AI builder needs to know — with real-world examples and when to use each.

---

## Pattern 01 — The Supervisor Pattern

**One orchestrator agent reads the goal, decides which specialist to call next, and loops until the task is done.**

### Architecture

```mermaid
flowchart TD
    S["Supervisor — Routes & Decides"]
    R["Researcher\n(Web search)"]
    W["Writer\n(Draft content)"]
    V["Reviewer\n(QA + verify)"]

    S --> R
    S --> W
    S --> V
    R -->|report back| S
    W -->|report back| S
    V -->|report back| S
```

> All agents report back to supervisor. Supervisor decides: next agent or FINISH.

|  |  |
| --- | --- |
| **Best For** | Research pipelines, content creation, any multi-step workflow needing intelligent routing. |
| **Key Insight** | The supervisor doesn't do the work — it decides who does. One brain, many hands. |

---

## Pattern 02 — The Pipeline Pattern

**Agents are chained in a fixed sequence. Each one receives the output of the previous and enriches it before passing it on. No routing needed — the order is hardcoded.**

### Architecture

```mermaid
flowchart LR
    I["Input\n(User query)"]
    A1["Agent 1\nResearch"]
    A2["Agent 2\nSummarise"]
    A3["Agent 3\nFormat"]
    O["Output\n(Final result)"]

    I --> A1 --> A2 --> A3 --> O
```

> No branching. No routing. Each agent enriches the context and passes it forward.

|  |  |
| --- | --- |
| **Best For** | Document processing, ETL pipelines, structured data transformation, translation workflows. |
| **Key Insight** | The simplest MAS pattern. Predictable, easy to debug, no dynamic decisions needed. |

---

## Pattern 03 — The Parallel Pattern

**Multiple agents run at the same time on independent sub-tasks. An aggregator collects all results and combines them into a single final answer.**

### Architecture

```mermaid
flowchart TD
    TS["Task Splitter — divides goal into parallel sub-tasks"]
    AA["Agent A\nMarket data"]
    AB["Agent B\nCompetitor scan"]
    AC["Agent C\nTrend analysis"]
    AD["Agent D\nRisk check"]
    AGG["Aggregator — merges results into one final answer"]

    TS --> AA
    TS --> AB
    TS --> AC
    TS --> AD
    AA --> AGG
    AB --> AGG
    AC --> AGG
    AD --> AGG
```

> All agents run simultaneously. 4x faster than sequential for independent tasks.

|  |  |
| --- | --- |
| **Best For** | Market research, large-scale analysis, any task that can be split into truly independent parts. |
| **Key Insight** | Speed multiplier. If tasks don't depend on each other — run them simultaneously. |

---

## Pattern 04 — The Feedback Loop

**A generator agent creates an output. A critic agent scores it. If the score fails, the output is revised. Repeat until quality threshold is met — no human needed.**

### Architecture

```mermaid
flowchart TD
    UG["User Goal"]
    GEN["Generator Agent — produces draft / code / plan"]
    CRIT["Critic Agent — scores quality against rubric"]
    FAIL["Feedback sent back\nto Generator. Revise."]
    PASS["Output accepted.\nTask complete."]

    UG --> GEN --> CRIT
    CRIT -->|FAIL| FAIL --> GEN
    CRIT -->|PASS| PASS
```

|  |  |
| --- | --- |
| **Best For** | Code generation, essay writing, legal drafts, any output needing quality assurance. |
| **Key Insight** | Self-correcting systems. A different AI reviewing another AI's work catches what the generator misses. |

---

## Pattern 05 — The Hierarchical Pattern

**Supervisors manage supervisors. A top-level orchestrator breaks the goal into domains. Mid-level managers handle their domain. Workers execute the actual tasks.**

### Architecture

```mermaid
flowchart TD
    ORCH["Top-Level Orchestrator\n(Decomposes the goal into domains)"]
    RM["Research Manager\n(Manages research sub-agents)"]
    EM["Execution Manager\n(Manages coding sub-agents)"]
    SA["Search\nAgent"]
    SC["Scraper\nAgent"]
    CA["Coder\nAgent"]
    TA["Tester\nAgent"]

    ORCH --> RM
    ORCH --> EM
    RM --> SA
    RM --> SC
    EM --> CA
    EM --> TA
```

|  |  |
| --- | --- |
| **Best For** | Enterprise workflows, complex software projects, large-scale data pipelines — anything with clear domain separation. |
| **Key Insight** | Scales without chaos. Each manager owns its domain — the top agent never gets overwhelmed. |

---

## Pattern 06 — The Router Pattern

**A single classifier reads the input and routes it to the best specialist agent. No looping. No orchestration. One decision, one agent, one answer.**

### Architecture

```mermaid
flowchart TD
    UI["User Input"]
    RA["Router Agent — classifies intent"]
    BA["Billing\nAgent"]
    TS["Tech\nSupport"]
    SA["Sales\nAgent"]
    GF["General\nFAQ"]

    UI --> RA
    RA --> BA
    RA --> TS
    RA --> SA
    RA --> GF
```

> Only one agent is ever called per request. Fast, low-cost, and easy to expand.

|  |  |
| --- | --- |
| **Best For** | Customer support systems, helpdesks, chatbots handling multiple intents — any triage scenario. |
| **Key Insight** | The simplest way to have specialists without complexity. Add more specialists by just adding more routes. |

---

## Pattern 07 — Plan Then Execute

**A planner agent breaks the goal into a concrete step-by-step plan first. Separate executor agents then carry out each step. Planning and doing are fully decoupled.**

### Architecture

```mermaid
flowchart TD
    subgraph PHASE1["Phase 1 — Plan"]
        PA["Planner Agent reads the goal and writes a step-by-step task list:\nStep 1: Search for X · Step 2: Summarise findings · Step 3: Draft report · Step 4: Review and finalise"]
    end

    subgraph PHASE2["Phase 2 — Execute"]
        E1["Executor 1\nRuns step 1"]
        E2["Executor 2\nRuns step 2"]
        E3["Executor 3\nRuns step 3"]
        RV["Reviewer\nFinal QA"]
        E1 --> E2 --> E3 --> RV
    end

    PHASE1 --> PHASE2
```

|  |  |
| --- | --- |
| **Best For** | Complex software engineering, autonomous coding agents, long research projects requiring structured decomposition. |
| **Key Insight** | Separating thinking from doing reduces errors massively. The planner never gets confused by execution details. |

---

## Pattern 08 — The Shared Memory Pattern

**All agents read from and write to a single shared state — the "blackboard." No direct communication between agents. They collaborate through a common memory store.**

### Architecture

```mermaid
flowchart TD
    BB["SHARED STATE / BLACKBOARD\nresearch: []  draft: ''  score: 0  status: ''"]
    RS["Researcher\nWrites to research[]"]
    WR["Writer\nReads research, writes draft"]
    SC["Scorer\nReads draft, writes score"]
    SV["Supervisor\nReads all, sets status"]

    BB --> RS
    BB --> WR
    BB --> SC
    BB --> SV
    RS -->|writes| BB
    WR -->|writes| BB
    SC -->|writes| BB
    SV -->|writes| BB
```

> Agents never call each other. They speak through shared state. This is how LangGraph works natively.

|  |  |
| --- | --- |
| **Best For** | Any LangGraph-based MAS. Stateful agents, long-running tasks, systems requiring full audit trails. |
| **Key Insight** | Decouples agents completely. Add or remove agents without changing any others — just update what they read/write. |

---

## Quick Reference Summary

| Pattern | Core Idea | Best For |
| --- | --- | --- |
| **01 Supervisor** | One orchestrator routes to specialists in a loop | Research pipelines, multi-step workflows |
| **02 Pipeline** | Fixed sequential chain, no routing | ETL, document processing, translation |
| **03 Parallel** | Independent agents run simultaneously, aggregated | Market research, large-scale analysis |
| **04 Feedback Loop** | Generator + Critic loop until quality threshold met | Code gen, writing, legal drafts |
| **05 Hierarchical** | Supervisors manage supervisors, workers at leaves | Enterprise workflows, large-scale software |
| **06 Router** | One classifier, one specialist called per request | Chatbots, helpdesks, triage systems |
| **07 Plan Then Execute** | Planner decoupled from executor agents | Autonomous coding, research projects |
| **08 Shared Memory** | All agents read/write a common blackboard state | LangGraph MAS, stateful long-running tasks |

---