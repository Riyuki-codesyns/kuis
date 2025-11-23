#module import
import webbrowser
import pyttsx3
import threading
import time

#external libraries
import customtkinter as ctk
from customtkinter import CTkImage
from PIL import Image

#local import
from menu import Menu
from tema.matematika import Mtk
from tema.ipsXsejarah import IXS
from tema.teknologi import Tech
from tema.astronomi import Astronomi

class Main(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Kuis Game")
        self.geometry("360x720")
        self.configure(fg_color="#1E201E")
        
        self.menu_page = Menu(self)
        self.mtk_page = Mtk(self)
        self.IXS_page = IXS(self)
        self.Tech_page = Tech(self)
        self.Astronomi_page = Astronomi(self)
        
        self.home_frame = ctk.CTkFrame(self)
        self.home_frame.pack(fill="both", expand=True)
        
        engine = pyttsx3.init()
        voices = engine.getProperty("voices")
        engine.setProperty("voice", voices[1].id)
        
        def speak(text, delay=0):
            def run():
                if delay > 0:
                    time.sleep(delay)
                engine.say(text)
                engine.runAndWait()
            threading.Thread(target=run, daemon=True).start()

        #Welcome Text
        ctk.CTkLabel(self.home_frame, text="Welcome To  Kuis Game", font=("Times New Roman", 25, "bold", "underline"), pady=60, padx=20, text_color=("#ECDFCC")).pack()
        speak("Welcome to Kuis game", delay=0.5)

        #Images 1
        img = CTkImage(dark_image=Image.open("images/img1.png"), size=(100, 200))
        ctk.CTkLabel(self.home_frame, image=img, text="").pack()

        #Button Play
        def menu():
            engine.say("Let's play the game")
            self.menu_page.pack(fill="both", expand=True)
            self.home_frame.pack_forget()
                
        ctk.CTkButton(self.home_frame, text=("Play!"), border_width=2, height=20, font=("roboto", 20, "bold"), fg_color=("#697565"), text_color=("#ECDFCC"), hover_color=("#3C3D37"), hover=(True), cursor=("hand2"), command=menu).pack(padx=30)

        #Directed
        ctk.CTkLabel(self.home_frame, text=("Created By Charles..."), font=("roboto", 12, "bold")).place(rely=0.90, relx=0.02, anchor="sw")

        #Feedback
        def wa_button():
            Phone_Number = "085222689501"
            text = "Silahkan masukkan feedback anda"
            
            url = f"https://wa.me/{Phone_Number}?text={text}"
            webbrowser.open_new_tab(url)
                
        img2 = CTkImage(dark_image=Image.open("images/wa.png"), size=(20, 20))
        ctk.CTkButton(self.home_frame, image=img2, text=("WhatApp"), font=("roboto", 12, "italic"), hover_color=("#3C3D37"), command=wa_button).place(rely=0.90, relx=0.98, anchor="se")
        

if __name__ == "__main__":
    app = Main()
    app.mainloop()