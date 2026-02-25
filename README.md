# CNT-water with H3O+ and OH-

This repo contains data and input files needed to train and deploy a Deep Potential model. 
Data was collected via active learning and labeled with forces computed at the SCAN XC functional as implemented in the Quantum-ESPRESSO package. 

All the data is available in DeepMD-kit raw format inside the folder [data](data/). Each subfolder in this directory contains the raw files for a specific system we used to train our model.

You will also find the DeepMD-kit input files (used to train DP models) in the folder [train](train/). Subfolders [1](train/1/),[2](train/2/),[3](train/3/) contain the input file and the graphs we trained.

The folder [lammps](lammps/) has all LAMMPS input files (lammps.in) and initial coordinates (conf.lmp). We used LAMMPS version 23 Jun 2022 - Update 2 integrated with DeepMD-kit version 2.1.5.
