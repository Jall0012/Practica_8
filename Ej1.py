import numpy as np
def funcionpreferencia(matriz,q,p):
    for j in range(len(matriz)):
        for k in range(len(matriz[j])):
            for l in range(len(matriz[j][k])):
                if matriz[j][k][l] <= q[l]:
                    matriz[j][k][l] = 0.0
                elif matriz[j][k][l] >= p[l]:
                    matriz[j][k][l] = 1.0
                else:
                    matriz[j][k][l] = (matriz[j][k][l] - q[l]) / (p[l] - q[l])

    return matriz

nalternativas = 5

Normal = 8
Malo = 4
Muymalo = 1
Muybueno = 10
Bueno = 9

costeBeneficio = ["C","C","B","B"]
peso = [0.3,0.4,0.1,0.15]
q = [25000,8,Malo,20] # Indiferencia
p = [10000,2,Bueno,90] # Preferencia

opciones = np.array([
    [15000, 7.5, Muymalo, 50],
    [29000, 9, Malo ,110],
    [38000, 8.5, Muybueno, 90],
    [24000, 8, Normal, 75],
    [25500, 7, Normal, 85]
])

# print(opciones[:,np.newaxis,:])
print(opciones[np.newaxis,:,:])
diferencias = opciones[np.newaxis, :, :] - opciones[:, np.newaxis, :]

for j,valor in zip(range(len(costeBeneficio)),costeBeneficio):
    if valor == "C":
        diferencias[:, :, j] = diferencias[:,:,j] * -1

ponderado = funcionpreferencia(diferencias,q,p)

flujoSalienteUnicriterio = np.sum(ponderado, axis=1) / (nalternativas - 1)
flujoEntranteUnicriterio = np.sum(ponderado, axis=0) / (nalternativas - 1)
flujoNetoUnicriterio = flujoEntranteUnicriterio - flujoSalienteUnicriterio

flujoSalienteGlobal = flujoSalienteUnicriterio * peso
flujoEntranteGlobal = flujoEntranteUnicriterio * peso

flujoSalienteGlobal = np.sum(flujoSalienteGlobal, axis=1)
flujoEntranteGlobal = np.sum(flujoEntranteGlobal, axis=1)

flujoNetoGlobal =  flujoSalienteGlobal - flujoEntranteGlobal

print(flujoNetoGlobal)