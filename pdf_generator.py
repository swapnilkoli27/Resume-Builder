from fpdf import FPDF
from fpdf.enums import XPos, YPos
import unicodedata
import io


# ─── Unicode → Latin-1 sanitizer ─────────────────────────────────────────────
_CHAR_MAP = {
    # Smart / curly quotes
    "\u2018": "'",  # left single quotation mark
    "\u2019": "'",  # right single quotation mark  ← the reported culprit
    "\u201a": ",",  # single low-9 quotation mark
    "\u201b": "'",  # single high-reversed-9 quotation mark
    "\u201c": '"',  # left double quotation mark
    "\u201d": '"',  # right double quotation mark
    "\u201e": '"',  # double low-9 quotation mark
    "\u201f": '"',  # double high-reversed-9 quotation mark
    # Dashes
    "\u2013": "-",   # en dash
    "\u2014": "--",  # em dash
    "\u2015": "--",  # horizontal bar
    "\u2011": "-",   # non-breaking hyphen
    "\u2012": "-",   # figure dash
    # Ellipsis & misc punctuation
    "\u2026": "...",
    "\u2022": "-",   # bullet
    "\u00b7": ".",   # middle dot
    "\u00a0": " ",   # non-breaking space
    "\u00ad": "-",   # soft hyphen
    # Arrows
    "\u2192": "->",
    "\u2190": "<-",
    "\u21d2": "=>",
    # Math / symbols
    "\u00d7": "x",   # multiplication sign
    "\u00f7": "/",   # division sign
    "\u2212": "-",   # minus sign
    "\u00b1": "+/-",
    "\u2248": "~",
    "\u2260": "!=",
    "\u2264": "<=",
    "\u2265": ">=",
    # Misc
    "\u2122": "(TM)",
    "\u00ae": "(R)",
    "\u00a9": "(C)",
    "\u20ac": "EUR",
    "\u00a3": "GBP",
    "\u2019\u2019": "''",
}


def sanitize_text(text: str) -> str:
    """Normalize unicode text to Latin-1 safe characters for Helvetica font."""
    if not text:
        return ""
    # 1. Apply explicit character map (common problem chars)
    for char, replacement in _CHAR_MAP.items():
        text = text.replace(char, replacement)
    # 2. NFKC normalization (decomposes ligatures like \ufb01 → fi, etc.)
    text = unicodedata.normalize("NFKC", text)
    # 3. Final fallback: encode to latin-1, replacing anything still unmappable
    text = text.encode("latin-1", errors="replace").decode("latin-1")
    return text


# ─── Colour palettes per template ───────────────────────────────────────────
PALETTES = {
    "Classic": {
        "primary": (26, 58, 92),      # navy
        "accent":  (74, 96, 128),     # slate blue
        "text":    (34, 34, 34),
        "muted":   (100, 100, 100),
        "tag_bg":  (232, 238, 245),
        "tag_fg":  (26, 58, 92),
        "line":    (26, 58, 92),
    },
    "Modern": {
        "primary": (15, 76, 117),     # deep blue
        "accent":  (108, 99, 255),    # purple
        "text":    (30, 30, 46),
        "muted":   (120, 120, 150),
        "tag_bg":  (240, 238, 255),
        "tag_fg":  (15, 76, 117),
        "line":    (108, 99, 255),
    },
    "Minimal": {
        "primary": (17, 17, 17),
        "accent":  (100, 100, 100),
        "text":    (26, 26, 26),
        "muted":   (150, 150, 150),
        "tag_bg":  (245, 245, 245),
        "tag_fg":  (51, 51, 51),
        "line":    (200, 200, 200),
    },
}


class ResumePDF(FPDF):
    def __init__(self, template: str):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.template = template
        self.pal = PALETTES.get(template, PALETTES["Classic"])
        self.set_margins(18, 18, 18)
        self.set_auto_page_break(auto=True, margin=15)

    # ── helpers ──────────────────────────────────────────────────────────────

    def set_color(self, key: str, fill: bool = False):
        r, g, b = self.pal[key]
        if fill:
            self.set_fill_color(r, g, b)
        else:
            self.set_text_color(r, g, b)

    def section_title(self, title: str):
        self.ln(3)
        r, g, b = self.pal["line"]
        self.set_draw_color(r, g, b)
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(r, g, b)
        self.cell(0, 6, sanitize_text(title.upper()), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_line_width(0.4)
        self.line(self.get_x(), self.get_y(), self.get_x() + 174, self.get_y())
        self.ln(2)

    def entry_header(self, left_bold: str, left_sub: str, right: str):
        self.set_font("Helvetica", "B", 10)
        r, g, b = self.pal["primary"]
        self.set_text_color(r, g, b)
        self.cell(120, 5, sanitize_text(left_bold), new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.set_font("Helvetica", "", 9)
        r2, g2, b2 = self.pal["muted"]
        self.set_text_color(r2, g2, b2)
        self.cell(54, 5, sanitize_text(right), align="R", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        if left_sub:
            r3, g3, b3 = self.pal["accent"]
            self.set_font("Helvetica", "I", 9)
            self.set_text_color(r3, g3, b3)
            self.cell(0, 4, sanitize_text(left_sub), new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def bullet_item(self, text: str):
        self.set_font("Helvetica", "", 9)
        r, g, b = self.pal["text"]
        self.set_text_color(r, g, b)
        self.set_x(self.get_x() + 4)
        self.cell(4, 4, chr(149), new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.multi_cell(166, 4, sanitize_text(text.strip()), new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def body_text(self, text: str):
        self.set_font("Helvetica", "", 9.5)
        r, g, b = self.pal["text"]
        self.set_text_color(r, g, b)
        self.multi_cell(0, 5, sanitize_text(text), new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def skill_tags_line(self, category: str, items_str: str):
        if not items_str.strip():
            return
        items = [sanitize_text(s.strip()) for s in items_str.split(",") if s.strip()]
        if not items:
            return
        self.set_font("Helvetica", "B", 8.5)
        r, g, b = self.pal["accent"]
        self.set_text_color(r, g, b)
        self.cell(28, 5, sanitize_text(category) + ": ", new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.set_font("Helvetica", "", 8.5)
        r2, g2, b2 = self.pal["text"]
        self.set_text_color(r2, g2, b2)
        self.multi_cell(0, 5, ", ".join(items), new_x=XPos.LMARGIN, new_y=YPos.NEXT)


# ── Main generation function ─────────────────────────────────────────────────

def generate_pdf(data: dict, template: str) -> bytes:
    """Generate a PDF resume from the data dict and return bytes."""
    pdf = ResumePDF(template)
    pdf.add_page()

    p = data.get("personal", {})
    pal = pdf.pal

    # ── Header ───────────────────────────────────────────────────────────────
    if template == "Modern":
        # Filled header bar
        r, g, b = pal["primary"]
        pdf.set_fill_color(r, g, b)
        pdf.rect(0, 0, 210, 36, "F")
        pdf.set_font("Helvetica", "B", 20)
        pdf.set_text_color(255, 255, 255)
        pdf.set_y(8)
        pdf.set_x(18)
        pdf.cell(0, 10, sanitize_text(p.get("name", "Your Name")), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        if p.get("job_title"):
            pdf.set_font("Helvetica", "", 11)
            pdf.set_text_color(200, 220, 255)
            pdf.set_x(18)
            pdf.cell(0, 6, sanitize_text(p["job_title"]), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(4)
        pdf.set_y(40)
    else:
        pdf.set_font("Helvetica", "B", 20)
        r, g, b = pal["primary"]
        pdf.set_text_color(r, g, b)
        pdf.cell(0, 10, sanitize_text(p.get("name", "Your Name")), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        if p.get("job_title"):
            pdf.set_font("Helvetica", "", 11)
            r2, g2, b2 = pal["accent"]
            pdf.set_text_color(r2, g2, b2)
            pdf.cell(0, 6, sanitize_text(p["job_title"]), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(1)
        r3, g3, b3 = pal["line"]
        pdf.set_draw_color(r3, g3, b3)
        pdf.set_line_width(0.8)
        pdf.line(18, pdf.get_y(), 192, pdf.get_y())
        pdf.ln(2)

    # Contact line
    contact_parts = []
    if p.get("email"):
        contact_parts.append(p["email"])
    if p.get("phone"):
        contact_parts.append(p["phone"])
    if p.get("location"):
        contact_parts.append(p["location"])
    if p.get("linkedin"):
        contact_parts.append(p["linkedin"])
    if p.get("github"):
        contact_parts.append(p["github"])
    if p.get("website"):
        contact_parts.append(p["website"])

    if contact_parts:
        pdf.set_font("Helvetica", "", 8.5)
        r, g, b = pal["muted"]
        pdf.set_text_color(r, g, b)
        pdf.multi_cell(0, 4.5, sanitize_text("  |  ".join(contact_parts)), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)

    # ── Summary ───────────────────────────────────────────────────────────────
    if data.get("summary", "").strip():
        pdf.section_title("Professional Summary")
        pdf.body_text(data["summary"])
        pdf.ln(2)

    # ── Experience ────────────────────────────────────────────────────────────
    if data.get("experience"):
        pdf.section_title("Work Experience")
        for exp in data["experience"]:
            end = "Present" if exp.get("current") else exp.get("end_date", "")
            date_str = f"{exp.get('start_date', '')} – {end}".strip(" –")
            subtitle = exp.get("company", "")
            if exp.get("location"):
                subtitle += f"  ·  {exp['location']}"
            pdf.entry_header(exp.get("role", ""), subtitle, date_str)
            if exp.get("bullets", "").strip():
                for line in exp["bullets"].splitlines():
                    stripped = line.strip().lstrip("•-– ")
                    if stripped:
                        pdf.bullet_item(stripped)
            pdf.ln(2)

    # ── Education ─────────────────────────────────────────────────────────────
    if data.get("education"):
        pdf.section_title("Education")
        for edu in data["education"]:
            period = sanitize_text(f"{edu.get('start_year', '')} - {edu.get('end_year', '')}".strip(" -"))
            deg = edu.get("degree", "")
            if edu.get("field"):
                deg += f", {edu['field']}"
            if edu.get("gpa"):
                deg += f"  ·  GPA: {edu['gpa']}"
            pdf.entry_header(edu.get("institution", ""), deg, period)
            pdf.ln(2)

    # ── Skills ────────────────────────────────────────────────────────────────
    skills = data.get("skills", {})
    if any(v.strip() for v in skills.values()):
        pdf.section_title("Skills")
        pdf.skill_tags_line("Technical", skills.get("technical", ""))
        pdf.skill_tags_line("Tools", skills.get("tools", ""))
        pdf.skill_tags_line("Soft Skills", skills.get("soft", ""))
        pdf.skill_tags_line("Languages", skills.get("languages", ""))
        pdf.ln(2)

    # ── Projects ──────────────────────────────────────────────────────────────
    if data.get("projects"):
        pdf.section_title("Projects")
        for proj in data["projects"]:
            link_str = proj.get("link", "")
            pdf.entry_header(proj.get("name", ""), proj.get("description", ""), "")
            if proj.get("tech"):
                pdf.set_font("Helvetica", "I", 8.5)
                r, g, b = pal["muted"]
                pdf.set_text_color(r, g, b)
                pdf.cell(0, 4, sanitize_text("Stack: " + proj["tech"]), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            if link_str:
                pdf.set_font("Helvetica", "U", 8.5)
                r, g, b = pal["accent"]
                pdf.set_text_color(r, g, b)
                pdf.cell(0, 4, sanitize_text(link_str), new_x=XPos.LMARGIN, new_y=YPos.NEXT,
                         link=link_str if link_str.startswith("http") else "https://" + link_str)
            pdf.ln(2)

    # ── Certifications ────────────────────────────────────────────────────────
    if data.get("certifications"):
        pdf.section_title("Certifications")
        for cert in data["certifications"]:
            right = cert.get("date", "")
            sub = cert.get("issuer", "")
            pdf.entry_header(cert.get("name", ""), sub, right)
            pdf.ln(1)

    return bytes(pdf.output())
