import tkinter as tk
from tkinter import ttk, messagebox


def center_window(window, width, height):
    """Центрирование окна на экране"""
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    window.geometry(f'{width}x{height}+{x}+{y}')


def create_treeview(parent, columns, headings, heights=15):
    """Создание таблицы Treeview"""
    tree = ttk.Treeview(parent, columns=columns, show='headings', height=heights)

    for col, heading in zip(columns, headings):
        tree.heading(col, text=heading)
        tree.column(col, width=120, anchor='center')

    scrollbar_y = ttk.Scrollbar(parent, orient='vertical', command=tree.yview)
    scrollbar_x = ttk.Scrollbar(parent, orient='horizontal', command=tree.xview)
    tree.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)

    return tree, scrollbar_y, scrollbar_x


def show_message(title, message, type='info'):
    """Показ сообщений"""
    if type == 'info':
        messagebox.showinfo(title, message)
    elif type == 'warning':
        messagebox.showwarning(title, message)
    elif type == 'error':
        messagebox.showerror(title, message)
    elif type == 'question':
        return messagebox.askyesno(title, message)


class TreeViewWithScroll:
    """Класс для таблицы с прокруткой"""

    def __init__(self, parent, columns, headings, height=15):
        self.frame = ttk.Frame(parent)
        self.tree = ttk.Treeview(self.frame, columns=columns, show='headings', height=height)

        for col, heading in zip(columns, headings):
            self.tree.heading(col, text=heading)
            self.tree.column(col, width=120, anchor='center')

        self.scroll_y = ttk.Scrollbar(self.frame, orient='vertical', command=self.tree.yview)
        self.scroll_x = ttk.Scrollbar(self.frame, orient='horizontal', command=self.tree.xview)
        self.tree.configure(yscrollcommand=self.scroll_y.set, xscrollcommand=self.scroll_x.set)

        self.tree.grid(row=0, column=0, sticky='nsew')
        self.scroll_y.grid(row=0, column=1, sticky='ns')
        self.scroll_x.grid(row=1, column=0, sticky='ew')

        self.frame.grid_rowconfigure(0, weight=1)
        self.frame.grid_columnconfigure(0, weight=1)

    def pack(self, **kwargs):
        self.frame.pack(**kwargs)

    def grid(self, **kwargs):
        self.frame.grid(**kwargs)