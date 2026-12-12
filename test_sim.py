import pytest
import numpy as np
import sqlite3
from sim import SpringMassDamper


@pytest.fixture()
def spr():
    spr=SpringMassDamper(m=1,c=0.5,k=10)
    return spr

def max_error(spr,method,dt):
    t,x,v=method(x0=0.1,v0=0,dt=dt,T=10)
    t_ex,x_ex,v_ex=spr.exact_solution(x0=0.1,v0=0,dt=dt,T=10)
    x_max_error=np.max(np.abs(x_ex-x))

    return x_max_error

def test_exact_start(spr):
    t_ex,x_ex,v_ex=spr.exact_solution(x0=0.1,v0=0,dt=0.01,T=10)
    assert x_ex[0]==pytest.approx(0.1)

def test_euler_error(spr):
    t_ex,x_ex,v_ex=spr.exact_solution(x0=0.1,v0=0,dt=0.01,T=10)
    t_euler,x_euler,v_euler=spr.euler_method(x0=0.1,v0=0,dt=0.01,T=10)
    euler_error=np.max(np.abs(x_ex-x_euler))
    assert euler_error< 0.01
    

def test_heun_error(spr):
    t_ex,x_ex,v_ex=spr.exact_solution(x0=0.1,v0=0,dt=0.01,T=10)
    t_heun,x_heun,v_heun=spr.heun_method(x0=0.1,v0=0,dt=0.01,T=10)
    heun_error=np.max(np.abs(x_ex-x_heun))
    assert heun_error<0.0001
    

def test_scipy_error(spr):
    t_ex,x_ex,v_ex=spr.exact_solution(x0=0.1,v0=0,dt=0.01,T=10)
    t_scipy,x_scipy,v_scipy=spr.scipy_method(x0=0.1,v0=0,dt=0.01,T=10)
    scipy_error=np.max(np.abs(x_ex-x_scipy))
    assert scipy_error<0.000001

def test_rk4_method(spr):
    t_ex,x_ex,v_ex=spr.exact_solution(x0=0.1,v0=0,dt=0.01,T=10)
    t_rk4,x_rk4,v_rk4=spr.rk4_method(x0=0.1,v0=0,dt=0.01,T=10)
    rk4_error=np.max(np.abs(x_ex-x_rk4))
    assert rk4_error<0.000001

    

def test_halving_dt(spr):
    #euler
    coarse=max_error(spr,spr.euler_method,dt=0.01)
    fine=max_error(spr,spr.euler_method,dt=0.005)
    ratio=coarse/fine
    assert 1.8<ratio<2.3

    #heun
    coarse=max_error(spr,spr.heun_method,dt=0.01)
    fine=max_error(spr,spr.heun_method,dt=0.005)
    ratio=coarse/fine
    assert 3.5<ratio<4.5

if __name__=='__main__':

    damber=SpringMassDamper(m=1,c=0.5,k=10)

    dt_list=[0.001,0.005,0.01,0.02,0.05,0.1,1]

    conn=sqlite3.connect('dt_change_experiment.db')
    cursor=conn.cursor()

    cursor.execute("""
     create table if not exists dt_table(
        dt real,
        error_of_euler_method real,
        error_of_heun_method real,
        error_of_rk4_method real
        )
    """)

    sql='delete from dt_table;'
    cursor.execute(sql)
    
    for dt in dt_list:
        
        euler_error=max_error(damber,damber.euler_method,dt=dt) 
        heun_error=max_error(damber,damber.heun_method,dt=dt)
        rk4_error=max_error(damber,damber.rk4_method,dt=dt)

        sql='insert into dt_table (dt,error_of_euler_method,error_of_heun_method,error_of_rk4_method) values(?,?,?,?)'
        cursor.execute(sql,(dt,euler_error,heun_error,rk4_error))   

 

    conn.commit()
    cursor.execute('select*from dt_table')
    dt_error=cursor.fetchall()
    

    print(f"{'dt':^5}|{'euler_error':^10}|{'heun_error':^11}|{'rk4_error':^10}")
    print("-"*50)
    for line in dt_error:
        dt,euler_error,heun_error,rk4_error=line
        print(f"{dt:>5.5}|{euler_error:>11.3e}|{heun_error:>11.3e}|{rk4_error:>11.3e}")
    conn.close()

