import os
from datetime import datetime

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

NOTES_FOLDER = "notes"
LOG_FILE = "activity_log.txt"

os.makedirs(NOTES_FOLDER, exist_ok=True)




def log_activity(action):
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"{datetime.now()} - {action}\n")




def banner():
    console.print(
        Panel.fit(
            "📒 PYVAULT SMART NOTES MANAGER",
            style="bold cyan"
        )
    )




def create_note():

    filename = input("Enter note name: ").strip()

    path = os.path.join(
        NOTES_FOLDER,
        filename + ".txt"
    )

    if os.path.exists(path):
        console.print("[red]Note already exists[/red]")
        return

    content = input("Enter note content: ")

    with open(path, "w", encoding="utf-8") as file:
        file.write(content)

    log_activity(f"Created note: {filename}")

    console.print("[green]Note Created[/green]")




def view_note():

    filename = input("Enter note name: ").strip()

    path = os.path.join(
        NOTES_FOLDER,
        filename + ".txt"
    )

    if not os.path.exists(path):
        console.print("[red]Note not found[/red]")
        return

    with open(path, "r", encoding="utf-8") as file:
        content = file.read()

    console.print(
        Panel(
            content,
            title=filename
        )
    )

    log_activity(f"Viewed note: {filename}")




def list_notes():

    files = os.listdir(NOTES_FOLDER)

    if not files:
        console.print("[yellow]No Notes Found[/yellow]")
        input("\nPress Enter to continue...")
        return

    table = Table(title="Available Notes")

    table.add_column("No")
    table.add_column("File")

    for i, file in enumerate(files, start=1):
        table.add_row(str(i), file)

    console.print(table)

    input("\nPress Enter to continue...")




def append_note():

    filename = input("Enter note name: ").strip()

    path = os.path.join(
        NOTES_FOLDER,
        filename + ".txt"
    )

    if not os.path.exists(path):
        console.print("[red]Note not found[/red]")
        return

    text = input("Enter text to append: ")

    with open(path, "a", encoding="utf-8") as file:
        file.write("\n" + text)

    log_activity(f"Appended note: {filename}")

    console.print("[green]Text Added[/green]")




def edit_note():

    filename = input("Enter note name: ").strip()

    path = os.path.join(
        NOTES_FOLDER,
        filename + ".txt"
    )

    if not os.path.exists(path):
        console.print("[red]Note not found[/red]")
        return

    with open(path, "r", encoding="utf-8") as file:
        content = file.read()

    console.print("\nCurrent Content:\n")
    print(content)

    new_content = input("\nNew Content: ")

    with open(path, "w", encoding="utf-8") as file:
        file.write(new_content)

    log_activity(f"Edited note: {filename}")

    console.print("[green]Note Updated[/green]")




def delete_note():

    filename = input("Enter note name: ").strip()

    path = os.path.join(
        NOTES_FOLDER,
        filename + ".txt"
    )

    if not os.path.exists(path):
        console.print("[red]Note not found[/red]")
        return

    os.remove(path)

    log_activity(f"Deleted note: {filename}")

    console.print("[red]Note Deleted[/red]")




def search_notes():

    keyword = input("Keyword: ").lower()

    files = os.listdir(NOTES_FOLDER)

    found = False

    for file in files:

        path = os.path.join(
            NOTES_FOLDER,
            file
        )

        with open(path, "r", encoding="utf-8") as f:
            content = f.read().lower()

        if keyword in content:
            console.print(
                f"[green]Found In:[/green] {file}"
            )
            found = True

    if not found:
        console.print(
            "[red]No Matches Found[/red]"
        )




def file_statistics():

    files = os.listdir(NOTES_FOLDER)

    total_notes = len(files)

    total_size = 0

    for file in files:

        path = os.path.join(
            NOTES_FOLDER,
            file
        )

        total_size += os.path.getsize(path)

    console.print(
        Panel(
            f"""
📒 Total Notes : {total_notes}

💾 Total Size  : {total_size} Bytes
""",
            title="PyVault Statistics"
        )
    )

    input("\nPress Enter to continue...")




while True:

    banner()

    print("\n1. Create Note")
    print("2. View Note")
    print("3. Append Note")
    print("4. Edit Note")
    print("5. Delete Note")
    print("6. Search Notes")
    print("7. List Notes")
    print("8. File Statistics")
    print("9. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        create_note()

    elif choice == "2":
        view_note()

    elif choice == "3":
        append_note()

    elif choice == "4":
        edit_note()

    elif choice == "5":
        delete_note()

    elif choice == "6":
        search_notes()

    elif choice == "7":
        list_notes()

    elif choice == "8":
        file_statistics()

    elif choice == "9":
        console.print("[green]Goodbye![/green]")
        break

    else:
        console.print("[red]Invalid Choice[/red]")