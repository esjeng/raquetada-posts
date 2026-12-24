import numpy as np,sys; from PIL import Image
f,w,h,cols,s,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
a=np.fromfile(f,np.uint8); n=w*h*3; k=len(a)//n; W,H=int(w*s),int(h*s); r=(k+cols-1)//cols; S=Image.new("RGB",(W*min(cols,k),H*r))
for i in range(k):
    m=Image.fromarray(a[i*n:(i+1)*n].reshape(h,w,3)); S.paste(m if s==1 else m.resize((W,H),Image.LANCZOS),(W*(i%cols),H*(i//cols)))
S.save(o); print(k,"quadros",S.size)
