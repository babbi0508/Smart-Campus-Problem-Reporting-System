
import os
import streamlit as st
from database import (
    init_db, create_user, authenticate, add_complaint,
    get_user_complaints, get_all_complaints,
    update_status, save_feedback, stats
)
from ai_agent import analyze_complaint
from styles import apply_theme

st.set_page_config(
    page_title="Smart Campus",
    page_icon="🏫",
    layout="wide",
    initial_sidebar_state="collapsed"
)

init_db()

if "theme" not in st.session_state:
    st.session_state.theme = "Light"

if "user" not in st.session_state:
    st.session_state.user = None

if "page" not in st.session_state:
    st.session_state.page = "Home"

apply_theme(st.session_state.theme)


def go(page):
    st.session_state.page = page


def header():
    a, b, c, d = st.columns([2, 1, 1, 1])

    with a:
        st.markdown(
            "<div class='brand'>🏫 Smart Campus</div>"
            "<div class='tagline'>A better campus begins with your voice.</div>",
            unsafe_allow_html=True
        )

    with b:
        if st.button("Home", use_container_width=True):
            go("Home")
            st.rerun()

    with c:
        if st.button("Features", use_container_width=True):
            go("Features")
            st.rerun()

    with d:
        choice = st.selectbox(
            "Theme",
            ["Light", "Dark"],
            index=0 if st.session_state.theme == "Light" else 1,
            label_visibility="collapsed"
        )

        if choice != st.session_state.theme:
            st.session_state.theme = choice
            st.rerun()

    st.divider()


def logout():
    st.session_state.user = None
    go("Home")
    st.rerun()


def home():
    st.markdown(
        """
        <div class='hero'>
            <div class='eyebrow'>SMARTER CAMPUS • BETTER EXPERIENCE</div>
            <h1>A smarter campus<br>starts with <span>your voice.</span></h1>
            <p>
            Report campus issues, follow every update, and help make
            your learning environment better — all in one place.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    x, y, z = st.columns([1, 1, 2])

    with x:
        if st.button(
            "Report a problem →",
            type="primary",
            use_container_width=True
        ):
            go("Login")
            st.rerun()

    with y:
        if st.button("Track a complaint", use_container_width=True):
            go("Login")
            st.rerun()

    st.markdown("### Everything your campus needs")

    cards = st.columns(4)

    features = [
        ("📝", "Easy reporting",
         "Submit an issue with its location and a photo."),
        ("🧠", "AI assistance",
         "Get a suggested category and priority."),
        ("📍", "Live tracking",
         "Know whether your complaint is pending or resolved."),
        ("⭐", "Your feedback",
         "Rate the resolution and help improve services.")
    ]

    for col, (ico, title, desc) in zip(cards, features):
        with col:
            st.markdown(
                f"""
                <div class='feature'>
                    <div class='feature-icon'>{ico}</div>
                    <h3>{title}</h3>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown(
        """
        <div class='steps'>
            <h3>Simple process. Visible progress.</h3>
            <div class='step-row'>
                <span>01 · Report</span>
                <b>→</b>
                <span>02 · Review</span>
                <b>→</b>
                <span>03 · Resolve</span>
                <b>→</b>
                <span>04 · Feedback</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='footer'>SMART CAMPUS · Making campus services more responsive.</div>",
        unsafe_allow_html=True
    )


def login():
    st.markdown("## Welcome to Smart Campus")

    left, right = st.columns(2, gap="large")

    with left:
        st.markdown("### Sign in")

        email = st.text_input(
            "Email address",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button(
            "Login",
            type="primary",
            use_container_width=True
        ):
            user = authenticate(email, password)

            if user:
                st.session_state.user = user
                go("Admin" if user["role"] == "admin" else "Student")
                st.rerun()
            else:
                st.error("Invalid email or password.")

        # Admin credentials are intentionally not displayed here.

    with right:
        st.markdown("### Create student account")

        name = st.text_input(
            "Full name",
            key="reg_name"
        )

        remail = st.text_input(
            "College email",
            key="reg_email"
        )

        rp = st.text_input(
            "Create password",
            type="password",
            key="reg_pass"
        )

        if st.button(
            "Create account",
            use_container_width=True
        ):
            if not name.strip() or not remail.strip() or len(rp) < 6:
                st.warning(
                    "Enter all details. Password must have at least 6 characters."
                )

            elif create_user(name, remail, rp):
                st.success("Account created. You can now sign in.")

            else:
                st.error("This email is already registered.")


def student():
    user = st.session_state.user

    st.markdown(f"## Hello, {user['name']} 👋")
    st.caption("Your campus concerns, all in one place.")

    t1, t2 = st.tabs([
        "＋ Raise a complaint",
        "My complaints"
    ])

    with t1:
        with st.form("complaint_form", clear_on_submit=True):

            title = st.text_input(
                "Short title",
                placeholder="e.g. Projector not working"
            )

            category = st.selectbox(
                "Category",
                [
                    "Electricity",
                    "Water Supply",
                    "Classroom Maintenance",
                    "Hostel Issues",
                    "Washroom Cleaning",
                    "Internet / Wi-Fi",
                    "Furniture Damage",
                    "Other"
                ]
            )

            building = st.text_input("Building / campus area")

            c1, c2 = st.columns(2)

            with c1:
                floor = st.text_input("Floor")

            with c2:
                room = st.text_input("Room number (if applicable)")

            desc = st.text_area(
                "Describe the problem",
                height=120
            )

            photo = st.file_uploader(
                "Upload an image (optional)",
                type=["png", "jpg", "jpeg"]
            )

            submit = st.form_submit_button(
                "Submit complaint",
                type="primary",
                use_container_width=True
            )

        if submit:
            if not title.strip() or not building.strip() or not desc.strip():
                st.error(
                    "Please fill in the title, location and description."
                )

            else:
                result = analyze_complaint(title, desc, category)

                path = ""

                if photo:
                    os.makedirs("uploads", exist_ok=True)

                    safe_name = (
                        f"{user['id']}_{photo.name.replace(' ', '_')}"
                    )

                    path = os.path.join("uploads", safe_name)

                    with open(path, "wb") as f:
                        f.write(photo.getbuffer())

                cid = add_complaint(
                    user["id"],
                    title,
                    category,
                    building,
                    floor,
                    room,
                    desc,
                    path,
                    result["priority"],
                    result["summary"]
                )

                st.success(
                    f"Complaint #{cid} submitted. "
                    f"Suggested priority: {result['priority']}."
                )

                st.rerun()

    with t2:
        rows = get_user_complaints(user["id"])

        if not rows:
            st.info("You have not submitted any complaints yet.")

        for r in rows:
            with st.container(border=True):

                st.markdown(
                    f"**#{r['id']} · {r['title']}**"
                )

                st.caption(
                    f"{r['category']} · {r['building']} · {r['created_at']}"
                )

                status = r["status"]

                st.markdown(
                    f"**Status:** `{status}` · "
                    f"**Priority:** `{r['priority']}`"
                )

                st.write(r["description"])

                if r["image_path"] and os.path.exists(r["image_path"]):
                    st.image(r["image_path"], width=220)

                if status == "Resolved" and not r["rating"]:

                    with st.form(f"feedback_{r['id']}"):

                        rating = st.slider(
                            "Rate the resolution",
                            1, 5, 5,
                            key=f"rate_{r['id']}"
                        )

                        feedback = st.text_input(
                            "Any feedback?",
                            key=f"fb_{r['id']}"
                        )

                        if st.form_submit_button("Send feedback"):
                            save_feedback(
                                r["id"],
                                rating,
                                feedback
                            )

                            st.success("Thank you for your feedback.")
                            st.rerun()

                elif r["rating"]:
                    st.caption(
                        f"Your rating: {'⭐' * r['rating']}"
                    )


def admin():
    st.markdown("## Admin overview")

    data = stats()

    cols = st.columns(4)

    metrics = [
        ("Total", data["total"]),
        ("Pending", data["pending"]),
        ("In progress", data["progress"]),
        ("Resolved", data["resolved"])
    ]

    for col, (label, val) in zip(cols, metrics):
        with col:
            st.metric(label, val)

    st.markdown("### Complaint management")

    rows = get_all_complaints()

    if not rows:
        st.info("No complaints have been submitted.")

    for r in rows:

        with st.container(border=True):

            c1, c2 = st.columns([3, 1])

            with c1:
                st.markdown(
                    f"**#{r['id']} · {r['title']}**"
                )

                st.caption(
                    f"{r['student_name']} ({r['email']}) · "
                    f"{r['category']} · {r['created_at']}"
                )

                st.write(
                    f"**Location:** {r['building']} / "
                    f"Floor {r['floor'] or '—'} / "
                    f"Room {r['room'] or '—'}"
                )

                st.write(r["description"])

                st.caption(
                    f"AI priority: {r['priority']} · {r['ai_summary']}"
                )

                if r["image_path"] and os.path.exists(r["image_path"]):
                    st.image(r["image_path"], width=180)

            with c2:

                new = st.selectbox(
                    "Update status",
                    ["Pending", "In Progress", "Resolved"],
                    index=[
                        "Pending",
                        "In Progress",
                        "Resolved"
                    ].index(r["status"]),
                    key=f"status_{r['id']}"
                )

                if st.button(
                    "Save",
                    key=f"save_{r['id']}",
                    use_container_width=True
                ):
                    update_status(r["id"], new)
                    st.success("Updated")
                    st.rerun()

                if r["rating"]:
                    st.caption(
                        f"Feedback: {'⭐' * r['rating']} "
                        f"{r['feedback'] or ''}"
                    )


header()

if st.session_state.user:

    c1, c2 = st.columns([5, 1])

    with c1:
        st.caption(
            f"Signed in as {st.session_state.user['name']} · "
            f"{st.session_state.user['role'].title()}"
        )

    with c2:
        if st.button("Logout", use_container_width=True):
            logout()

    if st.session_state.user["role"] == "admin":
        admin()
    else:
        student()

else:

    if st.session_state.page == "Login":
        login()

    elif st.session_state.page == "Features":

        st.markdown("## Features built around campus needs")

        st.write(
            "Students can report issues, upload evidence, "
            "track progress and rate completed work. "
            "Administrators can review reports, prioritize work "
            "and update resolution status."
        )

        st.write(
            "AI-assisted categorization and priority suggestions "
            "are provided with a transparent fallback when an "
            "AI provider is not configured."
        )

        if st.button("Get started", type="primary"):
            go("Login")
            st.rerun()

    else:
        home()
