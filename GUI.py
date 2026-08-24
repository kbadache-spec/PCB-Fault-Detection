import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import PCB_Image_processing as PCBIMG

# The GUI initially shows a welcome message until a file is selected.
first_time = True


def get_file() :
    global file_path, first_time
    file_path = filedialog.askopenfilename(
        title="Import an image (.png, .jpeg ...etc)",
        filetypes=[
            ("PNG files", "*.png"),
            ("JPEG files", "*.jpeg *.jpg *.jpe"),
            ("webP files", "*.webp"),
        ],
    )
    if file_path:
        first_time = False
        ending_frame.pack_forget()

        Pil_image = Image.open(file_path)

        Pil_image.thumbnail((640, 640))
        tk_image = ImageTk.PhotoImage(Pil_image)

        Image_placeholder.config(image = tk_image)
        Image_placeholder.image = tk_image

        confirmation_frame.pack()


def check_answer() :
    confirmation_frame.pack_forget()
    if yes.get() == 1 :
        wait_label.config(text = "Please wait while your image is being processed ...")
        wait_label.pack()
        window.update_idletasks()
        error, CV2Image, num_defects = PCBIMG.process(file_path)
        wait_label.pack_forget()
        if error is None :
            Pil_image = Image.fromarray(CV2Image)
            Pil_image.thumbnail((900, 600))
            tk_image = ImageTk.PhotoImage(Pil_image)
            ending_label.config(text = f"Found {num_defects} defects in this PCB")
            Image_placeholder.config(image = tk_image)
            Image_placeholder.image = tk_image
            ending_frame.pack()
        else:
            Image_placeholder.config(image = None)
            Image_placeholder.image = None
            ending_label.config(text = error, fg = "red")
            ending_frame.pack()
    else :
        return


# Create the main application window and UI elements.
window = tk.Tk()
yes = tk.IntVar()
window.title("PCB Fault Detection Program")
window.geometry("1000x720")
welcome_text = "Welcome to the PCB Fault Detector program\n Upload an image of a PCB,\n and let the model check for any faults (eg. short circuits, mouse bites...etc) in it"
confirmation_frame = tk.Frame(window)
ending_frame = tk.Frame(window)
ending_label = tk.Label(ending_frame)
confirmation_label = tk.Label(confirmation_frame, text="Are you sure you want to upload this image?")
upload_button = tk.Button(window,text = "upload image", command = get_file)
Image_placeholder = tk.Label(window)
if first_time == True:
    Image_placeholder.config(text = welcome_text, fg = "green")
else :
    Image_placeholder.config(text = None)
Image_placeholder.pack(fill="both", expand=True)
Yes_button = tk.Radiobutton(confirmation_frame, text = "Yes", variable = yes, value = 1, command = check_answer)
No_button = tk.Radiobutton(confirmation_frame, text = "No", variable = yes, value = 0, command = check_answer)
wait_label = tk.Label(window, text = "Please wait while your image is being processed ...")
upload_button.pack()
confirmation_label.pack()
Yes_button.pack(side="left")
No_button.pack(side="left")
ending_label.pack()
window.mainloop()