import tkinter as tk
from random import shuffle, choice

def password_creator():
    
    alphabets_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    alphabets_lower = "abcdefghijklmnopqrstuvwxyz"
    numbers = "1234567890"
    special_chars = "!@#$%^&*()<.][}{|/"

    password_list = []
    
    for i in range(3):
        password_list.append(choice(alphabets_upper))
        password_list.append(choice(alphabets_lower))
        password_list.append(choice(numbers))
        password_list.append(choice(special_chars))

    shuffle(password_list)

    final_password = "".join(password_list)
    
    print(f"Generated Password: {final_password}")
    Entery_3.insert(0,final_password)
    

def password_saving():
    Website=Entery_1.get()
    Email = Entery_2.get()
    Password = Entery_3.get()
    with open('password_saving.txt','a',encoding='utf-8')as f:
        f.write(f"{Website} | {Email} | {Password}\n")
    Entery_1.delete(0, tk.END)
    Entery_3.delete(0, tk.END)
    Entery_2.delete(0,tk.END)
screen=tk.Tk()

#screen.minsize(300,300) optinal if you want otherwise tkinter handle it
screen.title('Password Manager')
logo_img = tk.PhotoImage(file="logo.png")
my_pass_canva=tk.Canvas(width=220,height=220)
my_pass_canva.grid(row=0,column=1,pady=20)
my_pass_canva.create_image(100,100,image=logo_img)

lable_1=tk.Label(text="Website:")
lable_1.grid(row=1,column=0,padx=10,pady=10)

lable_2=tk.Label(text="Email/Username:")
lable_2.grid(row=2,column=0,padx=10,pady=10)

lable_3=tk.Label(text="Password:")
lable_3.grid(row=3,column=0,padx=10,pady=10)

Entery_1=tk.Entry(width=35)
Entery_1.grid(row=1,column=1,columnspan=2,padx=10,pady=10)

Entery_2=tk.Entry(width=35)
Entery_2.grid(row=2,column=1,columnspan=2,padx=10,pady=10)

Entery_3=tk.Entry(width=30)
Entery_3.grid(row=3,column=1,columnspan=2,padx=10,pady=10)

button_1=tk.Button(text="Generate Password",command=password_creator)
button_1.grid(row=3,column=3,padx=10,pady=10)

button_2=tk.Button(text="Add",width=36,command=password_saving)
button_2.grid(row=4,column=1,padx=10,pady=10,columnspan=2)




screen.mainloop()