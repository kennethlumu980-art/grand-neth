import json
import sys
from pathlib import Path

FILE = Path("todo.json")

def load():
	if FILE.exists():
		return json.loads(FILE.read_text())
	return []

def save(tasks):
	FILE.write_text(json.dumps(tasks, indent=2))

def main():
	if len(sys.argv) < 2:
		sys.exit("Usage: python todo.py add TEXT | list | done NUMBER")
	command = sys.argv[1]
	tasks = load()
	if command == "add" and len(sys.argv) > 2:
		tasks.append({"text": " ".join(sys.argv[2:]), "done": False})
		save(tasks)
		print("Added")
	elif command == "list":
		for number, task in enumerate(tasks, 1):
			mark = "x" if task["done"] else " "
			print(f"{number}. [{mark}] {task['text']}")
	elif command == "done" and len(sys.argv) == 3 and sys.argv[2].isdigit():
		index = int(sys.argv[2]) - 1
		if 0 <= index < len(tasks):
			tasks[index]["done"] = True
			save(tasks)
			print("Marked done")
		else:
			sys.exit("No such task")
	else:
		sys.exit("Unknown command")

if __name__ == "__main__":
	main()