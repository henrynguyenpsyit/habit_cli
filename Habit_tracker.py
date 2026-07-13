import os, questionary, json
from datetime import date, timedelta
from rich.console import Console
from rich.table import Table
from rich.text import Text
from questionary import Choice, Style

console = Console()

custom_style = Style([
    ("pointer", "fg:#ffff00 bold"),
    ("highlighted", "fg:#ffff00 bold"),
    ])

FOLDER = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(FOLDER, "habit.json")
TOOLS_PATH = r"C:\Python\hub_cli\tools.json"

def get_todo_py_path():
    with open(TOOLS_PATH, "r", encoding="utf-8") as f:
        tools = json.load(f)
    for t in tools:
        if t["name"] == "Todo list":
            return t["path"]
    return None

def get_todo_json_path():
    py_path = get_todo_py_path()
    folder = os.path.dirname(py_path)
    return os.path.join(folder, "todo.json")

def get_todo_data():
    path = get_todo_json_path()
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def add_habit(data, habit):
    new_id = data["next_id"]
    data["items"].append({"id": f"habit_{new_id}","habit": habit, "history": []})
    data["next_id"] += 1


def habit_list(habits):
    table = Table(title= "Habit List")

    table.add_column("")
    table.add_column("Strk", justify= "center", style= "red")
    table.add_column(Text("Habit", justify= "center"), justify = "left", style= "yellow")
    table.add_column("History", justify = "center", style= "green")

    for i, h in enumerate(habits, 1):
        table.add_row(f"{i}", f"{calc_streak(h['history'])}",f"{h['habit']}", "\n".join(h['history']))

    console.print(table)


def calc_streak(history):
    history_set = {date.fromisoformat(s) for s in history}
    today = date.today()
    streak = 0
    
    if today in history_set:
        streak = streak + 1

    day = date.today() - timedelta(days=1)
    while day in history_set:
            streak = streak + 1
            day = day - timedelta(days=1)

    return streak
        

def ask_nonempty(prompt):
    while True:
        s = input(prompt).strip()
        if not s:
            print("Không hợp lệ!")
            continue
        elif s is None:
            continue
        return s

def save_habit(data):
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_habit():
    try:
        with open(PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return {"items": [], "next_id": 1}
    
    if isinstance(data,list):
        for i, habit in enumerate(data, 1):
            habit["id"] = f"habit_{i}"
        return {"items": data, "next_id": len(data) + 1}
    return data


CHECK = "Xem habits"
ADD = "Thêm habit"
TICK = "CHECK-IN habit"
DEL = "Xoá habit"
EXIT = "Thoát"


def main():
    data = load_habit()
    habits = data["items"]
    while True:
        choice = questionary.select(
            "Habit Tracker",
            choices = [CHECK, ADD, TICK, DEL, EXIT],
            style=custom_style
        ).ask()
        if choice == CHECK:
            if not habits:
                print("Chưa có habit. Hãy tạo mới!")
                continue
            habit_list(habits)
        elif choice == ADD:
            name = ask_nonempty("Tên habit: ")
            add_habit(data, name)
            save_habit(data)
        elif choice == TICK:
            if not habits:
                print("Chưa có habit. Hãy tạo mới!")
                continue
            chosen = questionary.select(
                "Bạn muốn chọn habit nào?",
                choices = [Choice(f"{h['habit']}", value=h) for h in habits]
            ).ask()
            if chosen:
                confirm = questionary.confirm(f"Bạn muốn check-in {chosen['habit']}?").ask()
                if confirm:
                        if date.today().isoformat() in chosen['history']:
                            print("Hôm nay đã check-in!")
                        else:
                            chosen['history'].append(date.today().isoformat())
                            save_habit(data)
                            print("Check-in thành công!")
                else: 
                    print("Huỷ check-in")
                    continue
            
        elif choice == DEL:
            if not habits:
                print("Chưa có habit!")
                continue
            chosen = questionary.select(
                "Bạn muốn chọn habit nào?",
                choices = [Choice(f"{h['habit']}", value=h) for h in habits],
                style=custom_style
            ).ask()
            if chosen:
                confirm = questionary.confirm(f"Bạn muốn xoá {chosen['habit']}?").ask()
                if not confirm:
                    print("Huỷ bỏ!")
                    continue
                else:
                    habits.remove(chosen)
                    print(f"Đã xoá {chosen['habit']}!")
                    save_habit(data)
        elif choice == EXIT:
            break
if __name__ == "__main__":
    main()
    