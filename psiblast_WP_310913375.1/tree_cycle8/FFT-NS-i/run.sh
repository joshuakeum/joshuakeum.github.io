#!/bin/bash
# MAFFT FFT-NS-i -> VeryFastTree -> ETE3 circular tree with pE ring
set -e
T=/tmp/claude-0/s/542074653103/scratchpad/tree
cd $T/fftnsi
echo "$(date +%T) MAFFT FFT-NS-i start"
mafft --amino --retree 2 --maxiterate 1000 --thread 4 ../data/cycle8_all.faa > cycle8_FFT-NS-i.aln 2> mafft_fftnsi.log
echo "$(date +%T) MAFFT done: $(grep -c '>' cycle8_FFT-NS-i.aln) seqs; $(grep -A1 Strategy mafft_fftnsi.log | tail -1)"
VeryFastTree -threads 4 cycle8_FFT-NS-i.aln > cycle8_FFT-NS-i_VeryFastTree.nwk 2> veryfasttree.log
echo "$(date +%T) VeryFastTree done: $(grep 'Total time' veryfasttree.log)"
MSA_METHOD=FFT-NS-i QT_QPA_PLATFORM=offscreen PYTHONPATH=$T/../pylib python3 $T/draw_tree.py cycle8_FFT-NS-i_VeryFastTree.nwk ../data/cycle_8_pE_sorted_desc.csv cycle8_FFT-NS-i_circular_tree_pE 2>&1 | grep -v -E "Warning|QUERY_INT|XDG"
echo "$(date +%T) ALL DONE"
