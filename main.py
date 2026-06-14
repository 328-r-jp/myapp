import tkinter as tk

def main():
    root = tk.Tk()
    root.title("My App")
    root.geometry("400x300")

    label = tk.Label(root, text="Hello, World!", font=("Arial", 20))
    label.pack(pady=50)

    button = tk.Button(root, text="クリック", command=lambda: label.config(text="押されました！"))
    button.pack()

    root.mainloop()

if __name__ == "__main__":
    main()
