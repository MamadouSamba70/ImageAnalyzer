from PIL import ImageStat

def analyser_image(image):
    stats = ImageStat.Stat(image.convert("L"))
    moyenne = stats.mean[0]
    
    if moyenne < 70:
        return "Anomalies détectées : zones trop sombres"
    elif moyenne > 180:
        return "Anomalies détectées : zones trop claires"
    else:
        return "Aucune anomalie détectée"
