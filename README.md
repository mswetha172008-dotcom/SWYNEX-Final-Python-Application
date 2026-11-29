# SWYNEX Final Python Application

Smart Study Planner is a command-line application to plan study tasks. It brings together the skills from the internship: functions, modules, input validation, error handling, file storage and documentation.

## Features
- Add tasks with subject, priority (High/Medium/Low) and due date
- View tasks sorted by due date
- Mark tasks as done and delete tasks
- Summary of done and pending tasks by priority
- Data saved in a JSON file (tasks.json)

## Project Structure
- main.py : menu and program flow
- manager.py : task operations (add, view, complete, delete, summary)
- validators.py : input validation (text, priority, date, number)
- storage.py : loading and saving data with error handling
- requirements.txt : dependencies (none needed)

## Requirements
- Python 3.8 or newer
- No external libraries (see requirements.txt)

## Setup and Run
1. Install Python 3 from python.org
2. Download or clone this repository
3. Open a terminal in the project folder
4. Run: python main.py

## Validation and Error Handling
- Empty inputs are rejected
- Priority must be High, Medium or Low
- Dates must follow the YYYY-MM-DD format
- Task numbers must be valid
- Corrupt or missing data files and file write errors are handled safely

## Learnings
Learned how to structure a Python project into modules, validate user input, handle errors and document a project clearly.
