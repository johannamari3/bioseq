# bioseq
bioinformatics algorithms in python; sequence analysis, ORF finding, pairwise alignment

### melting temperature (Wallace rule)

estimates the melting temperature of short (<14 nucleotides) primers

formula: 2 * (A+T) + 4 * (C+G)

G and C pairs contribute more because they have three hydrogen bonds instead of two

```bash
python sequence.py
# enter the sequence: ATCG
# melting temperature of ATCG is 12 °C
```