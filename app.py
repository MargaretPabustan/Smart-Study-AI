
# ==========================================
# 1. IMPORT REQUIRED LIBRARIES AND CLASSES
# ==========================================

# Import Streamlit to build the web application interface
import streamlit as st

# Import pandas to organise and display tabular data
import pandas as pd
from html import escape

# Import datetime and timedelta to work with dates and calculate date differences
from datetime import datetime

# Import OOP classes from planner.py
from planner import Student, Subject, Task

# Import machine learning functions from ai_recommender.py
from ai_recommender import (
    train_model,
    predict_priority,
    get_feature_importance
)


# ==========================================
# 2. CONFIGURE THE STREAMLIT PAGE
# ==========================================

# Configure the application page
st.set_page_config(
    page_title="SmartStudy AI",
    page_icon="📚",
    layout="wide"
)


# ==========================================
# 3. CUSTOMISE THE APPLICATION DESIGN
# ==========================================

# Apply custom CSS styling to match the dashboard preview
st.markdown("""
<style>
    :root, html, body {
        color-scheme: light !important;
    }
    .stApp, [data-testid="stAppViewContainer"] {
        background: #f5f3ff;
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    [data-testid="stSidebar"] {
        display: none;
    }
    .block-container {
        width: 100%;
        max-width: none;
        min-height: 100vh;
        box-sizing: border-box;
        padding: 1.5rem 2rem 0.65rem;
        margin: 0;
        background: #f5f3ff;
        border: 0;
        border-radius: 0;
        box-shadow: none;
    }
    p, label, [data-testid="stMarkdownContainer"] {
        color: #64748b;
    }
    .brand-row {
        display: flex;
        align-items: center;
        gap: 10px;
        margin: 0 0 18px;
        color: #3730a3;
        font-size: 16px;
        font-weight: 700;
    }
    .brand-icon {
        display: inline-flex;
        width: 42px;
        height: 42px;
        align-items: center;
        justify-content: center;
        border-radius: 13px;
        background: #625cf5;
        color: white;
        font-size: 22px;
    }
    .ai-tag {
        margin-left: auto;
        padding: 5px 11px;
        border-radius: 999px;
        background: #e9ddff;
        color: #6d3cc8;
        font-size: 12px;
        font-weight: 600;
    }
    .hero-title {
        margin: 0;
        color: #3730a3;
        font-size: 27px;
        font-weight: 750;
        letter-spacing: -0.5px;
    }
    .hero-subtitle {
        margin: 8px 0 12px;
        color: #625cf5;
        font-size: 21px;
        font-weight: 650;
    }
    .hero-description {
        margin: 0 0 14px;
        color: #64748b;
        font-size: 14px;
    }
    .stats-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 10px;
        margin-bottom: 14px;
    }
    .stat-card {
        min-height: 92px;
        padding: 12px 14px;
        border-radius: 15px;
        background: #fff;
    }
    .stat-icon {
        display: block;
        margin-bottom: 5px;
        font-size: 17px;
    }
    .stat-value {
        color: #3730a3;
        font-size: 22px;
        font-weight: 700;
        line-height: 1.1;
    }
    .stat-label {
        margin-top: 5px;
        color: #64748b;
        font-size: 13px;
    }
    .assistant-card {
        padding: 15px 16px;
        border-radius: 15px;
        background: white;
    }
    .task-added-notice {
        margin: 0 0 14px;
        padding: 11px 14px;
        border: 1px solid #bbf7d0;
        border-radius: 12px;
        background: #ecfdf3;
        color: #166534;
        font-weight: 600;
    }
    .task-card {
        margin: 8px 0;
        padding: 12px 14px;
        border: 1px solid #bbf7d0;
        border-radius: 13px;
        background: #f0fdf4;
    }
    .task-card-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
    }
    .task-card.completed {
        border-color: #e2e8f0;
        background: #f8fafc;
    }
    .task-card-title {
        color: #166534;
        font-weight: 700;
    }
    .task-card.completed .task-card-title {
        color: #475569;
    }
    .priority-badge {
        flex: 0 0 auto;
        padding: 4px 9px;
        border-radius: 999px;
        font-size: 11px;
        font-weight: 700;
    }
    .priority-badge.high {
        background: #fee2e2;
        color: #b91c1c;
    }
    .priority-badge.medium {
        background: #fef3c7;
        color: #b45309;
    }
    .priority-badge.low {
        background: #dcfce7;
        color: #15803d;
    }
    .task-card-details {
        margin-top: 4px;
        color: #64748b;
        font-size: 13px;
    }
    .empty-task-card {
        margin: 8px 0 14px;
        padding: 14px 16px;
        border: 1px dashed #c7d2fe;
        border-radius: 13px;
        background: #fafaff;
        color: #64748b;
    }
    .matrix-card {
        margin: 8px 0 18px;
        padding: 18px;
        overflow-x: auto;
        border: 1px solid #e8e4ff;
        border-radius: 15px;
        background: #fff;
        box-shadow: 0 3px 12px rgba(79, 70, 229, 0.06);
    }
    .matrix-note {
        margin-bottom: 12px;
        color: #64748b;
        font-size: 13px;
    }
    .confusion-matrix {
        width: 100%;
        border-collapse: separate;
        border-spacing: 6px;
        text-align: center;
    }
    .confusion-matrix th {
        padding: 10px 12px;
        border-radius: 9px;
        background: #f5f3ff;
        color: #3730a3;
        font-size: 13px;
        font-weight: 650;
        white-space: nowrap;
    }
    .confusion-matrix td {
        padding: 12px;
        border: 1px solid #e8e4ff;
        border-radius: 9px;
        background: #fafaff;
        color: #334155;
        font-size: 16px;
        font-weight: 700;
    }
    .confusion-matrix td.correct-count {
        border-color: #bbf7d0;
        background: #ecfdf3;
        color: #166534;
    }
    .classification-card {
        margin: 8px 0 18px;
        padding: 14px 18px;
        overflow-x: auto;
        border: 1px solid #e8e4ff;
        border-radius: 15px;
        background: #fff;
        box-shadow: 0 3px 12px rgba(79, 70, 229, 0.06);
    }
    .classification-table {
        width: 100%;
        table-layout: fixed;
        border-collapse: separate;
        border-spacing: 6px;
        color: #475569;
        font-size: 13px;
        text-align: center;
    }
    .classification-table thead th {
        padding: 11px 12px;
        border-radius: 9px;
        background: #f5f3ff;
        color: #3730a3;
        font-weight: 700;
        white-space: nowrap;
    }
    .classification-table tbody th,
    .classification-table tbody td {
        padding: 10px 12px;
        border: 1px solid #e8e4ff;
        border-radius: 9px;
        background: #fafaff;
    }
    .classification-table tbody th {
        color: #3730a3;
        font-weight: 650;
        text-align: left;
        white-space: nowrap;
    }
    .classification-table tbody tr.summary-row th,
    .classification-table tbody tr.summary-row td {
        background: #f5f3ff;
        font-weight: 650;
    }
    .importance-card {
        margin: 8px 0 18px;
        padding: 18px;
        border: 1px solid #e8e4ff;
        border-radius: 15px;
        background: #fff;
        box-shadow: 0 3px 12px rgba(79, 70, 229, 0.06);
    }
    .importance-row {
        display: grid;
        grid-template-columns: minmax(150px, 1fr) minmax(100px, 3fr) 64px;
        align-items: center;
        gap: 14px;
        padding: 10px 4px;
    }
    .importance-row + .importance-row {
        border-top: 1px solid #f1f0fa;
    }
    .importance-label {
        color: #3730a3;
        font-size: 13px;
        font-weight: 650;
    }
    .importance-track {
        height: 10px;
        overflow: hidden;
        border-radius: 999px;
        background: #f1f0fa;
    }
    .importance-fill {
        height: 100%;
        border-radius: inherit;
        background: linear-gradient(90deg, #818cf8, #8b5cf6);
    }
    .importance-value {
        color: #64748b;
        font-size: 12px;
        font-weight: 650;
        text-align: right;
    }
    @media (max-width: 640px) {
        .importance-row {
            grid-template-columns: minmax(90px, 1fr) minmax(60px, 2fr) 52px;
            gap: 8px;
        }
        .classification-table {
            font-size: 11px;
        }
        .classification-table thead th,
        .classification-table tbody th,
        .classification-table tbody td {
            padding: 8px 5px;
        }
    }
    [data-testid="stExpander"] {
        margin-top: 14px;
        padding: 2px 14px 10px;
        border: 1px solid #e8e4ff;
        border-radius: 15px;
        background: #fff;
        box-shadow: 0 3px 12px rgba(79, 70, 229, 0.06);
        color-scheme: light;
    }
    [data-testid="stExpander"] details,
    [data-testid="stExpander"] details > summary {
        border: 0 !important;
        background: #fff !important;
    }
    [data-testid="stExpander"] details > summary,
    [data-testid="stExpander"] details > summary * {
        color: #3730a3 !important;
        font-weight: 700;
    }
    [data-testid="stExpander"] details > summary:hover,
    [data-testid="stExpander"] details > summary:hover * {
        color: #625cf5 !important;
    }
    [data-testid="stExpander"] [data-testid="stExpanderDetails"] {
        border: 0 !important;
        background: #fff !important;
    }
    [data-testid="stForm"] {
        padding-top: 6px;
        border: 0 !important;
        background: #fff !important;
        color-scheme: light;
    }
    [data-testid="stForm"] input,
    [data-testid="stForm"] textarea,
    [data-testid="stForm"] [data-baseweb="select"] > div {
        border: 1px solid #c7d2fe !important;
        background: #fafaff !important;
        color: #334155 !important;
        color-scheme: light;
    }
    [data-testid="stForm"] input::placeholder,
    [data-testid="stForm"] textarea::placeholder {
        color: #94a3b8 !important;
        opacity: 1;
    }
    [data-testid="stForm"] label {
        color: #475569 !important;
        font-weight: 600;
    }
    [data-testid="stForm"] [data-baseweb="select"] *,
    [data-testid="stForm"] [data-testid="stDateInput"] *,
    [data-testid="stForm"] [data-testid="stNumberInput"] * {
        color: #334155 !important;
    }
    [data-testid="stForm"] [data-baseweb="select"],
    [data-testid="stForm"] [data-baseweb="select"] > div,
    [data-testid="stForm"] [data-baseweb="select"] > div > div,
    [data-testid="stForm"] [data-baseweb="select"] > div > div > div {
        border-color: #c7d2fe !important;
        background-color: #fafaff !important;
        color-scheme: light !important;
    }
    [data-testid="stForm"] [data-baseweb="select"] div {
        background-color: #fafaff !important;
    }
    [data-testid="stForm"] [data-baseweb="select"] svg {
        fill: #64748b !important;
        color: #64748b !important;
    }
    [data-baseweb="popover"],
    [data-baseweb="popover"] > div,
    [data-baseweb="menu"],
    [role="listbox"] {
        border-color: #e8e4ff !important;
        background-color: #fff !important;
        color: #334155 !important;
        color-scheme: light !important;
    }
    [data-baseweb="popover"] div,
    [data-baseweb="menu"] div,
    [role="listbox"] div {
        background-color: #fff !important;
        color: #334155 !important;
    }
    [role="option"] {
        background: #fff !important;
        color: #334155 !important;
    }
    [role="option"]:hover,
    [role="option"][aria-selected="true"] {
        background: #f5f3ff !important;
        color: #3730a3 !important;
    }
    [data-testid="stForm"] [data-testid="stDateInput"] div,
    [data-testid="stForm"] [data-testid="stDateInput"] input,
    [data-testid="stForm"] [data-testid="stDateInput"] button {
        border-color: #c7d2fe !important;
        background-color: #fafaff !important;
        color: #334155 !important;
        color-scheme: light !important;
    }
    [data-testid="stForm"] [data-testid="stDateInput"] svg {
        fill: #64748b !important;
        color: #64748b !important;
    }
    [data-testid="stForm"] [data-testid="stNumberInput"] button {
        border-color: #c7d2fe !important;
        background: #f1f5f9 !important;
    }
    [data-testid="stFormSubmitButton"] button {
        min-height: 44px;
        margin-top: 6px;
        color: #fff !important;
    }
    [data-testid="stFormSubmitButton"] button * {
        color: #fff !important;
    }
    .assistant-heading {
        margin-bottom: 7px;
        color: #171717;
        font-size: 16px;
        font-weight: 700;
    }
    .assistant-copy {
        color: #64748b;
        font-size: 14px;
    }
    .assistant-meta {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        margin-top: 10px;
        color: #64748b;
        font-size: 12px;
    }
    .priority-pill {
        padding: 4px 9px;
        border-radius: 999px;
        background: #fee2e2;
        color: #dc2626;
        font-weight: 650;
    }
    .priority-pill.medium {
        background: #fef3c7;
        color: #b45309;
    }
    .priority-pill.low, .priority-pill.ready {
        background: #dcfce7;
        color: #15803d;
    }
    .dashboard-footer {
        margin: 14px -2rem 0;
        padding: 10px 16px;
        border-radius: 0;
        background: #eef2ff;
        color: #64748b;
        text-align: center;
        font-size: 12px;
    }
    .stButton > button, [data-testid="stFormSubmitButton"] button {
        border: 0;
        border-radius: 11px;
        background: linear-gradient(90deg, #6366f1, #8b5cf6);
        color: #fff !important;
        font-weight: 650;
    }
    .stButton > button *,
    [data-testid="stFormSubmitButton"] button * {
        color: #fff !important;
    }
    .stButton > button:hover, [data-testid="stFormSubmitButton"] button:hover {
        border: 0;
        background: linear-gradient(90deg, #4f46e5, #7c3aed);
        color: #fff !important;
    }
    .stTextInput input, .stTextArea textarea, .stNumberInput input,
    .stDateInput input, [data-baseweb="select"] > div {
        border-radius: 10px;
        border-color: #c7d2fe;
    }
    @media (max-width: 640px) {
        .block-container {
            padding: 1rem 0.8rem 0.5rem;
        }
        .stats-grid {
            gap: 7px;
        }
        .stat-card {
            padding: 10px 9px;
        }
        .dashboard-footer {
            margin-right: -0.8rem;
            margin-left: -0.8rem;
        }
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_model():
    model, accuracy, cm, report = train_model()
    return model, accuracy, cm, report


def build_task_features(deadline, difficulty, subject_priority, estimated_hours):
    """Build and return the input values expected by the priority model."""
    return {
        "days_until_deadline": max((deadline - datetime.today().date()).days, 0),
        "difficulty": difficulty,
        "subject_priority": subject_priority,
        "estimated_hours": estimated_hours
    }


def render_task(task, show_complete_button):
    """Render a task card and its supported actions."""
    task_col, complete_col, edit_col, delete_col = st.columns([5, 1, 1, 1])
    subject = task.getSubject()
    features = st.session_state.task_features[task.getTaskId()]
    priority = features["priority"]
    priority_class = priority.lower()
    priority_badge = (
        f'<span class="priority-badge {priority_class}">{priority} priority</span>'
        if task.getStatus() == "Incomplete"
        else ""
    )

    with task_col:
        status_label = "Completed" if task.getStatus() == "Complete" else "Pending"
        difficulty_label = {1: "Easy", 2: "Moderate", 3: "Hard"}[features["difficulty"]]
        task_details = (
            f"{subject.getName()} · Due {task.getDeadline()} · {status_label} · "
            f"{features['estimated_hours']} study hours · {difficulty_label}"
        )
        card_class = "completed" if task.getStatus() == "Complete" else ""
        st.markdown(
            f'<div class="task-card {card_class}">'
            '<div class="task-card-header">'
            f'<div class="task-card-title">{escape(task.getTitle())}</div>'
            f'{priority_badge}'
            '</div>'
            f'<div class="task-card-details">{escape(task_details)}</div>'
            f'<div class="task-card-details">{escape(task.getDescription())}</div>'
            '</div>',
            unsafe_allow_html=True
        )

    with complete_col:
        if show_complete_button and task.getStatus() == "Incomplete" and st.button(
            "Complete", key=f"complete_{task.getTaskId()}", use_container_width=True
        ):
            task.markComplete()
            st.session_state.notice = f"Completed: {task.getTitle()}"
            st.rerun()

    with edit_col:
        if st.button("Edit", key=f"edit_{task.getTaskId()}", use_container_width=True):
            st.session_state.editing_task_id = task.getTaskId()
            st.rerun()

    with delete_col:
        if st.button("Delete", key=f"delete_{task.getTaskId()}", use_container_width=True):
            subject.getTasks().remove(task)
            st.session_state.task_features.pop(task.getTaskId(), None)
            if st.session_state.editing_task_id == task.getTaskId():
                st.session_state.editing_task_id = None
            st.session_state.notice = f"Deleted: {task.getTitle()}"
            st.rerun()

# ==========================================
# 4. APPLICATION HEADER
# ==========================================

st.markdown("""
<div class="brand-row">
    <span class="brand-icon">📖</span>
    <span>SmartStudy AI</span>
    <span class="ai-tag">AI Powered</span>
</div>
<div class="hero-title">Study smarter. ✨</div>
<div class="hero-subtitle">Stay organised. Achieve more.</div>
<div class="hero-description">Your personal study planner powered by machine learning.</div>
""", unsafe_allow_html=True)

if "notice" in st.session_state:
    notice = escape(st.session_state.pop("notice"))
    st.markdown(
        f'<div class="task-added-notice">✓ {notice}</div>',
        unsafe_allow_html=True
    )


# ==========================================
# 5. INITIALISE STUDENT AND SUBJECTS
# ==========================================

# Check whether a student object has already been created
if "student" not in st.session_state:

    # Create a Student object
    student = Student(
        studentId="S001",
        name="Student",
        email="student@example.com"
    )

    # Create Subject objects
    math = Subject("SUB001", "Mathematics", priority=1)
    science = Subject("SUB002", "Science", priority=2)
    programming = Subject("SUB003", "Programming", priority=3)

    # Add subjects to the student's planner
    student.addSubject(math)
    student.addSubject(science)
    student.addSubject(programming)

    # Store the student object in Streamlit's session state
    st.session_state.student = student

    # Store the subject objects in a dictionary
    st.session_state.subjects = {
        "Mathematics": math,
        "Science": science,
        "Programming": programming
    }

    # Initialise a dictionary to store additional ML features for each task
    st.session_state.task_features = {}

st.session_state.setdefault("task_features", {})
st.session_state.setdefault("editing_task_id", None)


# ==========================================
# 6. STUDY DASHBOARD METRICS
# ==========================================

# Retrieve all tasks belonging to the student
tasks = st.session_state.student.getTasks()
model = accuracy = cm = report = None

# Fill in model inputs for tasks created before feature tracking was added.
if tasks:
    model, accuracy, cm, report = load_model()
    for task in tasks:
        features = st.session_state.task_features.setdefault(task.getTaskId(), {})
        deadline = datetime.strptime(task.getDeadline(), "%Y-%m-%d").date()
        features.setdefault(
            "days_until_deadline",
            max((deadline - datetime.today().date()).days, 0)
        )
        features.setdefault("difficulty", 2)
        features.setdefault("subject_priority", task.getSubject().getPriority())
        features.setdefault("estimated_hours", 2)
        if features.get("priority") not in {"High", "Medium", "Low"}:
            features["priority"] = predict_priority(
                model,
                features["days_until_deadline"],
                features["difficulty"],
                features["subject_priority"],
                features["estimated_hours"]
            )

# Count all tasks, including pending and completed tasks
total_tasks = len(tasks)

# Count tasks that are still incomplete
pending_tasks = sum(
    1 for task in tasks
    if task.getStatus() == "Incomplete"
)

# Count tasks that have been completed
completed_tasks = sum(
    1 for task in tasks
    if task.getStatus() == "Complete"
)

# Render three compact metric cards to match the reference dashboard
st.markdown(f"""
<div class="stats-grid">
    <div class="stat-card">
        <span class="stat-icon" style="color:#625cf5">▣</span>
        <div class="stat-value">{total_tasks:02d}</div>
        <div class="stat-label">All tasks</div>
    </div>
    <div class="stat-card">
        <span class="stat-icon" style="color:#f97316">◷</span>
        <div class="stat-value">{pending_tasks:02d}</div>
        <div class="stat-label">Pending</div>
    </div>
    <div class="stat-card">
        <span class="stat-icon" style="color:#10b981">✓</span>
        <div class="stat-value">{completed_tasks:02d}</div>
        <div class="stat-label">Completed</div>
    </div>
</div>
""", unsafe_allow_html=True)


# Show the current highest-priority task, or a helpful empty state
pending = [task for task in tasks if task.getStatus() == "Incomplete"]
priority_order = {"High": 0, "Medium": 1, "Low": 2}
pending.sort(key=lambda task: priority_order.get(
    st.session_state.task_features.get(task.getTaskId(), {}).get("priority", "Low"), 3
))

if pending:
    featured_task = pending[0]
    featured_priority = st.session_state.task_features.get(
        featured_task.getTaskId(), {}
    ).get("priority", "Not predicted")
    pill_class = featured_priority.lower() if featured_priority in priority_order else "ready"
    assistant_copy = f"Your next focus: {escape(featured_task.getTitle())}"
    assistant_label = f"{featured_priority} priority"
else:
    pill_class = "ready"
    assistant_copy = "Add a task and let machine learning estimate its priority."
    assistant_label = "Ready for a task"

st.markdown(f"""
<div class="assistant-card">
    <div class="assistant-heading">Your AI study assistant</div>
    <div class="assistant-copy">{assistant_copy}</div>
    <div class="assistant-meta">
        <span class="priority-pill {pill_class}">{assistant_label}</span>
        <span>{'Recommended next' if pending else 'Personalised prediction'}</span>
    </div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 7. ADD AND MANAGE STUDY TASKS
# ==========================================

today = datetime.today().date()

with st.expander("＋  Add a study task", expanded=True):
    st.caption("Add a few details and the AI will estimate the task’s priority for you.")
    with st.form("add_task_form", clear_on_submit=True):
        task_title = st.text_input("Task title", placeholder="e.g. Revise calculus")
        task_description = st.text_area("Description", placeholder="What do you need to work on?")
        subject_name = st.selectbox("Subject", list(st.session_state.subjects))
        form_col1, form_col2 = st.columns(2)
        with form_col1:
            deadline = st.date_input("Deadline", value=today, min_value=today)
            difficulty = st.selectbox(
                "Difficulty",
                options=[1, 2, 3],
                index=1,
                format_func=lambda level: {1: "Easy", 2: "Moderate", 3: "Hard"}[level]
            )
        with form_col2:
            estimated_hours = st.number_input(
                "Estimated study hours", min_value=1, max_value=40, value=2, step=1
            )
        submitted = st.form_submit_button("Add task and predict priority", use_container_width=True)

    if submitted:
        if not task_title.strip():
            st.error("Please enter a task title.")
        elif deadline < today:
            st.error("The deadline cannot be in the past.")
        else:
            subject = st.session_state.subjects[subject_name]
            existing_ids = {task.getTaskId() for task in tasks}
            task_number = 1
            while f"TASK{task_number:03d}" in existing_ids:
                task_number += 1
            task_id = f"TASK{task_number:03d}"
            features = build_task_features(
                deadline, difficulty, subject.getPriority(), estimated_hours
            )
            prediction_model = model if model is not None else load_model()[0]
            priority = predict_priority(prediction_model, **features)
            task = Task(
                task_id,
                task_title.strip(),
                task_description.strip(),
                deadline.strftime("%Y-%m-%d")
            )
            subject.addTask(task)
            features["priority"] = priority
            st.session_state.task_features[task_id] = features
            st.session_state.notice = f"Task added — the AI predicts {priority.lower()} priority."
            st.rerun()


current_tasks = [task for task in tasks if task.getStatus() == "Incomplete"]
completed_task_list = [task for task in tasks if task.getStatus() == "Complete"]

def priority_rank(task):
    priority = st.session_state.task_features[task.getTaskId()]["priority"]
    return priority_order.get(priority, len(priority_order))


current_tasks.sort(key=priority_rank)
completed_task_list.sort(key=priority_rank)

st.markdown(f"### Current tasks · {len(current_tasks)}")
if current_tasks:
    for task in current_tasks:
        render_task(task, show_complete_button=True)
else:
    st.markdown(
        '<div class="empty-task-card">You are all caught up — no current tasks.</div>',
        unsafe_allow_html=True
    )

st.markdown(f"### Completed tasks · {len(completed_task_list)}")
if completed_task_list:
    for task in completed_task_list:
        render_task(task, show_complete_button=False)
else:
    st.markdown(
        '<div class="empty-task-card">Completed tasks will appear here.</div>',
        unsafe_allow_html=True
    )

editing_task_id = st.session_state.get("editing_task_id")
if editing_task_id:
    editing_task = next(
        (task for task in tasks if task.getTaskId() == editing_task_id),
        None
    )
    if editing_task is None:
        st.session_state.editing_task_id = None
    else:
        current_features = st.session_state.task_features[editing_task_id]
        current_subject_name = editing_task.getSubject().getName()
        current_deadline = datetime.strptime(
            editing_task.getDeadline(), "%Y-%m-%d"
        ).date()
        edit_deadline_value = max(current_deadline, today)

        with st.expander(f"✎ Edit task: {editing_task.getTitle()}", expanded=True):
            if current_deadline < today:
                st.info("This task has a past deadline. Choose today or a future date to update it.")
            with st.form(f"edit_task_form_{editing_task_id}"):
                edited_title = st.text_input(
                    "Task title", value=editing_task.getTitle()
                )
                edited_description = st.text_area(
                    "Description", value=editing_task.getDescription()
                )
                edited_subject_name = st.selectbox(
                    "Subject",
                    options=list(st.session_state.subjects),
                    index=list(st.session_state.subjects).index(current_subject_name)
                )
                edit_col1, edit_col2 = st.columns(2)
                with edit_col1:
                    edited_deadline = st.date_input(
                        "Deadline", value=edit_deadline_value, min_value=today,
                        key=f"deadline_{editing_task_id}"
                    )
                    edited_difficulty = st.selectbox(
                        "Difficulty",
                        options=[1, 2, 3],
                        index=max(0, min(int(current_features["difficulty"]) - 1, 2)),
                        format_func=lambda level: {
                            1: "Easy", 2: "Moderate", 3: "Hard"
                        }[level]
                    )
                with edit_col2:
                    edited_hours = st.number_input(
                        "Estimated study hours",
                        min_value=1,
                        max_value=40,
                        value=int(current_features["estimated_hours"]),
                        step=1
                    )
                save_edit = st.form_submit_button(
                    "Save changes and update priority", use_container_width=True
                )

            if save_edit:
                if not edited_title.strip():
                    st.error("Please enter a task title.")
                elif edited_deadline < today:
                    st.error("The deadline cannot be in the past.")
                else:
                    new_subject = st.session_state.subjects[edited_subject_name]
                    old_subject = editing_task.getSubject()
                    if new_subject is not old_subject:
                        old_subject.getTasks().remove(editing_task)
                        new_subject.addTask(editing_task)
                    editing_task.setTitle(edited_title.strip())
                    editing_task.setDescription(edited_description.strip())
                    editing_task.setDeadline(edited_deadline.strftime("%Y-%m-%d"))
                    updated_features = build_task_features(
                        edited_deadline,
                        edited_difficulty,
                        new_subject.getPriority(),
                        edited_hours
                    )
                    updated_features["priority"] = predict_priority(
                        model, **updated_features
                    )
                    st.session_state.task_features[editing_task_id] = updated_features
                    st.session_state.editing_task_id = None
                    st.session_state.notice = (
                        f"Updated: {editing_task.getTitle()} — "
                        f"{updated_features['priority'].lower()} priority."
                    )
                    st.rerun()

            if st.button("Cancel editing", key=f"cancel_edit_{editing_task_id}"):
                st.session_state.editing_task_id = None
                st.rerun()

def render_ai_model_insights(model, accuracy, cm, report):
    """Display model evaluation details after study tasks are available."""
    st.markdown("## 🧠 AI Model Insights")
    st.markdown(
        "Explore how the Decision Tree model learns and predicts study task priorities."
    )

    st.markdown("### Model Accuracy")
    accuracy_col1, accuracy_col2 = st.columns([1, 3])
    with accuracy_col1:
        st.metric("Test Accuracy", f"{accuracy * 100:.1f}%")
    with accuracy_col2:
        st.caption(
            "Accuracy measures the percentage of test predictions "
            "that matched the actual labels."
        )

    st.markdown("### Confusion Matrix")
    confusion_df = pd.DataFrame(
        cm,
        index=[f"Actual {label}" for label in ["High", "Medium", "Low"]],
        columns=[f"Predicted {label}" for label in ["High", "Medium", "Low"]]
    )
    matrix_labels = ["High", "Medium", "Low"]
    matrix_header = "".join(
        f"<th scope=\"col\">Predicted {label}</th>" for label in matrix_labels
    )
    matrix_body = "".join(
        "<tr>"
        f"<th scope=\"row\">Actual {matrix_labels[row_index]}</th>"
        + "".join(
            f"<td class=\"{'correct-count' if row_index == column_index else ''}\">"
            f"{int(confusion_df.iat[row_index, column_index])}</td>"
            for column_index in range(len(matrix_labels))
        )
        + "</tr>"
        for row_index in range(len(matrix_labels))
    )
    st.markdown(
        '<div class="matrix-card">'
        '<div class="matrix-note">Rows show the actual priority; columns show the model prediction. '
        'Green cells are correct predictions.</div>'
        '<table class="confusion-matrix" aria-label="Confusion matrix">'
        f'<thead><tr><th></th>{matrix_header}</tr></thead>'
        f'<tbody>{matrix_body}</tbody>'
        '</table></div>',
        unsafe_allow_html=True
    )

    st.markdown("### Classification Report")
    report_labels = ["High", "Medium", "Low"]
    report_rows = []
    for label in report_labels:
        metrics = report[label]
        report_rows.append(
            f'<tr><th scope="row">{escape(label)}</th>'
            f'<td>{float(metrics["precision"]):.2f}</td>'
            f'<td>{float(metrics["recall"]):.2f}</td>'
            f'<td>{float(metrics["f1-score"]):.2f}</td>'
            f'<td>{int(metrics["support"])}</td></tr>'
        )
    total_support = sum(int(report[label]["support"]) for label in report_labels)
    report_rows.append(
        '<tr><th scope="row">Accuracy</th><td>—</td><td>—</td>'
        f'<td>{float(report["accuracy"]):.2f}</td><td>{total_support}</td></tr>'
    )
    for label in ("macro avg", "weighted avg"):
        metrics = report[label]
        report_rows.append(
            f'<tr class="summary-row"><th scope="row">{escape(label.title())}</th>'
            f'<td>{float(metrics["precision"]):.2f}</td>'
            f'<td>{float(metrics["recall"]):.2f}</td>'
            f'<td>{float(metrics["f1-score"]):.2f}</td>'
            f'<td>{int(metrics["support"])}</td></tr>'
        )
    report_html = (
        '<table class="classification-table" aria-label="Classification report">'
        '<colgroup><col style="width:28%"><col style="width:18%">'
        '<col style="width:18%"><col style="width:18%"><col style="width:18%"></colgroup>'
        '<thead><tr><th scope="col">Priority</th><th scope="col">Precision</th>'
        '<th scope="col">Recall</th><th scope="col">F1 score</th>'
        '<th scope="col">Support</th></tr></thead>'
        f'<tbody>{"".join(report_rows)}</tbody></table>'
    )
    st.markdown(
        f'<div class="classification-card">{report_html}</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Feature Importance")
    importance_df = get_feature_importance(model)
    maximum_importance = max(importance_df["Importance"].tolist(), default=0)
    importance_rows = []
    for _, feature in importance_df.iterrows():
        importance = float(feature["Importance"])
        bar_width = (importance / maximum_importance * 100) if maximum_importance else 0
        importance_rows.append(
            '<div class="importance-row">'
            f'<div class="importance-label">{escape(str(feature["Feature"]).replace("_", " ").title())}</div>'
            f'<div class="importance-track"><div class="importance-fill" style="width:{bar_width:.2f}%"></div></div>'
            f'<div class="importance-value">{importance * 100:.1f}%</div>'
            '</div>'
        )
    st.markdown(
        f'<div class="importance-card">{"".join(importance_rows)}</div>',
        unsafe_allow_html=True
    )
    st.caption(
        "Note: This model was trained using 30 illustrative dataset examples. "
        "Its evaluation results are for demonstration and do not establish "
        "real-world prediction accuracy."
    )


if tasks:
    render_ai_model_insights(model, accuracy, cm, report)
