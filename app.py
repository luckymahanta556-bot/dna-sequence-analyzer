
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="DNA Sequence Analyzer",
    page_icon="🧬",
    layout="wide"
)

# Title
st.title("🧬 DNA Sequence Analyzer")
st.write("Analyze your DNA sequence using Python.")

# DNA input
dna = st.text_area("Enter your DNA sequence:")

# Analyze button
if st.button("Analyze DNA"):

    dna = dna.upper().replace(" ", "").replace("\n", "")

    valid_bases = ["A", "T", "G", "C"]

    # Validation
    if not dna:
        st.error("Please enter a DNA sequence.")

    elif not all(base in valid_bases for base in dna):
        st.error("Invalid DNA sequence! Only A, T, G and C are allowed.")

    else:
        st.success("Valid DNA sequence!")

        # Sequence length
        length = len(dna)

        # Nucleotide counts
        a_count = dna.count("A")
        t_count = dna.count("T")
        g_count = dna.count("G")
        c_count = dna.count("C")

        # GC percentage
        gc_percentage = ((g_count + c_count) / length) * 100

        # Most common nucleotide
        counts = {
            "A": a_count,
            "T": t_count,
            "G": g_count,
            "C": c_count
        }

        maximum = max(counts.values())

        most_common = [
            base for base, count in counts.items()
            if count == maximum
        ]

        # Complementary strand
        complement = dna.translate(
            str.maketrans("ATGC", "TACG")
        )

        # Reverse complement
        reverse_complement = complement[::-1]

        # DNA to RNA
        rna = dna.replace("T", "U")

        # Codon table
        codon_table = {
            "UUU": "F", "UUC": "F",
            "UUA": "L", "UUG": "L",
            "UCU": "S", "UCC": "S",
            "UCA": "S", "UCG": "S",
            "UAU": "Y", "UAC": "Y",
            "UAA": "Stop", "UAG": "Stop",
            "UGU": "C", "UGC": "C",
            "UGA": "Stop", "UGG": "W",
            "CUU": "L", "CUC": "L",
            "CUA": "L", "CUG": "L",
            "CCU": "P", "CCC": "P",
            "CCA": "P", "CCG": "P",
            "CAU": "H", "CAC": "H",
            "CAA": "Q", "CAG": "Q",
            "CGU": "R", "CGC": "R",
            "CGA": "R", "CGG": "R",
            "AUU": "I", "AUC": "I",
            "AUA": "I", "AUG": "M",
            "ACU": "T", "ACC": "T",
            "ACA": "T", "ACG": "T",
            "AAU": "N", "AAC": "N",
            "AAA": "K", "AAG": "K",
            "AGU": "S", "AGC": "S",
            "AGA": "R", "AGG": "R",
            "GUU": "V", "GUC": "V",
            "GUA": "V", "GUG": "V",
            "GCU": "A", "GCC": "A",
            "GCA": "A", "GCG": "A",
            "GAU": "D", "GAC": "D",
            "GAA": "E", "GAG": "E",
            "GGU": "G", "GGC": "G",
            "GGA": "G", "GGG": "G"
        }

        # RNA translation
        protein = []

        for i in range(0, len(rna) - 2, 3):
            codon = rna[i:i+3]
            amino_acid = codon_table[codon]

            if amino_acid == "Stop":
                break

            protein.append(amino_acid)

        # Display results
        st.subheader("Analysis Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Sequence Length", length)
        col2.metric("GC Content", f"{gc_percentage:.2f}%")
        col3.metric("Most Common Base", ", ".join(most_common))

        st.subheader("Nucleotide Count")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("A", a_count)
        col2.metric("T", t_count)
        col3.metric("G", g_count)
        col4.metric("C", c_count)

        st.subheader("DNA Sequences")

        st.write("**Original DNA:**", dna)
        st.write("**Complementary DNA:**", complement)
        st.write("**Reverse Complement:**", reverse_complement)

        st.subheader("RNA Sequence")
        st.code(rna)

        st.subheader("Protein Sequence")
        st.write("-".join(protein) if protein else "No amino acids translated.")
