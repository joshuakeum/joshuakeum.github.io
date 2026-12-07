#!/bin/bash
# FastTree 2 (OpenMP build, defaults: JTT+CAT) on the MAFFT FFT-NS-i alignment -> ETE3 circular tree
set -e
T=/tmp/claude-0/s/542074653103/scratchpad/tree
cd $T/fasttree2
echo "$(date +%T) FastTree2 start"
OMP_NUM_THREADS=4 fasttreeMP ../fftnsi/cycle8_FFT-NS-i.aln > cycle8_FFT-NS-i_FastTree2.nwk 2> fasttree2.log
echo "$(date +%T) FastTree2 done: $(grep -E 'Total time' fasttree2.log)"
MSA_METHOD=FFT-NS-i TREE_METHOD="FastTree 2" QT_QPA_PLATFORM=offscreen PYTHONPATH=$T/../pylib python3 $T/draw_tree.py cycle8_FFT-NS-i_FastTree2.nwk ../data/cycle_8_pE_sorted_desc.csv cycle8_FFT-NS-i_FastTree2_circular_tree_pE 2>&1 | grep -v -E "Warning|QUERY_INT|XDG"
echo "$(date +%T) ALL DONE"
