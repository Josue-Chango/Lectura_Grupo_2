import json

nb = json.load(open(r"notebooks\analisis_seguridad_pichincha_def.ipynb", encoding="utf-8"))
with open("_nb_revisado.txt", "w", encoding="utf-8") as f:
    for i, c in enumerate(nb["cells"]):
        src = "".join(c["source"])
        f.write(f"========== CELDA {i} [{c['cell_type']}] ==========\n")
        f.write(src)
        f.write("\n\n")
print("ok")
