# Lab0_guia_completa_codigo_y_conceptos.pdf

## Page 1

MACHINE LEARNING FROM DATA

         Lab0 explicado
    Código, conceptos y report

 Una guía para entender qué hace cada bloque, por qué se escribe así y cómo interpretar lo que devuelve.
 Especial atención a la construcción desde cero del notebook 3.




 Lab0 · Preparación para el 8 de octubre de 2026

 Basado en tus tres notebooks, iris.csv, la guía y el report. Elaborado el 7 de octubre de 2026.

 Cómo usarlo hoy. Empieza por los conceptos y después sigue los tres notebooks. Para el examen, intenta
 explicar cada bloque sin leerlo y reconstruye Q6 y Q7 en una hoja en blanco. El segundo PDF contiene
 preguntas y soluciones separadas.

 Qué incluye. Todas las celdas de código de los tres archivos, con sus identificadores originales (numeración
 desde 0), explicaciones y figuras seleccionadas. Las líneas largas se ajustan visualmente al ancho. El código
 original y las ampliaciones didácticas están identificados por separado.

 Verificación. Los resultados de Q6, Q7, momentos y correlaciones se recalculan con el CSV suministrado. Las
 figuras reproducidas son las salidas guardadas de los notebooks; no equivalen a una nueva ejecución de
 todas las celdas gráficas.





Lab0 | Código, conceptos y report                                                                                    1

## Page 2

Ruta de estudio


   Bloque                      Qué deberías poder explicar


   Fundamentos                      Muestra, variable, clase, densidad, CDF, cuantiles y normalidad.


   Notebook 1 / Q1              Cómo simular distribuciones y reconocer asimetría y colas.


   Notebook 2 / Q2-Q5            Cómo filtrar Iris, interpretar gráficos y comparar las especies.


   Notebook 3 / Q6              Cómo pasar de una pregunta sobre la media a un intervalo t; versión manual y función.


   Notebook 3 / Q7              Cómo plantear y programar dos contrastes para 12 combinaciones.


   Repaso final                        Errores frecuentes, vocabulario y referencias.

 1. Lo que estás intentando averiguar

 EDA significa análisis exploratorio de datos. Antes de modelar, miras qué contiene la tabla, cómo se
 distribuyen las variables, si hay observaciones extrañas y qué variables distinguen grupos. Una gráfica
 describe evidencias; por sí sola no demuestra una hipótesis ni mide el rendimiento de un clasificador.

 En Iris, una muestra u observación es una flor. Una feature es una medición: longitud/anchura del sépalo o del
 pétalo. Una clase es la especie. Hay 150 filas, 4 variables numéricas y una etiqueta; cada clase tiene 50
  flores. Si entrenases un modelo supervisado, X tendría forma (150, 4) e y tendría longitud 150.

 Una población es el conjunto del que quieres aprender; los datos disponibles son una muestra. La media
 poblacional mu es desconocida. La media muestral x_bar se calcula con las flores observadas y cambia si
 recoges otra muestra. Esa variabilidad entre muestras es la razón para usar intervalos de confianza.

 Centro, dispersión y forma


   Concepto                   Qué mide / cómo interpretarlo


   Media                     Suma de las mediciones / n. Sensible a valores extremos.


   Mediana                            Cuantil 0.5: deja aproximadamente la mitad de observaciones a cada lado. Más resistente a
                                    extremos.


   Varianza y desviación s             Variabilidad de las mediciones respecto a la media. La desviación tiene las mismas unidades que x;
                                              la varianza, unidades al cuadrado.


   IQR = Q3 - Q1                  Anchura del 50% central. Q1 es el cuantil 0.25; Q3, el 0.75.


   Asimetría (skewness)           Momento estandarizado de orden 3. El signo orienta la asimetría; 0 no prueba normalidad.


   Exceso de curtosis             Momento estandarizado de orden 4 menos 3. Resume la importancia de extremos respecto a la
                                        dispersión; no es simplemente la anchura o altura del pico.





Lab0 | Código, conceptos y report                                                                                    2

## Page 3

2. Tres formas de mirar una distribución

 Histograma y densidad

 Un histograma divide el eje x en intervalos o bins. Con conteos, la altura es el número de observaciones del
 intervalo. Con density=True, la altura es conteo/(n × anchura del bin): la suma de áreas es 1. La altura puede
 superar 1; lo que representa una probabilidad es el área de una región. Muchos bins producen ruido y muy
 pocos ocultan estructura.

 La densidad f(x) de una variable continua no es P(X=x), que vale 0. Una KDE es una estimación suave
 construida alrededor de los datos mediante núcleos. El grado de suavizado altera el aspecto. No obliga a que
  la población sea gaussiana.

 CDF y CDF empírica

 F(t) = P(X <= t)
 F_n(t) = numero de observaciones <= t / n
 P(a < X <= b) = F(b) - F(a)

 La CDF es creciente y va de 0 a 1. Si sube deprisa en una zona, allí hay mucha masa de probabilidad. La
 ECDF exacta es una escalera: con n=50 cada observación aporta 0.02, y los empates producen saltos
 mayores. El histograma acumulado aproxima esa escalera a través de bins.

 Una CDF normal de comparación usa una media y una desviación estimadas. Que esté cerca de la ECDF
 indica compatibilidad visual. No representa un contraste formal, y una diferencia vertical entre ambas no es un
 p-valor.

 Cuantil, Q-Q y lectura de las colas

 Un cuantil responde a la pregunta inversa a la CDF: ¿qué valor deja por debajo una proporción p? Un Q-Q
 normal coloca cuantiles normales teóricos en horizontal y observaciones ordenadas en vertical. Si el modelo
 normal encaja, la relación se aproxima a una recta; no tiene que ser y=x, porque la localización y escala
 pueden ser distintas.


   Respecto a la recta de referencia                                 Lectura orientativa


   Izquierda por debajo / derecha por encima                      Extremos más alejados que los normales: colas relativamente
                                                               pesadas.


   Izquierda por encima / derecha por debajo                      Extremos menos alejados: colas relativamente ligeras o límites.


   Curvatura asimétrica                                     Puede señalar asimetría; hay que mirar también histograma y
                                                          momentos.


   Escalones y pequeñas oscilaciones                          Pueden venir de redondeo, empates y una muestra pequeña. No
                                                                              identifican una familia por sí solos.


 Evita una confusión del report: un Q-Q que recuerda a Laplace o Rayleigh no demuestra que los datos sigan
 esa distribución. Describe la desviación observada (asimetría, extremos, límites) y apóyala con otros
 diagnósticos.





Lab0 | Código, conceptos y report                                                                                    3

## Page 4

Notebook 1 · Datos sintéticos

 Herramientas · N1, celda 5

 import numpy as np              #import numpy with the alias np
 import matplotlib.pyplot as plt #import matplotlib.pyplot with the alias plt
 import pandas as pd             #import pandas with the alias pd
 import seaborn as sns           #import seaborn with the alias sns
 import scipy.stats as ss        #import scipy.stats with the alias ss

 NumPy maneja vectores y números; pandas, tablas; Matplotlib, figuras; Seaborn, gráficos estadísticos;
 SciPy.stats, distribuciones y estadísticas. Los alias np, pd, plt, sns y ss solo acortan nombres. Importar una
  librería no carga Iris ni ejecuta análisis.

 Tamaño, bins y aleatoriedad reproducible · N1, celda 7

 n= 100000
 nbins = 50
 from numpy.random import default_rng


 # initialize a random seed such that every execution will raise same random sequences of results
 rng = default_rng(seed=1)

 n=100000 fija el número de muestras; nbins=50 define el detalle de los histogramas. default_rng(seed=1) crea
 un generador pseudoaleatorio. La misma semilla y el mismo orden de llamadas reproducen la secuencia.
 Volver a ejecutar únicamente una celda de muestreo avanza el estado del generador y da otros datos: para
  repetirlos, reinicia también la celda de la semilla.

 Simular una normal · N1, celda 9

 nmu, nsigma = 3,5
 data_normal = rng.normal(nmu, nsigma, n)
 plt.hist(data_normal, nbins, density=True)
 plt.show()

 rng.normal recibe media, desviación estándar y tamaño. Aquí la población tiene media 3, desviación 5 y
 varianza 25. data_normal tiene forma (100000,). plt.hist produce densidad con 50 bins y show muestra la
  figura. La campana es aproximadamente simétrica, pero los valores muestrales no tienen por qué coincidir
 exactamente con los parámetros.

 Simular una uniforme · N1, celda 11

 data_uniform = rng.uniform( -0.5, 0.5, n)
 plt.hist(data_uniform, nbins, density=True)
 plt.show()

 Todos los intervalos de igual longitud dentro de [-0.5, 0.5) tienen la misma probabilidad. Su densidad teórica
 es 1, media 0 y varianza 1/12. Es simétrica pero no gaussiana: tiene límites y colas cortas. Este es el
 contraejemplo básico a «asimetría 0 implica normalidad».

 Simular Laplace · N1, celda 13

 data_laplace = rng.laplace( 0, 1, n)
 plt.hist(data_laplace, nbins, density=True)
 plt.show()

 Los parámetros son localización 0 y escala b=1. La escala no es su desviación: la varianza es 2b² y la
 desviación es sqrt(2)b. Es simétrica, con concentración central y extremos más frecuentes que una normal de
 igual varianza. Su exceso de curtosis teórico es 3.





Lab0 | Código, conceptos y report                                                                                    4

## Page 5

Simular Rayleigh · N1, celda 15

 data_rayleigh = rng.rayleigh(5, n)
 plt.hist(data_rayleigh, nbins, density=True)
 plt.show()

 El primer argumento es escala=5 y el segundo tamaño=n. Solo genera valores no negativos. Es asimétrica
 hacia la derecha; su media no es 5, sino 5×sqrt(pi/2), aproximadamente 6.267. Su desviación es
 5×sqrt((4-pi)/2), aproximadamente 3.276. No confundas el parámetro de escala con la media o la desviación.

 Cuatro histogramas y KDE · N1, celda 17

 from scipy.stats import norm
 fig, ax = plt.subplots(figsize=(10,8), ncols=2, nrows=2)
 fig.suptitle('Histograms - Fitting a normal distribution', fontsize=14)
 sns.histplot(data=data_normal, kde=True, ax=ax[0][0])
 sns.histplot(data=data_uniform, kde=True, ax=ax[0][1])
 sns.histplot(data=data_laplace,  kde=True, ax=ax[1][0])
 sns.histplot(data=data_rayleigh, kde=True, ax=ax[1][1])
 ax[0][0].set_title('Normal')
 ax[0][1].set_title('Uniform')
 ax[1][0].set_title('Laplace')
 ax[1][1].set_title('Rayleigh')


 plt.show()

 subplots crea una figura y una matriz ax de 2×2 ejes. ax[0][1] es arriba a la derecha. Cada histplot dibuja el
 conjunto correspondiente en un eje y kde=True añade una estimación suave de densidad, adaptada a la
 escala de representación del histograma. set_title titula cada panel y suptitle, toda la figura.

 Corrección conceptual: aunque el título original dice «Fitting a normal distribution», este bloque no ajusta ni
 dibuja una normal. Importa norm pero no lo usa. Para una comparación paramétrica se puede superponer
 stats.norm.pdf con media y desviación estimadas sobre un histograma de densidad.





Lab0 | Código, conceptos y report                                                                                    5

## Page 6

Figura guardada en notebook 1, celda 17. Salida del archivo suministrado.





Lab0 | Código, conceptos y report                                                                                    6

## Page 7

Comparar acumuladas · N1, celda 19

 fig, ax = plt.subplots(figsize=(10,8), ncols=2, nrows=2)
 fig.suptitle('Cumulative distribution function', fontsize=14)
 npoints = 10000


 plt.subplot(2,2,1)
 x = np.linspace(np.min(data_normal),np.max(data_normal),npoints)
 ncdf = ss.norm.cdf(x,np.mean(data_normal),np.std(data_normal));
 plt.plot(x,ncdf)
 plt.hist(data_normal, npoints, density=True,histtype='step',cumulative=True,color='r')
 plt.title('Normal')


 plt.subplot(2,2,2)
 x = np.linspace(np.min(data_uniform),np.max(data_uniform),npoints)
 ncdf = ss.norm.cdf(x,np.mean(data_uniform),np.std(data_uniform));
 plt.plot(x,ncdf)
 plt.hist(data_uniform, npoints, density=True,histtype='step',cumulative=True,color='r')
 plt.title('Uniform')


 plt.subplot(2,2,3)
 x = np.linspace(np.min(data_laplace),np.max(data_laplace),npoints)
 ncdf = ss.norm.cdf(x,np.mean(data_laplace),np.std(data_laplace));
 plt.plot(x,ncdf)
 plt.hist(data_laplace, npoints, density=True,histtype='step',cumulative=True,color='r')
 plt.title('Laplace')


 plt.subplot(2,2,4)
 x = np.linspace(np.min(data_rayleigh),np.max(data_rayleigh),npoints)
 ncdf = ss.norm.cdf(x,np.mean(data_rayleigh),np.std(data_rayleigh));
 plt.plot(x,ncdf)
 plt.hist(data_rayleigh, npoints, density=True,histtype='step',cumulative=True,color='r')
 plt.title('Rayleigh')


 plt.show()

 La rejilla x contiene 10000 posiciones entre mínimo y máximo. ss.norm.cdf(x, media, desviación) evalúa una
 CDF normal ajustada por momentos. plot la dibuja en azul; hist con cumulative=True, density=True e
 histtype="step" representa una acumulada basada en bins en rojo.

 subplot(2,2,k) selecciona uno de cuatro paneles numerados desde 1. El bloque repite el mismo procedimiento
 cambiando los datos. np.std usa ddof=0 por defecto: aquí describe la muestra y define la curva de referencia.
 No confundas ese uso con la desviación muestral ddof=1 que se utilizará para inferencia en Q6.





Lab0 | Código, conceptos y report                                                                                    7

## Page 8

Figura guardada en notebook 1, celda 19. Salida del archivo suministrado.

 Calcular momentos para las cuatro muestras · N1, celda 21

 all_data = np.vstack((data_normal,data_uniform, data_laplace, data_rayleigh))
 dkurt = ss.kurtosis(all_data,axis=1)
 dskew = ss.skew(all_data,axis=1)


 dist = ('Normal','Uniform','Laplace','Rayleigh')
 pos = np.arange(len(dist))


 fig, ax = plt.subplots(figsize=(10,8), ncols=2, nrows=1)


 plt.subplot(2,1,1)
 plt.bar(pos, dkurt, align='center')
 plt.xticks(pos,dist)
 plt.title('Kurtosis (-3)')


 plt.subplot(2,1,2)
 plt.bar(pos, dskew, align='center')
 plt.xticks(pos,dist)
 plt.title('Skewness')


 plt.show()

 vstack apila cuatro vectores por filas y crea una matriz (4,100000). axis=1 reduce las columnas dentro de
 cada fila: sale una estadística por distribución, forma (4,). Con axis=0 obtendrías 100000 resultados




Lab0 | Código, conceptos y report                                                                                    8

## Page 9

calculados sobre grupos de solo cuatro valores, que no responden a la pregunta.

 ss.kurtosis devuelve exceso de curtosis por defecto; ss.skew, asimetría. arange genera posiciones 0,1,2,3 y
 xticks les pone nombres. El código mezcla subplots(1 fila,2 columnas) con subplot(2 filas,1 columna); es más
 claro crear directamente dos ejes verticales. La celda 25 presenta una alternativa más limpia.

 Comparar cuantiles normales · N1, celda 23

 fig, ax = plt.subplots(figsize=(10,8), ncols=2, nrows=2)
 fig.suptitle('Quantile-quantile plot', fontsize=14)


 plt.subplot(2,2,1)
 ss.probplot(data_normal, plot=plt)
 plt.title('Normal')


 plt.subplot(2,2,2)
 ss.probplot(data_uniform, plot=plt)
 plt.title('Uniform')


 plt.subplot(2,2,3)
 ss.probplot(data_laplace, plot=plt)
 plt.title('Laplace')


 plt.subplot(2,2,4)
 ss.probplot(data_rayleigh, plot=plt)
 plt.title('Rayleigh')


 plt.show()

 ss.probplot usa por defecto una normal y estima una recta de referencia. plot=plt envía el dibujo al panel
 seleccionado. En la normal se espera alineación; en la uniforme, extremos limitados; en Laplace, mayor
 separación en colas; en Rayleigh, curvatura asimétrica. Son patrones diagnósticos, no una identificación
 automática de distribución.





Lab0 | Código, conceptos y report                                                                                    9

## Page 10

Figura guardada en notebook 1, celda 23. Salida del archivo suministrado.

 Ampliación guardada: momentos anotados · N1, celda 25

 # Compare sample moments with the theoretical reference values.
 samples = [data_normal, data_uniform, data_laplace, data_rayleigh]
 names = ['Normal', 'Uniform', 'Laplace', 'Rayleigh']
 skewness = ss.skew(np.vstack(samples), axis=1)
 excess = ss.kurtosis(np.vstack(samples), axis=1)
 fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))
 for ax, values, label in zip(axes, [skewness, excess],
                            ['Skewness', 'Excess kurtosis']):
     ax.bar(names, values, color=['#3f77a8', '#c48a3a', '#548d72', '#986b9d'])
     ax.axhline(0, color='black', linewidth=0.8)
     ax.set_ylabel(label)
     for i, value in enumerate(values):
         ax.annotate(f'{value:.3f}', (i, value), xytext=(0, 5 if value >= 0 else -14),
                     textcoords='offset points', ha='center', fontsize=9)
     ax.margins(y=0.2)
 fig.tight_layout()
 plt.show()

 samples y names mantienen el mismo orden. zip empareja cada eje con sus valores y etiqueta; enumerate da
  el índice y el valor de cada barra. annotate coloca el número con tres decimales; el desplazamiento cambia
 según sea positivo o negativo para que se lea bien. axhline(0) dibuja la referencia y tight_layout reduce
 solapamientos. Este bloque cambia la presentación, no la definición de los momentos.




Lab0 | Código, conceptos y report                                                                                   10

## Page 11

Figura guardada en notebook 1, celda 25. Salida del archivo suministrado.

 Ampliación guardada: ECDF exacta menos CDF normal · N1, celda
 26

 # Exact ECDF minus the matched normal CDF on a common standardised scale.
 samples = [data_normal, data_uniform, data_laplace, data_rayleigh]
 names = ['Normal', 'Uniform', 'Laplace', 'Rayleigh']
 z = np.linspace(-4, 4, 3001)
 fig, axes = plt.subplots(2, 2, figsize=(10, 6), sharex=True, sharey=True)
 for ax, name, x in zip(axes.flat, names, samples):
     grid = x.mean() + x.std() * z
     empirical = np.searchsorted(np.sort(x), grid, side='right') / len(x)
     difference = empirical - ss.norm.cdf(z)
     ax.plot(z, difference, color='#28669a')
     ax.axhline(0, color='black', linewidth=0.8)
     ax.set_title(name)
     ax.set_ylim(-0.10, 0.10)
     ax.set_xlabel('z = (x - sample mean) / sample SD')
     ax.set_ylabel('Empirical CDF - normal CDF')
     ax.grid(alpha=0.2)
 fig.tight_layout()
 plt.show()

 z es una rejilla común de valores estandarizados. Para cada muestra, grid=media+desviación×z vuelve a sus
 unidades. sort ordena los datos; searchsorted(..., side="right") cuenta cuántos valores son menores o iguales
 a cada punto, incluidos empates. Al dividir por len(x), resulta la ECDF.

 norm.cdf(z) es la normal estándar; equivale a comparar la normal con media y desviación de cada muestra en
 su propia escala. Si difference es positiva, hay más proporción acumulada observada que bajo esa referencia.
 Si es negativa, hay menos. sharex y sharey facilitan comparar paneles; axes.flat recorre los cuatro ejes de
 una matriz. El gráfico es descriptivo: estimar parámetros y restar CDF no produce un p-valor.





Lab0 | Código, conceptos y report                                                                                   11

## Page 12

Figura guardada en notebook 1, celda 26. Salida del archivo suministrado.

 Report · Q1

 Describe brevemente las conclusiones de tu análisis (puedes insertar gráficos).

 Respuesta razonada: la normal presenta simetría y un Q-Q aproximadamente lineal; las pequeñas diferencias
 son esperables por muestreo. La uniforme también es simétrica, pero su soporte limitado y exceso de curtosis
 negativo la distinguen de una normal. Laplace tiene simetría y extremos relativamente pesados. Rayleigh
 tiene soporte no negativo y asimetría positiva.

 Las conclusiones deben combinar forma, CDF, Q-Q y momentos. La coincidencia entre CDF empírica y
 normal es aproximada, no «perfecta». No hay que memorizar dónde se cruzan dos curvas en un ejemplo:
 depende de los parámetros y la muestra. En la guía, Q1 se refiere al análisis sintético; el report añade
 además un resumen global de Iris.


   Distribución                    Media               Desviación                  Asimetría             Exceso


   Normal(3,5)                    3                 5                       0                   0


   Uniforme(-0.5,0.5)               0                      sqrt(1/12)                0                         -1.2


   Laplace(0,1)                   0                       sqrt(2)                  0                   3


   Rayleigh(5)                      6.267               3.276                     0.631                 0.245





Lab0 | Código, conceptos y report                                                                                   12

## Page 13

Notebook 2 · Explorar Iris

 Importaciones · N2, celda 4

 import numpy as np              #import numpy with the alias np
 import matplotlib.pyplot as plt #import matplotlib.pyplot with the alias plt
 import pandas as pd             #import pandas with the alias pd
 import seaborn as sns           #import seaborn with the alias sns
 import scipy.stats as ss

 Son las mismas herramientas del notebook 1. Cada notebook debe poder arrancar en una sesión limpia: las
 variables y los imports de otro archivo no aparecen automáticamente aquí.

 Cargar el CSV · N2, celda 7

 iris = pd.read_csv("C:/Users/groli/OneDrive/Documents/MATT/Q2 -
     Tardor/MLEARN/LAB/Lab0/Lab0/Lab0/iris.csv")

 read_csv convierte el archivo en un DataFrame. La ruta absoluta del original funciona en tu ordenador; en
 Colab o en otra carpeta tendrás que usar la ruta donde esté realmente iris.csv. Una ruta inexistente produce
 FileNotFoundError, no un problema estadístico.

 Inspeccionar el principio · N2, celda 9

 iris.head() # print first rows

 head muestra las primeras cinco filas. Permite comprobar nombres de columnas y lectura del separador. Es
 una inspección rápida, no una selección representativa: Iris está ordenado por especie y aquí solo ves setosa.

 Inspeccionar el final · N2, celda 12

 iris.tail()

  tail muestra las últimas cinco filas, aquí de virginica. head y tail no alteran el DataFrame ni muestrean
 aleatoriamente sus filas.

 Consultar tipos · N2, celda 14

 iris.dtypes

 dtypes es un atributo, por eso no lleva paréntesis. Las mediciones deben ser numéricas; species contiene
 texto. Dependiendo de la versión puede mostrarse como str, object o un tipo de cadena. Convertir
 arbitrariamente las especies a números no las transforma en una variable continua.

 Comprobar estructura y ausentes · N2, celda 15

 iris.info()

  info() muestra 150 entradas y 150 valores no nulos por columna: en este CSV no faltan datos. Muestra
 también tipos y memoria. Es una función que imprime un resumen; su retorno no es una nueva tabla. Antes
 de calcular estadísticas conviene comprobar tamaño, tipos y ausentes.

 Resumen descriptivo · N2, celda 17

 iris.describe()

 describe() calcula conteo, media, desviación, mínimo, cuartiles y máximo de columnas numéricas. El 50% es
  la mediana. La desviación de pandas usa ddof=1. El resumen mezcla las tres especies: puede ocultar
 diferencias entre clases; para el análisis de gaussianidad hay que separar cada especie.




Lab0 | Código, conceptos y report                                                                                   13

## Page 14

Filtrar una clase y una variable · N2, celda 20

 x = iris[iris["species"]== "Iris-setosa"]["sepal_length"]
 print(x.shape)
 plt.hist(x,density=True)
 plt.show()

 Primero iris["species"]=="Iris-setosa" crea 150 booleanos. El filtro conserva 50 filas; ["sepal_length"] extrae
 una Series de 50 números, con shape (50,). El histograma representa solo esa combinación. Equivalente:
  iris.loc[iris["species"] == "Iris-setosa", "sepal_length"].

 Los corchetes filtran/seleccionan; == compara; = asigna. Si quisieras escribir valores en una selección, usa
 loc para expresar la modificación con claridad.

 Automatizar los doce histogramas · N2, celda 22

 # itererate over the classes and features
 # extract the data and plot a separated plot with the histogram


 fig, ax = plt.subplots(figsize=(10,10), nrows= 4, ncols=3)
 fig.suptitle('Histograms per class and feature', fontsize=14)
 fig.subplots_adjust(hspace=0.8, wspace=0.4)
 for idx, feat_ in enumerate(["sepal_length","sepal_width","petal_length","petal_width"]):
   for idy, class_ in enumerate(["Iris-setosa","Iris-versicolor","Iris-virginica"]):
   #extract data
     x = iris[iris["species"]== class_][feat_]
     iax = 3*idx+idy+1


     plt.subplot(4,3,iax)
     plt.hist(x,density=True,bins=10)
     plt.title(class_, fontsize=8)
     plt.xlabel(feat_, fontsize=8)
     plt.axis('auto')


 plt.show()

 Hay 4 variables × 3 especies = 12 combinaciones. enumerate devuelve índice y nombre. idx varía de 0 a 3 y
 define la fila; idy, de 0 a 2, define la columna. iax=3*idx+idy+1 transforma esas coordenadas en el índice de
 subplot, que empieza en 1: idx=2, idy=1 da el panel 8.

 Cada iteración vuelve a filtrar la clase y elegir la variable. bins=10 controla el número de barras. hspace y
 wspace separan paneles. Como los ejes pueden autoajustarse, compara también sus escalas: dos formas
 parecidas no implican la misma dispersión.





Lab0 | Código, conceptos y report                                                                                   14

## Page 15

Figura guardada en notebook 2, celda 22. Salida del archivo suministrado.

 FacetGrid: paneles por especie · N2, celda 25

 #from scipy.stats import norm
 for idx, feature in enumerate(list(iris.columns)[:-1]):
   fg = sns.FacetGrid(iris, col='species', height=3)
   fg.map(sns.histplot, feature, kde=True).add_legend()
 plt.show()

  list(iris.columns)[:-1] elimina la última columna, dando por supuesto que es species. Por cada variable,
 FacetGrid crea una columna de paneles por especie y map aplica histplot al subconjunto correspondiente.
 kde=True sigue siendo una KDE. idx no se utiliza en el cuerpo; sería suficiente iterar sobre feature.





Lab0 | Código, conceptos y report                                                                                   15

## Page 16

Si cambiara el orden de columnas, esa selección dejaría de ser fiable. Una alternativa explícita es
 features=["sepal_length", "sepal_width", "petal_length", "petal_width"].

 Comparar histogramas apilados · N2, celda 27

 for idx, feature in enumerate(list(iris.columns)[:-1]):
     sns.histplot(data=iris, x=feature, hue="species",kde=True, bins=30, multiple="stack")
     plt.show()

 hue colorea por especie; multiple="stack" apila los conteos de las clases por bin. El total de cada barra suma
 las aportaciones. bins=30 da una división común para esa gráfica. Es útil para ver composición por rangos,
 aunque el apilado puede dificultar comparar la forma de cada grupo. No interpretes la altura acumulada como
 altura de una sola clase.

 CDF por clase y variable · N2, celda 29

 npoints = 1000
 fig, ax = plt.subplots(figsize=(10,10), nrows=4, ncols=3)
 fig.suptitle('Cumulative distribution function', fontsize=14)
 fig.subplots_adjust(hspace=0.8, wspace=0.4)


 # itererate over the classes and features
 # extract the data and plot a separated plot with the cdf
 for idx, feat_ in enumerate(["sepal_length","sepal_width","petal_length","petal_width"]):
   for idy, class_ in enumerate(["Iris-setosa","Iris-versicolor","Iris-virginica"]):
   #extract data
     x = iris[iris["species"]== class_][feat_]
     iax = 3*idx+idy+1


     plt.subplot(4,3,iax)


     xxx = np.linspace(np.min(x),np.max(x),npoints)
     ncdf = ss.norm.cdf(xxx,np.mean(x),np.std(x));
     plt.plot(xxx,ncdf)
     plt.hist(x, bins=50, density=True,histtype='step',cumulative=True,color='r')
     plt.title(class_, fontsize=8)
     plt.xlabel(feat_, fontsize=8)
     plt.axis('auto')


 plt.show()

 Repite las 12 combinaciones. xxx contiene 1000 puntos de evaluación; no son 1000 nuevas observaciones.
 ncdf calcula una normal con parámetros del grupo. La curva roja procede de un histograma acumulado de 50
 bins, mientras que cada grupo solo tiene 50 observaciones.

 Las diferencias de forma importan más que la apariencia suave de la curva azul. Para una ECDF exacta,
 puedes usar sort y searchsorted como en N1, celda 26. Con datos redondeados, los empates son naturales.





Lab0 | Código, conceptos y report                                                                                   16

## Page 17

Figura guardada en notebook 2, celda 29. Salida del archivo suministrado.





Lab0 | Código, conceptos y report                                                                                   17

## Page 18

Q-Q de las doce combinaciones · N2, celda 36

 fig, ax = plt.subplots(figsize=(10,10), nrows=4, ncols=3)
 fig.suptitle('Quantile-quantile plot', fontsize=14)
 fig.subplots_adjust(hspace=0.8, wspace=0.4)


 # itererate over the classes and features
 # extract the data and plot a separated plot with the cdf
 for idx, feat_ in enumerate(["sepal_length","sepal_width","petal_length","petal_width"]):
   for idy, class_ in enumerate(["Iris-setosa","Iris-versicolor","Iris-virginica"]):
   #extract data
     x = iris[iris["species"]== class_][feat_]
     iax = 3*idx+idy+1


     plt.subplot(4,3,iax)


     ss.probplot(x, plot=plt)
     plt.title(class_, fontsize=8)
     plt.xlabel(feat_, fontsize=8)
     plt.axis('auto')


 plt.show()

 Esta celda se explica antes de las 31-34 para completar Q2. Cada panel ordena los 50 valores de su
 combinación y los compara con cuantiles normales. El xlabel del código se sustituye por el nombre de la
 feature, pero el eje horizontal sigue conteniendo cuantiles normales teóricos, no las mediciones de esa
 variable. El eje vertical contiene los valores ordenados en cm.

 Las alineaciones centrales son compatibles con una normal; desviaciones sistemáticas en extremos o una
 curvatura marcada señalan problemas. No etiquetes como Rayleigh o Laplace una especie solo porque
 algunos puntos se parezcan a un patrón.





Lab0 | Código, conceptos y report                                                                                   18

## Page 19

Figura guardada en notebook 2, celda 36. Salida del archivo suministrado.

 Report · Q2

 Para cada clase y variable, analiza histogramas, CDF y gráficos normales. ¿Podemos asumir
 una distribución gaussiana para alguna variable?

 Cómo responder: describe simetría y forma en el histograma, proximidad de acumuladas y alineación del
 Q-Q. Después formula una conclusión prudente por combinación. sepal_length es una aproximación normal
 razonable dentro de las tres especies. petal_width de setosa presenta la incompatibilidad más clara.

 Con 50 observaciones y medidas redondeadas no esperes curvas ideales. petal_width de versicolor parece
 bastante simétrica, pero los tests de Q7 rechazan al 5%. La simetría visual no garantiza normalidad. La tabla
 siguiente resume el diagnóstico descriptivo; Q7 añade evidencia formal.





Lab0 | Código, conceptos y report                                                                                   19

## Page 20

Variable               Setosa                               Versicolor                             Virginica


   sepal_length            Casi simétrica; Q-Q próximo a       Aproximación normal razonable.    Buen centro; algunos extremos se
                               recta.                                                                  desvían.


   sepal_width            Casi simétrica; desviaciones de      Asimetría negativa moderada.       Asimetría positiva moderada.
                              colas.


   petal_length            Casi simétrica; extremos            Asimetría negativa y desviación      Asimetría positiva.
                            relativamente destacados.            izquierda.


   petal_width              Asimetría positiva clara; mal        Casi simétrica; revisar Q7.          Casi simétrica; exceso negativo.
                             ajuste normal.


 Curtosis por especie · N2, celda 31

 iris.groupby('species').apply(pd.DataFrame.kurt)

 groupby separa los datos por species; apply aplica DataFrame.kurt a cada grupo. pandas proporciona exceso
 de curtosis con corrección de sesgo. El resultado debería contener una fila por especie y una columna por
 variable. Para evitar depender de si la versión incluye species dentro del grupo, selecciona explícitamente
 columnas numéricas: iris.groupby("species")[features].agg(lambda x: x.kurt()).

 Asimetría por especie · N2, celda 32

 #iris.groupby('species').skew(axis=0) original line
 iris.groupby('species').skew() #fixed line

 groupby(...).skew() obtiene una asimetría por variable y clase. La línea comentada no se ejecuta. El
 comentario «fixed line» documenta el cambio de API realizado en el notebook; la idea estadística es la
 misma: reducir las observaciones de cada grupo, manteniendo las cuatro variables separadas.

 Comprobar una curtosis con SciPy · N2, celda 34

 # kurtosis just for "Iris-setosa" and "sepal_length"
 x = iris[iris["species"]== "Iris-setosa"]["sepal_length"]
 ss.kurtosis(x,bias=False)

 Se seleccionan los 50 sepal_length de setosa. bias=False solicita la corrección de sesgo y hace comparable
  el resultado con pandas; fisher=True es el valor por defecto y significa restar 3. En N1 se usaban los defaults
 de SciPy con bias=True: son estimadores distintos y pueden diferir especialmente con n pequeño.

 Report · Q3

 Analiza asimetría y curtosis para cada variable y clase.

 Qué significan: asimetría positiva apunta a una desviación hacia valores altos; negativa, hacia bajos. El
 exceso de curtosis compara el cuarto momento estandarizado con la normal. Son medidas de forma, no de
 escala: cambiar cm a mm no altera estos valores.

 En setosa destaca petal_width (asimetría alrededor de 1.197 y exceso 1.566). En versicolor destaca la
 asimetría negativa de petal_length, aproximadamente -0.607, pese a exceso cercano a 0. En virginica,
 sepal_length tiene momentos próximos a los normales, mientras petal_length presenta asimetría positiva.
 Ninguna pareja de momentos basta para demostrar gaussianidad.





Lab0 | Código, conceptos y report                                                                                   20

## Page 21

Especie                    Variable                                     Asimetría                 Exceso


   setosa                    sepal_length                               0.120                        -0.253


   setosa                    sepal_width                                0.107                      0.889


   setosa                     petal_length                                0.072                      1.032


   setosa                     petal_width                                1.197                      1.566


    versicolor                 sepal_length                               0.105                        -0.533


    versicolor                 sepal_width                                  -0.363                       -0.366


    versicolor                  petal_length                                 -0.607                      0.048


    versicolor                  petal_width                                  -0.031                       -0.410


    virginica                   sepal_length                               0.118                      0.033


    virginica                  sepal_width                                0.366                      0.706


    virginica                   petal_length                                0.549                        -0.154


    virginica                   petal_width                                  -0.129                       -0.602


 Boxplot con pandas · N2, celda 38

 iris.boxplot(column="petal_length", by= "species",figsize= (6,6))
 plt.show()

 column elige qué medir y by define los grupos. La línea interior marca la mediana; la caja va de Q1 a Q3; los
 bigotes se extienden hasta observaciones dentro de los límites de 1.5×IQR. Los puntos más allá se marcan
 como posibles atípicos, no como errores confirmados.

 La misma comparación con Seaborn · N2, celda 40

 sns.boxplot(x='species',y='petal_length', data=iris)
 plt.draw()

 x es una categoría, y una medición y data contiene la tabla. No es un gráfico de puntos individuales aunque
 tenga dos ejes. plt.draw solicita actualizar el dibujo; show se utiliza normalmente para mostrar las figuras al
 terminar.





Lab0 | Código, conceptos y report                                                                                   21

## Page 22

Construir los otros tres boxplots · N2, celda 42

 #Add code here:
 features = ['petal_width', 'sepal_length', 'sepal_width']
 titles = ['Anchura del pétalo', 'Longitud del sépalo', 'Anchura del sépalo']
 species = ['Iris-setosa', 'Iris-versicolor', 'Iris-virginica']
 colors = dict(zip(species, sns.color_palette('Set2', 3)))


 fig, axes = plt.subplots(
     1, 3, figsize=(15, 5), constrained_layout=True
 )
 fig.suptitle(
     'Comparación de medidas por especie',
     fontsize=16,
     fontweight='bold'
 )


 for ax, feature, title in zip(axes, features, titles):
     sns.boxplot(
         data=iris,
         x='species',
         y=feature,
         hue='species',
         order=species,
         hue_order=species,
         palette=colors,
         dodge=False,
         width=0.6,
         ax=ax
     )


     # Las especies ya están identificadas en el eje horizontal.
     if ax.get_legend() is not None:
         ax.get_legend().remove()


     ax.set_title(title, fontsize=13, pad=12)
     ax.set_xlabel('')
     ax.set_ylabel('Medida (cm)')
     ax.set_xticks(range(3))
     ax.set_xticklabels(['Setosa', 'Versicolor', 'Virginica'])


     ax.set_axisbelow(True)
     ax.grid(axis='y', alpha=0.25)
     sns.despine(ax=ax)


 plt.show()

 Esta era una zona «Add code here». Se empieza por enumerar las tres variables pendientes, sus títulos y las
 especies. dict(zip(...)) crea un diccionario especie→color para mantener el color estable. subplots crea tres
 ejes en una fila; zip empareja cada eje con una variable y su título.

 Dentro del bucle, x agrupa y y selecciona la medición. hue replica la especie para asignar colores; order y
 hue_order fijan el mismo orden. dodge=False evita desplazar cajas dentro de cada categoría. ax=ax manda el
 gráfico al panel correcto. Se retira la leyenda porque las etiquetas del eje ya identifican clases.

 set_ylabel conserva las unidades en cm; set_xticks/labels abrevia nombres; grid dibuja referencias
 horizontales; despine elimina bordes decorativos. Estas últimas líneas afectan a la presentación, no a los
 datos ni a los estadísticos.





Lab0 | Código, conceptos y report                                                                                   22

## Page 23

Figura guardada en notebook 2, celda 42. Salida del archivo suministrado.

 Report · Q4

 Crea boxplots para todas las variables y analiza si hay diferencias «significativas» entre
 clases.

 Respuesta: las diferencias visuales más claras están en pétalos. La longitud de pétalo de setosa va de 1.0 a
 1.9 cm, frente a 3.0-5.1 de versicolor y 4.5-6.9 de virginica. Las dos últimas se solapan; sus medianas
 distintas no garantizan separación de todas las flores. En sépalos hay más solapamiento, especialmente para
 anchura.

 Matiz de examen: un boxplot no calcula significación estadística. Puedes afirmar diferencias descriptivas
 claras; para contrastar diferencias entre poblaciones haría falta un contraste adecuado y sus supuestos.
 Tampoco debes eliminar automáticamente los puntos fuera de los bigotes.


   Variable                        Mediana setosa              Mediana versicolor            Mediana virginica


   sepal_length                       5.00                           5.90                           6.50


   sepal_width                        3.40                           2.80                           3.00


   petal_length                       1.50                           4.35                           5.55


   petal_width                        0.20                           1.30                           2.00


 Violinplot · N2, celda 44

 sns.violinplot(x="species", y="petal_length", data=iris, hue="species")
 plt.draw()

 El violín dibuja una densidad estimada a ambos lados del eje de cada grupo. Su anchura local indica
 concentración relativa, no el ancho de un intervalo de confianza. Ayuda a ver formas que una caja oculta, pero
  el suavizado puede generar apariencia de continuidad e incluso prolongaciones fuera de los datos
 observados. Combínalo con tamaño muestral y valores reales.

 Dispersión sin clases · N2, celda 46

 iris.plot(kind='scatter',x='sepal_length',y='sepal_width')
 plt.draw()

 Cada punto es una flor con longitud y anchura de sépalo. Sirve para buscar relación, agrupaciones y atípicos.
 Al no colorear por especie, mezclas poblaciones y puedes ocultar relaciones dentro de cada grupo.





Lab0 | Código, conceptos y report                                                                                   23

## Page 24

Dispersión y marginales · N2, celda 48

 sns.jointplot(x="sepal_length", y="sepal_width", data=iris);

  jointplot combina la relación de dos variables con sus distribuciones marginales. Una marginal describe una
 variable ignorando la otra. El punto y las distribuciones laterales responden a preguntas distintas. El punto y
 coma final solo puede suprimir la representación textual del objeto en el notebook.

 Añadir la clase como color · N2, celda 50

 sns.jointplot(x="sepal_length", y="sepal_width", data=iris, hue="species");

 hue="species" permite comprobar si la relación global viene de diferencias entre especies o de variación
 dentro de ellas. Una tendencia agregada puede ser muy distinta de las tendencias por grupo. Correlación no
 implica causalidad ni necesariamente buena separación de clases.

 Pairplot: todos los pares · N2, celda 52

 sns.pairplot(iris, hue="species", height=3);
 plt.draw()

 pairplot cruza las cuatro variables numéricas. Fuera de la diagonal muestra dispersión por pares; en la
 diagonal, distribuciones univariantes. hue colorea las clases y height fija el tamaño de cada panel. La matriz
 permite elegir candidatos de variables para clasificar, pero no mide exactitud predictiva en datos nuevos.





Lab0 | Código, conceptos y report                                                                                   24

## Page 25

Figura guardada en notebook 2, celda 52. Salida del archivo suministrado.

 Report · Q5

 Analiza el scatter plot. ¿Están relacionadas las variables? ¿Qué puedes decir de la
 separabilidad de las clases?

 En el conjunto completo, petal_length y petal_width tienen relación positiva muy fuerte (r≈0.963). sepal_length
 también se relaciona positivamente con ambas medidas de pétalo (≈0.872 y ≈0.818). La correlación global
 entre longitud y anchura de sépalo es débil y negativa (≈-0.109). Parte de estas relaciones viene de
 diferencias entre especies.

 Setosa queda claramente separada usando pétalos. Versicolor y virginica se distinguen mejor con pétalos que
 con sépalos, aunque conservan solapamiento. Dos features correlacionadas pueden aportar información
 redundante; que exista correlación entre variables no garantiza separabilidad de clases. Estas observaciones
 son exploratorias, sin entrenar ni evaluar un clasificador.





Lab0 | Código, conceptos y report                                                                                   25

## Page 26

Notebook 3 · De un enunciado a una solución

 Este notebook contiene el código que debías construir. La idea no es aprender una receta opaca: para cada
 pregunta identifica qué población estudias, qué parámetro o hipótesis necesitas, qué datos entran y qué
 salida debes presentar. Primero resuelve una combinación; después generaliza con bucles.

 Preparar un notebook autónomo · N3, celda 1

 import numpy as np
 import pandas as pd
 from scipy import stats
 from pathlib import Path
 path = Path('iris.csv')
 if not path.exists():
     path = Path('LAB/Lab0/Lab0/Lab0/iris.csv')
 iris = pd.read_csv(path)
 features = list(iris.columns[:-1])
 print(iris.groupby('species').size())

 Importa numpy, pandas y stats de SciPy. Aquí el alias es stats, mientras en los anteriores era ss: ambos
 apuntan al mismo módulo. Path representa rutas de archivos. Se prueba iris.csv en el directorio actual y, si no
 existe, una ruta relativa al proyecto. No busca en todo el ordenador: si ninguna ruta existe, la lectura falla.

 features toma todas las columnas salvo la última, asumiendo que species está al final. groupby(...).size()
 cuenta filas de cada clase y permite comprobar que hay 50 por especie. Este control evita usar n=150 en un
 intervalo de una sola especie. Para hacerlo portable, sitúa iris.csv junto al notebook y comprueba el directorio
 de trabajo.

 Report · Q6

 Elige una variable y calcula la media y los intervalos de confianza al 95%, 99% y 99.9% para
 las tres clases. La guía pide hacerlo manualmente y también con stats.t.interval.

 Elegimos sepal_length, como en tu notebook. La pregunta busca la media poblacional de cada especie, no el
 valor de una flor futura. Necesitamos tres grupos separados y tres niveles para cada grupo: nueve intervalos.
 La aproximación normal dentro de cada especie es razonable a la vista del EDA. Las flores se tratan como
 observaciones independientes.

 Q6 · Qué es un intervalo de confianza y cuándo usarlo

 La media observada es una estimación puntual. Un intervalo añade un margen que representa la
 incertidumbre de esa estimación debida al muestreo. Se usa cuando quieres estimar un parámetro
 poblacional y expresar la precisión disponible, por ejemplo la longitud media del sépalo de setosa.

 Un procedimiento de confianza 95% cubriría la media verdadera en aproximadamente el 95% de muestras
 repetidas, bajo los supuestos del método. Una vez calculado este intervalo concreto, la media fija está dentro
 o fuera: el 95% describe el procedimiento. No significa que el intervalo contenga el 95% de flores ni que el
 95% de los valores observados caiga en él.

 Q6 · Por qué aparece la t de Student

 Si conociéramos la desviación poblacional, podríamos construir un intervalo normal usando esa desviación.
 Aquí no la conocemos: la estimamos con s. Esa incertidumbre adicional se refleja con una distribución t,
 cuyas colas son más anchas. Para muestras normales independientes, el estadístico (x_bar - mu)/(s/sqrt(n))
 sigue una t con n-1 grados de libertad. Con tamaños mayores, la t se aproxima a la normal.





Lab0 | Código, conceptos y report                                                                                   26

## Page 27

El intervalo t es exacto bajo muestreo normal independiente. Con datos no normales puede ser una
 aproximación razonable para medias si la muestra es suficiente y no hay asimetría o extremos problemáticos.
 n=50 no es una garantía universal; el EDA sirve para valorar el contexto.

 n = numero de observaciones de UNA especie
 x_bar = sum(x) / n
 s = sqrt(sum((x - x_bar)**2) / (n - 1))
 SE = s / sqrt(n)
 alpha = 1 - confianza
 df = n - 1
 t_critico = t.ppf(1 - alpha/2, df)
 IC = (x_bar - t_critico*SE, x_bar + t_critico*SE)


   Elemento                            Significado y motivo


   s                                   Dispersión entre flores individuales. Se estima con ddof=1.


  SE = s / sqrt(n)                       Error estándar: estima cuánto varía la media entre muestras. Es menor que s.


    df = n - 1                        Grados de libertad: al estimar la media, las desviaciones suman 0 y queda una restricción.


   alpha = 1 - confianza                Probabilidad total que queda fuera del intervalo bilateral.


   1 - alpha/2                          Probabilidad acumulada del extremo superior: repartimos alpha entre las dos colas.


   ppf                              Función cuantil, inversa de la CDF. Convierte una probabilidad acumulada en un valor crítico.





Lab0 | Código, conceptos y report                                                                                   27

## Page 28

Q6 · Construir primero un solo caso

 Ampliación didáctica que completa la guía. Este bloque no estaba en tu notebook: hace explícito el cálculo
 manual y lo compara con la función. Usa NumPy para media y desviación, tal como pide el enunciado.

 x = iris.loc[iris['species'] == 'Iris-setosa',
              'sepal_length'].to_numpy()
 n = len(x)
 media = np.mean(x)
 s = np.std(x, ddof=1)
 se = s / np.sqrt(n)
 confianza = 0.95
 alfa = 1 - confianza
 grados = n - 1
 t_critico = stats.t.ppf(1 - alfa/2, df=grados)
 margen = t_critico * se
 ic_manual = (media - margen, media + margen)
 ic_funcion = stats.t.interval(confianza, df=grados,
                              loc=media, scale=stats.sem(x))
 print(media, s, se, t_critico)
 print(ic_manual, ic_funcion)
 assert np.allclose(ic_manual, ic_funcion)

 Cómo pensé la solución: primero filtré las observaciones de la población objetivo; después calculé su media y
  la incertidumbre de esa media; elegí el cuantil t que deja 2.5% a cada lado; multipliqué ese cuantil por el error
 estándar; y finalmente sumé/resté el margen. La función compacta debe reproducir esos mismos pasos.

 Lectura línea a línea. loc selecciona filas y columna en una sola operación. to_numpy obtiene un vector. len
 mide el número de flores seleccionadas. ddof=1 divide la varianza por n-1, mientras el default de np.std es 0.
 sqrt toma una raíz cuadrada. ppf(0.975,49) da aproximadamente 2.0096. allclose compara numéricamente las
 dos parejas sin exigir igualdad bit a bit.

 Para setosa: n=50; media=5.0060 cm; s=0.352490 cm; SE=0.049850 cm; t*=2.009575; margen≈0.100176
 cm. El intervalo es [4.905824, 5.106176] cm. Observa que el margen se calcula con SE, no con s.

 Q6 · Generalizar a las tres especies y niveles

 filas_ic = []
 for especie, grupo in iris.groupby('species', sort=False):
     x = grupo['sepal_length'].to_numpy()
     n = len(x)
     media = np.mean(x)
     s = np.std(x, ddof=1)
     se = s / np.sqrt(n)
     for confianza in [0.95, 0.99, 0.999]:
         alfa = 1 - confianza
         tcrit = stats.t.ppf(1 - alfa/2, df=n-1)
         manual = (media - tcrit*se, media + tcrit*se)
         automatico = stats.t.interval(
             confianza, df=n-1, loc=media, scale=stats.sem(x))
         assert np.allclose(manual, automatico)
         filas_ic.append({'species': especie,
                          'confianza': confianza,
                          'media': media,
                          'inferior': manual[0],
                          'superior': manual[1]})
 print(pd.DataFrame(filas_ic).to_string(index=False))

 El bucle externo cambia de especie; el interno, de confianza. Guardamos una fila por intervalo: 3×3=9 filas. Tu
 notebook usa una fila por especie y tres columnas de intervalos; ambas estructuras expresan los mismos
 resultados. append guarda un diccionario por fila y DataFrame convierte la lista de diccionarios en una tabla.





Lab0 | Código, conceptos y report                                                                                   28

## Page 29

Q6: entender la solución compacta original · N3, celda 3

 resultados = []
 for especie, grupo in iris.groupby('species', sort=False):
     x = grupo['sepal_length']
     fila = {'species': especie, 'mean': x.mean()}
     for confianza in [0.95, 0.99, 0.999]:
         fila[f'IC {confianza}'] = stats.t.interval(confianza, len(x)-1, loc=x.mean(),
     scale=stats.sem(x))
     resultados.append(fila)
 print(pd.DataFrame(resultados).to_string(index=False))

 resultados=[] crea una lista vacía para las tres filas. groupby entrega pares (nombre de especie, tabla del
 grupo); sort=False conserva el orden de aparición. x selecciona la feature. fila empieza con la especie y su
 media.

 El bucle de confianza añade claves como "IC 0.95" mediante una f-string. stats.t.interval recibe confianza, n-1
 grados, loc=media y scale=error estándar. stats.sem calcula ese error usando ddof=1 por defecto. La función
 devuelve una tupla (inferior, superior), que se almacena en el diccionario.

 append se ejecuta después de los tres niveles: por eso queda una fila por especie. to_string(index=False)
 muestra una tabla sin numeración de filas. Por qué scale no es s: aquí modelas incertidumbre de la media,
 cuya escala es s/sqrt(n), no dispersión individual.

 Q6 · Tabla comprobada con tu CSV


   Especie           Media        IC 95%                        IC 99%                        IC 99.9%


   setosa             5.0060        [4.9058, 5.1062]                 [4.8724, 5.1396]                  [4.8315, 5.1805]


    versicolor          5.9360        [5.7893, 6.0827]                 [5.7404, 6.1316]                  [5.6805, 6.1915]


    virginica           6.5880        [6.4073, 6.7687]                 [6.3470, 6.8290]                  [6.2732, 6.9028]


 Interpretación. Setosa tiene la menor media estimada y virginica la mayor. A igualdad de grupo, más
 confianza exige más anchura. A igualdad aproximada de s y confianza, aumentar n reduce el error estándar.
 Para reducir aproximadamente a la mitad el margen hace falta cuadruplicar n; con t hay además un pequeño
 cambio del cuantil por los grados de libertad.

 Los intervalos de estas medias están separados, pero no sustituyen directamente un contraste específico de
 diferencias ni describen el solapamiento de flores individuales. Un intervalo de predicción de una nueva
 observación respondería a otra pregunta y sería más ancho.





Lab0 | Código, conceptos y report                                                                                   29

## Page 30

Q7 · Contrastar normalidad con sentido

 Report · Q7

 Programa Shapiro-Wilk y Anderson-Darling para todas las variables y clases. Para
 alpha=0.05 y alpha=0.01, indica la decisión y el p-valor o el estadístico y valor crítico. Explica
 qué significan.

 Hay 4 variables × 3 clases = 12 muestras a examinar. En cada una, H0: los datos proceden de una
 distribución normal; H1: no proceden de una normal. La media y la desviación no están fijadas a 0 y 1.
 Aplicamos dos procedimientos a los mismos datos y evaluamos cada resultado en dos niveles.

 Alpha es el riesgo nominal de rechazar H0 cuando H0 es cierta, bajo los supuestos del contraste. Se elige
 antes de decidir. 0.01 exige evidencia más fuerte que 0.05: si rechazas al 1%, también rechazas al 5% con el
 mismo test y muestra; la implicación contraria no vale.

 Q7 · Qué es el p-valor

 El p-valor cuantifica la probabilidad, suponiendo H0 y el modelo del contraste, de obtener un estadístico al
 menos tan incompatible con H0 como el observado. Un valor pequeño señala que el resultado sería poco
 habitual bajo normalidad. No es P(H0 verdadera), no mide cuánto importa una diferencia y no es la
 probabilidad de que «los datos sean aleatorios».

 Si p<alpha, rechazamos H0. Si p≥alpha, no rechazamos H0: no hay evidencia suficiente a ese nivel. Un test
 puede no detectar una desviación con pocos datos; con muchos datos puede detectar una desviación
 pequeña. Por eso se acompaña de gráficos y del contexto del análisis.

 Q7 · Shapiro-Wilk: qué devuelve y cómo usarlo

 Shapiro-Wilk compara el patrón de los valores ordenados con el esperado bajo normalidad. Devuelve W y un
 p-valor. Un W próximo a 1 suele indicar mayor concordancia; valores menores indican desviación. La decisión
 del código usa el p-valor, no compara W con alpha. Se usa como contraste univariante de normalidad, una
 variable de una clase cada vez.

 x = iris.loc[iris['species'] == 'Iris-versicolor', 'petal_width']
 sw = stats.shapiro(x)
 print(sw.statistic, sw.pvalue)
 for alfa in [0.05, 0.01]:
     decision = 'Rechazar' if sw.pvalue < alfa else 'No rechazar'
     print(alfa, decision)

 En este ejemplo p≈0.027278. Al 5%, 0.027278<0.05 y se rechaza. Al 1%, 0.027278>0.01 y no se rechaza. No
 cambian los datos, W ni p: cambia el nivel de exigencia. Evita decir que la variable «se ha vuelto normal al
 1%».

 Q7 · Anderson-Darling: estadístico y valor crítico

 Anderson-Darling compara la distribución empírica con el modelo normal y da especial peso a discrepancias
 en las colas. Un A² mayor representa peor ajuste. En la interfaz usada por tu notebook, devuelve un
 estadístico y arrays de niveles y valores críticos. Un valor crítico es el umbral del estadístico para un nivel
 dado; no es una probabilidad ni un p-valor.





Lab0 | Código, conceptos y report                                                                                   30

## Page 31

ad = stats.anderson(x, dist='norm')
 print(ad.statistic)
 print(ad.significance_level)
 print(ad.critical_values)
 alfa = 0.05
 indice = np.flatnonzero(
     np.isclose(ad.significance_level, 100*alfa))[0]
 critico = ad.critical_values[indice]
 decision = 'Rechazar' if ad.statistic > critico else 'No rechazar'

 Para n=50, los niveles devueltos son [15,10,5,2.5,1], expresados en porcentaje. Por eso se busca
 100×0.05=5, no 0.05. Los valores críticos correspondientes son [0.552,0.621,0.740,0.859,1.019]. Al 1% el
 umbral es mayor porque hay que exigir evidencia más fuerte.

 En petal_width de versicolor A²≈0.956851: supera 0.740 (rechazo al 5%), pero no 1.019 (no rechazo al 1%).
 En Shapiro usamos p pequeño; en Anderson con críticos usamos A² grande. Mezclar esas reglas es un error
 habitual.

 Q7 · Desmontar la línea más difícil

 niveles = np.array([15., 10., 5., 2.5, 1.])
 mascara = np.isclose(niveles, 100 * 0.05)
 # [False, False, True, False, False]
 indices = np.flatnonzero(mascara)  # [2]
 indice = indices[0]               # 2
 critico = ad.critical_values[indice]  # 0.740 para n=50

 isclose compara números con tolerancia; flatnonzero devuelve posiciones donde la máscara es verdadera; [0]
 extrae la primera coincidencia. Se busca por nivel, no se memoriza arbitrariamente el índice 2. Si solicitas un
 nivel que no aparece, no habrá coincidencias y [0] fallará. La versión original es adecuada para 5% y 1%,
 presentes en el resultado.

 Compatibilidad: este documento explica la interfaz de valores críticos del notebook y verificada en SciPy
 1.18.1. Esa versión avisa de una transición de API para Anderson-Darling. Si otra versión ya no devuelve
 significance_level y critical_values, consulta su documentación; el razonamiento estadístico sigue siendo
 válido. No añadas method sin revisar los atributos que devuelve.





Lab0 | Código, conceptos y report                                                                                   31

## Page 32

Q7 · Automatizar sin perder el significado

 Primero hemos resuelto una sola combinación. Ahora añadimos un bucle por especie y otro por variable.
 Calculamos cada test una vez y después comparamos sus resultados con ambos alpha. Esto evita recalcular
 un estadístico que no depende del nivel elegido.

 Q7: solución completa original · N3, celda 5

 resultados = []
 for especie, grupo in iris.groupby('species', sort=False):
     for variable in features:
         x = grupo[variable]
         sw = stats.shapiro(x)
         ad = stats.anderson(x, dist='norm')
         fila = {'species': especie, 'feature': variable, 'W': sw.statistic, 'p': sw.pvalue, 'A2':
     ad.statistic}
         for alfa in [0.05, 0.01]:
             indice = np.flatnonzero(np.isclose(ad.significance_level, 100*alfa))[0]
             critico = ad.critical_values[indice]
             fila[f'SW {alfa}'] = 'Rechazar' if sw.pvalue < alfa else 'No rechazar'
             fila[f'AD critico {alfa}'] = critico
             fila[f'AD {alfa}'] = 'Rechazar' if ad.statistic > critico else 'No rechazar'
         resultados.append(fila)
 print(pd.DataFrame(resultados).to_string(index=False))

 resultados=[] reinicia la variable que antes contenía Q6: ahora almacenará Q7. El bucle externo selecciona
 una especie; el segundo selecciona una variable, dando 12 vectores x. sw y ad son objetos resultado:
  .statistic y .pvalue son atributos, no funciones.

 El diccionario fila guarda identidad y estadísticas. El bucle interno sobre alfa añade decisiones y valores
  críticos para 0.05 y 0.01. Las expresiones "Rechazar" if condición else "No rechazar" son condicionales en
 una línea. append está fuera del bucle de alfa y dentro del de variable: queda una fila por combinación, no
 una por nivel.

 Una estructura esperada de la salida es 12 filas. Dos tests × 12 grupos = 24 resultados de contraste; evaluar
 dos alpha da 48 decisiones, pero los dos niveles no son tests independientes. Si append estuviera dentro del
 bucle de alfa, duplicarías filas y, además, reutilizarías referencias al mismo diccionario mutable.

 Q7 · Resultados comprobados: Shapiro-Wilk

 R = rechazar H0. NR = no rechazar H0. Los p-valores se muestran con cifras suficientes; las decisiones se toman antes de redondear.





Lab0 | Código, conceptos y report                                                                                   32

## Page 33

Especie              Variable              W              p               5%         1%


   setosa              sepal_length                     0.9777           0.459513          NR         NR


   setosa              sepal_width                      0.9687           0.204657          NR         NR


   setosa               petal_length                      0.9549           0.0546505         NR         NR


   setosa               petal_width                       0.8138           1.85256e-06        R          R


    versicolor            sepal_length                     0.9778           0.464737          NR         NR


    versicolor           sepal_width                      0.9741           0.337995          NR         NR


    versicolor            petal_length                      0.9660           0.158478          NR         NR


    versicolor            petal_width                       0.9476           0.0272778         R          NR


    virginica             sepal_length                     0.9712           0.258315          NR         NR


    virginica             sepal_width                      0.9674           0.180896          NR         NR


    virginica             petal_length                      0.9622           0.109775          NR         NR


    virginica             petal_width                       0.9598           0.0869542         NR         NR


 Al 5%, Shapiro rechaza petal_width de setosa y versicolor. Al 1%, solo petal_width de setosa. Por ejemplo,
 petal_length de setosa tiene p≈0.054650: queda por encima de 0.05, así que no se rechaza, aunque esté
 cerca del umbral.

 Q7 · Resultados comprobados: Anderson-Darling


   Especie            Variable                     A²                       Crít. 5%            Crít. 1%      5%       1%


   setosa             sepal_length                 0.407986           0.740           1.019        NR       NR


   setosa             sepal_width                 0.563545           0.740           1.019        NR       NR


   setosa             petal_length                 1.011127           0.740           1.019        R        NR


   setosa             petal_width                  4.307008           0.740           1.019        R        R


    versicolor          sepal_length                 0.360841           0.740           1.019        NR       NR


    versicolor          sepal_width                 0.559755           0.740           1.019        NR       NR


    versicolor          petal_length                 0.555056           0.740           1.019        NR       NR


    versicolor          petal_width                  0.956851           0.740           1.019        R        NR


    virginica           sepal_length                 0.551641           0.740           1.019        NR       NR


    virginica           sepal_width                 0.618205           0.740           1.019        NR       NR


    virginica            petal_length                 0.608956           0.740           1.019        NR       NR


    virginica            petal_width                  0.738786           0.740           1.019        NR       NR


 Al 5%, Anderson rechaza petal_length de setosa y petal_width de setosa y versicolor. Al 1%, solo petal_width
 de setosa. El caso virginica/petal_width queda muy cerca del límite: A²≈0.738786 es menor que 0.740, por lo
 que no se rechaza al 5%.





Lab0 | Código, conceptos y report                                                                                   33

## Page 34

Q7 · Por qué no siempre coinciden los tests

 Setosa/petal_length da p≈0.05465 en Shapiro (NR al 5%) y A²≈1.01113 en Anderson (R al 5%). No es un
 error lógico: usan estadísticas y sensibilidades distintas. No puedes escoger el resultado que más te
 convenga; comunica ambos y describe lo observado en Q-Q y momentos.

 El resultado más consistente es setosa/petal_width: ambos tests rechazan en ambos niveles y el EDA ya
 mostraba asimetría marcada. En los demás casos, no rechazar no demuestra normalidad. Los datos tienen
 n=50 y empates por redondeo, factores que conviene recordar al interpretar tests diseñados para
 distribuciones continuas.

 Múltiples comparaciones: estos son resultados individuales sin corrección, tal como se plantea en la práctica.
 El riesgo de algún falso positivo crece al hacer muchos contrastes. Si 12 contrastes fueran independientes y
 sus H0 ciertas, al 5% sería 1-0.95^12≈46%; aquí las variables y los tests están relacionados, por lo que esa
  cifra no es el riesgo exacto de Iris.

 Q6: formatear los intervalos para el report · N3, celda 6

 # Resumen de Q6 para el informe (cm)
 filas = []
 for especie, grupo in iris.groupby('species', sort=False):
     x = grupo['sepal_length']
     fila = {'Especie': especie, 'Media': f'{x.mean():.4f}'}
     for confianza in [0.95, 0.99, 0.999]:
         a, b = stats.t.interval(confianza, len(x)-1, loc=x.mean(), scale=stats.sem(x))
         fila[f'IC {confianza}'] = f'[{a:.4f}, {b:.4f}]'
     filas.append(fila)
 print(pd.DataFrame(filas).to_string(index=False))

 Este bloque repite Q6 para mostrar cuatro decimales. a,b desempaqueta los extremos devueltos por interval.
 Las f-strings convierten números a texto formateado; no cambian el cálculo previo. La lista se llama filas, por
  lo que no sobrescribe resultados de Q7. Guardar cifras sin redondear permite hacer decisiones y
 comprobaciones correctamente.

 Q7: mostrar solo Shapiro · N3, celda 7

 # Resumen de Shapiro-Wilk calculado en Q7
 resumen = pd.DataFrame(resultados)
 print(resumen[['species', 'feature', 'W', 'p', 'SW 0.05', 'SW 0.01']]
       .to_string(index=False, float_format=lambda x: f'{x:.6f}'))

 resumen se construye con resultados, que en este punto debe contener Q7. La lista interna selecciona
 columnas en el orden deseado. lambda x: f"{x:.6f}" es una función anónima de formato para los números. No
 modifica el test ni recalcula p.

 Dependencia de ejecución: si después de Q7 vuelves a ejecutar Q6 (celda 3), resultados pasa a contener
 intervalos y este bloque falla al buscar W y p. Ejecuta de arriba abajo o usa nombres distintos, por ejemplo
 resultados_ic y resultados_normalidad.

 Q7: mostrar solo Anderson · N3, celda 8

 # Resumen de Anderson-Darling calculado en Q7
 columnas = ['species', 'feature', 'A2', 'AD critico 0.05',
             'AD critico 0.01', 'AD 0.05', 'AD 0.01']
 print(resumen[columnas].to_string(index=False, float_format=lambda x: f'{x:.4f}'))

 columnas define la selección de estadístico, umbrales y decisiones. Se reutiliza resumen de la celda anterior.
 La precisión impresa de cuatro decimales sirve para presentación, pero no debe usarse para volver a tomar
 decisiones en casos límite.





Lab0 | Código, conceptos y report                                                                                   34

## Page 35

Repaso: lo que no debes confundir


   Confusión                                         Corrección para explicar en el examen


  KDE = normal ajustada                     KDE estima una densidad flexible; una normal se especifica mediante media y
                                                         desviación.


   Simetría = normalidad                             Uniforme y Laplace también son simétricas.


   Curtosis = anchura                           Es un momento estandarizado: cambiar unidades no lo altera.


  CDF = densidad                         CDF acumula probabilidad; una densidad se integra para obtener probabilidad.


  Q-Q en diagonal y=x                           La referencia puede tener otra pendiente e intercepto.


   std = sem                                             std describe flores; sem describe incertidumbre de la media.


  95% de flores dentro del IC                            El IC estima la media poblacional, no un rango de observaciones.


   scale=s en el IC de media                         Aquí scale=SE=s/sqrt(n).


   ppf(0.95) para IC bilateral 95%                  Se necesita ppf(0.975), porque alpha se reparte en dos colas.


   p es probabilidad de H0                               El p-valor se calcula suponiendo H0.


   p>alpha prueba normalidad                        Solo significa no rechazar a ese nivel.


   A² pequeño implica rechazo                    En Anderson se rechaza por A² grande, superior al crítico.


   Boxplots separados prueban significación          Son evidencia visual; hace falta un contraste apropiado.


   Rechazo al 5% implica rechazo al 1%             Es al revés: el 1% es más exigente.


   Mezclar clases para probar normalidad             La mezcla puede no ser normal aunque cada clase sí lo sea.


 Cómo defender una solución en cinco frases

 1. Identifico los datos y separo las clases porque la pregunta se refiere a una población concreta.
 2. Elijo el método por el objetivo: explorar forma, estimar una media o contrastar normalidad.
 3. Explico los parámetros del código en términos estadísticos, especialmente n, df, SE y alpha.
 4. Interpreto el resultado con sus unidades y su nivel de incertidumbre.
 5. Expongo el límite: aproximación visual, supuestos del intervalo, no rechazo o falta de evaluación predictiva.

 Fuentes y alcance

 Fuentes locales: Mlearn_lab0_1.ipynb, Mlearn_lab0_2.ipynb, Mlearn_lab0_3.ipynb, Mlearn_lab0_guide_python.pdf,
  Mlearn_lab0_report_python.docx e iris.csv, en LAB/Lab0/Lab0/Lab0. Las preguntas se presentan en español manteniendo su contenido y
 completando Q6 con el requisito manual de la guía. No se han modificado los originales.

 Los comentarios informales del report se han tratado como notas a revisar, no como hechos establecidos. Los nombres de distribuciones
  sugeridos visualmente no se presentan como conclusiones demostradas. Las fórmulas y explicaciones son material didáctico adicional.

  SciPy: error estándar (sem) · Documentación oficial consultada el 7/10/2026.

  SciPy: Shapiro-Wilk · Documentación oficial consultada el 7/10/2026.

  SciPy: Anderson-Darling y transición de interfaz · Documentación oficial consultada el 7/10/2026.

 Seaborn: histplot y KDE · Documentación oficial consultada el 7/10/2026.





Lab0 | Código, conceptos y report                                                                                   35
