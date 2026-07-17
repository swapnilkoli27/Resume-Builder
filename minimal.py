def get_minimal_css() -> str:
    """Minimal template: Clean single-column, lots of whitespace, monochrome with gray accents."""
    return """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&display=swap');

      * { margin: 0; padding: 0; box-sizing: border-box; }

      body {
        font-family: 'DM Sans', sans-serif;
        font-size: 11px;
        color: #1a1a1a;
        background: #fff;
        padding: 36px 48px;
        line-height: 1.65;
      }

      .resume-header { margin-bottom: 24px; }

      .resume-name {
        font-size: 30px;
        font-weight: 700;
        color: #111;
        letter-spacing: -1px;
        line-height: 1.1;
      }

      .resume-title {
        font-size: 13px;
        font-weight: 400;
        color: #666;
        margin-top: 5px;
      }

      .contact-row {
        display: flex;
        flex-wrap: wrap;
        gap: 4px 0;
        margin-top: 10px;
        font-size: 10.5px;
        color: #555;
        border-top: 1px solid #e5e5e5;
        padding-top: 10px;
      }

      .contact-row .c-item {
        padding-right: 14px;
        margin-right: 14px;
        border-right: 1px solid #ddd;
      }

      .contact-row .c-item:last-child {
        border-right: none;
      }

      .contact-row a { color: #111; text-decoration: underline; text-underline-offset: 2px; }

      .section { margin-bottom: 20px; }

      .section-title {
        font-size: 10px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 3px;
        color: #999;
        margin-bottom: 10px;
        padding-bottom: 6px;
        border-bottom: 1px solid #e5e5e5;
      }

      .summary-text { font-size: 11px; color: #333; line-height: 1.8; }

      .entry { margin-bottom: 13px; }

      .entry-header {
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        margin-bottom: 1px;
      }

      .entry-title { font-weight: 600; color: #111; font-size: 12px; }
      .entry-subtitle { color: #666; font-size: 11px; font-weight: 400; }
      .entry-date { color: #999; font-size: 10.5px; }

      ul.bullets { padding-left: 14px; margin-top: 5px; list-style: none; }
      ul.bullets li {
        margin-bottom: 3px;
        font-size: 10.5px;
        color: #444;
        position: relative;
      }
      ul.bullets li::before {
        content: "–";
        position: absolute;
        left: -14px;
        color: #bbb;
      }

      .skills-grid { display: flex; flex-wrap: wrap; gap: 6px; }

      .skill-tag {
        background: #f5f5f5;
        color: #333;
        padding: 3px 10px;
        border-radius: 2px;
        font-size: 10px;
        font-weight: 500;
        border: 1px solid #e0e0e0;
      }

      .skill-category { margin-bottom: 9px; }
      .skill-category-label {
        font-weight: 600;
        color: #888;
        font-size: 10px;
        margin-bottom: 4px;
        text-transform: uppercase;
        letter-spacing: 1px;
      }

      .project-link { color: #555; font-size: 10px; text-decoration: underline; text-underline-offset: 2px; }
      .project-tech { color: #888; font-size: 10px; margin-top: 2px; font-style: italic; }

      .cert-entry {
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        margin-bottom: 6px;
      }
      .cert-name { font-weight: 600; font-size: 11px; color: #1a1a1a; }
      .cert-issuer { color: #777; font-size: 10.5px; }
      .cert-date { color: #aaa; font-size: 10.5px; }
    </style>
    """
