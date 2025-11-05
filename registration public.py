from openpyxl import load_workbook
from tkinter import *
from PIL import Image,ImageTk
pyinstaller --onefile --windowed --add-data r"logo.jpg" "registration form.py"

wb = load_workbook(r"excel.xlsx")
ws = wb.active

# Set header row
def init_excel():
    headers = ["Name", "Date of Birth", "Contact No.", "Email", "Name of Parent"]
    for i, h in enumerate(headers, 1):
        ws.cell(row=1, column=i).value = h
    wb.save('excel.xlsx')

# Add form data
def insert_data():
    if all(f.get() for f in entries):
        row = ws.max_row + 1
        for i, f in enumerate(entries, 1):
            ws.cell(row=row, column=i).value = f.get()
        wb.save('excel.xlsx')
        clear_fields()
    else:
        message_label.config(text="Please fill in all fields.")

# Clear form
def clear_fields():
    for f in entries:
        f.delete(0, END)
    message_label.config(text="")

# Move to next field
def focus_next(entry):
    entry.focus_set()

init_excel()
root = Tk()
root.title("Registration Form")
root.geometry("500x300")
root.config(bg="white")

labels = ["Name", "Date of Birth", "Contact No.", "Email", "Name of Parent"]
entries = [Entry(root) for _ in labels]

image=Image.open(r"logo.jpg")
image=image.resize((120,90))
photo=ImageTk.PhotoImage(image)

bg_label=Label(root, image=photo)

bg_label.place(relx=0.5,rely=1.0,anchor="s")

for i, lbl in enumerate(labels):
    Label(root, text=lbl, bg="white").grid(row=i+1, column=0)
    entries[i].grid(row=i+1, column=1, ipadx=100)
    if i < len(labels) - 1:
        entries[i].bind("<Return>", lambda e, nf=entries[i+1]: focus_next(nf))

Button(root, text="Submit", fg="white", bg="maroon", command=insert_data).grid(row=len(labels)+1, column=1)
message_label=Label(root,text="",fg="maroon",bg="white")
message_label.place(relx=0.5,rely=0.6,anchor="center")
root.mainloop()