
# Overview

The main goals are:
- Construction of a complete proteome from genome assemblies
- Functional annotation using UniProt and DIAMOND
- Retrieval of predicted 3D structures from AlphaFold DB
- Evaluation of structural confidence using pLDDT scores
- Preparation for KEGG pathway analysis

---

# Data acquisition

## 1. Proteome download via UniProt FTP

The reference proteome for *Aureobasidium pullulans* (Proteome ID: UP001341245) was obtained from UniProt.

The dataset was accessed via:

https://ftp.uniprot.org/pub/databases/uniprot/current_release/knowledgebase/reference_proteomes/README

From this page, the FTP location was identified:

https://ftp.uniprot.org/pub/databases/uniprot/current_release/knowledgebase/reference_proteomes/Eukaryota/

The file downloaded was:
UP001341245_5580.fasta.gz


## What is FTP?

FTP (File Transfer Protocol) is a standard network protocol used to transfer large biological datasets from remote servers. In bioinformatics, FTP servers are commonly used to distribute genome and proteome files efficiently without browser limitations.

The UniProt FTP server provides bulk downloadable reference proteomes, which are essential for large-scale computational analysis.

---

# Workflow

## 1. Proteome construction
- Downloaded reference proteome from UniProt FTP
- Extracted protein sequences in FASTA format

## 2. Functional annotation
- DIAMOND BLASTP was used to map predicted proteins against UniProt database
- Output used to extract UniProt identifiers

## 3. AlphaFold structure retrieval
- UniProt IDs were mapped to AlphaFold DB entries
- 3D structures were downloaded using AlphaFold file API

## 4. Quality filtering
- Protein structures were evaluated using pLDDT scores
- Scores were extracted from PDB B-factor fields
- Only high-confidence structures (pLDDT ≥ 70) were retained

---

# Results

- Total proteins analyzed: 9051
- AlphaFold structures retrieved: 45
- All structures showed high confidence (pLDDT ≥ 70)

---

# Tools used

- DIAMOND
- AlphaFold DB
- UniProt
- Python
- Bash scripting
