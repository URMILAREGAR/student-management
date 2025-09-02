# Student Management System

A comprehensive student management system with both command-line interface (CLI) and graphical user interface (GUI).

## Features

- **Add Students**: Add new students with name, age, grade, email, and phone
- **View Students**: Display all students in a formatted table
- **Search Students**: Search by name, ID, or email
- **Update Students**: Modify existing student information
- **Delete Students**: Remove students from the system
- **Dual Interface**: Use either CLI or GUI

## Requirements

- Python 3.6 or higher
- tkinter (usually comes with Python)

## Installation

1. Clone or download the project files
2. Ensure Python is installed on your system
3. Install dependencies (if needed):
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command Line Interface

Run the main program:
```bash
python main.py
```

This will show a menu with options:
- 1: Add Student
- 2: View Students
- 3: Search Student
- 4: Update Student
- 5: Delete Student
- 6: Launch GUI
- 0: Exit

### Graphical User Interface

Launch the GUI directly:
```bash
python gui.py
```

Or launch it from the main menu by selecting option 6.

## File Structure

- `main.py` - Main CLI application
- `gui.py` - Graphical user interface
- `student.py` - Student class definition
- `storage.py` - Data persistence and management
- `requirements.txt` - Python dependencies
- `README.md` - This file

## Data Storage

Student data is automatically saved to `student.pkl` using Python's pickle module. The system will initialize with sample data if no existing data is found.

## Sample Data

The system comes with three sample students:
- Alice Johnson (Age: 20, Grade: A)
- Bob Smith (Age: 22, Grade: B+)
- Carol Davis (Age: 19, Grade: A-)

## Features in Detail

### Adding Students
- Name and age are required fields
- Grade, email, and phone are optional
- Each student gets a unique 8-character ID

### Searching
- Search by name (partial matches supported)
- Search by exact ID
- Search by email (partial matches supported)

### Updating
- Select a student to update
- All fields can be modified
- Previous values are shown as defaults

### GUI Features
- Clean, modern interface
- Real-time search and filtering
- Easy form-based data entry
- Table view with sortable columns
- Confirmation dialogs for destructive actions

## Troubleshooting

- If tkinter is not available, the GUI option will show an error message
- Ensure you have write permissions in the directory for data storage
- The system automatically handles missing data files

## License

This project is open source and available under the MIT License.
