import numpy as np

from scipy.integrate import solve_ivp

class SpringMassDamper:
    def __init__(self,m,c,k):
        self.m=m
        self.k=k
        self.c=c
        
        pass

    def acceleration(self, x, v):
        acc=(-self.k*x-self.c*v)/self.m
        return acc
        
    def euler_method(self,x0,v0,dt,T):
        #m·a + c·v + k·x = 0
        #x place, v speed
        #T is end of time
        n_steps=int(round(T/dt))
        t=np.linspace(0,T,n_steps+1)


        #settitg x and v arry
        x=np.zeros(n_steps+1)
        v=np.zeros(n_steps+1)

        x[0]=x0
        v[0]=v0

        for i in range(n_steps):
            a=self.acceleration(x[i],v[i])
            x[i + 1]=x[i]+v[i]*dt
            v[i + 1]=v[i]+a*dt

        return t,x,v

    def heun_method(self,x0,v0,dt,T):
            #改良オイラー法
            n_steps=int(round(T/dt))
            t=np.linspace(0,T,n_steps+1)
            
            #settitg x and v arry
            x=np.zeros(n_steps+1)
            v=np.zeros(n_steps+1)
            

            x[0]=x0
            v[0]=v0

            for i in range(n_steps):
                 #kv is acc kx is speed
                 kv1=self.acceleration(x[i],v[i])
                 kx1=v[i]
                 x_pre=x[i]+kx1*dt
                 v_pre=v[i]+kv1*dt

                 kv2=self.acceleration(x_pre,v_pre)
                 kx2=v_pre

                 x[i + 1]=x[i]+np.mean([kx1,kx2])*dt
                 v[i + 1]=v[i]+np.mean([kv1,kv2])*dt

            return t,x,v

    def exact_solution(self,x0,v0,dt,T):
        #exact sol 
        #x(t) = e^{-\zeta \omega_n t} \left( A \cos \omega_d t + B \sin \omega_d t \right)
        omega_n=np.sqrt(self.k/self.m)
        zeta=self.c/2/np.sqrt(self.m*self.k)
        omega_d=omega_n*np.sqrt(1-zeta**2)

        a=x0
        b=(v0+zeta*omega_n*x0)/omega_d

        n_steps=int(round(T/dt))
        t=np.linspace(0,T,n_steps+1)
        
        x=np.exp(-zeta*omega_n*t)*(a*np.cos(omega_d*t)+b*np.sin(omega_d*t))
        v=np.exp(-zeta*omega_n*t) * (
        (-zeta*omega_n*a + omega_d*b) * np.cos(omega_d*t)
        - (omega_d*a + zeta*omega_n*b) * np.sin(omega_d*t)
    )
        return t,x,v


    def scipy_method (self,x0,v0,dt,T):
        n_steps = int(round(T / dt))
        t_eval = np.linspace(0, T, n_steps + 1)

        def ode_func(_,state):
            x,v=state
            a=self.acceleration(x,v)

            return [v,a]

        sol=solve_ivp(
            fun=ode_func,
            t_span=(0,T),
            y0=[x0,v0],
            t_eval=t_eval,
            rtol=1e-8,
            atol=1e-10,
        )

        return sol.t,sol.y[0],sol.y[1]

    def rk4_method(self,x0,v0,dt,T):
        n_steps = int(round(T / dt))
        t= np.linspace(0, T, n_steps + 1)
        
        
        #settitg x and v arry
        x=np.zeros(n_steps+1)
        v=np.zeros(n_steps+1)
        
        x[0]=x0
        v[0]=v0

        for i in range(n_steps):
            k_x1=v[i]
            k_v1=self.acceleration(x[i],v[i])

            x2=x[i]+0.5*dt*k_x1
            v2=v[i]+0.5*dt*k_v1
            k_x2=v2
            k_v2=self.acceleration(x2,v2)

            x3=x[i]+0.5*dt*k_x2
            v3=v[i]+0.5*dt*k_v2
            k_x3=v3
            k_v3=self.acceleration(x3,v3)

            x4=x[i]+dt*k_x3
            v4=v[i]+dt*k_v3
            k_x4=v4
            kv_4=self.acceleration(x4,v4)

            x[i+1]=x[i]+dt*(k_x1+2*k_x2+2*k_x3+k_x4)/6
            v[i+1]=v[i]+dt*(k_v1+2*k_v2+2*k_v3+kv_4)/6

        return t,x,v
        

#test
def solve_euler(m,c,k,x0,v0,dt,T):
    spr=SpringMassDamper(m,c,k)
    return spr.euler_method(x0,v0,dt,T)

def solve_heun(m,c,k,x0,v0,dt,T):
    spr=SpringMassDamper(m,c,k)
    return spr.heun_method(x0,v0,dt,T)

def exact_solution(m,c,k,x0,v0,dt,T):
    spr=SpringMassDamper(m,c,k)
    return spr.exact_solution(x0,v0,dt,T)

def scipy_method(m,c,k,x0,v0,dt,T):
    spr=SpringMassDamper(m,c,k)
    return spr.scipy_method(x0,v0,dt,T)

def rkr_method(m,c,k,x0,v0,dt,T):
    spr=SpringMassDamper(m,c,k)
    return spr.rk4_method(x0,v0,dt,T)

if __name__=='__main__':
    import matplotlib.pyplot as plt
    spr=SpringMassDamper(1,0.5,10)

    t, x_euler, v_euler = spr.euler_method(x0=0.1, v0=0.0, dt=0.05, T=10.0)
    t, x_heun, v_heun = spr.heun_method(x0=0.1, v0=0.0, dt=0.05, T=10.0)
    t,x_exact,v_exact=spr.exact_solution(x0=0.1, v0=0.0, dt=0.05, T=10.0)
    t,x_scipy,v_scipy=spr.scipy_method(x0=0.1, v0=0.0, dt=0.05, T=10.0)
    t,x_rk4,v_rk4 =spr.rk4_method(x0=0.1, v0=0.0, dt=0.05, T=10.0)

    plt.plot(t, x_euler, label="Euler", linestyle="--")
    plt.plot(t, x_heun, label="Heun (Improved Euler)")
    plt.plot(t,x_exact,label="Exact sol",color="blue")
    plt.plot(t,x_scipy,label="Scipy ipv sol",color="yellow")
    plt.plot(t,x_rk4,label="RK4-method",color="purple")

    plt.xlabel("Time [s]")
    plt.ylabel("Position [m]")
    plt.title("Spring-Mass-Damper Simulation")
    plt.grid(True)
    plt.legend()
    plt.show()








        




        
