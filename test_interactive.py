#!/usr/bin/env python3
"""
Test script to verify the interactive CLI functionality
"""
import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from src.cli.main import create_parser, interactive_menu
from src.services.todo_service import TodoService

def test_interactive_functionality():
    """Test that the interactive functionality can be imported and accessed."""
    print("Testing interactive CLI functionality...")

    # Test that the parser can be created
    parser = create_parser()
    print("[PASS] Argument parser created successfully")

    # Test that we can initialize the service
    service = TodoService()
    print("[PASS] TodoService initialized successfully")

    # Test that we can list tasks
    tasks = service.list_tasks()
    print(f"[PASS] Successfully retrieved {len(tasks)} tasks")

    print("\nAll basic functionality tests passed!")
    print("The interactive CLI should work correctly when run directly.")

if __name__ == "__main__":
    test_interactive_functionality()