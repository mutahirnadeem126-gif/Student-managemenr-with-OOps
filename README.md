# Student Management & File Logger (OOP)

A simple command-line Python project demonstrating Object-Oriented Programming (OOP), file handling, and exception handling by storing student names and marks in a text file.

## Features
- **OOP Structure:** Uses a `Student` class to encapsulate student data (`name` and `marks`) and file-saving behavior (`save_to_file()`).
- **Persistent Storage:** Automatically appends each student record to `records.txt` in `Name - Marks` format.
- **Input Validation:** Handles invalid (non-numeric) marks cleanly using a `try-except ValueError` block.

## Project Structure
```text
Student-managemenr-with-OOps/
├── main.py         # Main Python script containing the Student class and CLI input
├── records.txt     # Auto-generated file storing saved student records
└── README.md       # Project documentation
