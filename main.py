from fastapi import FastAPI,Query,HTTPException
from sim import SpringMassDamper
import numpy as np


app=FastAPI()



def make_result(x,x_exact): 
    error= np.abs(x_exact-x)
    max_error=np.max(error)       
    warning =max_error > np.max(np.abs(x_exact))*0.1
    return {'x':x.tolist(),'error':error.tolist(),'max_error':float(max_error),'warning':bool(warning)}




@app.get("/api/simulate")
def simulate(m:float=Query(default=1.0, ge=0.5, le=5.0),
         c:float=Query(default=0.5, ge=0.0, le=3.0),
         k:float=Query(default=10,ge=5,le=50),
         x0:float=Query(default=0.1,ge=-0.5,le=0.5),
         v0:float=Query(default=0,ge=-1.0,le=1.0),
         dt:float=Query(default=0.01)):

    dt_list=[0.001,0.005,0.01,0.02,0.05,0.1,1]
    if dt not in dt_list:
        raise HTTPException(status_code=422, detail="dtが選択外から設定されました")


    spr=SpringMassDamper(m,c,k)
    t,x_euler,v_euler=spr.euler_method(x0,v0,dt,T=10)
    t, x_heun, v_heun = spr.heun_method(x0, v0, dt, T=10.0)
    t,x_exact,v_exact=spr.exact_solution(x0, v0, dt, T=10.0)
    t,x_scipy,v_scipy=spr.scipy_method(x0, v0, dt, T=10.0)
    t,x_rk4,v_rk4 =spr.rk4_method(x0, v0, dt, T=10.0)




    return { "t": t.tolist(),
             "exact": { "x": x_exact.tolist()},
             "euler":make_result(x_euler,x_exact),
             "heun":make_result(x_heun,x_exact),
             "scipy":make_result(x_scipy,x_exact),
             "rk4":make_result(x_rk4,x_exact)
    }
             
   
    # return {'m':m,'c':c,'k':k,'x0':x0,'v0':v0,'dt':dt}
from fastapi.staticfiles import StaticFiles
app.mount('/',StaticFiles(directory="static",html=True),name="static")