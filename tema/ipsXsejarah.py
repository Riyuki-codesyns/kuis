import customtkinter as ctk
import random

#local import
import sys
import os

# Tambahkan folder root ke path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from tema.soal_list import soal_ipsXsejarah


class IXS(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#1E201E")
        
        button = ctk.CTkButton
        label = ctk.CTkLabel
        
        #IXS title
        ctk.CTkLabel(self, text=("IPS X Sejarah"), font=("times new roman", 25, "bold", "underline")).pack(pady=30)
        
        # #soal
        self.soal = soal_ipsXsejarah.copy()
        random.shuffle(self.soal)
        self.index = 0
        
        tanya = ctk.CTkLabel(self, text=self.soal[self.index]["soal"], wraplength= 500, font=("roboto", 20, "bold"))
        tanya.pack()
        
        def wrap_soal(event):
            tanya.configure(wraplength=self.winfo_width() - 40)
            
        self.bind("<Configure>", wrap_soal)
        
        #jawaban input
        jawab = ctk.CTkEntry(self, font=("roboto", 12), border_color=("white"), placeholder_text=("Jawab :"), width=250)
        jawab.place(rely=0.50, relx=0.06)
        
        #function jawaban check
        def check():
            jawaban_user = jawab.get().strip().lower()
            jawaban_benar = self.soal[self.index]["jawaban"].strip().lower()
            
            #condition if answer correct and incorrect
            if jawaban_user == jawaban_benar:
                print("benar")
                self.index += 1
                if self.index < len(self.soal):
                    tanya.configure(text=self.soal[self.index]["soal"])
                    jawab.delete(0, ctk.END)
                else:
                    tanya.configure(text="🎉 Semua soal selesai!")
                    jawab.delete(0, ctk.END)
                    jawab.configure(state="disabled")
                    jawab_btn.configure(state="disabled")
            else:
                print("salah")
                self.index += 1
                if self.index < len(self.soal):
                    tanya.configure(text=self.soal[self.index]["soal"])
                    jawab.delete(0, ctk.END)
                else:
                    tanya.configure(text="Semua soal selesai!")
                    jawab.delete(0, ctk.END)
                    jawab.configure(state="disabled")
                    jawab_btn.configure(state="disabled")
                
        #button jawab
        jawab_btn = ctk.CTkButton(self, text="Jawab", font=("Roboto", 12, "bold"), command=check, width=60)
        jawab_btn.place(rely=0.50, relx=0.80)
        
        #back button
        def go_back():
            self.master.menu_page.pack(fill=("both"), expand=True)
            self.pack_forget()
            
        back = ctk.CTkButton(self, text="Back", font=("roboto", 13, "italic"), width=50, command=go_back)
        back.place(relx=0.03, rely=0.05)
        