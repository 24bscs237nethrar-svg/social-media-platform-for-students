import tkinter as tk
from tkinter import messagebox, scrolledtext, font

class StudentSocialApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Social Platform")
        self.root.state('zoomed')  # Maximize window

        # Larger colorful fonts
        self.header_font = font.Font(family="Helvetica", size=28, weight="bold")
        self.label_font = font.Font(family="Arial", size=18, weight="bold")
        self.text_font = font.Font(family="Verdana", size=16)
        self.button_font = font.Font(family="Helvetica", size=16, weight="bold")

        self.users = {"student1": "pass123"}
        self.create_login()

    def create_login(self):
        self.clear()
        self.root.configure(bg="#DDEEFF")
        container = tk.Frame(self.root, bg="#DDEEFF")
        container.pack(expand=True)

        tk.Label(container, text="Username", font=self.label_font, bg="#DDEEFF", fg="#0A3D62").pack(pady=(0,5))
        self.username_entry = tk.Entry(container, font=self.text_font)
        self.username_entry.pack(pady=(0, 15), ipady=8, ipadx=15)

        tk.Label(container, text="Password", font=self.label_font, bg="#DDEEFF", fg="#0A3D62").pack(pady=(0,5))
        self.password_entry = tk.Entry(container, font=self.text_font, show='*')
        self.password_entry.pack(pady=(0, 20), ipady=8, ipadx=15)

        tk.Button(container, text="Login", font=self.button_font, bg="#1B9CFC", fg="white",
                  command=self.login).pack(ipady=8, ipadx=30)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if self.users.get(username) == password:
            self.create_feed()
        else:
            messagebox.showerror("Error", "Invalid Credentials")

    def create_feed(self):
        self.clear()
        self.root.configure(bg="#FFF9F0")

        header = tk.Frame(self.root, bg="#12947F", height=80)
        header.pack(fill='x')
        tk.Label(header, text="Student Social Platform", font=self.header_font, fg="white", bg="#12947F").pack(pady=20)

        main_frame = tk.Frame(self.root, bg="#FFF9F0")
        main_frame.pack(fill='both', expand=True, padx=30, pady=30)

        # Post input
        input_frame = tk.Frame(main_frame, bg="#FFF9F0")
        input_frame.pack(side='top', fill='x')

        tk.Label(input_frame, text="Create Post:", font=self.label_font, bg="#FFF9F0", fg="#77635C").pack(anchor='w')
        self.post_text = scrolledtext.ScrolledText(input_frame, height=7, font=self.text_font)
        self.post_text.pack(fill='x')

        tk.Button(input_frame, text="Add Post", font=self.button_font, bg="#F97F51", fg="white",
                  command=self.add_post).pack(pady=20, anchor='e')

        # Posts display area
        self.posts_frame = tk.Frame(main_frame, bg="#FFF9F0")
        self.posts_frame.pack(fill='both', expand=True)

        self.posts = []

    def add_post(self):
        post = self.post_text.get("1.0", tk.END).strip()
        if post:
            post_label = tk.Label(self.posts_frame, text=post, font=self.text_font,
                                  bg="#FFE6E6", wraplength=self.root.winfo_width()-150,
                                  justify='left', anchor='w', padx=15, pady=15, bd=2, relief='raised', fg="#6B4226")
            post_label.pack(anchor='w', fill='x', pady=10)
            self.posts.append(post)
            self.post_text.delete("1.0", tk.END)

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentSocialApp(root)
    root.mainloop()
