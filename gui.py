import tkinter as tk
from main import WebAuto

class App:
    def __init__(self,root):
        self.root = root
        self.root.title("Web Automation GUI")

        #login frame
        self.login_frame = tk.Frame(self.root)
        self.login_frame.pack(padx=10, pady=10)

        #login widgets
        tk.Label(self.login_frame, text = "Username").grid(row = 0, column = 0, sticky = "w")
        self.entry_username = (tk.Entry(self.login_frame))
        self.entry_username.grid(row = 0, column = 1, sticky = "ew")

        tk.Label(self.login_frame, text = "Password").grid(row = 1, column = 0, sticky = "w")
        self.entry_password = (tk.Entry(self.login_frame))
        self.entry_password.grid(row = 1, column = 1, sticky = "ew")

        #form submission frame
        self.form_frame = tk.Frame(self.root)
        self.form_frame.pack(padx=10, pady=10)

        #form submission widgets
        tk.Label(self.form_frame, text = "Full Name").grid(row = 0, column = 0, sticky = "w")
        self.entry_name = (tk.Entry(self.form_frame))
        self.entry_name.grid(row = 0, column = 1, sticky = "ew")

        tk.Label(self.form_frame, text = "Email").grid(row = 1, column = 0, sticky = "w")
        self.entry_email = tk.Entry(self.form_frame)
        self.entry_email.grid(row = 1, column = 1, sticky = "ew")

        tk.Label(self.form_frame, text = "Current Address").grid(row = 2, column = 0, sticky = "w")
        self.entry_c_address = (tk.Entry(self.form_frame))
        self.entry_c_address.grid(row = 2, column = 1, sticky = "ew")

        tk.Label(self.form_frame, text = "Permanent Address").grid(row = 3, column = 0, sticky = "w")
        self.entry_p_address = (tk.Entry(self.form_frame))
        self.entry_p_address.grid(row = 3, column = 1, sticky = "ew")

        #buttons frame
        self.button_frame = tk.Frame(self.root)
        self.button_frame.pack(padx = 10, pady = 10)

        #buttons
        tk.Button(self.button_frame, text = "Submit", command = self.submit_data).grid(row=0, column = 0, padx=5)
        tk.Button(self.button_frame, text="close Browser", command = self.close_browser).grid(row=0, column = 1, padx=5)


    def submit_data(self):
        #log into the site and submits data entered by the user
        username = self.entry_username.get()
        password = self.entry_password.get()
        full_name = self.entry_name.get()
        email = self.entry_email.get()
        c_address =self.entry_c_address.get()
        p_address = self.entry_p_address.get()

        self.web_auto = WebAuto()
        self.web_auto.login(username, password)
        self.web_auto.fill_text_fields(name= full_name,
                                  email= email,
                                  c_address= c_address,
                                  p_address= p_address)



    def close_browser(self):
        #close web browser
        self.web_auto.close()



root = tk.Tk()
app = App(root)
root.mainloop()
#password: Password!123
#user: seanpryde