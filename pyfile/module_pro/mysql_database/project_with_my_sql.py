from tkinter import *
import mysql.connector
from tkinter import messagebox

# MySQL Insert Function
def insertToMySQL(first, last, gender, birth, email_val, phone_val, city_val, state_val, zip_val):
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',           # Change this if different
            password='',   # Change to your MySQL password
            database='formDB'      # Ensure this DB exists
        )
        cursor = conn.cursor()
        query = """
        INSERT INTO Users (FirstName, LastName, Gender, DOB, Email, Phone, City, State, ZipCode)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        gender_val = 'M' if gender == 1 else 'F' if gender == 2 else 'N'

        cursor.execute(query, (first, last, gender_val, birth, email_val, phone_val, city_val, state_val, zip_val))
        conn.commit()
        cursor.close()
        conn.close()
        messagebox.showinfo("Success", "Data inserted successfully into MySQL!")
    except Exception as e:
        messagebox.showerror("Database Error", str(e))


# Submit Button Callback
def saveToFile():
    saveFirstName = firstNameEntry.get()
    saveLastName = lastNameEntry.get()
    saveGender = gender.get()
    saveEmail = emailEntry.get()
    savePhone = phoneEntry.get()
    saveBirth = birthEntry.get()
    saveCity = cityEntry.get()
    saveState = stateEntry.get()
    saveZip = zipEntry.get()

    insertToMySQL(saveFirstName, saveLastName, saveGender, saveBirth, saveEmail, savePhone, saveCity, saveState, saveZip)

    # Clear fields
    firstNameEntry.delete(0, END)
    lastNameEntry.delete(0, END)
    male.deselect()
    female.deselect()
    no.select()
    emailEntry.delete(0, END)
    phoneEntry.delete(0, END)
    cityEntry.delete(0, END)
    stateEntry.delete(0, END)
    birthEntry.delete(0, END)
    zipEntry.delete(0, END)


# GUI Window
root = Tk()
root.geometry("300x400")
root.title("User Form")

# Labels
Label(root, text='First Name:', fg='violet').grid(row=0, sticky='E')
Label(root, text='Last Name:', fg='indigo').grid(row=1, sticky='E')
Label(root, text='Gender:', fg='red').grid(row=2, sticky='E')
Label(root, text='Date of Birth:\n(dd/mm/yyyy)', fg='blue').grid(row=3, sticky='E')
Label(root, text='Email:', fg='green').grid(row=4, sticky='E')
Label(root, text='Phone No:', fg='magenta').grid(row=5, sticky='E')
Label(root, text='City:', fg='cyan').grid(row=6, sticky='E')
Label(root, text='State:', fg='brown').grid(row=7, sticky='E')
Label(root, text='Zip Code:', fg='olive').grid(row=8, sticky='E')

# Entry Fields
firstNameEntry = Entry(root)
lastNameEntry = Entry(root)
birthEntry = Entry(root)
emailEntry = Entry(root)
phoneEntry = Entry(root)
cityEntry = Entry(root)
stateEntry = Entry(root)
zipEntry = Entry(root)

firstNameEntry.grid(row=0, column=1)
lastNameEntry.grid(row=1, column=1)
birthEntry.grid(row=3, column=1)
emailEntry.grid(row=4, column=1)
phoneEntry.grid(row=5, column=1)
cityEntry.grid(row=6, column=1)
stateEntry.grid(row=7, column=1)
zipEntry.grid(row=8, column=1)

# Gender Radio Buttons
gender = IntVar()
male = Radiobutton(root, text='Male', variable=gender, value=1)
female = Radiobutton(root, text='Female', variable=gender, value=2)
no = Radiobutton(root, text='Prefer not to say', variable=gender, value=3)
male.grid(row=2, column=1, sticky='W')
female.grid(row=2, column=1)
no.grid(row=2, column=1, sticky='E')
no.select()

# Buttons
submitButton = Button(root, text='Submit', command=saveToFile, bg='orange', fg='black')
submitButton.place(x=60, y=330, width=150)

quitButton = Button(root, text='Quit', bg='orange', fg='black', command=root.quit)
quitButton.place(x=60, y=365, width=150)

root.mainloop()
