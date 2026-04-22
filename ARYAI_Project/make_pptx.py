"""
ARYAI Presentation Generator using python-pptx
Beautiful 12-slide deck for the AI Herbal Medicine Project
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import copy

# Colors
DARK_GREEN = RGBColor(0x0D, 0x3D, 0x22)
PRIMARY = RGBColor(0x1A, 0x5C, 0x38)
LIGHT_GREEN = RGBColor(0x2D, 0x8A, 0x57)
ACCENT = RGBColor(0xF4, 0xA2, 0x61)
GOLD = RGBColor(0xC9, 0xA2, 0x27)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_BG = RGBColor(0xF7, 0xF9, 0xF6)
MUTED = RGBColor(0x6B, 0x7C, 0x6B)
TEXT = RGBColor(0x1A, 0x2E, 0x1A)
BORDER_GREEN = RGBColor(0xD4, 0xE6, 0xD4)
CARD_BG = RGBColor(0xE8, 0xF5, 0xEE)

W = Inches(13.33)   # LAYOUT_WIDE
H = Inches(7.5)

prs = Presentation()
prs.slide_width = W
prs.slide_height = H


def rgb_to_hex(r):
    return "{:02X}{:02X}{:02X}".format(r[0], r[1], r[2])


def add_rect(slide, x, y, w, h, fill_color=None, line_color=None, line_width=Pt(0)):
    from pptx.util import Pt
    shape = slide.shapes.add_shape(1, x, y, w, h)  # MSO_SHAPE_TYPE.RECTANGLE
    if fill_color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_color
    else:
        shape.fill.background()
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = line_width
    else:
        shape.line.fill.background()
    return shape


def add_text(slide, text, x, y, w, h, font_size=14, color=TEXT, bold=False,
             align=PP_ALIGN.LEFT, italic=False, font_name="Calibri", wrap=True):
    txBox = slide.shapes.add_textbox(x, y, w, h)
    tf = txBox.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.italic = italic
    run.font.name = font_name
    return txBox


def add_bullet_text(slide, items, x, y, w, h, font_size=13, color=TEXT, font_name="Calibri"):
    txBox = slide.shapes.add_textbox(x, y, w, h)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.space_before = Pt(4)
        run = p.add_run()
        run.text = f"  ✦  {item}"
        run.font.size = Pt(font_size)
        run.font.color.rgb = color
        run.font.name = font_name
    return txBox


def dark_slide_bg(slide, c1=DARK_GREEN, c2=PRIMARY):
    """Add solid dark background"""
    add_rect(slide, 0, 0, W, H, fill_color=c1)


# ══════════════════════════════════════════════════════════════════
# SLIDE 1: Title Slide
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
dark_slide_bg(slide)

# Decorative circles
add_rect(slide, Inches(-0.5), Inches(-0.5), Inches(4), Inches(4), fill_color=RGBColor(0x25, 0x70, 0x45))
add_rect(slide, Inches(10), Inches(4.5), Inches(4), Inches(4), fill_color=RGBColor(0x14, 0x4A, 0x2C))

# Top badge
badge = add_rect(slide, Inches(4.5), Inches(0.7), Inches(4.5), Inches(0.4),
                 fill_color=RGBColor(0x2D, 0x8A, 0x57))
add_text(slide, "🌿  AI-POWERED HERBAL INTELLIGENCE", Inches(4.5), Inches(0.68),
         Inches(4.5), Inches(0.45), font_size=10, color=WHITE, bold=True,
         align=PP_ALIGN.CENTER, font_name="Calibri")

# Main title
add_text(slide, "ARYAI", Inches(1), Inches(1.3), Inches(11.5), Inches(2.2),
         font_size=96, color=WHITE, bold=True, align=PP_ALIGN.CENTER, font_name="Calibri")

# Subtitle accent
add_text(slide, "AI-Based Herbal Medicine Recommendation System",
         Inches(1), Inches(3.3), Inches(11.5), Inches(0.8),
         font_size=22, color=ACCENT, bold=False, align=PP_ALIGN.CENTER, font_name="Calibri")

# Divider line
add_rect(slide, Inches(3.5), Inches(4.0), Inches(6.5), Inches(0.03), fill_color=ACCENT)

# Description
add_text(slide, "Bridging Ancient Ayurvedic Wisdom with Modern Machine Learning",
         Inches(1), Inches(4.2), Inches(11.5), Inches(0.6),
         font_size=14, color=RGBColor(0xCC, 0xDD, 0xCC), italic=True,
         align=PP_ALIGN.CENTER, font_name="Calibri")

# Stats row
stats = [("20+", "Herbal\nMedicines"), ("63", "Symptoms\nIndexed"), ("AI", "Random\nForest"), ("3NF", "DB\nNormalized")]
for i, (num, label) in enumerate(stats):
    bx = Inches(1.5 + i * 2.6)
    add_rect(slide, bx, Inches(5.1), Inches(2.2), Inches(1.6),
             fill_color=RGBColor(0x14, 0x4A, 0x2C))
    add_text(slide, num, bx, Inches(5.15), Inches(2.2), Inches(0.7),
             font_size=32, color=ACCENT, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, label, bx, Inches(5.7), Inches(2.2), Inches(0.65),
             font_size=10, color=RGBColor(0xAA, 0xCC, 0xAA), align=PP_ALIGN.CENTER)

# Team / subject line at bottom
add_text(slide, "Software Design Specification  |  AI Engineering Project",
         Inches(1), Inches(6.9), Inches(11.5), Inches(0.5),
         font_size=11, color=RGBColor(0x77, 0x99, 0x77), align=PP_ALIGN.CENTER)


# ══════════════════════════════════════════════════════════════════
# SLIDE 2: Problem Statement
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_rect(slide, 0, 0, W, H, fill_color=LIGHT_BG)

# Left dark panel
add_rect(slide, 0, 0, Inches(4.8), H, fill_color=DARK_GREEN)
add_rect(slide, Inches(4.8), 0, Inches(0.05), H, fill_color=ACCENT)

# Left panel content
add_text(slide, "02", Inches(0.3), Inches(0.3), Inches(4), Inches(1.2),
         font_size=72, color=RGBColor(0x25, 0x70, 0x45), bold=True)
add_text(slide, "PROBLEM\nSTATEMENT", Inches(0.4), Inches(1.2), Inches(4.2), Inches(1.8),
         font_size=32, color=WHITE, bold=True, font_name="Calibri")
add_rect(slide, Inches(0.4), Inches(2.85), Inches(1.2), Inches(0.05), fill_color=ACCENT)
add_text(slide, "Why does ARYAI exist?", Inches(0.4), Inches(3.0), Inches(4.2), Inches(0.5),
         font_size=12, color=RGBColor(0xCC, 0xDD, 0xCC), italic=True)

# Big emoji / visual
add_text(slide, "🌍", Inches(1.5), Inches(3.7), Inches(2), Inches(2),
         font_size=72, align=PP_ALIGN.CENTER)

# Right panel: Problem cards
problems = [
    ("💊", "Over-medication", "Excessive pharmaceutical use leads to side effects, antibiotic resistance, and long-term health issues worldwide."),
    ("🏥", "Limited Access", "Millions in rural areas lack access to modern healthcare, but traditional herbal knowledge exists locally."),
    ("📚", "Knowledge Gap", "Vast Ayurvedic knowledge exists in ancient texts but is difficult to access and apply correctly."),
    ("🤔", "No Personalization", "Generic advice doesn't match individual symptoms — AI can provide targeted, personalized recommendations."),
]
for i, (icon, title, desc) in enumerate(problems):
    row = i // 2
    col = i % 2
    bx = Inches(5.1 + col * 4.1)
    by = Inches(0.5 + row * 3.3)
    add_rect(slide, bx, by, Inches(3.9), Inches(3.0), fill_color=WHITE)
    add_rect(slide, bx, by, Inches(0.06), Inches(3.0), fill_color=PRIMARY)
    add_text(slide, icon, bx + Inches(0.2), by + Inches(0.15), Inches(0.7), Inches(0.6), font_size=22)
    add_text(slide, title, bx + Inches(0.2), by + Inches(0.65), Inches(3.5), Inches(0.45),
             font_size=15, color=PRIMARY, bold=True)
    add_text(slide, desc, bx + Inches(0.2), by + Inches(1.0), Inches(3.5), Inches(1.8),
             font_size=11, color=RGBColor(0x44, 0x55, 0x44))


# ══════════════════════════════════════════════════════════════════
# SLIDE 3: Objective / Solution
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_slide_bg(slide)

add_text(slide, "03  |  SOLUTION & OBJECTIVES", Inches(0.6), Inches(0.3), Inches(12), Inches(0.5),
         font_size=11, color=ACCENT, bold=True, font_name="Calibri")
add_text(slide, "What Does ARYAI Do?", Inches(0.6), Inches(0.7), Inches(12), Inches(0.9),
         font_size=38, color=WHITE, bold=True, font_name="Calibri")
add_rect(slide, Inches(0.6), Inches(1.55), Inches(2), Inches(0.04), fill_color=ACCENT)

# Central flow diagram
nodes = [
    (Inches(0.4), Inches(2.5), "🩺", "Symptom\nInput", "User selects\nsymptoms"),
    (Inches(3.0), Inches(2.5), "⚙️", "AI\nProcessing", "Feature extraction\n& ML analysis"),
    (Inches(5.6), Inches(2.5), "🧠", "Prediction", "Random Forest\nClassifier"),
    (Inches(8.2), Inches(2.5), "🌿", "Recommendation", "Top-3 herbal\nmedicines"),
    (Inches(10.8), Inches(2.5), "✅", "Result\nDisplay", "Dosage, benefits\n& precautions"),
]
for i, (nx, ny, icon, title, desc) in enumerate(nodes):
    add_rect(slide, nx, ny, Inches(2.4), Inches(3.6), fill_color=RGBColor(0x14, 0x4A, 0x2C))
    add_text(slide, icon, nx, ny + Inches(0.2), Inches(2.4), Inches(0.8), font_size=28, align=PP_ALIGN.CENTER)
    add_text(slide, title, nx, ny + Inches(0.95), Inches(2.4), Inches(0.7),
             font_size=13, color=ACCENT, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, desc, nx, ny + Inches(1.55), Inches(2.4), Inches(1.8),
             font_size=10, color=RGBColor(0xAA, 0xCC, 0xAA), align=PP_ALIGN.CENTER)
    if i < 4:
        add_text(slide, "→", nx + Inches(2.4), ny + Inches(1.5), Inches(0.5), Inches(0.6),
                 font_size=22, color=ACCENT, align=PP_ALIGN.CENTER)

# Objectives below
add_text(slide, "KEY OBJECTIVES", Inches(0.6), Inches(6.2), Inches(12), Inches(0.4),
         font_size=11, color=ACCENT, bold=True)
objs = ["Accurate AI herbal recommendations", "Multi-symptom analysis engine",
        "Scalable modular architecture", "Comprehensive herb knowledge base"]
for i, o in enumerate(objs):
    add_text(slide, f"✓  {o}", Inches(0.6 + i * 3.2), Inches(6.55), Inches(3.0), Inches(0.5),
             font_size=11, color=WHITE)


# ══════════════════════════════════════════════════════════════════
# SLIDE 4: System Architecture
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_rect(slide, 0, 0, W, H, fill_color=LIGHT_BG)

add_text(slide, "04  |  ARCHITECTURE", Inches(0.6), Inches(0.25), Inches(12), Inches(0.4),
         font_size=11, color=PRIMARY, bold=True)
add_text(slide, "3-Tier MVC System Architecture", Inches(0.6), Inches(0.6), Inches(12), Inches(0.8),
         font_size=34, color=DARK_GREEN, bold=True)

# 3 Tiers
tiers = [
    ("LAYER 1", "Presentation Tier", "Frontend", WHITE, PRIMARY,
     ["HTML5 + CSS Bootstrap 5", "JavaScript ES6+", "Font Awesome Icons", "Responsive Design", "REST API calls"]),
    ("LAYER 2", "Application Tier", "Backend", WHITE, RGBColor(0x1A, 0x4A, 0x30),
     ["Python 3 + Flask", "Random Forest Classifier", "scikit-learn ML", "Feature Engineering", "Session Management"]),
    ("LAYER 3", "Data Tier", "Database", WHITE, DARK_GREEN,
     ["JSON Knowledge Base", "Pickle Model Storage", "3NF Normalization", "20 Medicines", "63 Symptoms"]),
]
for i, (num, name, short, fc, bc, items) in enumerate(tiers):
    bx = Inches(0.4 + i * 4.3)
    # Header
    add_rect(slide, bx, Inches(1.6), Inches(4.0), Inches(0.65), fill_color=bc)
    add_text(slide, num, bx + Inches(0.15), Inches(1.62), Inches(0.8), Inches(0.55),
             font_size=10, color=ACCENT, bold=True)
    add_text(slide, short, bx + Inches(0.9), Inches(1.62), Inches(2.8), Inches(0.55),
             font_size=18, color=fc, bold=True)
    # Body card
    add_rect(slide, bx, Inches(2.25), Inches(4.0), Inches(4.5), fill_color=WHITE)
    add_rect(slide, bx, Inches(2.25), Inches(0.07), Inches(4.5), fill_color=bc)
    add_text(slide, name, bx + Inches(0.2), Inches(2.35), Inches(3.6), Inches(0.55),
             font_size=14, color=bc, bold=True)
    for j, item in enumerate(items):
        add_text(slide, f"✦  {item}", bx + Inches(0.2), Inches(2.95 + j * 0.65), Inches(3.6), Inches(0.55),
                 font_size=11.5, color=TEXT)

# Arrow connectors
add_text(slide, "⟷", Inches(4.3), Inches(4.0), Inches(0.8), Inches(0.6),
         font_size=22, color=ACCENT, align=PP_ALIGN.CENTER)
add_text(slide, "⟷", Inches(8.6), Inches(4.0), Inches(0.8), Inches(0.6),
         font_size=22, color=ACCENT, align=PP_ALIGN.CENTER)
add_text(slide, "REST API", Inches(4.1), Inches(4.5), Inches(1.2), Inches(0.35),
         font_size=9, color=MUTED, align=PP_ALIGN.CENTER)
add_text(slide, "Pickle/JSON", Inches(8.45), Inches(4.5), Inches(1.2), Inches(0.35),
         font_size=9, color=MUTED, align=PP_ALIGN.CENTER)


# ══════════════════════════════════════════════════════════════════
# SLIDE 5: AI Model / ML
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_slide_bg(slide, DARK_GREEN, DARK_GREEN)

add_text(slide, "05  |  AI & MACHINE LEARNING", Inches(0.6), Inches(0.25), Inches(12), Inches(0.4),
         font_size=11, color=ACCENT, bold=True)
add_text(slide, "How the AI Brain Works", Inches(0.6), Inches(0.65), Inches(7), Inches(0.8),
         font_size=34, color=WHITE, bold=True)

# Left: Algorithm description
steps = [
    ("1", "Data Preparation", "63 symptoms × 20 medicines dataset with augmentation"),
    ("2", "Feature Engineering", "One-hot encoding converts symptoms to binary feature vectors"),
    ("3", "Model Training", "Random Forest with 100 decision trees, trained on symptom-medicine mappings"),
    ("4", "Prediction", "Input features passed through ensemble; probabilities aggregated"),
    ("5", "Output", "Top-3 recommendations ranked by confidence percentage"),
]
for i, (num, title, desc) in enumerate(steps):
    by = Inches(1.6 + i * 1.1)
    add_rect(slide, Inches(0.4), by, Inches(0.5), Inches(0.5), fill_color=ACCENT)
    add_text(slide, num, Inches(0.4), by, Inches(0.5), Inches(0.5),
             font_size=16, color=DARK_GREEN, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, title, Inches(1.1), by, Inches(6.0), Inches(0.4),
             font_size=13, color=WHITE, bold=True)
    add_text(slide, desc, Inches(1.1), by + Inches(0.35), Inches(6.0), Inches(0.5),
             font_size=10.5, color=RGBColor(0xAA, 0xCC, 0xAA))

# Right: Stats panel
add_rect(slide, Inches(7.8), Inches(1.4), Inches(5.0), Inches(5.7),
         fill_color=RGBColor(0x14, 0x4A, 0x2C))

stats2 = [
    ("🌲", "100", "Decision Trees"),
    ("📊", "63", "Input Features"),
    ("💊", "20", "Output Classes"),
    ("⚡", "< 1s", "Prediction Time"),
]
for i, (icon, val, label) in enumerate(stats2):
    by = Inches(1.7 + i * 1.35)
    add_text(slide, icon, Inches(8.1), by, Inches(0.6), Inches(0.7), font_size=22)
    add_text(slide, val, Inches(8.75), by, Inches(2.5), Inches(0.65),
             font_size=36, color=ACCENT, bold=True)
    add_text(slide, label, Inches(8.75), by + Inches(0.55), Inches(3.5), Inches(0.45),
             font_size=11, color=RGBColor(0xAA, 0xCC, 0xAA))
    if i < 3:
        add_rect(slide, Inches(8.1), by + Inches(1.15), Inches(4.5), Inches(0.02),
                 fill_color=RGBColor(0x25, 0x70, 0x45))

add_text(slide, "Algorithm: Random Forest\nEncoding: One-Hot\nLib: scikit-learn",
         Inches(8.1), Inches(7.05), Inches(4.5), Inches(0.7),
         font_size=10, color=RGBColor(0x77, 0xAA, 0x88))


# ══════════════════════════════════════════════════════════════════
# SLIDE 6: UML Diagrams
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_rect(slide, 0, 0, W, H, fill_color=LIGHT_BG)

add_text(slide, "06  |  UML & DESIGN MODELS", Inches(0.5), Inches(0.25), Inches(12), Inches(0.4),
         font_size=11, color=PRIMARY, bold=True)
add_text(slide, "Analysis Model Diagrams", Inches(0.5), Inches(0.6), Inches(12), Inches(0.75),
         font_size=32, color=DARK_GREEN, bold=True)

diagrams = [
    ("Use Case\nDiagram", "Actors: User & Admin\n\nFlows:\n• Enter Symptoms → Validate → Predict\n• Admin: Add/Update/Delete Medicines\n• View Results & Medicine Details", "👤"),
    ("ER Model\n(Entity Diagram)", "Entities:\n• User (user_id, name, age)\n• Symptom (symptom_id, name)\n• Medicine (id, name, dosage)\n• Recommendation\n\nRelationships: User→Symptoms→Medicine", "🗄️"),
    ("Sequence\nDiagram", "Flow:\nUser→System: Enter Symptoms\nSystem→AI: Send Data\nAI→Database: Fetch Herbal Data\nDatabase→AI: Return Match\nAI→System: Recommendation\nSystem→User: Display Result", "🔄"),
    ("Activity\nDiagram", "Workflow:\nStart → Enter Symptoms\n→ Validate Input → AI Analysis\n→ Match Found?\n  YES → Show Medicine\n  NO  → Show General Advice\n→ End", "⚡"),
]
for i, (title, content, icon) in enumerate(diagrams):
    row, col = divmod(i, 2)
    bx = Inches(0.4 + col * 6.4)
    by = Inches(1.6 + row * 2.85)
    add_rect(slide, bx, by, Inches(6.1), Inches(2.7), fill_color=WHITE)
    add_rect(slide, bx, by, Inches(6.1), Inches(0.5), fill_color=PRIMARY)
    add_text(slide, icon + " " + title.replace("\n", " "), bx + Inches(0.15), by + Inches(0.07),
             Inches(5.8), Inches(0.4), font_size=13, color=WHITE, bold=True)
    add_text(slide, content, bx + Inches(0.2), by + Inches(0.6), Inches(5.7), Inches(1.9),
             font_size=10, color=TEXT)


# ══════════════════════════════════════════════════════════════════
# SLIDE 7: Database Design
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_slide_bg(slide)

add_text(slide, "07  |  DATABASE DESIGN", Inches(0.6), Inches(0.25), Inches(12), Inches(0.4),
         font_size=11, color=ACCENT, bold=True)
add_text(slide, "Data Dictionary & 3NF Normalization", Inches(0.6), Inches(0.65), Inches(12), Inches(0.8),
         font_size=32, color=WHITE, bold=True)

# Tables
tables_data = [
    ("USER", [("user_id", "INT", "PK"), ("name", "VARCHAR(100)", ""), ("age", "INT", ""), ("email", "VARCHAR", "")]),
    ("SYMPTOM", [("symptom_id", "INT", "PK"), ("symptom_name", "VARCHAR(100)", ""), ("category", "VARCHAR", "")]),
    ("MEDICINE", [("medicine_id", "INT", "PK"), ("name", "VARCHAR(150)", ""), ("dosage", "TEXT", ""), ("usage", "TEXT", "")]),
    ("RECOMMENDATION", [("rec_id", "INT", "PK"), ("user_id", "INT", "FK→USER"), ("medicine_id", "INT", "FK→MED"), ("confidence", "FLOAT", "")]),
]
for i, (tname, cols) in enumerate(tables_data):
    bx = Inches(0.3 + i * 3.25)
    by = Inches(1.7)
    h_total = Inches(0.55 + len(cols) * 0.62)
    # Table header
    add_rect(slide, bx, by, Inches(3.05), Inches(0.55), fill_color=ACCENT)
    add_text(slide, tname, bx + Inches(0.1), by + Inches(0.08), Inches(2.8), Inches(0.4),
             font_size=14, color=DARK_GREEN, bold=True)
    for j, (col, dtype, note) in enumerate(cols):
        row_y = by + Inches(0.55 + j * 0.62)
        bg = RGBColor(0x14, 0x4A, 0x2C) if j % 2 == 0 else RGBColor(0x18, 0x55, 0x35)
        add_rect(slide, bx, row_y, Inches(3.05), Inches(0.58), fill_color=bg)
        add_text(slide, col, bx + Inches(0.1), row_y + Inches(0.05), Inches(1.1), Inches(0.45),
                 font_size=10.5, color=WHITE, bold=True)
        add_text(slide, dtype, bx + Inches(1.15), row_y + Inches(0.05), Inches(1.2), Inches(0.45),
                 font_size=9, color=RGBColor(0x99, 0xCC, 0xAA))
        if note:
            add_rect(slide, bx + Inches(2.3), row_y + Inches(0.12), Inches(0.7), Inches(0.3),
                     fill_color=RGBColor(0x0A, 0x30, 0x1A))
            add_text(slide, note, bx + Inches(2.3), row_y + Inches(0.1), Inches(0.75), Inches(0.3),
                     font_size=8, color=ACCENT, bold=True, align=PP_ALIGN.CENTER)

# Normalization box
norm_y = Inches(5.35)
add_rect(slide, Inches(0.4), norm_y, Inches(12.5), Inches(1.75), fill_color=RGBColor(0x14, 0x4A, 0x2C))
add_text(slide, "NORMALIZATION — 3rd Normal Form (3NF)", Inches(0.6), norm_y + Inches(0.1),
         Inches(12), Inches(0.4), font_size=13, color=ACCENT, bold=True)
nf_items = ["1NF: Atomic values, no repeating groups in any table",
            "2NF: All non-key attributes fully dependent on primary key",
            "3NF: No transitive dependencies — every column depends only on PK"]
for i, nf in enumerate(nf_items):
    add_text(slide, f"✓  {nf}", Inches(0.6 + i * 4.3), norm_y + Inches(0.6), Inches(4.0), Inches(0.6),
             font_size=10.5, color=WHITE)


# ══════════════════════════════════════════════════════════════════
# SLIDE 8: Tech Stack
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_rect(slide, 0, 0, W, H, fill_color=LIGHT_BG)

add_text(slide, "08  |  TECHNOLOGY STACK", Inches(0.5), Inches(0.25), Inches(12), Inches(0.4),
         font_size=11, color=PRIMARY, bold=True)
add_text(slide, "Built With Modern Technologies", Inches(0.5), Inches(0.65), Inches(12), Inches(0.75),
         font_size=32, color=DARK_GREEN, bold=True)

tech_cats = [
    ("🖥️ Frontend", WHITE, PRIMARY, [
        "HTML5 — Semantic structure",
        "Bootstrap 5 — Responsive grid",
        "JavaScript ES6 — Interactivity",
        "Font Awesome — Icons",
        "Google Fonts — Typography",
    ]),
    ("⚙️ Backend", WHITE, RGBColor(0x1A, 0x4A, 0x30), [
        "Python 3.x — Core language",
        "Flask — Web framework",
        "Jinja2 — Template engine",
        "Session — State management",
        "REST API — Communication",
    ]),
    ("🧠 AI / ML", WHITE, DARK_GREEN, [
        "scikit-learn — ML library",
        "Random Forest — Algorithm",
        "NumPy — Array operations",
        "One-Hot Encoding — Features",
        "Pickle — Model persistence",
    ]),
    ("🗄️ Database", WHITE, RGBColor(0x08, 0x2A, 0x14), [
        "JSON — Knowledge base",
        "3NF — Normalization",
        "Pickle — Binary storage",
        "Session — History tracking",
        "Scalable to SQLite/MySQL",
    ]),
]
for i, (cat, fc, hc, items) in enumerate(tech_cats):
    bx = Inches(0.3 + i * 3.25)
    add_rect(slide, bx, Inches(1.6), Inches(3.05), Inches(0.6), fill_color=hc)
    add_text(slide, cat, bx + Inches(0.15), Inches(1.67), Inches(2.8), Inches(0.5),
             font_size=14, color=fc, bold=True)
    add_rect(slide, bx, Inches(2.2), Inches(3.05), Inches(5.0), fill_color=WHITE)
    for j, item in enumerate(items):
        add_rect(slide, bx, Inches(2.2 + j * 0.97), Inches(3.05), Inches(0.94),
                 fill_color=WHITE if j % 2 == 0 else LIGHT_BG)
        add_text(slide, f"✦  {item}", bx + Inches(0.15), Inches(2.3 + j * 0.97),
                 Inches(2.8), Inches(0.7), font_size=11, color=TEXT)


# ══════════════════════════════════════════════════════════════════
# SLIDE 9: Features Demo
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_slide_bg(slide)

add_text(slide, "09  |  KEY FEATURES", Inches(0.6), Inches(0.25), Inches(12), Inches(0.4),
         font_size=11, color=ACCENT, bold=True)
add_text(slide, "System Features & Capabilities", Inches(0.6), Inches(0.65), Inches(7), Inches(0.8),
         font_size=32, color=WHITE, bold=True)

features = [
    ("🔍", "Smart Symptom Search", "Searchable chip-based UI with 63 symptoms. Real-time filtering for easy selection."),
    ("🧠", "AI Prediction Engine", "Random Forest ML model provides top-3 ranked recommendations with confidence scores."),
    ("📊", "Confidence Scoring", "Visual confidence bars show how strongly the AI matches each herbal recommendation."),
    ("🌿", "Herb Encyclopedia", "Complete database of 20+ herbs with dosage, benefits, precautions and categories."),
    ("📱", "Fully Responsive", "Mobile-first Bootstrap design works seamlessly across all devices."),
    ("📜", "Session History", "Tracks user queries within a session for reference and continuity."),
]
for i, (icon, title, desc) in enumerate(features):
    row, col = divmod(i, 2)
    bx = Inches(0.4 + col * 6.4)
    by = Inches(1.6 + row * 1.9)
    add_rect(slide, bx, by, Inches(6.0), Inches(1.75), fill_color=RGBColor(0x14, 0x4A, 0x2C))
    add_text(slide, icon, bx + Inches(0.2), by + Inches(0.2), Inches(0.7), Inches(0.7), font_size=26)
    add_text(slide, title, bx + Inches(1.0), by + Inches(0.18), Inches(4.8), Inches(0.5),
             font_size=14, color=ACCENT, bold=True)
    add_text(slide, desc, bx + Inches(1.0), by + Inches(0.65), Inches(4.8), Inches(0.9),
             font_size=10.5, color=RGBColor(0xCC, 0xDD, 0xCC))


# ══════════════════════════════════════════════════════════════════
# SLIDE 10: Herbal Medicine Showcase
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_rect(slide, 0, 0, W, H, fill_color=LIGHT_BG)

add_text(slide, "10  |  HERBAL MEDICINE DATABASE", Inches(0.5), Inches(0.25), Inches(12), Inches(0.4),
         font_size=11, color=PRIMARY, bold=True)
add_text(slide, "Sample from Our Herb Knowledge Base", Inches(0.5), Inches(0.65), Inches(12), Inches(0.75),
         font_size=30, color=DARK_GREEN, bold=True)

herbs = [
    ("🌿", "Tulsi", "Holy Basil", "Immunity, Cold, Stress", "Adaptogen"),
    ("💛", "Turmeric", "Haldi", "Inflammation, Joints", "Anti-inflammatory"),
    ("🫚", "Ginger", "Adrak", "Nausea, Digestion", "Carminative"),
    ("🌱", "Ashwagandha", "Indian Ginseng", "Stress, Fatigue, Energy", "Adaptogen"),
    ("🍃", "Neem", "Margosa", "Skin, Fever, Blood", "Antibacterial"),
    ("🟡", "Amla", "Indian Gooseberry", "Vitamin C, Hair, Immunity", "Rasayana"),
    ("🧠", "Brahmi", "Water Hyssop", "Memory, Anxiety, Focus", "Nootropic"),
    ("💊", "Giloy", "Guduchi", "Fever, Malaria, Diabetes", "Immunomodulator"),
    ("🌸", "Shatavari", "Asparagus Root", "Hormonal, Female Health", "Female Tonic"),
    ("⚫", "Black Seed", "Kalonji", "Allergy, Asthma, BP", "Anti-allergic"),
]
for i, (icon, name, aka, treats, cat) in enumerate(herbs):
    row, col = divmod(i, 5)
    bx = Inches(0.3 + col * 2.6)
    by = Inches(1.6 + row * 2.7)
    add_rect(slide, bx, by, Inches(2.45), Inches(2.5), fill_color=WHITE)
    add_rect(slide, bx, by, Inches(2.45), Inches(0.06), fill_color=PRIMARY)
    add_text(slide, icon, bx, by + Inches(0.15), Inches(2.45), Inches(0.7),
             font_size=26, align=PP_ALIGN.CENTER)
    add_text(slide, name, bx + Inches(0.1), by + Inches(0.8), Inches(2.25), Inches(0.45),
             font_size=13, color=PRIMARY, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, aka, bx + Inches(0.1), by + Inches(1.2), Inches(2.25), Inches(0.35),
             font_size=9, color=MUTED, italic=True, align=PP_ALIGN.CENTER)
    add_text(slide, treats, bx + Inches(0.08), by + Inches(1.55), Inches(2.3), Inches(0.55),
             font_size=8.5, color=TEXT, align=PP_ALIGN.CENTER)
    add_rect(slide, bx + Inches(0.3), by + Inches(2.1), Inches(1.85), Inches(0.28),
             fill_color=CARD_BG)
    add_text(slide, cat, bx + Inches(0.3), by + Inches(2.1), Inches(1.85), Inches(0.3),
             font_size=8, color=PRIMARY, align=PP_ALIGN.CENTER, bold=True)


# ══════════════════════════════════════════════════════════════════
# SLIDE 11: Testing & Results
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_slide_bg(slide)

add_text(slide, "11  |  TESTING & RESULTS", Inches(0.6), Inches(0.25), Inches(12), Inches(0.4),
         font_size=11, color=ACCENT, bold=True)
add_text(slide, "Sample Predictions & Test Cases", Inches(0.6), Inches(0.65), Inches(12), Inches(0.8),
         font_size=32, color=WHITE, bold=True)

# Test cases
tests = [
    ("Case 1", ["cough", "fever", "headache"], "Tulsi (Holy Basil)", "30.7%"),
    ("Case 2", ["stress", "anxiety", "insomnia"], "Ashwagandha", "42.1%"),
    ("Case 3", ["joint pain", "inflammation"], "Turmeric", "38.5%"),
    ("Case 4", ["nausea", "indigestion"], "Ginger", "35.2%"),
]
for i, (case, symptoms, rec, conf) in enumerate(tests):
    bx = Inches(0.4 + (i % 2) * 6.4)
    by = Inches(1.6 + (i // 2) * 2.5)
    add_rect(slide, bx, by, Inches(6.0), Inches(2.3), fill_color=RGBColor(0x14, 0x4A, 0x2C))
    add_rect(slide, bx, by, Inches(0.85), Inches(2.3), fill_color=RGBColor(0x0D, 0x3A, 0x20))
    add_text(slide, case, bx + Inches(0.05), by + Inches(0.8), Inches(0.8), Inches(0.6),
             font_size=11, color=ACCENT, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, "Symptoms:", bx + Inches(1.0), by + Inches(0.15), Inches(4.7), Inches(0.35),
             font_size=10, color=RGBColor(0xAA, 0xCC, 0xAA))
    add_text(slide, "  •  " + "\n  •  ".join(symptoms), bx + Inches(1.0), by + Inches(0.45),
             Inches(4.7), Inches(0.8), font_size=11, color=WHITE)
    add_rect(slide, bx + Inches(1.0), by + Inches(1.3), Inches(4.7), Inches(0.06),
             fill_color=RGBColor(0x25, 0x70, 0x45))
    add_text(slide, f"🌿 Recommended: {rec}", bx + Inches(1.0), by + Inches(1.4),
             Inches(4.7), Inches(0.45), font_size=12, color=ACCENT, bold=True)
    add_text(slide, f"Confidence: {conf}", bx + Inches(1.0), by + Inches(1.8),
             Inches(4.7), Inches(0.35), font_size=10.5, color=RGBColor(0xCC, 0xDD, 0xCC))


# ══════════════════════════════════════════════════════════════════
# SLIDE 12: Conclusion
# ══════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
dark_slide_bg(slide, DARK_GREEN)

# Decorative
add_rect(slide, Inches(9.5), 0, Inches(3.9), H, fill_color=RGBColor(0x14, 0x4A, 0x2C))

add_text(slide, "12  |  CONCLUSION", Inches(0.6), Inches(0.3), Inches(9), Inches(0.4),
         font_size=11, color=ACCENT, bold=True)
add_text(slide, "Project Outcomes &\nFuture Scope", Inches(0.6), Inches(0.7), Inches(8.5), Inches(1.7),
         font_size=38, color=WHITE, bold=True)
add_rect(slide, Inches(0.6), Inches(2.2), Inches(1.5), Inches(0.04), fill_color=ACCENT)

# Achieved
add_text(slide, "✅  ACHIEVED", Inches(0.6), Inches(2.4), Inches(8.5), Inches(0.4),
         font_size=12, color=ACCENT, bold=True)
achieved = [
    "AI-powered symptom-to-herb mapping using Random Forest",
    "20+ herbs with complete dosage & precaution database",
    "3-tier MVC architecture with REST API integration",
    "Responsive Bootstrap UI with real-time prediction",
    "Session-based history tracking for users",
]
for i, item in enumerate(achieved):
    add_text(slide, f"  ✦  {item}", Inches(0.6), Inches(2.85 + i * 0.5),
             Inches(8.5), Inches(0.45), font_size=11.5, color=WHITE)

# Future
add_text(slide, "🚀  FUTURE SCOPE", Inches(0.6), Inches(5.6), Inches(8.5), Inches(0.4),
         font_size=12, color=ACCENT, bold=True)
future = ["Multi-language support (Hindi, Tamil, etc.)", "Deep Learning model for higher accuracy",
          "Expanding to 100+ diseases & herbs", "Mobile app with voice symptom input"]
for i, item in enumerate(future[:2]):
    add_text(slide, f"  ✦  {item}", Inches(0.6), Inches(6.0 + i * 0.44),
             Inches(4.0), Inches(0.4), font_size=10.5, color=RGBColor(0xAA, 0xCC, 0xAA))
for i, item in enumerate(future[2:]):
    add_text(slide, f"  ✦  {item}", Inches(4.5), Inches(6.0 + i * 0.44),
             Inches(4.5), Inches(0.4), font_size=10.5, color=RGBColor(0xAA, 0xCC, 0xAA))

# Right panel: Thank you
add_text(slide, "🌿", Inches(9.8), Inches(1.0), Inches(3), Inches(2.2),
         font_size=80, align=PP_ALIGN.CENTER)
add_text(slide, "ARYAI", Inches(9.6), Inches(2.9), Inches(3.4), Inches(1.0),
         font_size=32, color=ACCENT, bold=True, align=PP_ALIGN.CENTER)
add_text(slide, "Thank You", Inches(9.6), Inches(3.7), Inches(3.4), Inches(0.6),
         font_size=20, color=WHITE, align=PP_ALIGN.CENTER)
add_text(slide, "AI Herbal Medicine\nRecommendation System", Inches(9.6), Inches(4.3), Inches(3.4), Inches(0.8),
         font_size=11, color=RGBColor(0xAA, 0xCC, 0xAA), align=PP_ALIGN.CENTER, italic=True)
add_rect(slide, Inches(10.2), Inches(5.2), Inches(2.2), Inches(0.04), fill_color=ACCENT)
add_text(slide, "Python  |  Flask  |  scikit-learn\nBootstrap 5  |  Random Forest",
         Inches(9.6), Inches(5.35), Inches(3.4), Inches(0.8),
         font_size=9.5, color=RGBColor(0x88, 0xAA, 0x88), align=PP_ALIGN.CENTER)

# ── Save ─────────────────────────────────────────────────────────
out_path = "/mnt/user-data/outputs/ARYAI_Final_Presentation.pptx"
prs.save(out_path)
print(f"✅ Presentation saved: {out_path}")
print(f"   Total slides: {len(prs.slides)}")
