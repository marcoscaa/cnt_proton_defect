from deepmd.infer import DeepPot as DP
import matplotlib.pyplot as plt
import numpy as np

#dp = DP('/scratch/gpfs/mandrade/2020.01.19-pKa_tiO2/DeepMD/pka1/graphpka1.pb')
dp = DP('/p/gpfs1/calegari/12.07.2021-NCT_water_dpmd/train/1_smoother/graph.pb')
coord=np.load('set.000/coord.npy')
box=np.load('set.000/box.npy')
typ=np.loadtxt('type.raw')
force=np.load('set.000/force.npy')
energy=np.load('set.000/energy.npy')
#virial=np.loadtxt('virial.raw')

for i in np.arange(0,energy.shape[0],10):
  if (i==0):
    e,f,v=dp.eval(coord[i:i+10],box[i:i+10],typ)
  else:
    e_,f_,v_=dp.eval(coord[i:i+10],box[i:i+10],typ)
    e=np.concatenate((e,e_),axis=0)
    f=np.concatenate((f,f_),axis=0)
    v=np.concatenate((v,v_),axis=0)

#print('Energy:', np.std(e.reshape(-1)-energy.reshape(-1)))
#print('Forces:', np.std(f.reshape(-1)-force.reshape(-1) ))
print('Energy:', np.mean(np.abs(e.reshape(-1)-energy.reshape(-1))))
print('Forces:', np.mean(np.abs(f.reshape(-1)-force.reshape(-1) )))
#print('Virial:', np.std(v.reshape(-1)-virial.reshape(-1)))

np.save('force.infer.out.npy',f)
#plt.plot(f.reshape(-1),force.reshape(-1),'.')
#plt.plot(f.reshape(-1),f.reshape(-1))
#plt.show()
