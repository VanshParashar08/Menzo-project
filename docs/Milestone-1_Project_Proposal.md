# Project Proposal & Feasibility Report: MENZO
## Web-Based Contactless Digital Menu and Real-Time Table Ordering System

**Course:** B.Tech Final Year Capstone Project (Milestone-1)  
**Department:** Department of Computer Science & Engineering  
**Evaluation Rubric:** Milestone-1 — Problem Definition, Requirements & Feasibility (30 Marks)  
**Submission Deadline:** 18 October 2026  
**Source Code Repository:** `github.com/VanshParashar08/Menzo-project`  

**Project Team Members:**
- **Vansh Parashar** (Enrollment / Roll No: `E23CSEU1306`)
- **Lakshay Kumar** (Enrollment / Roll No: `E23CSEU1296`)
- **Rajnish Singh** (Enrollment / Roll No: `E23CSEU0094`)

---

## Abstract

**Menzo** is a lightweight, web-based digital menu and table-side ordering system designed for casual dining restaurants, cafes, and university food courts. The platform eliminates the dependency on printed paper menus and native mobile applications. Customers scan a table-specific Quick Response (QR) code using their smartphone camera, opening a responsive web application directly in their mobile browser. The client interface allows customers to view categorized food items with photos, filter by dietary preferences (Vegetarian, Non-Vegetarian, Vegan), add items to an order cart, and submit orders bound to their table identifier. 

On the administrative side, restaurant managers operate a web dashboard to manage menu categories, toggle real-time item availability (out-of-stock items), and monitor sales. Simultaneously, kitchen staff receive new orders on a dedicated real-time Kitchen Display System (KDS) powered by Google Cloud Firestore listeners. This report details the problem definition, United Nations Sustainable Development Goals (SDG) alignment, existing solution review, gap analysis, stakeholder requirements, technical architecture, feasibility assessment, risk matrix, and development roadmap for Milestone-1 evaluation.

---

## 1. Final Problem Statement & Motivation

### 1.1 Problem Statement
Dine-in food service operations in small-to-medium hospitality establishments face three practical challenges:

1. **High Inflexibility and Reprint Costs of Physical Menus:**  
   Printed paper and plastic-laminated menus are static. Any modification—such as seasonal price adjustments, daily specials, or inflation updates—requires a complete print cycle. An average casual dining restaurant reprints menus 4 to 6 times per year, incurring recurring printing costs (Rs. 25,000 to Rs. 1,50,000 annually) and generating plastic and paper waste.
2. **Operational Friction from Out-of-Stock Dishes:**  
   In a conventional setup, when an ingredient runs out during a shift, waitstaff must verbally communicate the unavailable items to every table. Frequently, communication lapses occur, and diners order items that the kitchen cannot prepare, causing order cancellations, kitchen re-work, and customer dissatisfaction.
3. **Usability Failures of PDF-Based QR Implementations:**  
   Following the pandemic, many restaurants attempted to reduce printing costs by placing QR codes that link to a PDF file hosted on cloud storage (e.g., Google Drive). However, standard PDF files are not optimized for mobile viewports:
   - Text and images do not reflow, forcing customers to manually pinch, zoom, and scroll horizontally.
   - Large file sizes result in slow rendering on congested mobile cellular connections.
   - PDFs are non-interactive: they lack search functionality, dietary filtering, and order submission capabilities.
4. **Capital and Commission Barriers in Existing Commercial Software:**  
   Enterprise Point-of-Sale (POS) platforms require proprietary hardware terminals and expensive monthly licensing fees. Conversely, third-party food delivery aggregators offer dine-in modules but charge high commission rates (15% to 25% per transaction) and require customers to install dedicated mobile apps and complete OTP registrations.

### 1.2 Motivation
The objective of this project is to develop an accessible, self-hosted web application that provides independent eateries with digital menu management and direct table ordering capabilities. The system operates on standard mobile web browsers without requiring customers to download third-party applications or register accounts, while providing restaurant operators with immediate synchronization between dining tables and the kitchen.

---

## 2. UN Sustainable Development Goals (SDG) Mapping

| SDG Goal & Title | Target Reference | Engineering Alignment & Contribution |
| :--- | :--- | :--- |
| **SDG 12: Responsible Consumption and Production** | **Target 12.5:** Substantially reduce waste generation through prevention, reduction, recycling, and reuse. | **Direct Reduction of Paper and Plastic Waste:** Replacing physical laminated menu cards with persistent QR code table displays eliminates periodic reprinting and disposal cycles.<br><br>**Food Waste Mitigation:** Immediate dish availability toggles prevent orders for depleting inventory, helping kitchens manage stock and utilize daily perishables effectively. |
| **SDG 9: Industry, Innovation, and Infrastructure** | **Target 9.3:** Increase the access of small-scale enterprises to financial and technical services. | **Digital Technology Adoption for Small Eateries:** Provides small-scale food enterprises (cafes, canteens, food trucks) with production-grade digital ordering tools using standard web technologies, removing hardware capital barriers. |
| **SDG 8: Decent Work and Economic Growth** | **Target 8.2:** Achieve higher levels of economic productivity through technological upgrading. | **Operational Efficiency:** Automating order taking and menu delivery reduces manual floor steps, allowing staff to focus on food preparation, service quality, and table turnaround. |

---

## 3. Background and Context

The hospitality industry has experienced significant shifts in consumer behavior and technology adoption:

1. **Ubiquity of Native QR Scanning:** Modern mobile operating systems (iOS 11+ and Android 9+) feature native QR code recognition within the default camera application, removing the historical barrier of requiring a dedicated barcode scanner application.
2. **Transition from Native Apps to Web-First Experiences:** Consumer research indicates that casual diners are reluctant to download a 100MB mobile application or undergo account verification simply to inspect a menu during a brief dining visit. Browser-native Progressive Web Applications (PWAs) provide the performance characteristics of installed applications without onboarding friction.
3. **Operational Need for Dynamic Menus:** Fluctuating ingredient wholesale costs and shifting supply chain schedules require restaurateurs to adjust pricing and mark items out of stock dynamically.

---

## 4. Literature and Existing Solutions Review

A structured review of current operational models in the food service sector was conducted:

1. **Traditional Paper / Laminated Menus:**  
   Simple for customers to read, but completely static, unhygienic in high-traffic settings, and costly to revise.
2. **Cloud-Hosted PDF Menus (Google Drive / QR Code Generators):**  
   Low cost to implement, but suffers from poor responsive design, lack of indexing, high data consumption on mobile networks, and complete absence of transactional functionality.
3. **Third-Party Aggregator Dine-In Modules (e.g., Zomato, Swiggy):**  
   Functionally robust, but economically extractive. Aggregators introduce high commission fees per order, enforce customer data collection, and present competitor restaurant advertisements within the application interface.
4. **Commercial Restaurant POS Suites (e.g., Toast, Petpooja, Posist):**  
   Comprehensive kitchen and accounting integration, but structured for established commercial chains. High setup costs, proprietary touchscreen hardware requirements, and multi-year software licensing make them impractical for small cafes and campus eateries.

---

## 5. Gap Analysis

The comparative matrix below evaluates existing market solutions across key technical and operational parameters:

| Parameter | Physical Paper Menu | Static PDF via QR | Food Delivery Aggregator | Enterprise POS | **Menzo (Proposed System)** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hardware Investment** | None | None | Tablet required | Proprietary terminals | **None (Runs on existing devices)** |
| **Setup & Maintenance Cost** | Recurring print costs | Minimal hosting | High commission (15–25%) | High monthly SaaS fees | **Zero / Low-cost cloud tier** |
| **Customer Friction** | Must wait for staff | Poor mobile zooming | App install + OTP login | Staff assistance needed | **Zero install (Instant camera scan)** |
| **Menu Update Latency** | Days (Print cycle) | Minutes (File re-upload) | Moderate (Sync delay) | Real-time | **Immediate (< 1 second)** |
| **Direct Table Ordering** | Manual written order | Not supported | Supported via app | Supported via hardware | **Supported via URL parameter** |
| **Dietary Search & Filters** | None | None | Supported | Limited | **Instant client-side filtering** |
| **Kitchen Order Notification**| Carbon KOT slip | None | Tablet notification | Kitchen printer / KDS | **Real-time browser KDS + Audio chime** |
| **Data Ownership** | None | None | Owned by aggregator | Owned by merchant | **Merchant-controlled database** |

---

## 6. System Requirements Specification

### 6.1 Stakeholder Personas & Requirements
- **Persona 1: Customer (Diner)**  
  - Wants to access the menu immediately without downloading apps or creating accounts.
  - Requires clean visual layout with item descriptions, dish photography, prices, and dietary indicators (Veg, Non-Veg).
  - Wants to search and filter dishes dynamically.
  - Wants to assemble an order in a cart and submit it with their table number.
- **Persona 2: Restaurant Owner / Manager**  
  - Requires an administrative dashboard to manage categories and menu items (CRUD operations).
  - Needs to toggle availability flags ("In Stock" / "Out of Stock") in real time.
  - Needs to generate and print custom QR codes mapped to specific tables (e.g., Table 1, Table 2).
  - Requires visibility into daily order history and top-selling dishes.
- **Persona 3: Kitchen Staff / Floor Captain**  
  - Requires a centralized order queue display that shows incoming orders chronologically.
  - Needs clear audio cues upon order arrival.
  - Needs the ability to transition order statuses: `NEW` $\rightarrow$ `PREPARING` $\rightarrow$ `READY` $\rightarrow$ `COMPLETED`.

### 6.2 Functional Requirements (MoSCoW Prioritization)

| Requirement ID | Module | Functional Description | Priority |
| :--- | :--- | :--- | :---: |
| **FR-01** | Authentication | Restaurant owner registration, secure login, and session persistence via Firebase Auth. | **MUST HAVE** |
| **FR-02** | Menu Management | Administrative CRUD operations for categories, dish names, pricing, descriptions, and dietary tags. | **MUST HAVE** |
| **FR-03** | Inventory Status | Instant one-click toggle to flag dishes as active or out-of-stock, updating the guest view immediately. | **MUST HAVE** |
| **FR-04** | QR Engine & Export | Deterministic QR code generation embedding table parameters (e.g., `/menu?table=T3`), with printable stand canvas rendering. | **MUST HAVE** |
| **FR-05** | Customer Menu View | Responsive mobile web interface with fast search, category navigation, and dish detail view. | **MUST HAVE** |
| **FR-06** | Table Cart & Order Submission | Client-side cart state management, total calculation, table validation, and direct order record creation. | **MUST HAVE** |
| **FR-07** | Kitchen Display System (KDS) | Real-time order dashboard with automatic sound alert on incoming orders and status transition workflow. | **MUST HAVE** |
| **FR-08** | Multi-Table Configuration | Administrative interface to configure floor table counts (1 to 50 tables) and batch export table stands. | **SHOULD HAVE** |
| **FR-09** | Dish Stock Library | Built-in repository of common food items with pre-configured descriptions and photography for rapid menu setup. | **SHOULD HAVE** |
| **FR-10** | Sales Metrics | Dashboard summary charts displaying daily order counts, top-ordered items, and category revenue share. | **SHOULD HAVE** |
| **FR-11** | External Link Sharing | Shareable URL generator formatted for social profiles (Instagram bio, WhatsApp Business). | **COULD HAVE** |

### 6.3 Non-Functional Requirements (NFR)
- **NFR-01: Performance & Network Efficiency:**  
  - Initial guest menu load time must remain under **1.8 seconds** on standard 4G mobile networks.
  - Client-side search and dietary filtering must execute in under **50 milliseconds**.
  - Total core bundle size (HTML, CSS, JS) must not exceed **50 KB gzipped** to guarantee operability on slow wireless networks.
- **NFR-02: Usability & Mobile Ergonomics:**  
  - Responsive layout compliant with mobile viewports ranging from 320px to 768px.
  - Touch targets must adhere to a minimum dimension of **44 × 44 pixels** in compliance with WCAG 2.1 mobile accessibility standards.
- **NFR-03: System Reliability & Availability:**  
  - Service availability target of **99.9%** backed by distributed CDN edge delivery (Firebase Hosting).
  - Client error handling: Local storage caching of menu data prevents application crashes during transient network disconnects.
- **NFR-04: Security & Data Privacy:**  
  - Mandatory HTTPS/TLS 1.3 encryption across all communication endpoints.
  - Anonymous customer model: Zero collection of customer phone numbers or personal credentials, ensuring privacy by design.
  - Multi-tenant Firestore security rules enforcing strict data partition between distinct restaurant accounts.

---

## 7. Technology Selection and Architectural Justification

```
+-------------------------------------------------------------------------------+
|                             SYSTEM ARCHITECTURE                               |
+-------------------------------------------------------------------------------+
|  CLIENT TIER (Mobile Browser - Diners)                                        |
|  - HTML5 Semantic Structure + CSS3 Responsive Design Tokens                   |
|  - Vanilla JavaScript ES6+ (Native DOM manipulation, zero framework overhead) |
|  - Table-parameterized routing (/menu?table=T1)                               |
+-------------------------------------------------------------------------------+
                                       |
                                       | HTTPS / WebSockets
                                       v
+-------------------------------------------------------------------------------+
|  CLOUD SERVICES & PERSISTENCE TIER (Google Firebase)                          |
|  - Firebase Authentication: Restaurant Owner Identity & JWT Session Handling  |
|  - Cloud Firestore: Document Database with Real-Time 'onSnapshot' Listeners   |
|  - Firebase Cloud Storage: Optimized food asset image delivery                |
|  - Firebase Hosting: Worldwide Edge CDN distribution                          |
+-------------------------------------------------------------------------------+
                                       ^
                                       | HTTPS / WebSockets
                                       |
+-------------------------------------------------------------------------------+
|  ADMINISTRATION & KITCHEN TIER (Web Dashboard - Tablet / Desktop)             |
|  - Management Console: Menu CRUD, Inventory Toggles, Sales Metrics            |
|  - Kitchen Display System: Chronological Order Stream with Audio Chime        |
|  - QR Generator Engine: qrcode.js + HTML5 Canvas Table Stand Exporter          |
+-------------------------------------------------------------------------------+
```

### 7.1 Component Justification
1. **Frontend: Vanilla JavaScript (ES6 Modules) over Single-Page Frameworks (React/Angular):**  
   Single-page application frameworks introduce significant initial download overhead (often 250KB–400KB of minified runtime libraries). For a casual diner scanning a QR code inside a restaurant with limited indoor cell reception, this framework overhead causes perceptible loading delays. Using modern Vanilla JavaScript with ES modules ensures the entire initial payload remains under **45KB**, rendering the menu in under 2 seconds.
2. **Build Tool: Vite 5:**  
   Provides rapid local development with native ES module serving, Hot Module Replacement (HMR), and Rollup-based asset optimization for production builds.
3. **Database: Google Cloud Firestore (NoSQL Document Store):**  
   Firestore provides out-of-the-box WebSocket-based document snapshot listeners (`onSnapshot`). When a customer submits an order, Firestore broadcasts the newly created document to the kitchen dashboard with sub-second latency, eliminating the need to architect and maintain a custom WebSocket server.
4. **QR Generation: qrcode.js Engine:**  
   Performs purely client-side vector calculations to render QR codes directly into HTML5 `<canvas>` and SVG elements without routing traffic through third-party QR generation APIs.

---

## 8. Feasibility Analysis

```
                           FEASIBILITY ASSESSMENT
                                     │
         ┌───────────────┬───────────┴───────────┬───────────────┐
         ▼               ▼                       ▼               ▼
   [ TECHNICAL ]   [ ECONOMIC ]            [ OPERATIONAL ]  [ LEGAL/ETHICAL ]
   - Standard Web   - Zero Hardware         - Self-Serve     - No Guest PII
   - Native Cam QR    Investment              5-min Setup    - Allergen Tags
   - WebSocket      - Free Cloud Tier       - Any Screen     - Data Security
     Real-Time        for Development         Compatible
```

1. **Technical Feasibility:**  
   - All modern mobile browsers (Chrome, Safari, Edge, Samsung Internet) support HTML5, CSS Flexbox/Grid, and JavaScript ES6.
   - Built-in camera QR reading is ubiquitous across iOS and Android.
   - Firestore real-time listeners have been verified to propagate order records within 200ms under standard 4G connectivity.
   - *Verdict:* **Technically Feasible.**
2. **Economic Feasibility:**  
   - Development and testing utilize Google Firebase’s free Spark tier (50,000 document reads, 20,000 document writes per day).
   - Production scaling for up to 100 small restaurants remains under Rs. 2,000/month.
   - The platform requires no proprietary hardware, yielding significant operational savings compared to physical print runs (Rs. 25,000 to Rs. 1,50,000/year) and commercial POS leases.
   - *Verdict:* **Economically Feasible.**
3. **Operational Feasibility:**  
   - The restaurant administration interface features a simple onboarding flow that enables menu creation in under 5 minutes.
   - Kitchen and floor staff require no specialized hardware training; the KDS functions on existing kitchen tablets, mobile phones, or checkout counter laptops.
   - *Verdict:* **Operationally Feasible.**
4. **Legal and Ethical Feasibility:**  
   - **Privacy Compliance:** In accordance with the Digital Personal Data Protection (DPDP) Act and GDPR guidelines, diners are not required to provide telephone numbers, email addresses, or personal data to browse or order.
   - **Food Safety:** The interface incorporates explicit allergen tags (Nut Alert, Dairy-Free, Gluten-Free) and dietary classifications (Veg, Non-Veg) to assist guest dietary safety.
   - *Verdict:* **Legally and Ethically Compliant.**

---

## 9. Scope and Limitations

### 9.1 In-Scope (Milestone-1 & Current Working System)
- Dynamic mobile web menu with category navigation, food photography, and dietary tags.
- Client-side real-time dish search and category filtering.
- Table-deterministic QR code generator with downloadable print-ready table tent canvas layouts.
- Restaurant owner admin console for menu management and live availability status toggles.
- Real-time Kitchen Display System (KDS) with visual order cards and auditory chime notifications.
- Local storage session handling for offline resilience during menu browsing.

### 9.2 Limitations & Out-of-Scope (Future Milestones)
- **Direct Digital Payment Gateway:** Payment settlement in the current version is completed table-side or at the billing counter (Cash / UPI / Physical POS terminal). In-app payment gateway integration (e.g., Razorpay / Stripe) is scheduled for subsequent project milestones.
- **Physical Thermal Receipt Printing:** Hardware-level integration via ESC/POS communication protocols over USB/Bluetooth is planned for Phase 2.
- **Offline Order Dispatch:** While menu viewing functions offline through local caching, order dispatch strictly requires an active internet connection to communicate with the kitchen.

---

## 10. Risk Analysis and Mitigation Strategy

| Risk ID | Identified Risk | Impact | Likelihood | Technical Mitigation Strategy |
| :--- | :--- | :---: | :---: | :--- |
| **R-01** | **Weak Dining Room Cellular Connectivity** | High | Medium | Implement aggressive local storage caching for active menu data. Once loaded, the menu remains fully browsable even if the mobile device experiences momentary network disconnects. |
| **R-02** | **Physical QR Code Tampering (Malicious Overlays)** | High | Low | Supply restaurant owners with formatted, high-resolution acrylic table tent templates containing verified domain names and custom center brand logos that cannot be easily mimicked by generic stickers. |
| **R-03** | **Kitchen Order Flooding during Peak Hours** | Medium | Medium | Provide a prominent "Pause Orders" master toggle on the owner dashboard to temporarily suspend online order intake when kitchen capacity is reached. |
| **R-04** | **Restaurateur Menu Entry Inertia** | Medium | Low | Integrate a pre-populated "Dish Library" containing 100+ standard dishes with high-quality photos, descriptions, and dietary tags for one-click catalog generation. |

---

## 11. Proposed Methodology and Work Plan

### 11.1 System Sequence Workflow
1. The customer scans the table QR code using their default smartphone camera.
2. The browser resolves the URL with embedded table parameters (e.g., `/menu?table=T4`).
3. The client application fetches the active menu configuration from Cloud Firestore.
4. The customer browses categories, applies dietary filters, and adds items to the cart.
5. The customer confirms their order; the client submits a new document to the `orders` collection.
6. The Kitchen Display System receives the document via a Firestore snapshot listener and sounds an auditory chime.
7. Kitchen staff transition the order status (`Preparing` $\rightarrow$ `Ready`); the customer's browser reflects the updated status.

### 11.2 Agile Sprint Plan (4 Sprints / 8 Weeks)
- **Sprint 1 (Weeks 1–2): System Foundation & Authentication**  
  Environment configuration (Vite, Firebase, ESLint), Firestore security rules, owner authentication, and base responsive design system.
- **Sprint 2 (Weeks 3–4): Menu Engine & QR Generation**  
  Menu CRUD implementation, dynamic category grouping, vector QR code generator with table parameterization, and print canvas exporter.
- **Sprint 3 (Weeks 5–6): Customer PWA & Order Assembly**  
  Mobile-first customer menu, live search engine (<50ms), dietary filters, interactive cart state, and order payload compilation.
- **Sprint 4 (Weeks 7–8): Kitchen Display, Testing & Quality Assurance**  
  Real-time KDS interface, audio chime alerts, cross-browser compatibility testing (iOS Safari, Android Chrome), and WCAG 2.1 accessibility validation.

---

## 12. Expected Deliverables & Measurable Outcomes

1. **Fully Functional Web Platform:** A live hosted application accessible across mobile and desktop browsers with sub-1.8 second initial load times.
2. **Measurable Operational Impact:** 100% elimination of routine paper menu reprinting expenses, saving partner establishments an estimated Rs. 25,000 to Rs. 1,00,000 annually.
3. **Order Cycle Acceleration:** Reduction of the table-side wait-to-order window from an average of 8–10 minutes down to under 2 minutes.
4. **Academic & Technical Deliverables:**
   - Modular, production-ready codebase hosted on GitHub.
   - Comprehensive Milestone-1 documentation, system architecture specifications, and verification data.
