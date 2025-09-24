import tkinter as tk

# set window
window = tk.Tk()
window.title("Type Flow APP(CoreXManzoid)")
window.config(bg="#FDF6E3")  # Cream background
text_written = ""
time = 5 # time after text will dissapear.
start_countdown = False


def start_count(event=None):
    """Call the countdown function if user has start typing."""
    global start_countdown
    if not start_countdown:
        start_countdown = True
        check_text()

def check_text():
    global time, start_countdown, text_written
    text = text_area.get(1.0, tk.END)
    label2.config(text=f"Text will delete in {time}s.")
    # Check if user has typed new words. than after one check again.
    if len(text) > len(text_written):
        time = 5
        text_written = text
        window.after(1000, check_text)
    # check if countown dropped to zero then reset everything.
    elif time == 0:
        time = 5
        text_area.delete(1.0, tk.END)
        label2.config(text="Start typing to continue.")
        start_countdown = False
        text_written = ""
    # check if user doesn't have typed new words than reduced time by 1 sec.
    else:
        time -= 1
        window.after(1000, check_text)

#-----------------------------------GUI Setup--------------------------------------------#
label = tk.Label(text="Type Flow", font=("Helvetica", 24, "bold"), bg="#FDF6E3", fg="#5DADE2")  # Sky Blue text
label.grid(row=0, column=0, columnspan=2, pady=10)

label2 = tk.Label(text="Powered By CoreXManzoid", font=("Helvetica", 14), bg="#FDF6E3", fg="#333333")  # Dark grey text
label2.grid(row=1, column=0, columnspan=2, pady=10)

text_area = tk.Text(window, height=10, width=50, font=("Helvetica", 14), bg="#E6E6FA", fg="#333333")  # Lavender background
text_area.grid(row=2, column=0, columnspan=2, padx=10, pady=10)
text_area.focus()

# start checking if user start typing.
window.bind('<KeyPress>', start_count)

window.mainloop()