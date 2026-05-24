import json
with open("shaheer_sft_notebook.ipynb") as f:
    nb = json.load(f)
cells = nb["cells"]
print("Total cells:", len(cells))
for i, c in enumerate(cells):
    src = "".join(c["source"])[:60].replace("\n", " ")
    print(str(i+1).rjust(2) + ". " + c["cell_type"][:4] + " | " + src)
