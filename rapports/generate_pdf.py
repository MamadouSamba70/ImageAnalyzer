from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

def generer_rapport_pdf(chemin, image, resultat):
    c = canvas.Canvas(chemin, pagesize=A4)

    # Titre
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, 800, "Rapport d'analyse d'image")
    c.line(50, 790, 550, 790)

    # Infos
    c.setFont("Helvetica", 12)
    c.drawString(50, 760, f"Date : {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    c.drawString(50, 740, f"Résultat de l'analyse : {resultat}")

    # Sauvegarder l'image temporairement
    temp_path = "temp_image.jpg"
    image.save(temp_path)

    # Insérer l'image
    c.drawImage(temp_path, 50, 420, width=300, height=300)

    # Conclusion
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 380, "Conclusion")

    c.setFont("Helvetica", 12)
    c.drawString(50, 360, "Analyse réalisée avec un algorithme simple de détection.")
    
    c.save()
