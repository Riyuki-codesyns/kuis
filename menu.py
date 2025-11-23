#module import
import webbrowser
import pyttsx3

#external libraries
import customtkinter as ctk
from customtkinter import CTkImage
from PIL import Image

#local import
from tema.matematika import Mtk
from tema.ipsXsejarah import IXS
from tema.teknologi import Tech
from tema.astronomi import Astronomi

class Menu(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#1E201E")
        
        engine = pyttsx3.init()
        voices = engine.getProperty("voices")
        engine.setProperty("voice", voices[1].id)
        
        button = ctk.CTkButton
        label = ctk.CTkLabel
        
        #Menu Text
        label(self, text=("Menu"), font=("times new roman", 25, "bold", "underline")).pack(pady=30)
        
        #Button choice
        
        def mtk():
            engine.say("Mathematic")
            self.master.mtk_page.pack(fill=("both"), expand=True)
            self.pack_forget()
            
        def IXS():
            engine.say("IPS and Historical")
            self.master.IXS_page.pack(fill=("both"), expand=True)
            self.pack_forget()
            
        def Tech():
            engine.say("Technologi")
            self.master.Tech_page.pack(fill=("both"), expand=True)
            self.pack_forget()
            
        def Astronomi():
            engine.say("Astronomi")
            self.master.Astronomi_page.pack(fill=("both"), expand=True)
            self.pack_forget()
        
        
        button(self, text=("IPS X Sejarah"), font=("roboto", 15), text_color=("#ECDFCC"), fg_color=('#697565'), hover_color=("#3C3D37"), cursor=("hand2"), command=IXS).pack(pady=20)
        
        button(self, text=("Matematika"), font=("roboto", 15), text_color=("#ECDFCC"), fg_color=('#697565'), hover_color=("#3C3D37"), cursor=("hand2"), command=mtk).pack(pady=20)
        
        button(self, text=("Teknologi"), font=("roboto", 15), text_color=("#ECDFCC"), fg_color=('#697565'), hover_color=("#3C3D37"), cursor=("hand2"), command=Tech).pack(pady=20)
        
        button(self, text=("Astronomi"), font=("roboto", 15), text_color=("#ECDFCC"), fg_color=('#697565'), hover_color=("#3C3D37"), cursor=("hand2"), command=Astronomi).pack(pady=20)
        
        #Directed
        ctk.CTkLabel(self, text=("Created By Charles..."), font=("roboto", 12, "bold")).place(rely=0.90, relx=0.02, anchor="sw")

        #Feedback
        def wa_button():
            Phone_Number = "085222689501"
            text = "Silahkan masukkan feedback anda"
            
            url = f"https://wa.me/{Phone_Number}?text={text}"
            webbrowser.open_new_tab(url)
                    
        img2 = CTkImage(dark_image=Image.open("images/wa.png"), size=(20, 20))
        ctk.CTkButton(self, image=img2, text=("WhatApp"), font=("roboto", 12, "italic"), hover_color=("#3C3D37"), cursor=("hand2"), command=wa_button).place(rely=0.90, relx=0.98, anchor="se")
        
        #back button
        def back_to_main():
            self.master.home_frame.pack(fill=("both"), expand=True)
            self.pack_forget()
            
        back = ctk.CTkButton(self, text="Back", font=("roboto", 13, "italic"), width=50, command=back_to_main)
        back.place(relx=0.03, rely=0.05)
        
        engine.runAndWait()