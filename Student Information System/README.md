# Student Information System (Cloud-Ready, GitHub Integrated)

## Overview
This project is a simple, cloud-ready Student Information System (SIS) demonstrating clean architecture, configuration management, logging, JSON/XML persistence, and GitHub collaboration best practices.

### Key Features
- Student CRUD: add, view, list, update, delete
- Pluggable storage: JSON (default) and XML
- Config-driven: paths, storage type, and logging configured via `config/config.json`
- Logging: file-based, rotating logs in `logs/`
- Clean, modular structure for cloud-readiness

## Project Structure
```
student-info-system/
├── src/
│   ├── models/
│   │   └── student.py
│   ├── services/
│   │   └── student_service.py
│   ├── utils/
│   │   ├── config.py
│   │   ├── logger.py
│   │   └── storage.py
│   └── main.py
├── data/
│   └── students.json
├── config/
│   └── config.json
├── logs/
│   └── .gitkeep
├── tests/
│   └── test_placeholder.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Setup
1) Ensure you have Python 3.10+ installed.
2) Clone the repository.
3) (Optional) Create and activate a virtual environment.
4) Install requirements:
```bash
pip install -r requirements.txt
```

## Configuration
Edit `config/config.json` to suit your environment:
```json
{
  "storage": {
    "type": "json", 
    "json_path": "data/students.json",
    "xml_path": "data/students.xml"
  },
  "logging": {
    "level": "INFO",
    "file": "logs/app.log",
    "max_bytes": 1048576,
    "backup_count": 3
  }
}
```

## Usage (CLI)
Run the CLI from the repository root:
```bash
python -m src.main --help
```

Examples:
```bash
# Add a student
python -m src.main add --id S001 --name "Alice" --age 18 --grade "12" --email alice@example.com

# List students
python -m src.main list

# Get one student
python -m src.main get --id S001

# Update a student
python -m src.main update --id S001 --name "Alice Johnson" --age 19

# Delete a student
python -m src.main delete --id S001
```

## GitHub Workflow
- Initialize repo and add remote
```bash
git init
git add .
git commit -m "feat: initial project scaffold with CRUD"
git branch -M main
git remote add origin <your_repo_url>
git push -u origin main
```

- Use feature branches and meaningful commits:
  - `feat: add XML storage`
  - `fix: validate email before creating student`
  - `docs: update README with usage examples`

- Open Pull Requests for review when collaborating.

## Tests
Basic placeholder is included in `tests/`. Extend with your preferred framework (e.g., `pytest`).

## Submission Form
- **GitHub repository URL**: <paste here>
- **Student Name**: <your name>
- **Features implemented**: <list key features>
- **Challenges faced**: <list challenges>

## License
MIT


