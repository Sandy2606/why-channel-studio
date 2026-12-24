import subprocess,sys,cv2,numpy as np
out=sys.argv[1];sys.argv=['x','no']
from film import S,E,END
W={'c2':'S[1]+.1,S[1]+.6,S[1]+1.2,S[21]+1.2,S[22]+.5,S[24]+.8,S[26]+.4,S[28]+.7,S[30]+.8,S[32]+1.0,S[34]+.5,S[34]+2.3,S[35]+1.8,S[37]+.5,S[38]+1.4,S[41]+.4','c3':'S[42]+.5,S[42]+1.3,S[43]+.9,S[43]+2.1,S[44]+1.0,S[44]+2.2,S[46]+.8,S[47]+1.4,S[48]+.7,S[50]+.6,S[51]+1.5,S[52]+.6,S[52]+1.9,S[54]+.6,END-.3,END-.02'}[out]
ts=eval('['+W+']');subprocess.run(['python3','film.py','still']+[f'{x:.2f}' for x in ts],check=True)
I=[cv2.resize(cv2.imread(f'/tmp/s_{float(f"{x:.2f}"):06.2f}.jpg'),(405,720)) for x in ts]
cv2.imwrite(f'/tmp/{out}.jpg',np.vstack([np.hstack(I[k:k+8]) for k in(0,8)]))
