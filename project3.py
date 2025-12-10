import mysql.connector
import tkinter as tk
from tkinter import messagebox, ttk

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="ROOT",
    database="phonebook"
)
mycursor = mydb.cursor()


class ButEntHnd:
    def __init__(self):
        root = tk.Tk()
        root.title("Phone Book")
        root.configure(bg='#90ee90')

        
        tk.Label(root, text='Name', bg='#90ee90').grid(row=0, column=0, padx=10, pady=5)
        tk.Label(root, text='Email',bg='#90ee90').grid(row=1, column=0, padx=10, pady=5)
        tk.Label(root, text='Phone Number',bg='#90ee90').grid(row=0, column=2, padx=10, pady=5)
        tk.Label(root, text='Address',bg='#90ee90').grid(row=1, column=2, padx=10, pady=5)

        self.Name = tk.Entry(root)
        self.Email = tk.Entry(root)
        self.Phone = tk.Entry(root)
        self.Address = tk.Entry(root)

        self.Name.grid(row=0, column=1, padx=10, pady=5)
        self.Email.grid(row=1, column=1, padx=10, pady=5)
        self.Phone.grid(row=0, column=3, padx=10, pady=5)
        self.Address.grid(row=1, column=3, padx=10, pady=5)

        self.button1 = tk.Button(root, text="Add", command=self.add_record)
        self.button2 = tk.Button(root, text="Update", command=self.update_record)
        self.button3 = tk.Button(root, text="Delete", command=self.delete_record)
        self.button4 = tk.Button(root, text="Clear", command=self.clear_fields)

        self.button1.grid(row=5, column=0, padx=30, pady=30)
        self.button2.grid(row=5, column=1, padx=30, pady=30)
        self.button3.grid(row=5, column=2, padx=30, pady=30)
        self.button4.grid(row=5, column=3, padx=30, pady=30)

        self.tree = ttk.Treeview(root, columns=("Name", "Phone", "Email", "Address"), show="headings")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Phone", text="Phone Number")
        self.tree.heading("Email", text="Email")
        self.tree.heading("Address", text="Address")
        self.tree.grid(row=7, column=0, columnspan=4, padx=10, pady=10)

        self.show_table()
        root.mainloop()

    def add_record(self):
        name = self.Name.get()
        phone = self.Phone.get()
        email = self.Email.get()
        address = self.Address.get()

        if name == "" or phone == "":
            messagebox.showerror("Error", "Name and Phone are required")
            return

        sql = "INSERT INTO contacts (Name, Phone_Number, Email, Address) VALUES (%s, %s, %s, %s)"
        values = (name, phone, email, address)

        try:
            mycursor.execute(sql, values)
            mydb.commit()
            messagebox.showinfo("Success", "Contact Added Successfully")
            self.show_table()  
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

        self.clear_fields()

    def update_record(self):
        name = self.Name.get()
        phone = self.Phone.get()
        email = self.Email.get()
        address = self.Address.get()

        if name == "" or phone == "":
            messagebox.showerror("Error", "Name and Phone are required for update")
            return

        sql = "UPDATE contacts SET Email=%s, Address=%s WHERE Name=%s AND Phone_Number=%s"
        values = (email, address, name, phone)

        try:
            mycursor.execute(sql, values)
            mydb.commit()
            if mycursor.rowcount > 0:
                messagebox.showinfo("Success", "Contact Updated Successfully")
                self.show_table()
            else:
                messagebox.showwarning("Not Found", "No matching contact found")
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

        self.clear_fields()

    def delete_record(self):
        name = self.Name.get()
        phone = self.Phone.get()

        if name == "" or phone == "":
            messagebox.showerror("Error", "Name and Phone are required for delete")
            return

        sql = "DELETE FROM contacts WHERE Name=%s AND Phone_Number=%s"
        values = (name, phone)

        try:
            mycursor.execute(sql, values)
            mydb.commit()
            if mycursor.rowcount > 0:
                messagebox.showinfo("Success", "Contact Deleted Successfully")
                self.show_table()
            else:
                messagebox.showwarning("Not Found", "No matching contact found")
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
            
        self.clear_fields()

    def clear_fields(self):
        self.Name.delete(0, tk.END)
        self.Email.delete(0, tk.END)
        self.Phone.delete(0, tk.END)
        self.Address.delete(0, tk.END)

    def show_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)


            
        mycursor.execute("SELECT Name, Phone_Number, Email, Address FROM contacts")
        rows = mycursor.fetchall()

        for row in rows:
            self.tree.insert("", tk.END, values=row)


if __name__ == '__main__':
    ButEntHnd()
