import numpy as np
import seaborn as sb
import matplotlib.pyplot as plt
import streamlit as st

EPSILON_0 = 8.854187817e-12 
COULOMB_CONSTANT = 1 / (4 * np.pi * EPSILON_0)

st.title("Electric Field Visualization")

class PointCharge:
    def __init__(self, q, x0, y0):
        self.q = q
        self.x0 = x0
        self.y0 = y0

    def electric_field(self, x, y):
        dx = x - self.x0
        dy = y - self.y0

        r = np.sqrt(dx**2 + dy**2)
        r = np.where(r == 0, 1e-10, r)

        Ex = COULOMB_CONSTANT * self.q * dx / r**3
        Ey = COULOMB_CONSTANT * self.q * dy / r**3

        return Ex, Ey
    
    


X,Y = np.meshgrid(np.linspace(-10, 10, 100), np.linspace(-10, 10, 100))


pointVec = []
userVec=[]
userAmt= st.number_input("Number of User Charges", min_value=1, max_value=10, value=2)

for i in range(userAmt):
    q = st.number_input(f"Charge {i+1}", value=1.0)
    x = st.number_input(f"X-coordinate {i+1}", value=0.0)
    y = st.number_input(f"Y-coordinate {i+1}", value=0.0)
    userVec.append(PointCharge(q, x, y))


pointVec.append(PointCharge(1, 5, 5))
pointVec.append(PointCharge(1, -5, -5))
pointVec.append(PointCharge(-1, 5, -5))
pointVec.append(PointCharge(-1, -5, 5))
eftot=0.0
extot=0.0
eytot=0.0



for i in range(len(pointVec)):
    ex, ey = pointVec[i].electric_field(X, Y)
    extot += ex
    eytot += ey
    
eftot= np.sqrt(extot**2 + eytot**2)
xnorm = extot/eftot
ynorm = eytot/eftot


#q1 = st.slider("Charge  1", -10, 10, 1)
#q2 = st.slider("Charge  2", -10, 10, 1)
#q3 = st.slider("Charge  3", -10, 10, 1)


#x0 = st.slider("x0", -10.0, 10.0, 0.0)
#y0 = st.slider("y0", -10.0, 10.0, 0.0)
#x1 = st.slider("x1", -10.0, 10.0, 0.0)
#y1 = st.slider("y1", -10.0, 10.0, 0.0)
#x2 = st.slider("x2", -10.0, 10.0, 0.0)
#y2 = st.slider("y2", -10.0, 10.0, 0.0)

#countours = st.checkbox("Show contours")


#R1 = np.sqrt((X-x0)**2 + (Y-y0)**2)
#R2 = np.sqrt((X-x1)**2 + (Y-y1)**2)
#R1 = np.where(R1 == 0, 1e-10, R1)
#R2 = np.where(R2 == 0, 1e-10, R2)

#I = Ex(X,x0, q1, R1)
#J = Ey(Y,y0, q1, R1)
#I2 = Ex(X,x1, q2, R2)
#J2 = Ey(Y,y1, q2, R2)

#I = I + I2
#J = J + J2

#Etot = np.sqrt(I**2 + J**2)
#Inorm=I/Etot
#Jnorm=J/Etot

fig, ax = plt.subplots()
#if countours:
 #   ax.contour(X, Y, np.log10(Etot), levels=25)

#quiv = ax.quiver(X, Y, Inorm, Jnorm, np.log10(Etot),cmap = 'viridis')


quiv = ax.quiver(X, Y, xnorm, ynorm,np.log10(eftot),cmap = 'viridis')
ax.contour(X, Y, np.log10(eftot), levels=25)
fig.colorbar(quiv, ax=ax)


for i in range(len(pointVec)):
    ax.plot(pointVec[i].x0, pointVec[i].y0, 'ro' if pointVec[i].q > 0 else 'bo', markersize=5)



#ax.plot(x0, y0, 'ro' if q1 > 0 else 'bo', markersize=5)
#ax.plot(x1, y1, 'ro' if q2 > 0 else 'bo', markersize=5)

st.pyplot(fig)




