import tkinter as tk

root = tk.Tk()
root.title("GUESS THE WORD GAME!")
root.geometry("500x500")
root.configure(bg="black")
secret_word = "apple"
attempts = 3

welcome = tk.Label(
    root,
    text = "WELCOME TO THE GUESS WORD GAME",
    font = ("Arial", 25, "bold"),
    bg="black",
    fg="red"
)

welcome.pack(pady=50)

photo = tk.PhotoImage(file="assets/welcome.new.png")

image_label = tk.Label(
    root,
    image=photo,
    bg="black"
)

image_label.pack(pady=10)

def start_game():
    welcome.pack_forget()
    image_label.pack_forget()
    start_button.pack_forget()

    game_title = tk.Label(
        root,
        text="GUESS THE WORD",
        font=("Arial", 25, "bold"),
        bg="black",
        fg="white"
    )
    game_title.pack(pady=30)

    hint = tk.Label(
    root,
    text="Hint: A fruit that keeps the doctor away",
    font=("Arial", 14),
    bg="black",
    fg="white"
)

    hint.pack(pady=20)

    guess_entry = tk.Entry(
    root,
    font=("Arial", 16),
    width=20
)

    guess_entry.pack(pady=10)
    result_label = tk.Label(
        root,
        text="",
        font=("Arial", 16, "bold"),
        bg="black",
        fg="yellow"
    )
    result_label.pack(pady=10)
    attempts_label = tk.Label(
        root,
        text="Attempts left: 3",
        font=("Arial", 14),
        bg="black",
        fg="white"
    )
    attempts_label.pack(pady=5)


    def check_guess(event=None):
        global attempts

        guess = guess_entry.get().strip().lower()

        if guess == "":
            result_label.config(text="Please type a word!", fg="orange")
            return

        if guess == secret_word:
            result_label.config(text="Correct! You win!", fg="lightgreen")
            guess_entry.config(state="disabled")
        else:
            attempts -= 1
            attempts_label.config(text=f"Attempts left: {attempts}")
            guess_entry.delete(0, tk.END)

            if attempts == 0:
                result_label.config(text=f"Game over! Word was {secret_word.upper()}", fg="red")
                guess_entry.config(state="disabled")
            else:
                result_label.config(text="Wrong! Try again.", fg="red")
    check_guess()

    submit_button = tk.Button(
        root,
        text="SUBMIT",
        font=("Arial", 14, "bold"),
        bg="blue",
        fg="white",
        command=check_guess
    )
    submit_button.pack(pady=10)

    root.bind("<Return>", check_guess)



start_button =tk.Button(
    root,
    text="START BUTTON",
    font=("arial",16,"bold"),
    bg="Green",
    fg="white",
    command=start_game
)


start_button.pack(pady=50)


root.mainloop()