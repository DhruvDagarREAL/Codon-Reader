from Bio.Seq import Seq
from Bio.SeqUtils.ProtParam import ProteinAnalysis
#(can you skip this?)lib-imp cant skip,like you can but that will be hard coded not real like print that and then that
print('''try puting these
1. AUGGCCAUGGCGCCCAGAACUGAGAUCAAUAGUACCCGUAUUAACGGGUGA
2. AUGGGCAUUGUGGAACAAUGCUGUACCAGCAUCUGCUCCCUCUACCAGCUGGAGAACUACUGCAACUAG
3. AUGGAUGAUGAUGAGGAAGAUGAUGAGGAUUGA
4. AUGAAAAAGAAGAAGCGUCGUCGUAAAAAGUAA
5. AUGCCUCCUCCUUCUUCUUCUCCUCCUUCUUGA
''')
#optional it is

sequence=input("enter: ").strip().upper()
#(can you skip this?)input-yes,you can skip this so you need to do that in code only

#strip:remves spaces by user
#upper: convert lowercase(a) into uppercase(A)

mrna = Seq(sequence)
#biology: Seq divides the 51 RNA into 17 or like sequence it 
chain=mrna.translate(to_stop=True)
protein_str=str(chain)
#converts to normal again like normal string
analysed=ProteinAnalysis(protein_str)
#has like all biochemicall formulas ready when user types
weight = analysed.molecular_weight()
#every ammino acid has a chemical mass 
point = analysed.isoelectric_point()

instability = analysed.instability_index()
amino_acids = analysed.count_amino_acids()




#it reads(translate) using Standerd genetic code 
#we use "to_stop=True" as Biophyton(the lib we are using)translates stop condon into an "*" and keep going if there are more 
# all printing here-to show user
print("mRNA sequence:", sequence)
print("Protein chain:", chain)
print("molecular weight:",weight," Da")#Da is the si unit
print("isoelectric Index: ",point)
print("ammino acid count:", amino_acids)
print("instability index: ", instability)
