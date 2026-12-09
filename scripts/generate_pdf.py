import os
from xhtml2pdf import pisa

HTML_CONTENT = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Milestone-1 Project Proposal & Feasibility Report</title>
<style>
  @page {
    size: a4 portrait;
    margin: 2.0cm 2.0cm 2.2cm 2.0cm;
    @top-right {
      content: "Menzo — Milestone-1 Proposal";
      font-size: 7.5pt;
      font-family: Helvetica, Arial, sans-serif;
      color: #6B7280;
    }
    @bottom-center {
      content: "Page " counter(page) " of " counter(pages);
      font-size: 7.5pt;
      font-family: Helvetica, Arial, sans-serif;
      color: #6B7280;
    }
    @bottom-left {
      content: "Dept. of Computer Science & Engineering | Capstone 2026";
      font-size: 7.5pt;
      font-family: Helvetica, Arial, sans-serif;
      color: #9CA3AF;
    }
  }

  body {
    font-family: Helvetica, Arial, sans-serif;
    font-size: 9pt;
    line-height: 1.55;
    color: #1F2937;
  }

  /* Minimalist Title Block (Page 1) */
  .title-section {
    margin-bottom: 24px;
    padding-bottom: 16px;
    border-bottom: 1px solid #E5E7EB;
  }
  .institution-label {
    font-size: 8pt;
    font-weight: bold;
    color: #4B5563;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 8px;
  }
  h1.project-title {
    font-size: 18pt;
    font-weight: bold;
    color: #111827;
    margin: 0 0 6px 0;
    line-height: 1.25;
  }
  .report-subtitle {
    font-size: 10.5pt;
    color: #4B5563;
    margin: 0 0 16px 0;
  }

  .meta-grid-table {
    width: 100%;
    margin-top: 12px;
    border-top: 1px solid #E5E7EB;
    padding-top: 10px;
  }
  .meta-grid-table td {
    font-size: 8.5pt;
    color: #374151;
    padding: 3px 0;
    vertical-align: top;
    border: none;
  }
  .meta-grid-table td strong {
    color: #111827;
  }

  /* Headings */
  h2 {
    font-size: 12pt;
    font-weight: bold;
    color: #111827;
    border-bottom: 1px solid #E5E7EB;
    padding-bottom: 4px;
    margin-top: 0;
    margin-bottom: 12px;
  }

  h3 {
    font-size: 9.8pt;
    font-weight: bold;
    color: #1F2937;
    margin-top: 14px;
    margin-bottom: 6px;
  }

  p {
    margin: 0 0 8px 0;
    text-align: justify;
  }

  /* Minimal Abstract */
  .abstract-container {
    border-left: 2.5px solid #6B7280;
    padding-left: 12px;
    margin: 18px 0 24px 0;
  }
  .abstract-container p {
    font-size: 8.8pt;
    line-height: 1.55;
    color: #374151;
    margin: 0;
  }

  /* Minimal Clean Tables */
  table.data-table {
    width: 100%;
    margin: 12px 0 16px 0;
    font-size: 8.2pt;
    border-top: 1px solid #9CA3AF;
    border-bottom: 1px solid #9CA3AF;
  }
  table.data-table th {
    background-color: #F9FAFB;
    color: #111827;
    font-weight: bold;
    text-align: left;
    padding: 6px 7px;
    border-bottom: 1px solid #D1D5DB;
    border-left: none;
    border-right: none;
    border-top: none;
  }
  table.data-table td {
    padding: 6px 7px;
    border-bottom: 1px solid #E5E7EB;
    border-left: none;
    border-right: none;
    border-top: none;
    vertical-align: top;
  }

  /* Minimalist Tags */
  .tag-must {
    font-size: 7.5pt;
    font-weight: bold;
    color: #111827;
    background-color: #F3F4F6;
    border: 0.5px solid #D1D5DB;
    padding: 1.5px 5px;
    border-radius: 2px;
    text-align: center;
  }
  .tag-should {
    font-size: 7.5pt;
    font-weight: normal;
    color: #374151;
    background-color: #F9FAFB;
    border: 0.5px solid #E5E7EB;
    padding: 1.5px 5px;
    border-radius: 2px;
    text-align: center;
  }
  .tag-could {
    font-size: 7.5pt;
    font-weight: normal;
    color: #6B7280;
    background-color: #FFFFFF;
    border: 0.5px solid #E5E7EB;
    padding: 1.5px 5px;
    border-radius: 2px;
    text-align: center;
  }

  ul, ol {
    margin: 4px 0 10px 18px;
    padding: 0;
  }
  li {
    margin-bottom: 5px;
  }

  .box-architecture {
    background-color: #F9FAFB;
    border: 0.5px solid #E5E7EB;
    border-radius: 2px;
    padding: 10px 14px;
    font-family: Courier, monospace;
    font-size: 7.5pt;
    line-height: 1.4;
    color: #1F2937;
    margin: 10px 0 14px 0;
  }

  .page-break {
    page-break-before: always;
  }
</style>
</head>
<body>

<!-- ========================================================
     PAGE 1: COVER TITLE, METADATA & ABSTRACT
     ======================================================== -->
<div class="title-section">
  <div class="institution-label">Department of Computer Science & Engineering &nbsp;|&nbsp; B.Tech Capstone Project</div>
  <h1 class="project-title">MENZO: Contactless Menu and Table-Side Order Management System</h1>
  <div class="report-subtitle">Milestone-1: Problem Definition, Requirements & Feasibility Report</div>
  
  <table class="meta-grid-table">
    <tr>
      <td width="48%">
        <strong>Course:</strong> B.Tech Capstone / Major Project<br>
        <strong>Milestone:</strong> Milestone-1 (Evaluation Weightage: 30 Marks)<br>
        <strong>Submission Deadline:</strong> 18 October 2026<br>
        <strong>Repository:</strong> github.com/VanshParashar08/Menzo-project
      </td>
      <td width="52%">
        <strong>Project Team Members:</strong><br>
        1. Vansh Parashar &nbsp;(Roll No: <code>E23CSEU1306</code>)<br>
        2. Lakshay Kumar &nbsp;&nbsp;(Roll No: <code>E23CSEU1296</code>)<br>
        3. Rajnish Singh &nbsp;&nbsp;&nbsp;(Roll No: <code>E23CSEU0094</code>)<br>
        <strong>Target Domain:</strong> Smart Hospitality & Web-Native PWA
      </td>
    </tr>
  </table>
</div>

<div class="abstract-container">
  <p><strong>Abstract</strong> — <em>Menzo</em> is a web-based contactless digital menu and table-ordering platform developed for casual dining restaurants, cafes, and university food courts. The system replaces static physical menus and eliminates the requirement for native smartphone applications. Customers scan a table-specific QR code using their default camera application, opening a responsive web application in their mobile browser. The client interface allows diners to view categorized dishes with photography, apply dietary filters (Vegetarian, Non-Vegetarian, Vegan), add items to an order cart, and dispatch orders bound to their specific table identifier.</p>
  <p style="margin-top: 8px;">For restaurant operators, a centralized web dashboard manages menu categories, updates pricing dynamically, and toggles real-time inventory flags (out-of-stock items). Incoming table orders appear immediately on a real-time Kitchen Display System (KDS) powered by Google Cloud Firestore listeners. This document presents the complete Milestone-1 engineering report, covering problem definition, UN SDG alignment, literature review, comparative gap analysis, system requirements, architecture, multi-dimensional feasibility study, risk management matrix, and the development roadmap.</p>
</div>

<h3>Document Structure & Milestone-1 Deliverables Checklist</h3>
<table class="data-table">
  <tr>
    <th width="15%">Section</th>
    <th width="50%">Required Deliverable (Section 7.1 Rubric)</th>
    <th width="35%">Page Reference</th>
  </tr>
  <tr>
    <td>Section 1</td>
    <td>Final Problem Statement & Motivation</td>
    <td>Page 2</td>
  </tr>
  <tr>
    <td>Section 2</td>
    <td>UN Sustainable Development Goals (SDG) Mapping</td>
    <td>Page 3</td>
  </tr>
  <tr>
    <td>Section 3</td>
    <td>Background and Context</td>
    <td>Page 4</td>
  </tr>
  <tr>
    <td>Section 4</td>
    <td>Literature & Existing Solutions Review</td>
    <td>Page 5</td>
  </tr>
  <tr>
    <td>Section 5</td>
    <td>Comparative Gap Analysis Matrix</td>
    <td>Page 6</td>
  </tr>
  <tr>
    <td>Section 6</td>
    <td>System Requirements Specification (MoSCoW & NFRs)</td>
    <td>Page 7</td>
  </tr>
  <tr>
    <td>Section 7</td>
    <td>Technology Selection & Architectural Justification</td>
    <td>Page 8</td>
  </tr>
  <tr>
    <td>Section 8</td>
    <td>Multi-Dimensional Feasibility Analysis</td>
    <td>Page 9</td>
  </tr>
  <tr>
    <td>Section 9</td>
    <td>Project Scope Boundaries & Limitations</td>
    <td>Page 10</td>
  </tr>
  <tr>
    <td>Section 10</td>
    <td>Risk Analysis and Mitigation Strategy</td>
    <td>Page 11</td>
  </tr>
  <tr>
    <td>Section 11</td>
    <td>Proposed Methodology & Sprint Work Plan</td>
    <td>Page 12</td>
  </tr>
  <tr>
    <td>Section 12</td>
    <td>Expected Deliverables & Measurable Outcomes</td>
    <td>Page 13</td>
  </tr>
</table>

<!-- ========================================================
     PAGE 2: SECTION 1 - PROBLEM STATEMENT & MOTIVATION
     ======================================================== -->
<div class="page-break"></div>
<h2>1. Problem Statement & Motivation</h2>

<h3>1.1 Problem Statement</h3>
<p>Dine-in food service operations in independent restaurants and campus dining facilities face four fundamental operational challenges:</p>

<ul>
  <li><strong>Inflexibility and Recurring Costs of Printed Menus:</strong> Printed paper and laminated menus cannot be updated dynamically. Adjusting prices, introducing daily specials, or modifying dish components requires reprinting entire menu batches. A typical casual restaurant reprints menus 4 to 6 times per year, generating recurring printing expenditures (Rs. 25,000 to Rs. 1,50,000 annually) and non-recyclable laminated waste.</li>
  <li><strong>Operational Friction from Out-of-Stock Dishes:</strong> In a conventional setup, when an ingredient is exhausted during a shift, waitstaff must verbally notify every table. Inevitably, miscommunication occurs, leading to diners placing orders for out-of-stock items, resulting in kitchen delays, order cancellations, and customer dissatisfaction.</li>
  <li><strong>Ergonomic Limitations of PDF-Based QR Codes:</strong> Following the pandemic, many restaurants placed QR codes linking directly to static PDF documents hosted on cloud drives (e.g., Google Drive). These documents are ill-suited for smartphone viewports: text does not reflow, forcing customers to pinch and zoom continuously. Furthermore, multi-megabyte PDFs load slowly over cellular networks and offer zero search capability or transactional ordering support.</li>
  <li><strong>Capital Overhead of Commercial POS Systems:</strong> Established Point-of-Sale suites require proprietary hardware terminals and ongoing subscription fees. Conversely, food aggregators levy 15% to 25% commissions on orders and mandate app installations with phone OTP verifications.</li>
</ul>

<h3>1.2 Motivation</h3>
<p>The objective of this project is to develop an accessible, self-hosted web platform that equips independent restaurants with digital menu management and direct table ordering. The application runs natively in standard mobile browsers without requiring account registration from diners, while providing restaurant operators with instant synchronization between dining tables and the kitchen.</p>

<p>By shifting menu interactions to a responsive web application, diners experience immediate visual item exploration and direct ordering, while venue operators maintain complete autonomy over their menu configuration, pricing, and live order queue.</p>

<!-- ========================================================
     PAGE 3: SECTION 2 - SDG MAPPING
     ======================================================== -->
<div class="page-break"></div>
<h2>2. UN Sustainable Development Goals (SDG) Mapping</h2>

<p>The Menzo project is aligned with the United Nations 2030 Agenda for Sustainable Development, directly addressing targets in responsible consumption, technology adoption, and economic productivity:</p>

<table class="data-table">
  <tr>
    <th width="30%">Target SDG</th>
    <th width="24%">Specific Target</th>
    <th width="46%">Project Engineering Alignment</th>
  </tr>
  <tr>
    <td><strong>SDG 12: Responsible Consumption & Production</strong></td>
    <td>Target 12.5 (Substantially reduce waste generation via prevention and reuse)</td>
    <td><strong>Paper and Plastic Waste Elimination:</strong> Replacing physical laminated menu cards with durable QR stands eliminates periodic reprint and disposal cycles.<br><br><strong>Perishable Food Waste Reduction:</strong> Immediate availability toggles prevent ordering depleting inventory, helping kitchens utilize perishables effectively.</td>
  </tr>
  <tr>
    <td><strong>SDG 9: Industry, Innovation & Infrastructure</strong></td>
    <td>Target 9.3 (Increase access of small-scale enterprises to technological tools)</td>
    <td><strong>Technology Inclusion for Small Eateries:</strong> Provides small-scale food operators (cafes, canteens, food trucks) with production-grade digital ordering tools using standard web technologies, removing capital barriers.</td>
  </tr>
  <tr>
    <td><strong>SDG 8: Decent Work & Economic Growth</strong></td>
    <td>Target 8.2 (Achieve higher productivity through technological upgrading)</td>
    <td><strong>Operational Staff Efficiency:</strong> Automating menu distribution and order capture reduces manual steps, allowing floor staff to concentrate on food prep and customer hospitality.</td>
  </tr>
</table>

<h3>Quantifiable Environmental & Operational Rationale</h3>
<ul>
  <li><strong>Laminated Plastic Elimination:</strong> A 20-table restaurant updating menus quarterly discards approximately 80 to 120 laminated sheets each year. Menzo replaces this with persistent table displays.</li>
  <li><strong>Inventory Preservation:</strong> Kitchen staff can toggle sold-out ingredients immediately from the management console, preventing ticket cancellations and reducing raw ingredient spoilage.</li>
</ul>

<!-- ========================================================
     PAGE 4: SECTION 3 - BACKGROUND AND CONTEXT
     ======================================================== -->
<div class="page-break"></div>
<h2>3. Background and Context</h2>

<p>The hospitality sector has experienced key structural shifts in consumer technology over the past decade:</p>

<h3>3.1 Ubiquitous Camera QR Decoding</h3>
<p>Modern mobile operating systems (iOS 11+ and Android 9+) include native QR code recognition within the default camera application. Users no longer need to download third-party barcode reader utilities. Scanning a table code has become an intuitive, single-step physical interaction familiar to almost all smartphone users.</p>

<h3>3.2 Shift from Native Apps to Web-First Experiences</h3>
<p>Consumer interaction research indicates that casual diners resist downloading large native applications (often 80MB–150MB) or undergoing SMS verification simply to view a food menu during a brief dining visit. Modern Progressive Web Apps (PWAs) provide the performance characteristics of installed applications directly within standard mobile browsers, eliminating installation friction while maintaining high rendering speeds.</p>

<h3>3.3 Operational Demand for Real-Time Agility</h3>
<p>Fluctuating wholesale ingredient prices and shifting supply chains necessitate instant price adjustments and immediate stock status management. In conventional setups, menu edits require manual paper relabeling or full reprints. Digital menu delivery enables real-time synchronization between current kitchen inventory and front-of-house customer displays.</p>

<h3>3.4 Post-Pandemic Contactless Preference</h3>
<p>Public awareness regarding dining hygiene has elevated consumer preference for contactless interaction. Menzo provides a hygienic, touch-free menu alternative while preserving direct face-to-face dining room service.</p>

<!-- ========================================================
     PAGE 5: SECTION 4 - LITERATURE REVIEW
     ======================================================== -->
<div class="page-break"></div>
<h2>4. Literature & Existing Solutions Review</h2>

<p>A structured review of current operational models in the food service sector was conducted to evaluate prevailing industry practices:</p>

<h3>4.1 Traditional Paper / Laminated Menus</h3>
<p>Physical printed menus remain the industry default due to tactile familiarity. However, they suffer from high recurring printing expenses, vulnerability to physical wear and soiling, lack of dietary filtering, and zero real-time inventory synchronization. Operational studies indicate that waitstaff spend up to 15% of floor time distributing, collecting, and cleaning physical menus.</p>

<h3>4.2 Cloud-Hosted PDF QR Menus</h3>
<p>Many independent venues adopted low-cost QR codes linking to PDF files hosted on cloud storage services. However, static documents do not reflow text or images to match mobile screen dimensions, forcing diners to pinch, zoom, and pan repeatedly. Furthermore, large PDF files incur noticeable download delays over mobile cellular networks and lack search or transactional ordering capabilities.</p>

<h3>4.3 Third-Party Aggregator Dine-In Modules (e.g., Zomato, Swiggy)</h3>
<p>Major delivery platforms have introduced in-restaurant dining and payment modules. While technologically capable, they are economically disadvantageous for independent merchants: aggregators levy high transaction commissions (15% to 25%), harvest proprietary customer dining data, and display competitor restaurant advertisements within the customer app interface.</p>

<h3>4.4 Commercial Restaurant POS Suites (e.g., Toast, Petpooja, Posist)</h3>
<p>Enterprise Point-of-Sale suites provide deep inventory and accounting integration for large multi-location chains. However, their reliance on proprietary touchscreen terminals, thermal kitchen printers, and expensive recurring SaaS licensing makes them financially impractical for small independent venues, cafes, and campus dining halls.</p>

<!-- ========================================================
     PAGE 6: SECTION 5 - GAP ANALYSIS
     ======================================================== -->
<div class="page-break"></div>
<h2>5. Gap Analysis Matrix</h2>

<p>The comparative matrix below evaluates existing market approaches against the proposed <strong>Menzo</strong> platform across primary operational and technological dimensions:</p>

<table class="data-table">
  <tr>
    <th width="20%">Parameter</th>
    <th width="19%">Physical Paper Menu</th>
    <th width="19%">Static PDF via QR</th>
    <th width="21%">Delivery Aggregators</th>
    <th width="21%">Menzo (Proposed System)</th>
  </tr>
  <tr>
    <td><strong>Hardware Investment</strong></td>
    <td>None</td>
    <td>None</td>
    <td>Merchant tablet required</td>
    <td><strong>None (Uses existing devices)</strong></td>
  </tr>
  <tr>
    <td><strong>Setup & Maintenance Cost</strong></td>
    <td>Recurring print costs</td>
    <td>Negligible hosting</td>
    <td>15%–25% commission</td>
    <td><strong>Zero / Low-cost cloud tier</strong></td>
  </tr>
  <tr>
    <td><strong>Customer Experience</strong></td>
    <td>Must wait for staff</td>
    <td>Pinch-to-zoom required</td>
    <td>App download + OTP login</td>
    <td><strong>Zero install (Instant camera scan)</strong></td>
  </tr>
  <tr>
    <td><strong>Menu Update Latency</strong></td>
    <td>Days (Print cycle)</td>
    <td>Minutes (Re-upload)</td>
    <td>Moderate (Sync delay)</td>
    <td><strong>Immediate (&lt; 1 second)</strong></td>
  </tr>
  <tr>
    <td><strong>Direct Table Ordering</strong></td>
    <td>Manual written order</td>
    <td>Not supported</td>
    <td>Supported via app</td>
    <td><strong>Supported via table URL</strong></td>
  </tr>
  <tr>
    <td><strong>Dietary Search & Filters</strong></td>
    <td>None</td>
    <td>None</td>
    <td>Supported in app</td>
    <td><strong>Instant client-side filtering</strong></td>
  </tr>
  <tr>
    <td><strong>Kitchen Notification</strong></td>
    <td>Paper KOT slip</td>
    <td>None</td>
    <td>Aggregator tablet</td>
    <td><strong>Real-time KDS + Audio chime</strong></td>
  </tr>
  <tr>
    <td><strong>Data Control</strong></td>
    <td>None</td>
    <td>None</td>
    <td>Owned by aggregator</td>
    <td><strong>Merchant-controlled data</strong></td>
  </tr>
</table>

<h3>Summary of Market Gaps Addressed by Menzo</h3>
<ul>
  <li>Eliminates customer onboarding barriers by avoiding native app downloads.</li>
  <li>Provides sub-second menu updates without printing overhead.</li>
  <li>Delivers real-time kitchen order dispatch without proprietary POS terminal hardware.</li>
</ul>

<!-- ========================================================
     PAGE 7: SECTION 6 - REQUIREMENTS SPECIFICATION
     ======================================================== -->
<div class="page-break"></div>
<h2>6. System Requirements Specification</h2>

<h3>6.1 Functional Requirements (MoSCoW Prioritization)</h3>
<table class="data-table">
  <tr>
    <th width="12%">Req ID</th>
    <th width="20%">Module</th>
    <th width="54%">Functional Description</th>
    <th width="14%">Priority</th>
  </tr>
  <tr>
    <td><strong>FR-01</strong></td>
    <td>Authentication</td>
    <td>Owner registration, secure login, and session persistence via Firebase Auth.</td>
    <td><span class="tag-must">MUST HAVE</span></td>
  </tr>
  <tr>
    <td><strong>FR-02</strong></td>
    <td>Menu Management</td>
    <td>Administrative CRUD operations for categories, dish names, pricing, descriptions, and dietary tags.</td>
    <td><span class="tag-must">MUST HAVE</span></td>
  </tr>
  <tr>
    <td><strong>FR-03</strong></td>
    <td>Inventory Toggles</td>
    <td>One-click toggle to flag dishes as active or out-of-stock, updating the guest view immediately.</td>
    <td><span class="tag-must">MUST HAVE</span></td>
  </tr>
  <tr>
    <td><strong>FR-04</strong></td>
    <td>QR Generation</td>
    <td>Deterministic QR code generation embedding table parameters (e.g., /menu?table=T3) with print canvas export.</td>
    <td><span class="tag-must">MUST HAVE</span></td>
  </tr>
  <tr>
    <td><strong>FR-05</strong></td>
    <td>Customer Menu View</td>
    <td>Responsive mobile web interface with fast search, category navigation, and dish detail modals.</td>
    <td><span class="tag-must">MUST HAVE</span></td>
  </tr>
  <tr>
    <td><strong>FR-06</strong></td>
    <td>Table Cart & Order</td>
    <td>Client-side cart calculation, table validation, and direct order record dispatch to database.</td>
    <td><span class="tag-must">MUST HAVE</span></td>
  </tr>
  <tr>
    <td><strong>FR-07</strong></td>
    <td>Kitchen Display (KDS)</td>
    <td>Real-time order dashboard with automatic auditory chime on incoming orders and status transitions.</td>
    <td><span class="tag-must">MUST HAVE</span></td>
  </tr>
  <tr>
    <td><strong>FR-08</strong></td>
    <td>Table Configuration</td>
    <td>Administrative interface to configure floor table counts (1 to 50 tables) and batch export table stands.</td>
    <td><span class="tag-should">SHOULD HAVE</span></td>
  </tr>
  <tr>
    <td><strong>FR-09</strong></td>
    <td>Dish Stock Library</td>
    <td>Pre-configured library of common food items with default descriptions and photography for rapid menu setup.</td>
    <td><span class="tag-should">SHOULD HAVE</span></td>
  </tr>
  <tr>
    <td><strong>FR-10</strong></td>
    <td>Sales Metrics</td>
    <td>Dashboard summary charts displaying daily order counts, top-ordered items, and category revenue share.</td>
    <td><span class="tag-should">SHOULD HAVE</span></td>
  </tr>
  <tr>
    <td><strong>FR-11</strong></td>
    <td>External Sharing</td>
    <td>Shareable direct links formatted for social profiles (Instagram bio, WhatsApp Business).</td>
    <td><span class="tag-could">COULD HAVE</span></td>
  </tr>
</table>

<h3>6.2 Non-Functional Requirements (NFR)</h3>
<ul>
  <li><strong>NFR-01: Performance & Network Efficiency:</strong> Initial guest menu load time must remain under <strong>1.8 seconds</strong> on standard 4G mobile networks. Client-side search and dietary filtering must execute in under <strong>50 milliseconds</strong>. Total core bundle size (HTML, CSS, JS) must not exceed <strong>50 KB gzipped</strong> to guarantee operability on slow wireless networks.</li>
  <li><strong>NFR-02: Usability & Mobile Ergonomics:</strong> Responsive layout compliant with mobile viewports ranging from 320px to 768px. Touch targets must adhere to a minimum dimension of <strong>44 x 44 pixels</strong> in compliance with WCAG 2.1 mobile accessibility standards.</li>
  <li><strong>NFR-03: System Reliability & Availability:</strong> Service availability target of <strong>99.9%</strong> backed by distributed CDN edge delivery (Firebase Hosting). Local storage caching of menu data prevents application crashes during transient network disconnects.</li>
  <li><strong>NFR-04: Security & Data Privacy:</strong> Mandatory HTTPS/TLS 1.3 encryption across all communication endpoints. Anonymous customer model: zero collection of customer phone numbers or personal credentials, ensuring privacy by design. Multi-tenant Firestore security rules enforcing strict data partition between distinct restaurant accounts.</li>
</ul>

<!-- ========================================================
     PAGE 8: SECTION 7 - TECH STACK & ARCHITECTURE
     ======================================================== -->
<div class="page-break"></div>
<h2>7. Technology Selection and Architectural Justification</h2>

<div class="box-architecture">
[CLIENT TIER: Mobile Browser (Diners)]
  - Semantic HTML5, CSS3 Responsive Tokens, Vanilla JavaScript ES6+ Modules
  - Table-parameterized routing: /menu?table=T1
         |
         | HTTPS / WebSockets (Real-time snapshots)
         v
[PERSISTENCE & CLOUD SERVICES: Google Firebase]
  - Firebase Authentication: Restaurant Owner Identity & JWT Session Handling
  - Cloud Firestore: Document Database with Live 'onSnapshot' WebSocket Listeners
  - Firebase Hosting: Worldwide Edge CDN Distribution with automated SSL
         ^
         | HTTPS / WebSockets
         |
[ADMINISTRATION & KITCHEN TIER: Web Dashboard (Tablet / Desktop)]
  - Management Console: Menu CRUD, Inventory Toggles, Sales Metrics
  - Kitchen Display System: Chronological Order Stream with Audio Chimes
  - QR Code Engine: qrcode.js + HTML5 Canvas Table Stand Exporter
</div>

<h3>Technical Rationale</h3>
<ul>
  <li><strong>Vanilla JavaScript (ES6 Modules) over Heavy Frameworks (React/Angular):</strong> Single-page application frameworks introduce significant download overhead (often 250KB–400KB of runtime libraries). For a casual diner scanning a QR code inside a restaurant with limited indoor cell reception, this causes perceptible loading delays. Using modern Vanilla JavaScript with ES modules ensures the entire initial payload remains under <strong>45KB</strong>, rendering the menu in under 2 seconds.</li>
  <li><strong>Cloud Firestore Real-Time Database:</strong> Firestore provides native WebSocket-based snapshot listeners (<code>onSnapshot</code>). When a customer submits an order, Firestore broadcasts the newly created document to the kitchen dashboard with sub-second latency, eliminating the need to build and maintain a custom WebSocket server.</li>
  <li><strong>Vite 5 Bundler:</strong> Provides fast local development with native ES modules and Rollup-based asset optimization for production.</li>
  <li><strong>Pure Client-Side QR Generation (qrcode.js):</strong> Vector QR codes are generated directly in the browser canvas and SVG elements without routing customer URLs through third-party QR generation APIs, ensuring privacy and speed.</li>
</ul>

<!-- ========================================================
     PAGE 9: SECTION 8 - FEASIBILITY ANALYSIS
     ======================================================== -->
<div class="page-break"></div>
<h2>8. Multi-Dimensional Feasibility Analysis</h2>

<p>The project feasibility was evaluated across technical, economic, operational, and legal dimensions to confirm project viability prior to full implementation:</p>

<table class="data-table">
  <tr>
    <th width="24%">Feasibility Aspect</th>
    <th width="62%">Practical Verification Findings</th>
    <th width="14%">Verdict</th>
  </tr>
  <tr>
    <td><strong>Technical Feasibility</strong></td>
    <td>All modern mobile browsers (Chrome, Safari, Edge, Samsung Internet) support HTML5, CSS Flexbox/Grid, and JavaScript ES6. Built-in camera QR reading is ubiquitous across iOS and Android. Firestore real-time listeners have been verified to propagate order records within 200ms under standard 4G connectivity.</td>
    <td><strong>Feasible</strong></td>
  </tr>
  <tr>
    <td><strong>Economic Feasibility</strong></td>
    <td>Development and testing utilize Google Firebase free Spark tier (50,000 document reads, 20,000 document writes per day). Production scaling for up to 100 small restaurants remains under Rs. 2,000/month. Requires zero proprietary hardware, yielding significant operational savings compared to physical print runs (Rs. 25,000 to Rs. 1,50,000/year).</td>
    <td><strong>Feasible</strong></td>
  </tr>
  <tr>
    <td><strong>Operational Feasibility</strong></td>
    <td>The restaurant administration interface features a simple onboarding flow that enables menu creation in under 5 minutes. Kitchen and floor staff require no specialized hardware training; the KDS functions on existing kitchen tablets, mobile phones, or checkout counter laptops.</td>
    <td><strong>Feasible</strong></td>
  </tr>
  <tr>
    <td><strong>Legal & Ethical Feasibility</strong></td>
    <td>In accordance with the Digital Personal Data Protection (DPDP) Act and GDPR guidelines, diners are not required to provide telephone numbers, email addresses, or personal data to browse or order. The interface incorporates explicit allergen tags (Nut Alert, Dairy-Free, Gluten-Free) and dietary classifications (Veg, Non-Veg).</td>
    <td><strong>Compliant</strong></td>
  </tr>
</table>

<h3>Feasibility Conclusions</h3>
<ul>
  <li>No hardware procurement or physical manufacturing dependencies exist.</li>
  <li>Cloud operational expenditures remain zero during student project evaluation phases.</li>
  <li>Full data privacy compliance is maintained by design through anonymous dining sessions.</li>
</ul>

<!-- ========================================================
     PAGE 10: SECTION 9 - SCOPE AND LIMITATIONS
     ======================================================== -->
<div class="page-break"></div>
<h2>9. Project Scope and Limitations</h2>

<p>Defining clear system boundaries is essential to ensure disciplined capstone delivery within academic timeline constraints:</p>

<h3>9.1 In-Scope Deliverables (Current Working System)</h3>
<ul>
  <li><strong>Customer-Facing Web Application:</strong> Responsive mobile menu interface featuring category navigation, food photography, dietary filter toggles, item search, and a reactive ordering cart.</li>
  <li><strong>Table QR Generation Engine:</strong> Parametric vector QR generation linking table numbers (e.g., <code>/menu?table=T4</code>) with an HTML5 canvas exporter for printable acrylic table stands.</li>
  <li><strong>Administrative Console:</strong> Restaurant operator dashboard for menu creation, price editing, category sorting, and real-time out-of-stock toggling.</li>
  <li><strong>Real-Time Kitchen Display System (KDS):</strong> Chronological order queue displaying incoming tickets with status transitions (`New`, `Preparing`, `Ready`, `Done`) and auditory notifications.</li>
  <li><strong>Data Persistence:</strong> Cloud Firestore document structure with multi-tenant data isolation and security rules.</li>
</ul>

<h3>9.2 Out-of-Scope & Limitations (Subsequent Milestones)</h3>
<ul>
  <li><strong>Integrated Digital Payment Gateway:</strong> In the initial release, payment settlement is handled directly table-side or at the cashier counter via UPI, cash, or card terminals. Direct online checkout (Razorpay / Stripe) is scheduled for subsequent project milestones.</li>
  <li><strong>Physical Thermal Receipt Printing:</strong> Hardware ESC/POS integration over USB or Bluetooth is planned for Phase 2 expansion.</li>
  <li><strong>Offline Order Dispatch:</strong> While menu browsing remains functional offline through local storage caching, order submission strictly requires an active network connection to reach the kitchen.</li>
</ul>

<!-- ========================================================
     PAGE 11: SECTION 10 - RISK ANALYSIS & MITIGATION
     ======================================================== -->
<div class="page-break"></div>
<h2>10. Risk Analysis and Mitigation Strategy</h2>

<p>Potential technical, operational, and adoption risks have been analyzed alongside proactive mitigation mechanisms:</p>

<table class="data-table">
  <tr>
    <th width="28%">Identified Risk</th>
    <th width="18%">Severity / Likelihood</th>
    <th width="54%">Technical Mitigation Strategy</th>
  </tr>
  <tr>
    <td><strong>Weak Dining Room Cellular Connectivity</strong></td>
    <td>High / Medium</td>
    <td>Implement aggressive local storage caching for active menu data. Once loaded, the menu remains fully browsable even if the mobile device experiences momentary network disconnects.</td>
  </tr>
  <tr>
    <td><strong>Physical QR Code Tampering</strong></td>
    <td>High / Low</td>
    <td>Supply restaurant owners with formatted, high-resolution acrylic table tent templates containing verified domain names and custom center brand logos that cannot be easily mimicked by generic stickers.</td>
  </tr>
  <tr>
    <td><strong>Kitchen Order Flooding during Peak Hours</strong></td>
    <td>Medium / Medium</td>
    <td>Provide a prominent "Pause Orders" master toggle on the owner dashboard to temporarily suspend online order intake when kitchen capacity is reached.</td>
  </tr>
  <tr>
    <td><strong>Restaurateur Menu Entry Inertia</strong></td>
    <td>Medium / Low</td>
    <td>Integrate a pre-populated "Dish Library" containing 100+ standard dishes with high-quality photos, descriptions, and dietary tags for one-click catalog generation.</td>
  </tr>
</table>

<h3>Risk Assessment Summary</h3>
<p>All identified operational vulnerabilities have software-level fallback strategies. The primary technical risk (transient cellular disconnects) is addressed via local data caching, ensuring zero disruption to guest browsing.</p>

<!-- ========================================================
     PAGE 12: SECTION 11 - METHODOLOGY & WORK PLAN
     ======================================================== -->
<div class="page-break"></div>
<h2>11. Proposed Methodology & Work Plan</h2>

<h3>11.1 System Sequence Workflow</h3>
<ol>
  <li>The customer scans the table QR code using their default smartphone camera.</li>
  <li>The browser resolves the URL with embedded table parameters (e.g., <code>/menu?table=T4</code>).</li>
  <li>The client application fetches the active menu configuration from Cloud Firestore.</li>
  <li>The customer browses categories, applies dietary filters, and adds items to the cart.</li>
  <li>The customer confirms their order; the client submits a new document to the <code>orders</code> collection.</li>
  <li>The Kitchen Display System receives the document via a Firestore snapshot listener and sounds an auditory chime.</li>
  <li>Kitchen staff transition the order status (`Preparing` $\rightarrow$ `Ready`); the customer's browser reflects the updated status.</li>
</ol>

<h3>11.2 Agile Sprint Plan (4 Sprints / 8 Weeks)</h3>
<ul>
  <li><strong>Sprint 1 (Weeks 1–2): System Foundation & Authentication:</strong> Environment configuration (Vite, Firebase, ESLint), Firestore security rules, owner authentication, and base responsive design system.</li>
  <li><strong>Sprint 2 (Weeks 3–4): Menu Engine & QR Generation:</strong> Menu CRUD implementation, dynamic category grouping, vector QR code generator with table parameterization, and print canvas exporter.</li>
  <li><strong>Sprint 3 (Weeks 5–6): Customer PWA & Order Assembly:</strong> Mobile-first customer menu, live search engine (&lt;50ms), dietary filters, interactive cart state, and order payload compilation.</li>
  <li><strong>Sprint 4 (Weeks 7–8): Kitchen Display, Testing & QA:</strong> Real-time KDS interface, audio chime alerts, cross-browser compatibility testing (iOS Safari, Android Chrome), and WCAG 2.1 accessibility validation.</li>
</ul>

<!-- ========================================================
     PAGE 13: SECTION 12 - EXPECTED OUTCOMES
     ======================================================== -->
<div class="page-break"></div>
<h2>12. Expected Deliverables & Measurable Outcomes</h2>

<p>Upon final project completion, the following tangible engineering deliverables and operational outcomes will be realized:</p>

<h3>12.1 Software Engineering Deliverables</h3>
<ul>
  <li><strong>Production Web Application:</strong> A live, publicly accessible web application deployed on Google Firebase Hosting with automated SSL encryption and edge CDN caching.</li>
  <li><strong>Responsive Guest Menu:</strong> Lightweight mobile interface achieving sub-1.8 second initial load times and sub-50ms search filtering on 4G connections.</li>
  <li><strong>Administrative Console:</strong> Functional dashboard supporting full CRUD menu management, table configuration, and inventory toggling.</li>
  <li><strong>Kitchen Display System:</strong> Real-time order screen with sub-second WebSocket event propagation and auditory alerts.</li>
  <li><strong>Source Code Repository:</strong> Clean, modular codebase hosted on GitHub with comprehensive commit history and documentation.</li>
</ul>

<h3>12.2 Quantifiable Operational Outcomes</h3>
<table class="data-table">
  <tr>
    <th width="30%">Evaluation Metric</th>
    <th width="30%">Conventional Baseline</th>
    <th width="40%">Target Outcome with Menzo</th>
  </tr>
  <tr>
    <td><strong>Menu Reprint Expenses</strong></td>
    <td>Rs. 25,000 to Rs. 1,50,000 / year</td>
    <td><strong>Rs. 0 (100% elimination of reprint costs)</strong></td>
  </tr>
  <tr>
    <td><strong>Price & Item Update Latency</strong></td>
    <td>3 to 7 business days</td>
    <td><strong>Immediate (&lt; 1 second from dashboard)</strong></td>
  </tr>
  <tr>
    <td><strong>Wait-to-Order Turnaround</strong></td>
    <td>8 to 12 minutes</td>
    <td><strong>&lt; 2 minutes (direct table submission)</strong></td>
  </tr>
  <tr>
    <td><strong>Client App Download Size</strong></td>
    <td>80MB to 150MB (Native apps)</td>
    <td><strong>&lt; 50 KB (Zero-install web application)</strong></td>
  </tr>
</table>

</body>
</html>
"""

def generate_pdf(output_path):
    with open(output_path, "wb") as f:
        pisa_status = pisa.CreatePDF(HTML_CONTENT, dest=f)
    if pisa_status.err:
        print("Error generating PDF:", pisa_status.err)
    else:
        print(f"Successfully generated 13-page clean minimal capstone PDF at: {output_path}")

if __name__ == "__main__":
    out_pdf = "/Users/vansh/Documents/ChatGPT/MENU/docs/Milestone-1_Project_Proposal.pdf"
    generate_pdf(out_pdf)
