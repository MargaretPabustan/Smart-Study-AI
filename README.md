# SmartStudy AI

SmartStudy AI is a Streamlit study-planning dashboard that helps students organise their schedule and decide on what to work on next. Tasks are grouped by subject, tracked as pending or completed, and assigned a High, Low or Medium priority by a scikit-learn Decision Tree. 

[SmartStudy AI · Streamlit](https://smart-study-ai-by-margaret.streamlit.app/)
[SmartStudy AI - Youtube Link](https://youtu.be/JedPoCVsfeI)

## Features

- **Study dashboard:** Shows all, pending, and completed task counts.
- **Task management:** Add, edit, complete, and delete tasks. Edit a task’s title, description, subject, deadline, difficulty, and estimated study hours.
- **Deadline validation:** New and edited tasks must have a deadline of today or later.
- **Machine-learning priority suggestions:** Predicts High, Medium, or Low priority from the task deadline, difficulty, subject priority, and estimated hours. Pending tasks display colored priority badges and are ordered High → Medium → Low.
- **Completed task list:** Completed tasks remain visible in their own section; their priority badges are hidden.
- **Model insights:** When there is at least one task, the dashboard displays the model’s test accuracy, confusion matrix, classification report, and feature importance.
- **OOP planner components:** `planner.py` defines Student, Subject, Task, StudySession, Reminder, and Planner classes for organising related planner data and providing schedule utilities.

## How the priority model works

The model reads its example data from `data/study_data.csv`. The four input features are:

| Feature | Meaning |
| --- | --- |
| `days_until_deadline` | Days from today until the task deadline |
| `difficulty` | Difficulty level from 1 (Easy) to 3 (Hard) |
| `subject_priority` | Priority assigned to the task’s subject |
| `estimated_hours` | Expected study time for the task |

The Decision Tree primarily uses the number of days until a task's deadline to determine its priority.

`ai_recommender.py` makes a stratified 80/20 train/test split, trains a Decision Tree classifier with a maximum depth of 4, and reports evaluation metrics. The Streamlit app uses the trained model to predict priorities for newly added and edited tasks.

The CSV contains 30 illustrative examples. Model metrics are educational demonstrations based on a small holdout set; they should not be interpreted as evidence of real-world accuracy.

## Project structure

```text
SmartStudyAI/
├── app.py                  # Streamlit dashboard and task workflow
├── ai_recommender.py       # Decision Tree training, prediction, and feature importance
├── planner.py              # OOP classes for tasks, subjects, students, sessions, and reminders
├── requirements.txt        # Python dependencies
├── data/
│   └── study_data.csv      # Illustrative labeled examples for model training
└── .streamlit/
    └── config.toml         # Light theme and dashboard colors
```

## Setup and run

Use Python 3 and run these commands from the project directory.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit prints a local URL in the terminal when the app starts. Open that URL in a browser. If PowerShell blocks virtual-environment activation, either adjust the local execution policy or run the commands using the virtual environment’s Python executable directly.

## Data and current scope

- Task objects and their saved model inputs are stored in Streamlit session state. They are available during the active app session but are **not persisted to a database or file**, so they may be lost when the session or server restarts.
- `study_data.csv` is the model’s training dataset; it is not a task database.
- The OOP `StudySession`, `Reminder`, and `Planner` utilities are defined in `planner.py`; the current Streamlit interface does not expose a workflow for scheduling sessions or sending reminders.
- Reminders are not connected to an external notification service.

## Main modules

### `app.py`

Builds the styled Streamlit dashboard, initializes a sample student and Mathematics, Science, and Programming subjects, and handles task creation, editing, completion, deletion, priority display, and model-insight rendering.

### `ai_recommender.py`

Loads the CSV training data, fits and evaluates the Decision Tree, predicts task priority, and returns feature-importance values.

### `planner.py`

Contains the object-oriented planner model:

- **Student:** Holds subjects and retrieves tasks across them.
- **Subject:** Stores a subject name, priority, and its tasks.
- **Task:** Stores task details and status; includes update, completion, and overdue-check methods.
- **StudySession:** Represents a study session associated with a task.
- **Reminder:** Represents a reminder associated with a task; it does not send real notifications.
- **Planner:** Provides schedule generation, rule-based task ordering, and suggested study sessions.
