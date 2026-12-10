
#!/usr/bin/env python3

from pathlib import Path

# Repository root (directory where this script is located)
ROOT_DIR = Path(__file__).resolve().parent

# Months to process
MONTHS = ["Month-01", "Month-02", "Month-03", "Month-04"]

# Weekly folders
WEEKS = ["Week-01", "Week-02", "Week-03", "Week-04"]


def create_week_readme(month, week):
    """Generate a basic README template for each week."""

    return f"""# {month} — {week}

## Weekly Overview

**Month:** {month}
**Week:** {week}
**Status:** Not Started

---

## Learning Objectives

- [ ] Objective 1
- [ ] Objective 2
- [ ] Objective 3

## Daily Progress

| Day | Learning Topic | Practical Task | Status |
|-----|----------------|----------------|--------|
|     |                |                | ⬜ |
|     |                |                | ⬜ |
|     |                |                | ⬜ |
|     |                |                | ⬜ |
|     |                |                | ⬜ |
|     |                |                | ⬜ |
|     |                |                | ⬜ |

## Learning Resources

- [ ] Resource 1
- [ ] Resource 2
- [ ] Resource 3

## Practical Labs Completed

| Platform | Lab Name | Status | Notes |
|----------|----------|--------|-------|
| HTB      |          |        |       |
| PortSwigger |       |        |       |
| LabEx    |          |        |       |

## Weekly Notes

Write your important concepts, commands, techniques, and lessons learned here.

## Challenges Faced

Document problems you encountered and how you solved them.

## Weekly Assessment

- [ ] Completed theoretical learning
- [ ] Completed practical exercises
- [ ] Revised previous concepts
- [ ] Tested knowledge without walkthroughs
- [ ] Updated GitHub progress

## Weekly Summary

**What I learned:**

**What I practiced:**

**What needs improvement:**

**Next week's preparation:**

---

*Part of the 4-Month Cybersecurity Learning Journey.*
"""


def setup_repository():

    print("\n[*] Setting up weekly folders...\n")

    created_folders = 0
    created_files = 0

    for month in MONTHS:

        month_path = ROOT_DIR / month

        # Ensure month directory exists
        month_path.mkdir(parents=True, exist_ok=True)

        for week in WEEKS:

            week_path = month_path / week

            # Create weekly directory
            if not week_path.exists():
                week_path.mkdir(parents=True)
                print(f"[+] Created folder: {month}/{week}")
                created_folders += 1
            else:
                print(f"[=] Already exists: {month}/{week}")

            # Create README only if missing
            readme_path = week_path / "README.md"

            if not readme_path.exists():

                readme_content = create_week_readme(
                    month, week
                )

                readme_path.write_text(
                    readme_content,
                    encoding="utf-8"
                )

                print(f"[+] Created README: {month}/{week}/README.md")
                created_files += 1

            else:
                print(f"[=] README exists: {month}/{week}/README.md")

    print("\n" + "=" * 45)
    print("         SETUP COMPLETED SUCCESSFULLY")
    print("=" * 45)

    print(f"Folders created : {created_folders}")
    print(f"Files created   : {created_files}")

    print("\n[*] Existing files were preserved.")
    print("[*] Your repository is ready for tracking!\n")


if __name__ == "__main__":
    setup_repository()
