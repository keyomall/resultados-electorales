La nomenclatura utilizada en los encabezados obedece a los estándares de estructuración de bases de datos de las autoridades electorales en México para registrar el escrutinio de los procesos locales de 2018.

A continuación, tienes el significado validado de cada columna:

1. Metadatos de Identificación Geográfica y Logística

ID_MUNICIPIO: Identificador numérico oficial del municipio. En este conjunto de datos, el valor 103 es la clave correspondiente a Uruapan.

MUNICIPIO: Nombre en texto de la localidad territorial.

SECCION: Clave numérica de la sección electoral. Es la unidad geográfica básica para el análisis territorial y la asignación de votantes.

TIPO CASILLA: Clasificación operativa de la mesa receptora de votos. Las nomenclaturas estándar son:

B: Básica (casilla principal de la sección).

C: Contigua (ej. C01, C02; se instalan cuando el número de electores en la sección rebasa los 750).

E: Extraordinaria (instalada por condiciones geográficas o de infraestructura complejas).

S: Especial (para votantes en tránsito).

2. Votación Directa por Partido Político (Fuerzas Individuales)
Estas columnas cuantifican los votos en donde el elector marcó únicamente el emblema de un solo partido:

PAN: Partido Acción Nacional.

PRI: Partido Revolucionario Institucional.

PRD: Partido de la Revolución Democrática.

PT: Partido del Trabajo.

PVEM: Partido Verde Ecologista de México.

PMC: Partido Movimiento Ciudadano.

PNA: Partido Nueva Alianza.

MORENA: Movimiento de Regeneración Nacional.

PES: Partido Encuentro Social.

3. Votación por Acuerdos de Alianza (Coaliciones y Candidaturas Comunes)
Para mantener la congruencia matemática, el sistema electoral separa los votos cruzados. Estas columnas registran los sufragios donde el elector marcó dos o más emblemas de partidos que competían unidos mediante convenios legales en esa elección local:

CC_PAN_PMC: Votos válidos marcados simultáneamente para la Candidatura Común integrada por el PAN y Movimiento Ciudadano.

CC_PRD_PVEM: Votos válidos para la Candidatura Común del PRD y el PVEM.

CO_PT_MORENA: Votos válidos asignados a la Coalición conformada por el Partido del Trabajo (PT) y MORENA.

4. Variables Adicionales y Cuadratura del Escrutinio

CI_1: Candidatura Independiente 1. Registra los votos a favor del aspirante ciudadano sin afiliación partidista registrado en esa contienda municipal.

NOREG: Votos correspondientes a Candidatos No Registrados (cuando el elector escribe un nombre libremente en el espacio en blanco de la boleta).

NULOS: Sufragios invalidados (boletas depositadas en blanco, marcas en toda la boleta, o marcas en múltiples partidos que no tenían coalición entre sí).

EMITIDOS: Total general de la votación en esa urna específica. Es la suma exacta de todas las columnas anteriores y resulta vital para comprobar la integridad de la base de datos y asegurar que no hay registros corruptos o faltantes.