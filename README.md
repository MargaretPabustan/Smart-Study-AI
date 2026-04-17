# Smart Study Planner (OOP Console Application)

An object-oriented study management system that allows students to organise subjects, manage tasks, simulate study sessions, and track academic progress through a structured console-based application.

This project demonstrates the practical use of Object-Oriented Programming (OOP) in Python, focusing on class relationships, encapsulation, and object collaboration in a realistic academic planning scenario.

---

## Project Motivation

Students often struggle with organising multiple subjects, tracking deadlines, and planning consistent study schedules.

This system was built as a simplified simulation of a study planner to:
- Organise tasks under subjects
- Track deadlines and task status
- Simulate study sessions linked to tasks
- Provide basic prioritisation of academic workload
- Improve visibility of student tasks in one system

---

## Key Objectives

- Design a modular OOP system using multiple interacting classes
- Model real-world relationships between Student, Subject, Task, StudySession, Reminder, and Planner
- Implement basic scheduling and prioritisation logic
- Demonstrate encapsulation through private attributes and controlled access methods
- Simulate academic planning in a console-based environment

---

## Features

### Task Management
- Create tasks with title, description, and deadline
- Update task details (title, description, deadline, status)
- Mark tasks as complete
- Check if a task is overdue using date comparison

### Subject Organisation
- Group tasks under specific subjects
- Assign priority levels to subjects
- Maintain structured subject-task relationships

### Study Session System
- Create study sessions linked to specific tasks
- Update session date and duration
- Cancel sessions (returns a message; does not delete object)
- Automatically suggest study sessions for tasks without sessions (basic scheduling)

### Reminder System
- Create reminders linked to tasks
- Store reminder message and scheduled date/time
- Simulate sending reminders through printed output

### Planner System
- Generate a simple schedule for all tasks
- Suggest study sessions for tasks without existing sessions
- Prioritise tasks based on:
  - Subject priority
  - Task status (Incomplete first)
  - Deadline (earlier deadlines first)

---

## System Design & OOP Principles

### Encapsulation
All class attributes are private and accessed through getter and setter methods to ensure controlled data access.

### Abstraction
Each class exposes only necessary functions such as marking tasks complete or scheduling study sessions, while internal data handling remains hidden.

### Object Collaboration
The system models relationships between objects:
- A Student contains multiple Subjects
- A Subject contains multiple Tasks
- A Task may be linked to a StudySession and a Reminder
- The Planner operates across all student data

### Composition
The system is built using hierarchical object relationships:
- Student → Subjects → Tasks → StudySessions / Reminders

---

## Class Overview

### Student
Represents a student and manages all subjects and tasks.

- **Attributes:** studentId, name, email, subjects  
- **Methods:** addSubject(), getSubjects(), getTasks(), getSimpleSchedule()

---

### Subject
Represents an academic subject containing multiple tasks.

- **Attributes:** subjectId, name, priority, tasks  
- **Methods:** addTask(), getTasks(), setName(), setPriority()

---

### Task
Represents a single academic task.

- **Attributes:** taskId, title, description, deadline, status, studySession, subject  
- **Methods:** markComplete(), updateDeadline(), isOverdue(), setSubject(), setStudySession()

---

### StudySession
Represents a study session linked to a task.

- **Attributes:** sessionId, date, duration, task  
- **Methods:** schedule(), update(), cancel()

Note: Cancel method only returns a message and does not remove the session object.

---

### Reminder
Represents a reminder linked to a task.

- **Attributes:** reminderId, message, dateTime, task  
- **Methods:** schedule(), sendReminder()

Note: Reminders are simulated using printed output.

---

### Planner
Handles scheduling logic and task prioritisation.

- **Attributes:** student  
- **Methods:** suggestStudySession(), prioritizeTasks(), generateSchedule()

---

## Technical Highlights

- Uses Python `datetime` for deadline tracking and overdue checking
- Implements sorting logic for task prioritisation
- Demonstrates multi-level object relationships (Student → Subject → Task → Session/Reminder)
- Handles missing study sessions using conditional checks
- Fully in-memory system (no database or file storage)
- Console-based simulation of a study planning system

---

## Limitations (Honest System Scope)

- No persistent storage (data resets when program ends)
- Study session scheduling is not time-optimized or calendar-aware
- Reminder system is simulated (no real notifications or alerts)
- Planner uses basic rule-based logic (not AI or predictive scheduling)

---

## Installation & Usage

### 1. Install Python
- Ensure Python 3.x is installed on your system.

### 2. Clone Repository

- git clone https://github.com/24020804-MargaretPabustan/Smart-Study-Planner-OOP

### 3. Navigate to Project Folder
- cd Smart-Study-Planner-OOP

### 4. Run Program
- python study_planner.py

### Summary

This project demonstrates a structured object-oriented system applied to academic task management. It showcases fundamental software engineering concepts such as encapsulation, composition, and object collaboration through a realistic student planner simulation.

While simplified, it reflects how modular design and class relationships can be used to model real-world systems in Python.

## What I Learned
What I Learned

During the development of this project, I strengthened both my programming fundamentals and system design thinking through practical implementation of an object-oriented system.

1. Object-Oriented Design in Practice

I learned how to design a system using multiple interacting classes rather than writing everything in a single script. This helped me understand how real-world systems are broken down into modular components such as Student, Subject, Task, and Planner.

2. Encapsulation and Data Protection

By using private attributes and getter/setter methods, I understood how encapsulation helps protect internal data while still allowing controlled access. This made the system more structured and reduced unintended direct modifications.

3. Object Relationships and Composition

I learned how objects can be linked together to form a hierarchy:

A Student contains multiple Subjects
A Subject contains multiple Tasks
A Task can be linked to StudySessions and Reminders

This helped me understand how real systems model relationships between entities.

4. Working with Dates and Time Logic

Using Python’s datetime, I learned how to:

Compare dates for overdue task detection
Parse string dates into usable objects
Implement simple deadline-based logic
5. Basic Scheduling and Prioritisation Logic

I implemented a rule-based sorting system in the Planner using:

Subject priority
Task status (Incomplete vs Complete)
Deadline urgency

This taught me how simple business rules can be translated into functional logic.

6. Handling Missing Data Safely

I learned how to prevent runtime errors using conditional checks (e.g., tasks without study sessions), which improved the robustness of the system.

7. Limitations of a Console-Based System

I also realised the constraints of a non-persistent system:

Data resets after program execution
No real-time scheduling or notifications
No database storage layer

This helped me understand the importance of backend persistence in real applications.