from html import escape


def _skill_tags(items: str, css_class: str = "skill-tag") -> str:
    """Convert comma-separated string to HTML skill tags."""
    tags = [s.strip() for s in items.split(",") if s.strip()]
    return "".join(f'<span class="{css_class}">{escape(t)}</span>' for t in tags)


def _bullet_list(text: str) -> str:
    """Convert newline-separated bullets to an HTML <ul>."""
    lines = [l.strip().lstrip("•-– ") for l in text.strip().splitlines() if l.strip()]
    if not lines:
        return ""
    items = "".join(f"<li>{escape(l)}</li>" for l in lines)
    return f'<ul class="bullets">{items}</ul>'


def _contact_items_classic(p: dict) -> str:
    items = []
    if p.get("location"):
        items.append(f'<span>📍 {escape(p["location"])}</span>')
    if p.get("email"):
        items.append(f'<span><a href="mailto:{escape(p["email"])}">✉ {escape(p["email"])}</a></span>')
    if p.get("phone"):
        items.append(f'<span>📞 {escape(p["phone"])}</span>')
    if p.get("linkedin"):
        url = p["linkedin"] if p["linkedin"].startswith("http") else "https://" + p["linkedin"]
        items.append(f'<span><a href="{url}" target="_blank">🔗 LinkedIn</a></span>')
    if p.get("github"):
        url = p["github"] if p["github"].startswith("http") else "https://" + p["github"]
        items.append(f'<span><a href="{url}" target="_blank">💻 GitHub</a></span>')
    if p.get("website"):
        url = p["website"] if p["website"].startswith("http") else "https://" + p["website"]
        items.append(f'<span><a href="{url}" target="_blank">🌐 Portfolio</a></span>')
    return "".join(items)


def _contact_items_minimal(p: dict) -> str:
    items = []
    if p.get("email"):
        items.append(f'<span class="c-item"><a href="mailto:{escape(p["email"])}">{escape(p["email"])}</a></span>')
    if p.get("phone"):
        items.append(f'<span class="c-item">{escape(p["phone"])}</span>')
    if p.get("location"):
        items.append(f'<span class="c-item">{escape(p["location"])}</span>')
    if p.get("linkedin"):
        url = p["linkedin"] if p["linkedin"].startswith("http") else "https://" + p["linkedin"]
        items.append(f'<span class="c-item"><a href="{url}" target="_blank">LinkedIn</a></span>')
    if p.get("github"):
        url = p["github"] if p["github"].startswith("http") else "https://" + p["github"]
        items.append(f'<span class="c-item"><a href="{url}" target="_blank">GitHub</a></span>')
    if p.get("website"):
        url = p["website"] if p["website"].startswith("http") else "https://" + p["website"]
        items.append(f'<span class="c-item"><a href="{url}" target="_blank">Portfolio</a></span>')
    return "".join(items)


def _build_experience_html(experiences: list, template: str) -> str:
    if not experiences:
        return ""
    html = ""
    for exp in experiences:
        company = escape(exp.get("company", ""))
        role = escape(exp.get("role", ""))
        location = escape(exp.get("location", ""))
        start = escape(exp.get("start_date", ""))
        end = escape(exp.get("end_date", "Present" if exp.get("current") else ""))
        date_str = f"{start} – {end}" if start or end else ""
        bullets_html = _bullet_list(exp.get("bullets", ""))
        loc_str = f" · {location}" if location else ""

        if template == "modern":
            html += f"""
            <div class="entry">
              <div class="entry-header">
                <div>
                  <div class="entry-title">{role}</div>
                  <div class="entry-subtitle">{company}{loc_str}</div>
                </div>
                {"<span class='entry-date'>" + date_str + "</span>" if date_str else ""}
              </div>
              {bullets_html}
            </div>"""
        else:
            html += f"""
            <div class="entry">
              <div class="entry-header">
                <div>
                  <div class="entry-title">{role}</div>
                  <div class="entry-subtitle">{company}{loc_str}</div>
                </div>
                <div class="entry-date">{date_str}</div>
              </div>
              {bullets_html}
            </div>"""
    return html


def _build_education_html(educations: list) -> str:
    if not educations:
        return ""
    html = ""
    for edu in educations:
        inst = escape(edu.get("institution", ""))
        deg = escape(edu.get("degree", ""))
        field = escape(edu.get("field", ""))
        sy = escape(edu.get("start_year", ""))
        ey = escape(edu.get("end_year", ""))
        gpa = edu.get("gpa", "")
        period = f"{sy} – {ey}" if sy or ey else ""
        deg_str = f"{deg}{', ' + field if field else ''}"
        gpa_str = f" · GPA: {escape(gpa)}" if gpa else ""
        html += f"""
        <div class="entry">
          <div class="entry-header">
            <div>
              <div class="entry-title">{inst}</div>
              <div class="entry-subtitle">{deg_str}{gpa_str}</div>
            </div>
            <div class="entry-date">{period}</div>
          </div>
        </div>"""
    return html


def _build_skills_html(skills: dict) -> str:
    categories = [
        ("💻 Technical", skills.get("technical", "")),
        ("🔧 Tools", skills.get("tools", "")),
        ("🤝 Soft Skills", skills.get("soft", "")),
        ("🌐 Languages", skills.get("languages", "")),
    ]
    html = ""
    for label, content in categories:
        if content.strip():
            html += f"""
            <div class="skill-category">
              <div class="skill-category-label">{label}</div>
              <div class="skills-grid">{_skill_tags(content)}</div>
            </div>"""
    return html


def _build_projects_html(projects: list, template: str) -> str:
    if not projects:
        return ""
    html = ""
    for proj in projects:
        name = escape(proj.get("name", ""))
        desc = escape(proj.get("description", ""))
        tech = proj.get("tech", "")
        link = proj.get("link", "")
        link_url = link if link.startswith("http") else ("https://" + link if link else "")

        tech_html = ""
        if tech.strip():
            if template == "modern":
                badges = "".join(
                    f'<span class="tech-badge">{escape(t.strip())}</span>'
                    for t in tech.split(",") if t.strip()
                )
                tech_html = f'<div class="project-tech">{badges}</div>'
            else:
                tech_html = f'<div class="project-tech">Stack: {escape(tech)}</div>'

        link_html = ""
        if link_url:
            link_html = f'<a href="{link_url}" target="_blank" class="project-link">🔗 {escape(link)}</a>'

        html += f"""
        <div class="entry">
          <div class="entry-header">
            <div class="entry-title">{name}</div>
            {link_html}
          </div>
          {"<div class='entry-subtitle'>" + desc + "</div>" if desc else ""}
          {tech_html}
        </div>"""
    return html


def _build_certifications_html(certs: list) -> str:
    if not certs:
        return ""
    html = ""
    for cert in certs:
        name = escape(cert.get("name", ""))
        issuer = escape(cert.get("issuer", ""))
        date = escape(cert.get("date", ""))
        html += f"""
        <div class="cert-entry">
          <div>
            <div class="cert-name">{name}</div>
            {"<div class='cert-issuer'>" + issuer + "</div>" if issuer else ""}
          </div>
          {"<div class='cert-date'>" + date + "</div>" if date else ""}
        </div>"""
    return html


def _section_wrapper(title: str, content: str) -> str:
    if not content.strip():
        return ""
    return f"""
    <div class="section">
      <div class="section-title">{title}</div>
      {content}
    </div>"""


def render_html_preview(data: dict, template: str, css: str) -> str:
    """Build full resume HTML from data dict and selected template CSS."""
    p = data.get("personal", {})
    name = escape(p.get("name", "Your Name"))
    job_title = escape(p.get("job_title", ""))
    summary = data.get("summary", "")

    # Contact row
    if template == "minimal":
        contact_html = f'<div class="contact-row">{_contact_items_minimal(p)}</div>'
    else:
        contact_html = f'<div class="contact-row">{_contact_items_classic(p)}</div>'

    # Header
    if template == "modern":
        header = f"""
        <div class="resume-header">
          <div class="resume-name">{name}</div>
          {"<div class='resume-title'>" + job_title + "</div>" if job_title else ""}
          {contact_html}
        </div>
        <div class="resume-body">"""
        footer = "</div>"
    else:
        header = f"""
        <div class="resume-header">
          <div class="resume-name">{name}</div>
          {"<div class='resume-title'>" + job_title + "</div>" if job_title else ""}
          {contact_html}
        </div>"""
        footer = ""

    # Sections
    sections_html = ""

    if summary.strip():
        sections_html += _section_wrapper("Professional Summary",
                                          f'<div class="summary-text">{escape(summary)}</div>')

    exp_html = _build_experience_html(data.get("experience", []), template)
    sections_html += _section_wrapper("Work Experience", exp_html)

    edu_html = _build_education_html(data.get("education", []))
    sections_html += _section_wrapper("Education", edu_html)

    skills_html = _build_skills_html(data.get("skills", {}))
    sections_html += _section_wrapper("Skills", skills_html)

    proj_html = _build_projects_html(data.get("projects", []), template)
    sections_html += _section_wrapper("Projects", proj_html)

    cert_html = _build_certifications_html(data.get("certifications", []))
    sections_html += _section_wrapper("Certifications", cert_html)

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{name} — Resume</title>
  {css}
</head>
<body>
  {header}
  {sections_html}
  {footer}
</body>
</html>"""
    return full_html
