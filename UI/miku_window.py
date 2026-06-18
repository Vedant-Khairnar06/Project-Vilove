import threading
import tkinter as tk
from PIL import Image, ImageTk
import math


class MikuWindow:

    def __init__(self, avatar, listen_callback):

        self.avatar = avatar

        self.float_time = 0

        self.root = tk.Tk()

        self.root.overrideredirect(
            True
        )

        self.listen_callback = (
            listen_callback
        )

        self.root.attributes(
            "-topmost",
            True
        )

        bg_color = "#3f1c44"

        self.root.configure(
            bg=bg_color
        )

        self.root.wm_attributes(
            "-transparentcolor",
            bg_color
        )

        screen_width = (
            self.root.winfo_screenwidth()
        )

        screen_height = (
            self.root.winfo_screenheight()
        )

        x = screen_width - 500
        y = screen_height - 900

        self.root.geometry(
            f"+{x}+{y}"
        )

        self.root.title("Project Miku")
        self.root.geometry("600x1000")

        self.base_x = 300
        self.base_y = 400

        # -----------------------------
        # Load Emotion Images
        # -----------------------------

        self.images = {}

        emotions = [
            "idle",
            "blink",
            "happy",
            "thinking",
            "sad",
            "surprised",
            "talking",
            "talking2"
        ]

        for emotion in emotions:

            image = Image.open(
                f"Assets\\Vilove/{emotion}.png"
            )

            image = image.resize(
                (450, 675),
                Image.LANCZOS
            )

            self.images[emotion] = ImageTk.PhotoImage(
                image
            )

        # -----------------------------
        # Avatar Image
        # -----------------------------

        self.canvas = tk.Canvas(
            self.root,
            width=600,
            height=800,
            highlightthickness=0
        )

        self.canvas.pack(
            pady=10
        )

        self.canvas.configure(
            bg=bg_color
        )

        self.avatar_image = self.canvas.create_image(
            self.base_x,
            self.base_y,
            image=self.images["idle"]
        )

        # -----------------------------
        # Drag Support
        # -----------------------------

        self.canvas.bind(
            "<Button-1>",
            self.start_drag
        )

        self.canvas.bind(
            "<B1-Motion>",
            self.drag
        )

        self.canvas.bind(
            "<Button-3>",
            self.listen_clicked
        )

        # -----------------------------
        # Emotion Text
        # -----------------------------

        self.emotion_label = tk.Label(
            self.root,
            text="Emotion: idle",
            font=("Arial", 20)
        )

        self.emotion_label.pack(
            pady=20
        )

        self.status_label = tk.Label(
            self.root,
            text="Status: Idle",
            font=("Arial", 16)
        )

        self.status_label.pack(
            pady=10
        )

        # Animation

        self.float_offset = 0

        self.float_direction = 1

        import random

        self.is_blinking = False

        self.blink_timer = random.randint(
            3000,
            7000
        )

    def update_avatar(self):

        current_emotion = (
            self.avatar.get_emotion()
        )

        # Update text

        self.emotion_label.config(
            text=f"Emotion: {current_emotion}"
        )

        current_status = (
            self.avatar.get_status()
        )

        self.status_label.config(
            text=f"Status: {current_status}"
        )

        # Update image

        if (
            current_emotion in self.images
            and not self.is_blinking
        ):

            self.canvas.itemconfig(
                self.avatar_image,
                image=self.images[current_emotion]
            )
        # Run again after 100 ms

        self.root.after(
            100,
            self.update_avatar
        )



    def run(self):

        self.update_avatar()

        self.animate_avatar()

        self.schedule_blink()

        self.root.mainloop()

    def animate_avatar(self):

       self.float_time += 0.05

       y_offset = math.sin(
           self.float_time
       ) * 8

       self.canvas.coords(
           self.avatar_image,
           self.base_x,
           self.base_y + y_offset
       )

       self.root.after(
           50,
           self.animate_avatar
       )

    def blink(self):

        print("BLINK!")

        current_emotion = (
            self.avatar.get_emotion()
        )

        if current_emotion != "sleeping":

            self.is_blinking = True

            self.canvas.itemconfig(
                self.avatar_image,
                image=self.images["blink"]
            )

            self.root.after(
                120,
                self.end_blink
            )

        else:

            self.schedule_blink()

    def end_blink(self):

        self.is_blinking = False

        self.canvas.itemconfig(
            self.avatar_image,
            image=self.images["idle"]
        )

        self.schedule_blink()

    def schedule_blink(self):

        import random

        delay = random.randint(
            3000,
            7000
        )

        self.root.after(
            delay,
            self.blink
        )

    def start_drag(
        self,
        event
    ):

        self.drag_x = event.x
        self.drag_y = event.y

    def drag(
        self,
        event
    ):

        x = (
            self.root.winfo_x()
            + event.x
            - self.drag_x
        )

        y = (
            self.root.winfo_y()
            + event.y
            - self.drag_y
        )

        self.root.geometry(
            f"+{x}+{y}"
        )

    def listen_clicked(
        self,
        event
    ):

        print(
            "\n[VILOVE] Listen Requested"
        )

        threading.Thread(
            target=self.listen_callback,
            daemon=True
        ).start()