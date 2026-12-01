SECS={
'1.1':(175486,'Teoría de conjuntos'),'1.2':(175487,'Lógica y métodos de demostración'),
'2.1':(175490,'Definición y representación de los números complejos'),'2.2':(175491,'Fórmula de Euler y operaciones'),'2.3':(175492,'Potencias, raíces y polinomios'),
'3.1':(175494,'Matrices y operaciones'),'3.2':(175495,'Determinantes'),'3.3':(175496,'Sistemas de ecuaciones lineales y método de Gauss'),'3.4':(175497,'Matriz inversa'),
'4.1':(175498,'Espacios y subespacios vectoriales'),'4.2':(175499,'Combinación lineal, envoltura lineal y sistemas generadores'),'4.3':(175500,'Dependencia lineal, base y dimensión'),
'5.1':(175502,'Aplicaciones lineales'),'5.2':(175503,'Matriz asociada, núcleo e imagen'),'5.3':(175504,'Cambio de base y operaciones con aplicaciones lineales'),
'6.1':(175505,'Autovalores y autovectores'),'6.2':(175506,'Diagonalización'),'6.3':(175507,'Aplicaciones de la diagonalización'),
'7.1':(175509,'Producto escalar, norma y ángulo'),'7.2':(175510,'Ortogonalidad y el método de Gram-Schmidt'),'7.3':(175511,'Complemento ortogonal y distancia'),
'8.1':(175513,'El problema de mínimos cuadrados'),'8.2':(175512,'Ajuste de rectas y modelos linealizables'),
'9.1':(175333,'Sucesiones'),'9.2':(175334,'Ecuaciones en diferencias'),'9.3':(175335,'Límite de una sucesión'),'9.4':(175336,'Cálculo de límites'),'9.5':(175337,'El número e'),'9.6':(175338,'Series'),'9.7':(175339,'Series de términos positivos'),'9.8':(175340,'Series alternadas y convergencia absoluta'),
'10.1':(175391,'Funciones reales de variable real'),'10.2':(175392,'Funciones elementales y transformaciones'),'10.3':(175393,'Límite de una función'),'10.4':(175394,'Continuidad'),'10.5':(175395,'Teoremas de las funciones continuas'),
'11.1':(175396,'Funciones de varias variables'),'11.2':(175397,'Campos escalares y vectoriales'),'11.3':(175398,'Curvas paramétricas y funciones vectoriales'),'11.4':(175399,'Coordenadas polares'),'11.5':(175400,'Límites y continuidad en varias variables'),
'12.1':(175411,'La derivada: historia y definición'),'12.2':(175412,'Reglas de derivación'),'12.3':(175413,'Teoremas del valor medio'),'12.4':(175414,'Estudio de funciones y optimización'),'12.5':(175415,'Polinomios de Taylor'),'12.6':(175416,'Series de Taylor y series de potencias'),
'13.1':(175417,'Derivadas parciales'),'13.2':(175418,'Regla de la cadena y derivación implícita'),'13.3':(175419,'Diferenciabilidad, derivadas direccionales y gradiente'),'13.4':(175420,'Extremos relativos y condicionados'),
'14.1':(175476,'La integral definida'),'14.2':(175477,'El teorema fundamental del cálculo'),'14.3':(175478,'Cambio de variable e integración por partes'),'14.4':(175479,'Integrales trigonométricas y funciones racionales'),'14.5':(175480,'Integrales impropias'),'14.6':(175481,'Aplicaciones de la integral'),'14.7':(175482,'Integrales dobles y teorema de Fubini'),
}
TEMAS={1:(175319,'Teoría de conjuntos y métodos de demostración'),2:(175320,'Números complejos'),3:(175321,'Sistemas de ecuaciones lineales'),4:(175322,'Espacios vectoriales'),5:(175323,'Aplicaciones lineales'),6:(175324,'Autovalores y diagonalización'),7:(175325,'Espacios euclídeos'),8:(175326,'Ajuste lineal por mínimos cuadrados'),9:(175327,'Sucesiones y series'),10:(175328,'Funciones de una variable: límites y continuidad'),11:(175329,'Funciones de varias variables'),12:(175330,'Derivación en una variable y polinomios de Taylor'),13:(175331,'Derivación en varias variables'),14:(175332,'Integración en una y varias variables')}
def link(s,text=None):
    i,t=SECS[s]; return f'<a href="/@go/page/{i}" title="{s}: {t}">{text or s}</a>'
