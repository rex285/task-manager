#!/usr/bin/env python3
"""Simple Task Manager CLI with JSON storage"""

import json
import os
from datetime import datetime
from pathlib import Path

class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load_tasks()
    
    def load_tasks(self):
        """Load tasks from JSON file"""
        if Path(self.filename).exists():
            with open(self.filename, 'r') as f:
                self.tasks = json.load(f)
    
    def save_tasks(self):
        """Save tasks to JSON file"""
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=2)
    
    def add_task(self, title, priority="medium"):
        """Add a new task"""
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "priority": priority,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"✅ Task added: {title}")
    
    def list_tasks(self, show_completed=False):
        """List all tasks"""
        if not self.tasks:
            print("📭 No tasks found.")
            return
        
        for task in self.tasks:
            if not show_completed and task["completed"]:
                continue
            
            status = "✅" if task["completed"] else "⏳"
            priority_emoji = {"high": "🔴", "medium": "🟡", "low": "🟢"}
            priority_icon = priority_emoji.get(task["priority"], "⚪")
            
            print(f"{status} [{task['id']}] {priority_icon} {task['title']}")
            print(f"   📅 {task['created_at']}")
            print(f"   📊 Priority: {task['priority'].upper()}")
            print()
    
    def complete_task(self, task_id):
        """Mark a task as completed"""
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                self.save_tasks()
                print(f"🎉 Task '{task['title']}' completed!")
                return
        print(f"❌ Task with ID {task_id} not found.")
    
    def delete_task(self, task_id):
        """Delete a task"""
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                deleted = self.tasks.pop(i)
                self.save_tasks()
                print(f"🗑️ Deleted task: '{deleted['title']}'")
                return
        print(f"❌ Task with ID {task_id} not found.")
    
    def clear_all(self):
        """Clear all tasks"""
        confirm = input("⚠️ Delete ALL tasks? (yes/no): ")
        if confirm.lower() == "yes":
            self.tasks = []
            self.save_tasks()
            print("🧹 All tasks cleared.")

def main():
    manager = TaskManager()
    
    while True:
        print("\n" + "="*40)
        print("📝 TASK MANAGER")
        print("="*40)
        print("1. ➕ Add task")
        print("2. 📋 List all tasks")
        print("3. ✅ Complete a task")
        print("4. 🗑️ Delete a task")
        print("5. 🧹 Clear all tasks")
        print("6. 🚪 Exit")
        
        choice = input("\nChoose option (1-6): ").strip()
        
        if choice == "1":
            title = input("Task title: ").strip()
            if title:
                print("Priority levels: high, medium, low")
                priority = input("Priority (medium): ").strip().lower()
                if priority not in ["high", "medium", "low"]:
                    priority = "medium"
                manager.add_task(title, priority)
            else:
                print("❌ Task title cannot be empty.")
        
        elif choice == "2":
            print("\n📋 YOUR TASKS:\n")
            manager.list_tasks()
        
        elif choice == "3":
            try:
                task_id = int(input("Task ID to complete: "))
                manager.complete_task(task_id)
            except ValueError:
                print("❌ Please enter a valid number.")
        
        elif choice == "4":
            try:
                task_id = int(input("Task ID to delete: "))
                manager.delete_task(task_id)
            except ValueError:
                print("❌ Please enter a valid number.")
        
        elif choice == "5":
            manager.clear_all()
        
        elif choice == "6":
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid option. Please choose 1-6.")

if __name__ == "__main__":
    main()