import glob
import os
import sys
import openpyxl


def verify_course(course_dir: str, mode: str = "ho") -> None:
    if not os.path.isdir(course_dir):
        raise SystemExit(f"Course directory not found: {course_dir}")

    csvs = glob.glob(os.path.join(course_dir, "**", "*.csv"), recursive=True)
    if csvs:
        raise SystemExit(f"Found forbidden CSV files: {csvs}")

    xlsx_files = glob.glob(os.path.join(course_dir, "*.xlsx"))
    if not xlsx_files:
        raise SystemExit("No .xlsx tracker found in course root.")

    for xp in xlsx_files:
        wb = openpyxl.load_workbook(xp)
        print(f"Excel OK: {os.path.basename(xp)} -> sheets={wb.sheetnames}")

    if mode.lower() == "ho":
        expected = {"concept_guide.md", "requirement_document.md", "implementation_plan.md", "test_plan.md"}
        projects = sorted(
            d for d in os.listdir(course_dir)
            if os.path.isdir(os.path.join(course_dir, d)) and d.startswith("Project_")
        )
        if not projects:
            raise SystemExit("No Project_* folders found for HO course.")
        for p in projects:
            pdir = os.path.join(course_dir, p)
            files = set(os.listdir(pdir))
            if files != expected:
                raise SystemExit(f"{p} file mismatch: {files}")
            with open(os.path.join(pdir, "implementation_plan.md"), encoding="utf-8") as f:
                txt = f.read()
            imgs = txt.count("data:image/")
            print(f"  {p}: 4 files OK | base64_imgs={imgs}")

    print("Verification PASSED.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python verify_course.py <course_dir> [ho|ku]")
        sys.exit(1)
    verify_course(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "ho")
