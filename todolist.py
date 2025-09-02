import tkinter as tk
from tkinter import messagebox, filedialog
import json, os, time

class TodoApp:
    def __init__(self, root):
        self.root = root
        root.title("Todo List")
        root.geometry("420x520")
        self.todos = []
        frame = tk.Frame(root)
        frame.pack(fill="both", expand=True, padx=12, pady=12)
        self.entry = tk.Entry(frame)
        self.entry.pack(fill="x")
        btn_frame = tk.Frame(frame)
        btn_frame.pack(fill="x", pady=6)
        tk.Button(btn_frame, text="Add", command=self.add).pack(side="left", expand=True, fill="x")
        tk.Button(btn_frame, text="Remove", command=self.remove).pack(side="left", expand=True, fill="x")
        tk.Button(btn_frame, text="Toggle Done", command=self.toggle_done).pack(side="left", expand=True, fill="x")
        self.listbox = tk.Listbox(frame, selectmode=tk.SINGLE, activestyle='none')
        self.listbox.pack(fill="both", expand=True)
        bottom = tk.Frame(root)
        bottom.pack(fill="x", padx=12, pady=8)
        tk.Button(bottom, text="Save As...", command=self.save_as).pack(side="left")
        tk.Button(bottom, text="Load...", command=self.load).pack(side="left")
        tk.Button(bottom, text="Clear All", command=self.clear_all).pack(side="left")
        self.status = tk.Label(bottom, text="")
        self.status.pack(side="right")
        self.filepath = "todos.json"
        self.load_default()
        self.loop_counter = 0
        self.loop()

    def add(self):
        text = self.entry.get().strip()
        if not text:
            return
        self.todos.append({"task": text, "done": False})
        self.entry.delete(0, "end")
        self.refresh()

    def remove(self):
        sel = self.listbox.curselection()
        if not sel:
            return
        idx = sel[0]
        del self.todos[idx]
        self.refresh()

    def toggle_done(self):
        sel = self.listbox.curselection()
        if not sel:
            return
        idx = sel[0]
        self.todos[idx]["done"] = not self.todos[idx]["done"]
        self.refresh()

    def refresh(self):
        self.listbox.delete(0, "end")
        for item in self.todos:
            prefix = "[x] " if item.get("done") else "[ ] "
            self.listbox.insert("end", prefix + item.get("task"))

    def save(self):
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(self.todos, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            messagebox.showerror("Save error", str(e))
            return False

    def save_as(self):
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON files","*.json"), ("All files","*.*")])
        if not path:
            return
        self.filepath = path
        self.save()

    def load(self):
        path = filedialog.askopenfilename(filetypes=[("JSON files","*.json"), ("All files","*.*")])
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                self.todos = json.load(f)
            self.filepath = path
            self.refresh()
        except Exception as e:
            messagebox.showerror("Load error", str(e))

    def load_default(self):
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, "r", encoding="utf-8") as f:
                    self.todos = json.load(f)
            except:
                self.todos = []
        else:
            self.todos = []
        self.refresh()

    def clear_all(self):
        if messagebox.askyesno("Confirm","Clear all tasks?"):
            self.todos = []
            self.refresh()

    def loop(self):
        self.loop_counter += 1
        now = time.strftime('%Y-%m-%d %H:%M:%S')
        count = len(self.todos)
        self.status.config(text=f"{count} tasks  |  {now}")
        if self.loop_counter % 30 == 0:
            self.save()
        self.root.after(1000, self.loop)

if __name__ == '__main__':
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
