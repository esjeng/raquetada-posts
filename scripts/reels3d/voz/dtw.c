// DTW com passos (1,1),(1,2),(2,1),(1,3),(3,1): custo euclidiano; devolve o quadro de B para cada quadro de A
#include <stdlib.h>
#include <math.h>
#include <float.h>
int dtw(const float*A,int n,const float*B,int m,int d,const float*pen,int*out){
  float*C=malloc(sizeof(float)*(size_t)n*m),*D=malloc(sizeof(float)*(size_t)n*m); signed char*bi=malloc((size_t)n*m),*bj=malloc((size_t)n*m);
  for(int i=0;i<n;i++)for(int j=0;j<m;j++){float s=0;const float*a=A+i*d,*b=B+j*d;for(int k=0;k<d;k++){float q=a[k]-b[k];s+=q*q;}C[i*m+j]=sqrtf(s)+(pen?pen[i*m+j]:0);}
  static const int st[7][2]={{1,1},{1,2},{2,1},{1,3},{3,1},{1,0},{0,1}}; static const float wt[7]={1.0f,1.5f,1.5f,2.2f,2.2f,1.35f,1.35f};
  for(int i=0;i<n;i++)for(int j=0;j<m;j++){ if(!i&&!j){D[0]=C[0];bi[0]=bj[0]=0;continue;} float b=FLT_MAX;int w=-1; for(int q=0;q<7;q++){int u=i-st[q][0],v=j-st[q][1]; if(u<0||v<0)continue; float e=D[u*m+v]+wt[q]*C[i*m+j]; if(e<b){b=e;w=q;}} D[i*m+j]=b; bi[i*m+j]=st[w][0]; bj[i*m+j]=st[w][1]; }
  for(int i=0;i<n;i++)out[i]=-1; int i=n-1,j=m-1; while(1){ if(out[i]<0)out[i]=j; if(!i&&!j)break; int u=bi[i*m+j],v=bj[i*m+j]; i-=u;j-=v; }
  int p=0; for(int k=0;k<n;k++){ if(out[k]<0){int e=k;while(e<n&&out[e]<0)e++; int q=e<n?out[e]:p; for(int z=k;z<e;z++)out[z]=p+(q-p)*(z-k+1)/(e-k+1); } p=out[k]; }
  free(C);free(D);free(bi);free(bj);return 0; }
