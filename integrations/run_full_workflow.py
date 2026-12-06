import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def run_step(command):
    print(f"\nRunning: {' '.join(command)}")
    result = subprocess.run(command, cwd=BASE_DIR)

    if result.returncode != 0:
        print("Workflow stopped because a step failed.")
        sys.exit(result.returncode)

def main():
    if len(sys.argv) != 2:
        print("Usage: python integrations/run_full_workflow.py <test_file>")
        sys.exit(1)

    test_file = str(Path(sys.argv[1]).resolve())

    run_step([
        "python",
        "integrations/helix_workflow.py",
        test_file
    ])

    run_step([
        "python",
        "integrations/add_mitre_tags.py"
    ])

    run_step([
        "python",
        "integrations/send_notification.py"
    ])

    run_step([
        "python",
        "dashboards/helix_dashboard.py"
    ])

    print("\nAll local workflow steps completed.")
    print("Incident: NB-CTI-001")
    print("Environment: Local simulation")

if __name__ == "__main__":
    main()
