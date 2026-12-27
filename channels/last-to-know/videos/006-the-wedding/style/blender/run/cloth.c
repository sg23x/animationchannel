// cloth by small steps (XPBD). A sheet of nu x nv points, wrapped (wrap=1) or open, pulled by gravity and wind, pushed out of capsules and the floor
#include <math.h>
#include <string.h>
typedef float f;
typedef struct{int a,b;f l,c;}C;
f HX0=1,HX1=0,HY0=0,HY1=0;int HF=1<<30;                                  // a hole in the floor from picture HF on

static C cs[900000];
int sim(int nu,int nv,int wrap,const f*rest,const f*pin,const unsigned char*fix,f*x,int F,int sub,f dt,int nc,const f*cap,const f*wind,f drag,f stretch,f bend,f floorz,f puff,f damp,f*out){
 int n=nu*nv,m=0;static f v[200000*3],p[200000*3];memset(v,0,sizeof(f)*n*3);
 #define ID(u,w) ((w)*nu+(u))
 #define ADD(A,B,K) {int a=A,b=B;f dx=rest[3*a]-rest[3*b],dy=rest[3*a+1]-rest[3*b+1],dz=rest[3*a+2]-rest[3*b+2];cs[m].a=a;cs[m].b=b;cs[m].l=sqrtf(dx*dx+dy*dy+dz*dz);cs[m].c=K;m++;}
 for(int w=0;w<nv;w++)for(int u=0;u<nu;u++){int u1=u+1,u2=u+2;if(wrap){u1%=nu;u2%=nu;}
  if(u1<nu){ADD(ID(u,w),ID(u1,w),stretch);if(w+1<nv){ADD(ID(u,w),ID(u1,w+1),stretch*30);ADD(ID(u1,w),ID(u,w+1),stretch*30);}}
  if(w+1<nv)ADD(ID(u,w),ID(u,w+1),stretch); if(u2<nu)ADD(ID(u,w),ID(u2,w),bend); if(w+2<nv)ADD(ID(u,w),ID(u,w+2),bend);}
 f h=dt/sub,ih2=1/(h*h);
 for(int fr=0;fr<F;fr++){
  for(int s=0;s<sub;s++){f q=(s+1.f)/sub;int f0=fr>0?fr-1:0;
   const f*P0=pin+(long)f0*n*3,*P1=pin+(long)fr*n*3,*K0=cap+(long)f0*nc*8,*K1=cap+(long)fr*nc*8,*W=wind+fr*3;
   memcpy(p,x,sizeof(f)*n*3);
   // air
   for(int w=0;w<nv;w++)for(int u=0;u<nu;u++){int i=ID(u,w);if(fix[i])continue;int ur=u+1<nu?u+1:(wrap?0:u),ul=u>0?u-1:(wrap?nu-1:0),wd=w+1<nv?w+1:w,wu=w>0?w-1:0;f*a=x+3*ID(ur,w),*b=x+3*ID(ul,w),*c=x+3*ID(u,wd),*d=x+3*ID(u,wu);
    f ex=a[0]-b[0],ey=a[1]-b[1],ez=a[2]-b[2],gx=c[0]-d[0],gy=c[1]-d[1],gz=c[2]-d[2];f Nx=ey*gz-ez*gy,Ny=ez*gx-ex*gz,Nz=ex*gy-ey*gx,L=sqrtf(Nx*Nx+Ny*Ny+Nz*Nz)+1e-6f;Nx/=L;Ny/=L;Nz/=L;
    f t=fr/24.f+s*h;f tu=1+.45f*sinf(t*9+x[3*i]*.05f+x[3*i+2]*.04f)+.3f*sinf(t*17+x[3*i]*.11f-x[3*i+1]*.03f);
    f rx=W[0]*tu-v[3*i],ry=W[1]*tu-v[3*i+1],rz=W[2]-v[3*i+2];f vn=rx*Nx+ry*Ny+rz*Nz;
    v[3*i]+=h*(drag*vn*Nx+drag*.06f*rx+puff*Nx);v[3*i+1]+=h*(drag*vn*Ny+drag*.06f*ry+puff*Ny);v[3*i+2]+=h*(-981+drag*vn*Nz+drag*.06f*rz+puff*Nz);
   }
   for(int i=0;i<n;i++){if(fix[i])for(int k=0;k<3;k++)x[3*i+k]=P0[3*i+k]*(1-q)+P1[3*i+k]*q;else for(int k=0;k<3;k++)x[3*i+k]+=h*v[3*i+k];}
   for(int it=0;it<2;it++)for(int j=0;j<m;j++){int jj=it?m-1-j:j;C*c=cs+jj;f wa=!fix[c->a],wb=!fix[c->b];if(wa+wb==0)continue;f*a=x+3*c->a,*b=x+3*c->b;f dx=a[0]-b[0],dy=a[1]-b[1],dz=a[2]-b[2],l=sqrtf(dx*dx+dy*dy+dz*dz)+1e-9f;f g=(l-c->l)/(l*(wa+wb+c->c*ih2));a[0]-=wa*g*dx;a[1]-=wa*g*dy;a[2]-=wa*g*dz;b[0]+=wb*g*dx;b[1]+=wb*g*dy;b[2]+=wb*g*dz;}
   for(int k=0;k<nc;k++){f A[3],B[3],ra=K0[8*k+6]*(1-q)+K1[8*k+6]*q,rb=K0[8*k+7]*(1-q)+K1[8*k+7]*q;for(int e=0;e<3;e++){A[e]=K0[8*k+e]*(1-q)+K1[8*k+e]*q;B[e]=K0[8*k+3+e]*(1-q)+K1[8*k+3+e]*q;}
    f D[3]={B[0]-A[0],B[1]-A[1],B[2]-A[2]},dd=D[0]*D[0]+D[1]*D[1]+D[2]*D[2]+1e-9f;f vx=(K1[8*k]-K0[8*k])*24*h,vy=(K1[8*k+1]-K0[8*k+1])*24*h,vz=(K1[8*k+2]-K0[8*k+2])*24*h;
    for(int i=0;i<n;i++){if(fix[i])continue;f*a=x+3*i;f wx=a[0]-A[0],wy=a[1]-A[1],wz=a[2]-A[2];f t=(wx*D[0]+wy*D[1]+wz*D[2])/dd;t=t<0?0:t>1?1:t;f r=ra+(rb-ra)*t;wx-=t*D[0];wy-=t*D[1];wz-=t*D[2];f l2=wx*wx+wy*wy+wz*wz;if(l2<r*r&&l2>1e-6f){f l=sqrtf(l2),g=(r-l)/l;a[0]+=g*wx;a[1]+=g*wy;a[2]+=g*wz;f mu=.25f;for(int e=0;e<3;e++){f mv=a[e]-p[3*i+e],cv=e==0?vx:e==1?vy:vz;a[e]-=mu*(mv-cv);}}}}
   for(int i=0;i<n;i++)if(!fix[i]&&x[3*i+2]<floorz&&!(fr>=HF&&x[3*i]>HX0&&x[3*i]<HX1&&x[3*i+1]>HY0&&x[3*i+1]<HY1&&1)&&x[3*i+2]>-14){x[3*i+2]=floorz;x[3*i]=p[3*i]+.5f*(x[3*i]-p[3*i]);x[3*i+1]=p[3*i+1]+.5f*(x[3*i+1]-p[3*i+1]);}
   f dm=1-damp*h;for(int i=0;i<3*n;i++){v[i]=(x[i]-p[i])/h*dm;}
  }
  memcpy(out+(long)fr*n*3,x,sizeof(f)*n*3);
 }
 return m;}
