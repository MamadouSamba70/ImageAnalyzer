import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
from analyse.detection import analyser_image
from rapports.generate_pdf import generer_rapport_pdf
import os
from datetime import datetime

image_chargee = None
resultat_analyse = None

def charger_image():
    global image_chargee
    chemin = filedialog.askopenfilename(
        title="Choisir une image",
        filetypes=[("Images", "*.jpg *.png")]
    )
    if chemin:
        image_chargee = Image.open(chemin)
        messagebox.showinfo("Image chargée", "L'image a été chargée avec succès.")

def analyser():
    global image_chargee, resultat_analyse
    if image_chargee is None:
        messagebox.showerror("Erreur", "Veuillez charger une image d'abord.")
        return
    
    resultat_analyse = analyser_image(image_chargee)
    messagebox.showinfo("Analyse terminée", f"Résultat : {resultat_analyse}")

def exporter_pdf():
    if resultat_analyse is None:
        messagebox.showerror("Erreur", "Veuillez analyser une image d'abord.")
        return
    
    nom = f"rapport_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    chemin_pdf = os.path.join("output", nom)

    generer_rapport_pdf(chemin_pdf, image_chargee, resultat_analyse)
    messagebox.showinfo("PDF généré", f"Le PDF a été enregistré dans : {chemin_pdf}")

# Interface Tkinter
root = tk.Tk()
root.title("Analyse d'image - Prototype")
root.geometry("350x200")

tk.Button(root, text="📁 Charger une image", command=charger_image).pack(pady=5)
tk.Button(root, text="🔍 Analyser l'image", command=analyser).pack(pady=5)
tk.Button(root, text="📄 Exporter en PDF", command=exporter_pdf).pack(pady=5)

root.mainloop()
