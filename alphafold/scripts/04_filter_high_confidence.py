input_file = "results/alphafold/plddt_scores.tsv"
output_file = "results/alphafold/high_confidence.tsv"

threshold = 70.0

with open(input_file) as f, open(output_file, "w") as out:

    for line in f:
        parts = line.strip().split("\t")

        protein = parts[0]
        score = float(parts[1])

        if score >= threshold:
            out.write(f"{protein}\t{score}\n")

print("DONE")
