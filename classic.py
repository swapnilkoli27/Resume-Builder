def get_classic_css() -> str:
    """Classic template: Traditional two-column header, serif-inspired fonts, navy palette."""
    return """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Merriweather:wght@400;700&family=Open+Sans:wght@400;600&display=swap');

      * { margin: 0; padding: 0; box-sizing: border-box; }

      body {
        font-family: 'Open Sans', sans-serif;
        font-size: 11px;
        color: #222;
        background: #fff;
        padding: 32px 40px;
        line-height: 1.5;
      }

      .resume-header {
        border-bottom: 3px solid #1a3a5c;
        padding-bottom: 14px;
        margin-bottom: 18px;
      }

      .resume-name {
        font-family: 'Merriweather', serif;
        font-size: 26px;
        font-weight: 700;
        color: #1a3a5c;
        letter-spacing: 1px;
      }

      .resume-title {
        font-size: 13px;
        color: #4a6080;
        font-weight: 600;
        margin-top: 3px;
      }

      .contact-row {
        display: flex;
        flex-wrap: wrap;
        gap: 14px;
        margin-top: 8px;
        font-size: 10.5px;
        color: #444;
      }

      .contact-row a { color: #1a3a5c; text-decoration: none; }
      .contact-row span::before { content: "•"; margin-right: 6px; color: #1a3a5c; }
      .contact-row span:first-child::before { content: ""; margin: 0; }

      .section { margin-bottom: 16px; }

      .section-title {
        font-family: 'Merriweather', serif;
        font-size: 13px;
        font-weight: 700;
        color: #1a3a5c;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        border-bottom: 1.5px solid #1a3a5c;
        padding-bottom: 3px;
        margin-bottom: 10px;
      }

      .summary-text { font-size: 11px; color: #333; }

      .entry { margin-bottom: 10px; }

      .entry-header {
        display: flex;
        justify-content: space-between;
        align-items: baseline;
      }

      .entry-title {
        font-weight: 600;
        color: #1a3a5c;
        font-size: 11.5px;
      }

      .entry-subtitle { color: #555; font-size: 11px; }
      .entry-date { color: #666; font-size: 10.5px; font-style: italic; }

      ul.bullets {
        margin-top: 4px;
        padding-left: 16px;
      }

      ul.bullets li { margin-bottom: 2px; font-size: 10.5px; color: #333; }

      .skills-grid {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
      }

      .skill-tag {
        background: #e8eef5;
        color: #1a3a5c;
        padding: 3px 10px;
        border-radius: 3px;
        font-size: 10px;
        font-weight: 600;
        border: 1px solid #c5d3e0;
      }

      .skill-category { margin-bottom: 8px; }
      .skill-category-label {
        font-weight: 600;
        color: #4a6080;
        font-size: 10.5px;
        margin-bottom: 4px;
      }

      .project-link { color: #1a3a5c; font-size: 10px; text-decoration: none; }
      .project-tech { color: #777; font-size: 10px; font-style: italic; margin-top: 2px; }

      .cert-entry {
        display: flex;
        justify-content: space-between;
        margin-bottom: 5px;
      }
      .cert-name { font-weight: 600; font-size: 11px; color: #222; }
      .cert-issuer { color: #555; font-size: 10.5px; }
      .cert-date { color: #666; font-size: 10.5px; font-style: italic; }
    </style>
    """
