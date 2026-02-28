import os
import shutil
import time
from pathlib import Path

class FileOrchestrator:
    """
    Smart-File-Orchestrator
    Demonstrates: Python, Automation, Software Development
    """
    def __init__(self, target_dir):
        self.target_dir = Path(target_dir)
        self.categories = {
            "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
            "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
            "Code": [".py", ".js", ".html", ".css", ".cpp", ".java"],
            "Audio/Video": [".mp3", ".mp4", ".mov", ".wav"],
            "Archives": [".zip", ".tar", ".rar", ".7z"]
        }

    def organize(self):
        print(f"--- Smart-File-Orchestrator Initiated on: {self.target_dir} ---")
        if not self.target_dir.exists():
            print("Error: Target directory does not exist.")
            return

        files = [f for f in self.target_dir.iterdir() if f.is_file()]
        if not files:
            print("No files found to organize.")
            return

        for file in files:
            self._move_file(file)
            time.sleep(0.1) # Smooth processing feel

        print("\nOrganization process complete. Directory is now optimized.")

    def _move_file(self, file_path):
        ext = file_path.suffix.lower()
        moved = False
        
        for category, extensions in self.categories.items():
            if ext in extensions:
                dest_dir = self.target_dir / category
                dest_dir.mkdir(exist_ok=True)
                
                try:
                    shutil.move(str(file_path), str(dest_dir / file_path.name))
                    print(f"[MOVED] {file_path.name} -> {category}/")
                    moved = True
                    break
                except Exception as e:
                    print(f"[ERROR] Could not move {file_path.name}: {e}")
                    moved = True
                    break
        
        if not moved:
            others_dir = self.target_dir / "Others"
            others_dir.mkdir(exist_ok=True)
            shutil.move(str(file_path), str(others_dir / file_path.name))
            print(f"[MOVED] {file_path.name} -> Others/")

if __name__ == "__main__":
    # For demonstration, it looks at a 'downloads_mock' folder
    mock_dir = "downloads_mock"
    if not os.path.exists(mock_dir):
        os.makedirs(mock_dir)
        # Create some dummy files
        Path(f"{mock_dir}/report.pdf").touch()
        Path(f"{mock_dir}/vacation.jpg").touch()
        Path(f"{mock_dir}/script.py").touch()
        Path(f"{mock_dir}/music.mp3").touch()
        Path(f"{mock_dir}/unknown.xyz").touch()

    orchestrator = FileOrchestrator(mock_dir)
    orchestrator.organize()
