# Smart Study Planner – Python OOP Console Application

An **object-oriented study management application** developed individually using **Python** for an academic project. The system allows students to organise subjects, manage academic tasks, schedule study sessions, create reminders and prioritise academic workloads through a **console-based application**.

The project demonstrates practical **Object-Oriented Programming (OOP)** concepts through multiple interacting classes, including **Student, Subject, Task, StudySession, Reminder and Planner**.

**GitHub Repository:** [MargaretPabustan/Smart-Study-Planner-OOP](https://github.com/24020804-MargaretPabustan/Smart-Study-Planner-OOP)

**Project Demo Videos:**

**Tech Stack:**
Python, Jupyter Notebook, datetime

---

## Project Motivation

Students often need to manage multiple subjects, deadlines and study commitments at the same time. This project was developed as a simplified study planning system to demonstrate how OOP can be used to model and manage these academic activities.

The system is designed to:

* Organise academic tasks under specific subjects
* Track task deadlines and completion status
* Associate study sessions with individual tasks
* Create and simulate task reminders
* Prioritise tasks based on predefined rules
* Generate a consolidated study schedule

---

## Key Features

### Task Management

* Create academic tasks with titles, descriptions, deadlines and completion status
* Update task titles, descriptions and deadlines
* Mark tasks as complete
* Check whether a task's deadline has passed

### Subject Organisation

* Create subjects with configurable priority levels
* Organise multiple tasks under individual subjects
* Link tasks back to their associated subjects

### Study Session Management

* Create study sessions associated with specific tasks
* Store study session dates and durations
* Update study session details
* Simulate session cancellation through console output

### Reminder System

* Create reminders linked to individual tasks
* Store reminder messages and scheduled date/time
* Simulate sending reminders through console output

### Task Prioritisation

* Automatically sort tasks based on:

  * Subject priority
  * Task completion status
  * Deadline

### Study Session Suggestions

* Automatically create study sessions for tasks that do not already have one
* Apply a default study duration and starting date

### Schedule Generation

* Generate a schedule containing:

  * Task titles
  * Subjects
  * Deadlines
  * Completion status
  * Associated study sessions

### Deadline Tracking

* Use Python's `datetime` functionality to compare task deadlines against the current date and identify overdue tasks.

---

## OOP Implementation

### Encapsulation

Private attributes are used within each class, with getter and setter methods providing controlled access to object data.

### Abstraction

Task management, scheduling, reminders and prioritisation are encapsulated within dedicated class methods, allowing functionality to be performed without directly manipulating internal object data.

### Object Collaboration

The system uses multiple interacting objects to represent different aspects of the study planner:

* **Student** manages multiple subjects
* **Subject** manages multiple tasks
* **Task** can be associated with a study session and subject
* **StudySession** is associated with a task
* **Reminder** is associated with a task
* **Planner** operates across the student's tasks to generate schedules, prioritise tasks and suggest study sessions

### Object Relationships

The application models relationships between objects through object references:

**Student → Subject → Task → StudySession**

**Task → Reminder**

This demonstrates how related objects can collaborate within an object-oriented system.

---

## Class Overview

### Student

Represents a student who manages their subjects and academic tasks.

**Attributes:**

* `studentId`
* `name`
* `email`
* `subjects`

**Key Methods:**

* `addSubject()`
* `getSubjects()`
* `getTasks()`
* `getSimpleSchedule()`

### Subject

Represents an academic subject containing multiple tasks and a priority level.

**Attributes:**

* `subjectId`
* `name`
* `priority`
* `tasks`

**Key Methods:**

* `addTask()`
* `getTasks()`
* `setName()`
* `setPriority()`

### Task

Represents an individual academic task.

**Attributes:**

* `taskId`
* `title`
* `description`
* `deadline`
* `status`
* `studySession`
* `subject`

**Key Methods:**

* `markComplete()`
* `updateDeadline()`
* `isOverdue()`
* `setSubject()`
* `setStudySession()`

### StudySession

Represents a study session associated with a specific task.

**Attributes:**

* `sessionId`
* `date`
* `duration`
* `task`

**Key Methods:**

* `schedule()`
* `update()`
* `cancel()`

> **Note:** The `cancel()` method currently simulates cancellation by returning a confirmation message; it does not remove the study session object.

### Reminder

Represents a reminder associated with a specific task.

**Attributes:**

* `reminderId`
* `message`
* `dateTime`
* `task`

**Key Methods:**

* `schedule()`
* `sendReminder()`

> **Note:** Reminders are simulated through console output and do not generate real notifications.

### Planner

Handles scheduling, task prioritisation and study session suggestions for a student.

**Attributes:**

* `student`

**Key Methods:**

* `generateSchedule()`
* `prioritizeTasks()`
* `suggestStudySession()`

---

## Technical Highlights

* Used Python's `datetime` module for deadline parsing and overdue checking
* Implemented sorting logic using subject priority, completion status and deadline
* Used object references to establish relationships between classes
* Automatically generated study sessions for tasks without existing sessions
* Implemented update functionality for task and study session details
* Used conditional checks to handle tasks without scheduled study sessions
* Developed the application as a fully **in-memory system**
* Implemented a **console-based simulation** rather than a graphical or web-based interface

---

## Limitations

As a console-based academic project, the system has several limitations:

* No persistent storage; data resets when the program terminates
* No database integration
* Study sessions are not integrated with a real calendar
* Suggested study sessions use a basic default duration and date
* Reminders are simulated and do not send real notifications
* Task prioritisation uses predefined rules rather than AI or predictive algorithms
* No graphical or web-based user interface

---

## Installation & Usage

### 1. Install Python

Ensure that **Python 3.x** is installed on your system.

### 2. Clone the Repository

```bash
git clone https://github.com/24020804-MargaretPabustan/Smart-Study-Planner-OOP
```

### 3. Navigate to the Project Folder

```bash
cd Smart-Study-Planner-OOP
```

### 4. Run the Program

```bash
python study_planner.py
```

---

## What I Learned

Developing this project strengthened my understanding of **object-oriented programming and software design** through practical implementation.

### 1. Object-Oriented Design

I learned how to break a problem into multiple classes with distinct responsibilities instead of implementing the entire system in a single script.

### 2. Encapsulation

Using private attributes and getter/setter methods helped me understand how encapsulation can be used to control access to object data.

### 3. Object Relationships

I learned how objects can interact and reference one another to represent real-world relationships, such as subjects containing tasks and tasks being associated with study sessions.

### 4. Date and Time Handling

Using Python's `datetime` module allowed me to implement deadline parsing, date comparison and overdue checking.

### 5. Rule-Based Prioritisation

I implemented a sorting system that prioritises tasks according to subject priority, completion status and deadline. This helped me understand how business rules can be translated into program logic.

### 6. Handling Missing Study Sessions

I learned how conditional checks can be used to safely handle tasks that do not have an associated study session, preventing errors when generating schedules.

### 7. Understanding System Limitations

Building the project as an in-memory console application also helped me recognise the limitations of non-persistent systems and the role that databases, real-time notifications and user interfaces would play in a more complete application.

---

## Summary

The Smart Study Planner demonstrates how **Python OOP principles can be applied to a realistic academic planning scenario**. Through six interacting classes, the project implements task management, subject organisation, study session scheduling, reminders, deadline tracking and rule-based task prioritisation.

While intentionally simplified for an academic project, the system provides practical experience in **class design, encapsulation, object relationships, data handling and basic scheduling logic**.
