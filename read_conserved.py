from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio import SeqIO
import gffutils
import shutil
import gzip
import json
import os
import subprocess
import math

def get_clustal_symbol_line(file_path):
    symbol_chunks = []

    def is_symbol_line(line):
        # Consensus lines contain only spaces and * : .
        allowed = set(" *:.")
        return line.strip() and set(line.rstrip("\n")).issubset(allowed)

    with open(file_path, "r") as f:
        for line in f:
            if line.startswith("CLUSTAL") or line.startswith("MUSCLE"):
                continue

            if is_symbol_line(line):
                # Skip the first 20 characters (alignment name column)
                symbol_chunks.append(line[20:].rstrip("\n"))

    return "".join(symbol_chunks)

# Example usage
symbols = get_clustal_symbol_line("p53_ClustalW.txt")
print(symbols)

conserved=[]
VIP=0
for n in range(1,len(symbols)+1):

    if symbols[n-1]=="*":
        conserved.append(n)

        if n>=102 and n<=292:
            VIP+=1

print (conserved)
print (len(conserved))
print (VIP)
