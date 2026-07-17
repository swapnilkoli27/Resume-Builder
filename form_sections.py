import streamlit as st
from utils.validators import validate_email, validate_phone, validate_url


def personal_info_section():
    """Render the Personal Information form section."""
    st.markdown("### 👤 Personal Information")
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name *", value=st.session_state.data["personal"].get("name", ""),
                             placeholder="Jane Doe", key="pi_name")
        email = st.text_input("Email *", value=st.session_state.data["personal"].get("email", ""),
                              placeholder="jane@example.com", key="pi_email")
        phone = st.text_input("Phone", value=st.session_state.data["personal"].get("phone", ""),
                              placeholder="+1 (555) 000-0000", key="pi_phone")
        location = st.text_input("Location", value=st.session_state.data["personal"].get("location", ""),
                                 placeholder="New York, NY", key="pi_location")
    with col2:
        job_title = st.text_input("Job Title / Role", value=st.session_state.data["personal"].get("job_title", ""),
                                  placeholder="Software Engineer", key="pi_jobtitle")
        linkedin = st.text_input("LinkedIn URL", value=st.session_state.data["personal"].get("linkedin", ""),
                                 placeholder="linkedin.com/in/janedoe", key="pi_linkedin")
        github = st.text_input("GitHub URL", value=st.session_state.data["personal"].get("github", ""),
                               placeholder="github.com/janedoe", key="pi_github")
        website = st.text_input("Portfolio / Website", value=st.session_state.data["personal"].get("website", ""),
                                placeholder="janedoe.dev", key="pi_website")

    # Inline validation
    if email and not validate_email(email):
        st.error("⚠️ Please enter a valid email address.")
    if phone and not validate_phone(phone):
        st.warning("⚠️ Phone number format looks unusual.")
    if linkedin and not validate_url(linkedin):
        st.warning("⚠️ LinkedIn URL doesn't look valid.")
    if github and not validate_url(github):
        st.warning("⚠️ GitHub URL doesn't look valid.")

    st.session_state.data["personal"].update({
        "name": name, "email": email, "phone": phone, "location": location,
        "job_title": job_title, "linkedin": linkedin, "github": github, "website": website,
    })


def summary_section():
    """Render the Professional Summary form section."""
    st.markdown("### 📝 Professional Summary")
    summary = st.text_area(
        "Summary",
        value=st.session_state.data.get("summary", ""),
        placeholder="Write 2-4 sentences highlighting your experience, key skills, and what you bring to the table...",
        height=130,
        key="sum_text",
        label_visibility="collapsed",
    )
    char_count = len(summary)
    col1, col2 = st.columns([4, 1])
    with col2:
        color = "green" if char_count <= 500 else "red"
        st.markdown(f"<p style='text-align:right;color:{color};font-size:12px'>{char_count}/500</p>",
                    unsafe_allow_html=True)
    st.session_state.data["summary"] = summary


def experience_section():
    """Render the Work Experience form section with dynamic entries."""
    st.markdown("### 💼 Work Experience")

    if "experience" not in st.session_state.data:
        st.session_state.data["experience"] = []

    if st.button("➕ Add Experience", key="add_exp"):
        st.session_state.data["experience"].append({
            "company": "", "role": "", "location": "",
            "start_date": "", "end_date": "", "current": False, "bullets": ""
        })

    for i, exp in enumerate(st.session_state.data["experience"]):
        with st.expander(f"🏢 {exp.get('role') or 'Position'} @ {exp.get('company') or 'Company'}", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                exp["company"] = st.text_input("Company *", value=exp.get("company", ""),
                                               placeholder="Acme Corp", key=f"exp_co_{i}")
                exp["role"] = st.text_input("Job Title *", value=exp.get("role", ""),
                                            placeholder="Software Engineer", key=f"exp_role_{i}")
                exp["location"] = st.text_input("Location", value=exp.get("location", ""),
                                                placeholder="Remote / NYC", key=f"exp_loc_{i}")
            with col2:
                exp["start_date"] = st.text_input("Start Date", value=exp.get("start_date", ""),
                                                  placeholder="Jan 2022", key=f"exp_start_{i}")
                exp["current"] = st.checkbox("Currently working here", value=exp.get("current", False),
                                             key=f"exp_curr_{i}")
                if not exp["current"]:
                    exp["end_date"] = st.text_input("End Date", value=exp.get("end_date", ""),
                                                    placeholder="Dec 2023", key=f"exp_end_{i}")
                else:
                    exp["end_date"] = "Present"

            exp["bullets"] = st.text_area(
                "Key Achievements / Responsibilities (one per line)",
                value=exp.get("bullets", ""),
                placeholder="• Led a team of 5 engineers to deliver a microservices migration\n• Reduced API latency by 40% through caching optimization",
                height=100,
                key=f"exp_bullets_{i}",
            )

            if st.button(f"🗑️ Remove", key=f"del_exp_{i}"):
                st.session_state.data["experience"].pop(i)
                st.rerun()


def education_section():
    """Render the Education form section with dynamic entries."""
    st.markdown("### 🎓 Education")

    if "education" not in st.session_state.data:
        st.session_state.data["education"] = []

    if st.button("➕ Add Education", key="add_edu"):
        st.session_state.data["education"].append({
            "institution": "", "degree": "", "field": "", "start_year": "", "end_year": "", "gpa": ""
        })

    for i, edu in enumerate(st.session_state.data["education"]):
        label = f"🏛️ {edu.get('degree') or 'Degree'} — {edu.get('institution') or 'Institution'}"
        with st.expander(label, expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                edu["institution"] = st.text_input("Institution *", value=edu.get("institution", ""),
                                                   placeholder="MIT", key=f"edu_inst_{i}")
                edu["degree"] = st.text_input("Degree *", value=edu.get("degree", ""),
                                              placeholder="B.Sc. / M.Sc. / Ph.D.", key=f"edu_deg_{i}")
                edu["field"] = st.text_input("Field of Study", value=edu.get("field", ""),
                                             placeholder="Computer Science", key=f"edu_field_{i}")
            with col2:
                edu["start_year"] = st.text_input("Start Year", value=edu.get("start_year", ""),
                                                  placeholder="2018", key=f"edu_sy_{i}")
                edu["end_year"] = st.text_input("End Year", value=edu.get("end_year", ""),
                                                placeholder="2022", key=f"edu_ey_{i}")
                edu["gpa"] = st.text_input("GPA (optional)", value=edu.get("gpa", ""),
                                           placeholder="3.8 / 4.0", key=f"edu_gpa_{i}")

            if st.button("🗑️ Remove", key=f"del_edu_{i}"):
                st.session_state.data["education"].pop(i)
                st.rerun()


def skills_section():
    """Render the Skills form section with categorized inputs."""
    st.markdown("### 🛠️ Skills")

    if "skills" not in st.session_state.data:
        st.session_state.data["skills"] = {"technical": "", "soft": "", "languages": "", "tools": ""}

    col1, col2 = st.columns(2)
    with col1:
        st.session_state.data["skills"]["technical"] = st.text_area(
            "💻 Technical Skills",
            value=st.session_state.data["skills"].get("technical", ""),
            placeholder="Python, JavaScript, React, SQL, AWS...",
            height=90, key="sk_tech",
            help="Comma-separated list of technical skills"
        )
        st.session_state.data["skills"]["languages"] = st.text_area(
            "🌐 Languages",
            value=st.session_state.data["skills"].get("languages", ""),
            placeholder="English (Native), Spanish (B2)...",
            height=90, key="sk_lang",
        )
    with col2:
        st.session_state.data["skills"]["tools"] = st.text_area(
            "🔧 Tools & Frameworks",
            value=st.session_state.data["skills"].get("tools", ""),
            placeholder="Git, Docker, Kubernetes, VS Code...",
            height=90, key="sk_tools",
        )
        st.session_state.data["skills"]["soft"] = st.text_area(
            "🤝 Soft Skills",
            value=st.session_state.data["skills"].get("soft", ""),
            placeholder="Leadership, Communication, Agile...",
            height=90, key="sk_soft",
        )


def projects_section():
    """Render the Projects form section with dynamic entries."""
    st.markdown("### 🚀 Projects")

    if "projects" not in st.session_state.data:
        st.session_state.data["projects"] = []

    if st.button("➕ Add Project", key="add_proj"):
        st.session_state.data["projects"].append({
            "name": "", "description": "", "tech": "", "link": ""
        })

    for i, proj in enumerate(st.session_state.data["projects"]):
        with st.expander(f"🔧 {proj.get('name') or 'Project ' + str(i + 1)}", expanded=True):
            proj["name"] = st.text_input("Project Name *", value=proj.get("name", ""),
                                         placeholder="E-Commerce Platform", key=f"proj_name_{i}")
            proj["description"] = st.text_area("Description", value=proj.get("description", ""),
                                               placeholder="Brief description of what you built and its impact...",
                                               height=80, key=f"proj_desc_{i}")
            col1, col2 = st.columns(2)
            with col1:
                proj["tech"] = st.text_input("Tech Stack", value=proj.get("tech", ""),
                                             placeholder="React, Node.js, MongoDB", key=f"proj_tech_{i}")
            with col2:
                proj["link"] = st.text_input("Project Link", value=proj.get("link", ""),
                                             placeholder="github.com/user/project", key=f"proj_link_{i}")
            if proj["link"] and not validate_url(proj["link"]):
                st.warning("⚠️ Project URL looks invalid.")

            if st.button("🗑️ Remove", key=f"del_proj_{i}"):
                st.session_state.data["projects"].pop(i)
                st.rerun()


def certifications_section():
    """Render the Certifications form section with dynamic entries."""
    st.markdown("### 🏆 Certifications")

    if "certifications" not in st.session_state.data:
        st.session_state.data["certifications"] = []

    if st.button("➕ Add Certification", key="add_cert"):
        st.session_state.data["certifications"].append({"name": "", "issuer": "", "date": ""})

    for i, cert in enumerate(st.session_state.data["certifications"]):
        with st.expander(f"🎖️ {cert.get('name') or 'Certification ' + str(i + 1)}", expanded=True):
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                cert["name"] = st.text_input("Certification Name *", value=cert.get("name", ""),
                                             placeholder="AWS Solutions Architect", key=f"cert_name_{i}")
            with col2:
                cert["issuer"] = st.text_input("Issuing Organization", value=cert.get("issuer", ""),
                                               placeholder="Amazon Web Services", key=f"cert_org_{i}")
            with col3:
                cert["date"] = st.text_input("Date", value=cert.get("date", ""),
                                             placeholder="2023", key=f"cert_date_{i}")
            if st.button("🗑️ Remove", key=f"del_cert_{i}"):
                st.session_state.data["certifications"].pop(i)
                st.rerun()
