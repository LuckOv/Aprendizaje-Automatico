import math

# Datos del conjunto original
total = 10
aceptaron = 5
no_aceptaron = 5

# Entropía del conjunto original
p_si = aceptaron / total
p_no = no_aceptaron / total
H_S = - (p_si * math.log2(p_si) + p_no * math.log2(p_no))

# División por el atributo 'Tiene deuda'
# Tiene deuda = Sí: IDs 2, 5, 7, 9 → 4 personas → 4 aceptaron
# Tiene deuda = No: IDs 1, 3, 4, 6, 8, 10 → 6 personas → 1 aceptó (ID 3), 5 no aceptaron

# Subconjunto: Tiene deuda = Sí
total_si = 4
aceptaron_si = 4
no_aceptaron_si = 0
p_si_si = aceptaron_si / total_si
p_no_si = 0
H_si = - (p_si_si * math.log2(p_si_si)) if p_no_si == 0 else - (p_si_si * math.log2(p_si_si) + p_no_si * math.log2(p_no_si))

# Subconjunto: Tiene deuda = No
total_no = 6
aceptaron_no = 1
no_aceptaron_no = 5
p_si_no = aceptaron_no / total_no
p_no_no = no_aceptaron_no / total_no
H_no = - (p_si_no * math.log2(p_si_no) + p_no_no * math.log2(p_no_no))

# Entropía ponderada
H_div = (total_si / total) * H_si + (total_no / total) * H_no

# Ganancia de información
gain = H_S - H_div

print("gain ", gain)
print("H_S ", H_S)
print("H_div ", H_div)


