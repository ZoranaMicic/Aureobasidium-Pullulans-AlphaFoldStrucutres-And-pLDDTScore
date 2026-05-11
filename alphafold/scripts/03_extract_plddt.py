import os

pdb_dir = "results/alphafold/pdb"

results = []

for file in os.listdir(pdb_dir):
    if not file.endswith(".pdb"):
        continue

    path = os.path.join(pdb_dir, file)

    scores = []

    with open(path) as f:
        for line in f:
            if line.startswith("ATOM"):
                try:
                    bfactor = float(line[60:66])
                    scores.append(bfactor)
                except:
                    pass

    if scores:
        avg = sum(scores) / len(scores)
        results.append((file, avg))

# sort by confidence
results.sort(key=lambda x: x[1], reverse=True)

# save
with open("results/alphafold/plddt_scores.tsv", "w") as out:
    for r in results:
        out.write(f"{r[0]}\t{r[1]:.2f}\n")

print("DONE")
