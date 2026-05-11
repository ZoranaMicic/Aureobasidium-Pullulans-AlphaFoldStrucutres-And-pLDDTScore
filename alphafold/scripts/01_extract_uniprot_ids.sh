#!/bin/bash

# Extract UniProt accession IDs from DIAMOND output

cut -f2 ../results/diamond/diamond_matches.tsv | \
cut -d "|" -f2 | \
sort | uniq > ../results/alphafold/uniprot_ids.txt

echo "Unique UniProt IDs extracted."
