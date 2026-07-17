def get_modern_css() -> str:
    """Modern template: Bold gradient header, vibrant teal/purple accents, sans-serif."""
    return """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

      * { margin: 0; padding: 0; box-sizing: border-box; }

      body {
        font-family: 'Inter', sans-serif;
        font-size: 11px;
        color: #1e1e2e;
        background: #fff;
        line-height: 1.6;
      }

      .resume-header {
        background: linear-gradient(135deg, #0f4c75 0%, #1b6ca8 50%, #6c63ff 100%);
        padding: 28px 40px 24px;
        color: #fff;
        position: relative;
        overflow: hidden;
      }

      .resume-header::after {
        content: "";
        position: absolute;
        bottom: -20px; left: 0; right: 0;
        height: 40px;
        background: #fff;
        border-radius: 50% 50% 0 0 / 40px 40px 0 0;
      }

      .resume-name {
        font-size: 28px;
        font-weight: 800;
        letter-spacing: -0.5px;
        color: #fff;
      }

      .resume-title {
        font-size: 13px;
        font-weight: 500;
        color: rgba(255,255,255,0.85);
        margin-top: 4px;
      }

      .contact-row {
        display: flex;
        flex-wrap: wrap;
        gap: 16px;
        margin-top: 10px;
        font-size: 10.5px;
        color: rgba(255,255,255,0.9);
      }

      .contact-row a { color: #a8d8ff; text-decoration: none; }

      .resume-body { padding: 36px 40px 28px; }

      .section { margin-bottom: 20px; }

      .section-title {
        font-size: 12px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 2px;
        color: #6c63ff;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
      }

      .section-title::after {
        content: "";
        flex: 1;
        height: 2px;
        background: linear-gradient(to right, #6c63ff33, transparent);
        border-radius: 2px;
      }

      .summary-text { font-size: 11px; color: #3d3d5c; line-height: 1.7; }

      .entry { margin-bottom: 14px; padding-left: 12px; border-left: 3px solid #6c63ff22; }

      .entry-header {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
      }

      .entry-title {
        font-weight: 700;
        color: #0f4c75;
        font-size: 12px;
      }

      .entry-subtitle {
        font-weight: 500;
        color: #6c63ff;
        font-size: 11px;
      }

      .entry-date {
        background: #f0eeff;
        color: #6c63ff;
        padding: 2px 8px;
        border-radius: 20px;
        font-size: 10px;
        font-weight: 600;
        white-space: nowrap;
      }

      ul.bullets { padding-left: 16px; margin-top: 5px; }
      ul.bullets li { margin-bottom: 3px; font-size: 10.5px; color: #3d3d5c; }

      .skills-grid { display: flex; flex-wrap: wrap; gap: 7px; }

      .skill-tag {
        background: linear-gradient(135deg, #f0eeff, #e8f4ff);
        color: #0f4c75;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 10px;
        font-weight: 600;
        border: 1px solid #c4b5fd;
      }

      .skill-category { margin-bottom: 10px; }
      .skill-category-label {
        font-weight: 700;
        color: #6c63ff;
        font-size: 10.5px;
        margin-bottom: 5px;
        text-transform: uppercase;
        letter-spacing: 1px;
      }

      .project-link { color: #1b6ca8; font-size: 10px; font-weight: 600; text-decoration: none; }
      .project-tech {
        display: inline-flex;
        flex-wrap: wrap;
        gap: 4px;
        margin-top: 4px;
      }
      .tech-badge {
        background: #0f4c7515;
        color: #0f4c75;
        padding: 1px 7px;
        border-radius: 3px;
        font-size: 9.5px;
        font-weight: 600;
      }

      .cert-entry { margin-bottom: 7px; }
      .cert-name { font-weight: 700; font-size: 11px; color: #0f4c75; }
      .cert-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
      }
      .cert-issuer { color: #6c63ff; font-size: 10.5px; font-weight: 500; }
      .cert-date { color: #999; font-size: 10px; }
    </style>
    """
