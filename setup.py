#!/usr/bin/env python
"""Quick setup script for Banking RAG Agent."""

import os
import sys
import subprocess
import shutil
from pathlib import Path


def run_command(cmd, description):
    """Run a shell command."""
    print(f"\n{'='*50}")
    print(f"▶ {description}")
    print(f"{'='*50}")
    try:
        result = subprocess.run(cmd, shell=True, check=False)
        if result.returncode != 0:
            print(f"✗ Failed: {description}")
            return False
        print(f"✓ Completed: {description}")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def main():
    print("\n" + "="*50)
    print("Banking RAG Agent - Setup Script")
    print("="*50)

    # Check Python version
    if sys.version_info < (3, 8):
        print("✗ Python 3.8+ required")
        sys.exit(1)
    
    print(f"✓ Python version: {sys.version_info.major}.{sys.version_info.minor}")

    # Create virtual environment
    if not Path("venv").exists():
        if not run_command(
            "python -m venv venv",
            "Creating virtual environment"
        ):
            sys.exit(1)
    else:
        print("✓ Virtual environment already exists")
    
    # Upgrade pip and setuptools first
    pip_cmd = "venv\\Scripts\\pip" if os.name == "nt" else "venv/bin/pip"
    
    print(f"\n{'='*50}")
    print("▶ Upgrading pip and setuptools")
    print(f"{'='*50}")
    subprocess.run(f"{pip_cmd} install --upgrade pip setuptools wheel", shell=True)
    
    # Install dependencies
    if not run_command(
        f"{pip_cmd} install -r requirements.txt",
        "Installing Python dependencies"
    ):
        print("\n⚠ Some dependencies failed to install, but continuing...")

    # Copy .env.example to .env if .env doesn't exist
    if not Path(".env").exists():
        if Path(".env.example").exists():
            shutil.copy(".env.example", ".env")
            print("\n✓ Created .env from .env.example")
            print("  ⚠ IMPORTANT: Update .env with your OpenAI API key!")
        else:
            print("\n✗ .env.example not found")
    else:
        print("✓ .env already exists")

    # Summary
    print("\n" + "="*50)
    print("✓ Setup Complete!")
    print("="*50)
    print("\nNext steps:")
    print("1. Update .env with your OpenAI API key:")
    print("   OPENAI_API_KEY=sk-your-key-here")
    print("\n2. Activate virtual environment:")
    if os.name == "nt":
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("\n3. Start backend: python backend/main.py")
    print("4. Start frontend: cd frontend && python -m http.server 8001")
    print("\n5. Open browser: http://localhost:8001")


if __name__ == "__main__":
    main()
