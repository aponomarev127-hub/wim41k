import tkinter as tk
from tkinter import ttk, messagebox
import random, json, os

HISTORY_FILE='quote_history.json'

class QuoteApp:
    def __init__(self, root):
        self.root=root
        self.root.title('Random Quote Generator')
        self.root.geometry('900x620')

        self.quotes=[
            {'text':'The obstacle is the way.','author':'Marcus Aurelius','theme':'Stoicism'},
            {'text':'Knowledge is power.','author':'Francis Bacon','theme':'Wisdom'},
            {'text':'Stay hungry, stay foolish.','author':'Steve Jobs','theme':'Motivation'},
            {'text':'Simplicity is the ultimate sophistication.','author':'Leonardo da Vinci','theme':'Creativity'},
            {'text':'Do what you can, with what you have.','author':'Theodore Roosevelt','theme':'Action'}
        ]
        self.history=[]
        self.build_ui()
        self.load_history()

    def build_ui(self):
        top=tk.Frame(self.root)
        top.pack(fill='x', padx=10, pady=10)

        tk.Button(top,text='Сгенерировать цитату',command=self.generate_quote).pack(side='left')

        tk.Label(top,text='Автор').pack(side='left', padx=(20,5))
        self.author_filter=ttk.Combobox(top,width=18,state='readonly')
        self.author_filter.pack(side='left')

        tk.Label(top,text='Тема').pack(side='left', padx=(20,5))
        self.theme_filter=ttk.Combobox(top,width=18,state='readonly')
        self.theme_filter.pack(side='left')

        tk.Button(top,text='Применить фильтр',command=self.refresh_history).pack(side='left', padx=10)

        self.quote_lbl=tk.Label(self.root,text='Нажмите кнопку для генерации цитаты',wraplength=850,justify='left',font=('Arial',14),anchor='w')
        self.quote_lbl.pack(fill='x', padx=10, pady=10)

        add=tk.LabelFrame(self.root,text='Добавить новую цитату')
        add.pack(fill='x', padx=10, pady=5)
        self.new_text=tk.Entry(add,width=50)
        self.new_text.grid(row=0,column=0,padx=5,pady=5)
        self.new_author=tk.Entry(add,width=20)
        self.new_author.grid(row=0,column=1,padx=5)
        self.new_theme=tk.Entry(add,width=20)
        self.new_theme.grid(row=0,column=2,padx=5)
        tk.Button(add,text='Добавить',command=self.add_quote).grid(row=0,column=3,padx=5)

        tk.Label(add,text='Текст').grid(row=1,column=0)
        tk.Label(add,text='Автор').grid(row=1,column=1)
        tk.Label(add,text='Тема').grid(row=1,column=2)

        self.listbox=tk.Listbox(self.root)
        self.listbox.pack(fill='both', expand=True, padx=10, pady=10)

        tk.Button(self.root,text='Сохранить историю',command=self.save_history).pack(pady=5)
        self.update_filters()

    def update_filters(self):
        authors=['Все']+sorted(set(q['author'] for q in self.quotes))
        themes=['Все']+sorted(set(q['theme'] for q in self.quotes))
        self.author_filter['values']=authors
        self.theme_filter['values']=themes
        self.author_filter.set('Все')
        self.theme_filter.set('Все')

    def filtered_quotes(self):
        arr=self.quotes[:]
        a=self.author_filter.get()
        t=self.theme_filter.get()
        if a and a!='Все':
            arr=[q for q in arr if q['author']==a]
        if t and t!='Все':
            arr=[q for q in arr if q['theme']==t]
        return arr

    def generate_quote(self):
        arr=self.filtered_quotes()
        if not arr:
            messagebox.showwarning('Нет данных','Нет цитат по выбранному фильтру')
            return
        q=random.choice(arr)
        text=f"\"{q['text']}\" — {q['author']} [{q['theme']}]"
        self.quote_lbl.config(text=text)
        self.history.append(q)
        self.refresh_history()
        self.save_history()

    def refresh_history(self):
        self.listbox.delete(0,'end')
        for q in self.history:
            a=self.author_filter.get()
            t=self.theme_filter.get()
            if a!='Все' and q['author']!=a:
                continue
            if t!='Все' and q['theme']!=t:
                continue
            self.listbox.insert('end', f"{q['author']}: {q['text']} ({q['theme']})")

    def add_quote(self):
        text=self.new_text.get().strip()
        author=self.new_author.get().strip()
        theme=self.new_theme.get().strip()
        if not text or not author or not theme:
            messagebox.showerror('Ошибка','Пустые строки недопустимы')
            return
        self.quotes.append({'text':text,'author':author,'theme':theme})
        self.update_filters()
        self.new_text.delete(0,'end')
        self.new_author.delete(0,'end')
        self.new_theme.delete(0,'end')

    def save_history(self):
        with open(HISTORY_FILE,'w',encoding='utf-8') as f:
            json.dump(self.history,f,ensure_ascii=False,indent=2)

    def load_history(self):
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE,'r',encoding='utf-8') as f:
                self.history=json.load(f)
        self.refresh_history()

root=tk.Tk()
app=QuoteApp(root)
root.mainloop()
