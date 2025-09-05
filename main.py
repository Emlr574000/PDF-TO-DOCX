from pdf2docx import Converter
import tkinter as tk
from tkinter import filedialog, Button


sec_dosya=None
kaydet_dosya=None

def dosyaSec():
    global sec_dosya
    sec_dosya = filedialog.askopenfilename(defaultextension=".pdf", filetypes=(("PDF files", "*.pdf"),("all files", "*.*")))

def dosyaKaydet():
    global kaydet_dosya
    kaydet_dosya=filedialog.asksaveasfilename(defaultextension=".docx",filetypes=(("docx files", "*.docx"),("all files", "*.*")))

def donustur():
    if (sec_dosya != None and kaydet_dosya != None):
        cv = Converter(sec_dosya)
        cv.convert(kaydet_dosya)
        cv.close()
        print("Dönüştürme Tamamlandı.")
    else:
        print("Dönüştürülemedi.")


dosya=tk.Tk()
dosya.geometry("400x300")
dosya.title("PDF to DOCX Converter")
button_sec=Button(text="Select PDF",command=dosyaSec)
button_sec.pack(pady=20)
button_donustur=Button(text="to Where?",command=dosyaKaydet)
button_donustur.pack(pady=20)
button_donustur=Button(text="Convert",command=donustur)
button_donustur.pack(pady=20)


dosya.mainloop()