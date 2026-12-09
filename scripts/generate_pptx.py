import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_deck(output_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Minimalist Palette (Monochrome + Deep Slate)
    C_BG = RGBColor(248, 250, 252)       # #F8FAFC
    C_CARD_BG = RGBColor(255, 255, 255)  # #FFFFFF
    C_TITLE = RGBColor(15, 23, 42)       # #0F172A (Deep Obsidian)
    C_HEADING = RGBColor(30, 41, 59)     # #1E293B
    C_BODY = RGBColor(51, 65, 85)        # #334155
    C_MUTED = RGBColor(100, 116, 139)    # #64748B
    C_BORDER = RGBColor(226, 232, 240)   # #E2E8F0 (Hairline Gray)
    C_DARK_BG = RGBColor(15, 23, 42)     # #0F172A (Cover only)

    def add_bg(slide, color):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = color
        bg.line.color.rgb = color
        return bg

    def add_header(slide, title, category="B.TECH CAPSTONE PROJECT — MILESTONE-1"):
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.3))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
        p_c = tf_cat.paragraphs[0]
        p_c.text = category.upper()
        p_c.font.name = "Arial"
        p_c.font.size = Pt(8.5)
        p_c.font.bold = True
        p_c.font.color.rgb = C_MUTED

        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.68), Inches(11.7), Inches(0.6))
        tf_t = title_box.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
        p_t = tf_t.paragraphs[0]
        p_t.text = title
        p_t.font.name = "Arial"
        p_t.font.size = Pt(20)
        p_t.font.bold = True
        p_t.font.color.rgb = C_TITLE

        # Subtle hairline divider
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(11.7), Inches(0.015))
        line.fill.solid()
        line.fill.fore_color.rgb = C_BORDER
        line.line.color.rgb = C_BORDER

    def add_card(slide, left, top, width, height, title, points):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = C_CARD_BG
        card.line.color.rgb = C_BORDER
        card.line.width = Pt(0.75)

        tb = slide.shapes.add_textbox(Inches(left + 0.3), Inches(top + 0.25), Inches(width - 0.6), Inches(height - 0.4))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p_title = tf.paragraphs[0]
        p_title.text = title
        p_title.font.name = "Arial"
        p_title.font.size = Pt(13)
        p_title.font.bold = True
        p_title.font.color.rgb = C_HEADING
        p_title.space_after = Pt(7)

        for pt in points:
            p = tf.add_paragraph()
            p.text = "• " + pt
            p.font.name = "Arial"
            p.font.size = Pt(10)
            p.font.color.rgb = C_BODY
            p.space_after = Pt(4)

    # ========================================================
    # SLIDE 1: CLEAN COVER SLIDE
    # ========================================================
    s1 = prs.slides.add_slide(blank_layout)
    add_bg(s1, C_DARK_BG)

    tb_dept = s1.shapes.add_textbox(Inches(1.0), Inches(1.0), Inches(11.3), Inches(0.4))
    p_d = tb_dept.text_frame.paragraphs[0]
    p_d.text = "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING"
    p_d.font.name = "Arial"
    p_d.font.size = Pt(10)
    p_d.font.bold = True
    p_d.font.color.rgb = RGBColor(148, 163, 184)

    tb_title = s1.shapes.add_textbox(Inches(1.0), Inches(1.4), Inches(11.3), Inches(1.5))
    tf1 = tb_title.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "MENZO"
    p1.font.name = "Arial"
    p1.font.size = Pt(44)
    p1.font.bold = True
    p1.font.color.rgb = RGBColor(255, 255, 255)

    p2 = tf1.add_paragraph()
    p2.text = "A Web-Based Contactless Menu and Real-Time Table Ordering System"
    p2.font.name = "Arial"
    p2.font.size = Pt(17)
    p2.font.color.rgb = RGBColor(203, 213, 225)

    tb_sub = s1.shapes.add_textbox(Inches(1.0), Inches(3.0), Inches(11.0), Inches(0.6))
    p_sub = tb_sub.text_frame.paragraphs[0]
    p_sub.text = "Milestone-1: Problem Definition, Requirements & Feasibility Report | Evaluation: 30 Marks"
    p_sub.font.name = "Arial"
    p_sub.font.size = Pt(12)
    p_sub.font.color.rgb = RGBColor(148, 163, 184)

    team_box = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(4.1), Inches(11.33), Inches(2.4))
    team_box.fill.solid()
    team_box.fill.fore_color.rgb = RGBColor(30, 41, 59)
    team_box.line.color.rgb = RGBColor(51, 65, 85)
    tf_team = team_box.text_frame
    tf_team.word_wrap = True

    p_t_head = tf_team.paragraphs[0]
    p_t_head.text = "PROJECT TEAM MEMBERS:"
    p_t_head.font.name = "Arial"
    p_t_head.font.size = Pt(10.5)
    p_t_head.font.bold = True
    p_t_head.font.color.rgb = RGBColor(226, 232, 240)
    p_t_head.space_after = Pt(6)

    mems = [
        "1. Vansh Parashar    (Roll No: E23CSEU1306)",
        "2. Lakshay Kumar     (Roll No: E23CSEU1296)",
        "3. Rajnish Singh     (Roll No: E23CSEU0094)"
    ]
    for m in mems:
        p_m = tf_team.add_paragraph()
        p_m.text = m
        p_m.font.name = "Arial"
        p_m.font.size = Pt(11.5)
        p_m.font.color.rgb = RGBColor(255, 255, 255)
        p_m.space_after = Pt(3)

    p_repo = tf_team.add_paragraph()
    p_repo.text = "Repository: github.com/VanshParashar08/Menzo-project  |  Deadline: 18 October 2026"
    p_repo.font.name = "Arial"
    p_repo.font.size = Pt(9)
    p_repo.font.color.rgb = RGBColor(148, 163, 184)

    # ========================================================
    # SLIDE 2: PROBLEM STATEMENT & MOTIVATION
    # ========================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_bg(s2, C_BG)
    add_header(s2, "1. Problem Statement & Motivation")

    add_card(s2, 0.8, 1.6, 3.6, 5.3, "Physical Menu Inefficiencies", [
        "Static and Inflexible: Any price modification or daily special requires reprinting the entire menu set.",
        "Recurring Print Expenses: Casual dining cafes spend Rs. 25,000 to Rs. 1,50,000 annually on print runs.",
        "Physical Wear & Sanitation: Paper menus tear, soil, and present hygiene concerns in high-traffic settings.",
        "Zero Stock Synchronization: Cannot indicate depleted kitchen ingredients in real time."
    ])

    add_card(s2, 4.8, 1.6, 3.6, 5.3, "Flaws in PDF QR Implementations", [
        "Poor Mobile Ergonomics: Standard static PDF documents do not reflow text to mobile screens.",
        "Pinch-to-Zoom Friction: Small fonts and multi-column formats are awkward to navigate on 5-6 inch viewports.",
        "Cellular Bandwidth Latency: Multi-megabyte PDF files load slowly over congested cellular connections.",
        "Zero Interactivity: No search capability, no dietary filtering, and no order placement support."
    ])

    add_card(s2, 8.8, 1.6, 3.7, 5.3, "High-Cost Commercial Alternatives", [
        "Aggregator Commission Cuts: Third-party food delivery platforms charge 15%–25% commission fees.",
        "Hardware Lock-in: Enterprise POS systems require costly proprietary touchscreen terminals.",
        "Customer Friction: Aggregator dining apps mandate installation and phone OTP registrations.",
        "Menzo Goal: A lightweight, browser-native platform functioning entirely on existing consumer devices."
    ])

    # ========================================================
    # SLIDE 3: UN SDG MAPPING
    # ========================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_bg(s3, C_BG)
    add_header(s3, "2. UN Sustainable Development Goals (SDG) Alignment")

    add_card(s3, 0.8, 1.6, 3.6, 5.3, "SDG 12: Responsible Consumption", [
        "Target 12.5: Substantially reduce waste generation through prevention and reuse.",
        "Paperless Menu Lifecycle: Replaces laminated menu cards reprinted 4-6 times yearly.",
        "Perishable Food Waste Reduction: Real-time inventory toggling prevents ordering unavailable items, reducing kitchen waste.",
        "Quantifiable Impact: Saves hundreds of laminated paper sheets per restaurant annually."
    ])

    add_card(s3, 4.8, 1.6, 3.6, 5.3, "SDG 9: Industry & Infrastructure", [
        "Target 9.3: Increase access of small-scale enterprises to financial and technical tools.",
        "Democratizing Digital Tools: Equips independent cafes, canteens, and food trucks with modern order systems.",
        "Zero Hardware Barrier: Functions entirely on existing smartphones and tablets.",
        "Standard Web Architecture: Built on accessible W3C web standards."
    ])

    add_card(s3, 8.8, 1.6, 3.7, 5.3, "SDG 8: Decent Work & Productivity", [
        "Target 8.2: Achieve higher levels of economic productivity via technological upgrading.",
        "Floor Staff Ergonomics: Automates routine menu distribution and manual order taking.",
        "Labor Optimization: Staff concentrate on food prep, customer care, and order turnaround.",
        "Table Turnaround: Shorter wait-to-order cycles increase dining room throughput."
    ])

    # ========================================================
    # SLIDE 4: GAP ANALYSIS MATRIX
    # ========================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_bg(s4, C_BG)
    add_header(s4, "3. Gap Analysis: Existing Systems vs Menzo")

    rows = 7
    cols = 5
    table_shape = s4.shapes.add_table(rows, cols, Inches(0.8), Inches(1.6), Inches(11.73), Inches(5.2))
    table = table_shape.table

    table.columns[0].width = Inches(2.33)
    table.columns[1].width = Inches(2.2)
    table.columns[2].width = Inches(2.2)
    table.columns[3].width = Inches(2.4)
    table.columns[4].width = Inches(2.6)

    matrix_data = [
        ["Evaluation Parameter", "Physical Paper", "Static PDF via QR", "Food Aggregator", "Menzo (Proposed System)"],
        ["Hardware Investment", "None", "None", "Merchant tablet required", "None (Runs on existing devices)"],
        ["Setup & Running Cost", "Recurring print costs", "Minimal hosting", "15%–25% commission", "Zero / Low-cost cloud tier"],
        ["Customer Requirement", "Must wait for staff", "Pinch-zoom PDF", "App download + OTP", "Zero install (Camera scan)"],
        ["Menu Update Latency", "Days (Print cycle)", "Minutes (Re-upload)", "Moderate (Sync delay)", "Immediate (< 1 second)"],
        ["Direct Table Ordering", "Manual pen/paper", "Not supported", "Supported via app", "Supported via table URL"],
        ["Kitchen Notification", "Paper KOT slip", "None", "Aggregator tablet", "Real-time KDS + Sound chime"]
    ]

    for r_idx, row in enumerate(matrix_data):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.font.name = "Arial"
            p.font.size = Pt(9.5)
            if r_idx == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(241, 245, 249) # Light slate
                p.font.bold = True
                p.font.color.rgb = C_TITLE
            elif c_idx == 4:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(241, 245, 249) # Subtle clean highlight
                p.font.bold = True
                p.font.color.rgb = C_TITLE
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255) if r_idx % 2 == 0 else RGBColor(248, 250, 252)
                p.font.color.rgb = C_BODY

    # ========================================================
    # SLIDE 5: SYSTEM REQUIREMENTS
    # ========================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_bg(s5, C_BG)
    add_header(s5, "4. System Requirements Specification (MoSCoW)")

    add_card(s5, 0.8, 1.6, 3.6, 5.3, "Must Have Requirements", [
        "FR-01: Admin Authentication (Firebase Auth session tokens).",
        "FR-02: Menu Management (Category & item CRUD, pricing, descriptions).",
        "FR-03: Real-Time Inventory Toggles (1-click active/out-of-stock flag).",
        "FR-04: Deterministic QR Generator (?table=T4 URL mapping).",
        "FR-05: Customer Mobile Menu (Live search & dietary filters).",
        "FR-06: Table Cart & Order Submission (State calculation & Firestore write).",
        "FR-07: Kitchen Display System (Real-time queue with audio chime)."
    ])

    add_card(s5, 4.8, 1.6, 3.6, 5.3, "Should & Could Have", [
        "FR-08: Multi-Table Configuration (Support 1 to 50 tables with print stands) [SHOULD].",
        "FR-09: Pre-Configured Dish Library (100+ standard culinary items) [SHOULD].",
        "FR-10: Sales Metrics Dashboard (Top-selling dishes & order volume) [SHOULD].",
        "FR-11: External Profile Sharing Links (Instagram bio, WhatsApp) [COULD]."
    ])

    add_card(s5, 8.8, 1.6, 3.7, 5.3, "Non-Functional Requirements", [
        "NFR-01 (Speed): First Contentful Paint < 1.0s, search latency < 50ms, core payload < 50KB.",
        "NFR-02 (Ergonomics): Mobile-first responsive layout (320px–768px), min 44x44px touch targets.",
        "NFR-03 (Reliability): 99.9% uptime backed by Firebase Edge CDN; local caching for network drops.",
        "NFR-04 (Privacy): Zero customer phone number or personal identity collection required."
    ])

    # ========================================================
    # SLIDE 6: TECH STACK & ARCHITECTURE
    # ========================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_bg(s6, C_BG)
    add_header(s6, "5. Technology Selection & Architecture Rationale")

    add_card(s6, 0.8, 1.6, 3.6, 5.3, "Client Tier (Mobile Diners)", [
        "Semantic HTML5 + Vanilla ES6+ Modules:",
        "  - Zero framework overhead (<45KB minified footprint).",
        "  - Rapid hydration on cellular data connections.",
        "Responsive CSS3 System:",
        "  - Clean mobile layout, CSS Grid/Flexbox, design tokens.",
        "URL Parameter Routing:",
        "  - Resolves table identifier directly (/menu?table=T1)."
    ])

    add_card(s6, 4.8, 1.6, 3.6, 5.3, "Backend & Cloud Services", [
        "Google Cloud Firestore:",
        "  - NoSQL document store with live 'onSnapshot' listeners.",
        "  - Sub-200ms latency between table order and kitchen chime.",
        "Firebase Authentication:",
        "  - Secure admin login with JWT session management.",
        "Firebase Hosting:",
        "  - Global edge CDN delivery with automated TLS 1.3 certificates."
    ])

    add_card(s6, 8.8, 1.6, 3.7, 5.3, "Tooling & Utilities", [
        "Vite 5 Bundler:",
        "  - Instant development server HMR and Rollup tree-shaking.",
        "qrcode.js Engine:",
        "  - Pure client-side vector calculation rendering to canvas/SVG.",
        "HTML5 Canvas Exporter:",
        "  - Creates high-resolution, print-ready acrylic table tent graphics.",
        "Local Storage API:",
        "  - Caches active menu to ensure offline browsing resilience."
    ])

    # ========================================================
    # SLIDE 7: FEASIBILITY ASSESSMENT
    # ========================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_bg(s7, C_BG)
    add_header(s7, "6. Multi-Dimensional Feasibility Assessment")

    add_card(s7, 0.8, 1.6, 2.7, 5.3, "Technical", [
        "Browser Standards:",
        "100% support for HTML5, CSS Grid, and ES6 across modern engines.",
        "Native QR Scanning:",
        "Supported by default camera apps on iOS and Android.",
        "Real-Time Sync:",
        "Firestore WebSockets validated with <200ms latency.",
        "Verdict: FEASIBLE"
    ])

    add_card(s7, 3.8, 1.6, 2.7, 5.3, "Economic", [
        "Zero Hardware Costs:",
        "No dedicated POS terminals or tablets needed.",
        "Free Development Tier:",
        "Google Firebase Spark tier covers development and testing.",
        "High Merchant ROI:",
        "Eliminates recurring menu reprint budgets (Rs. 25,000 - Rs. 1,50,000/yr).",
        "Verdict: FEASIBLE"
    ])

    add_card(s7, 6.8, 1.6, 2.7, 5.3, "Operational", [
        "Rapid Onboarding:",
        "Self-serve admin console allows menu creation in under 5 minutes.",
        "Minimal Staff Training:",
        "KDS runs on existing kitchen phones, tablets, or counter laptops.",
        "Auditory Chime:",
        "Alerts kitchen staff immediately without continuous monitoring.",
        "Verdict: FEASIBLE"
    ])

    add_card(s7, 9.8, 1.6, 2.7, 5.3, "Legal & Ethical", [
        "Privacy by Design:",
        "Zero customer PII collection (no phone numbers or logins required).",
        "Regulatory Compliance:",
        "Complies with DPDP Act and GDPR data minimization rules.",
        "Dietary Transparency:",
        "Explicit allergen flags and Veg/Non-Veg indicators.",
        "Verdict: COMPLIANT"
    ])

    # ========================================================
    # SLIDE 8: SCOPE & RISK MATRIX
    # ========================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_bg(s8, C_BG)
    add_header(s8, "7. Project Scope & Risk Mitigation Strategy")

    add_card(s8, 0.8, 1.6, 5.6, 5.3, "Project Scope Boundaries", [
        "IN-SCOPE (Milestone-1 & Current Working Platform):",
        "  - Dynamic customer mobile web menu with instant search and dietary filters.",
        "  - Table-deterministic QR generator with printable table tent canvas layouts.",
        "  - Merchant administration dashboard for menu CRUD and real-time stock toggles.",
        "  - Real-time Kitchen Display System (KDS) with sound chime alerts.",
        "OUT-OF-SCOPE (Subsequent Development Milestones):",
        "  - Integrated in-app payment gateway (payments settled table-side or at counter).",
        "  - Hardware thermal receipt printer integration using ESC/POS protocol."
    ])

    add_card(s8, 6.8, 1.6, 5.7, 5.3, "Risk Analysis & Mitigation Strategies", [
        "Risk 1: Weak Dining Room Cellular Connectivity (High Severity / Med Likelihood)",
        "  - Mitigation: Local storage caching ensures loaded menus remain fully readable even during transient connection drops.",
        "Risk 2: Physical QR Code Tampering (High Severity / Low Likelihood)",
        "  - Mitigation: High-resolution branded acrylic stands featuring restaurant logo and verified subdomain.",
        "Risk 3: Kitchen Order Flooding During Rush Hours (Med Severity / Med Likelihood)",
        "  - Mitigation: Master 'Pause Orders' toggle on dashboard allows kitchen to halt incoming tickets.",
        "Risk 4: Menu Entry Inertia (Med Severity / Low Likelihood)",
        "  - Mitigation: Pre-populated 100+ item Dish Library for 1-click catalog generation."
    ])

    # ========================================================
    # SLIDE 9: METHODOLOGY & OUTCOMES
    # ========================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_bg(s9, C_BG)
    add_header(s9, "8. Development Methodology & Measurable Outcomes")

    add_card(s9, 0.8, 1.6, 5.6, 5.3, "Agile Sprint Plan (4 Sprints / 8 Weeks)", [
        "Sprint 1 (Weeks 1–2): System Foundation & Authentication",
        "  - Vite & Firebase initialization, security rules, owner authentication.",
        "Sprint 2 (Weeks 3–4): Menu Engine & QR Generation",
        "  - Category/dish CRUD, vector QR engine, printable stand exporter.",
        "Sprint 3 (Weeks 5–6): Customer PWA & Order Assembly",
        "  - High-speed mobile view, instant search, table-side ordering.",
        "Sprint 4 (Weeks 7–8): Kitchen Display, Testing & QA",
        "  - Real-time KDS, auditory chimes, cross-browser compatibility & WCAG testing."
    ])

    add_card(s9, 6.8, 1.6, 5.7, 5.3, "Measurable Final Deliverables", [
        "1. Working Web Application: Live hosted production build with sub-1.8s load times.",
        "2. Operational Cost Reduction: 100% elimination of routine paper menu reprinting expenses.",
        "3. Wait-Time Reduction: Cuts table-side wait-to-order window from 8–10 mins to under 2 mins.",
        "4. Software Engineering Artifacts: Complete GitHub repository, system documentation, and verification test suites."
    ])

    # Save
    prs.save(output_path)
    print(f"Successfully generated clean minimal presentation at: {output_path}")

if __name__ == "__main__":
    out_pptx = "/Users/vansh/Documents/ChatGPT/MENU/docs/Milestone-1_Presentation.pptx"
    create_deck(out_pptx)
