# Guías de sistemas de diseño

## ¿Qué convención de alturas se ajusta a dos botones agrupados?

### Takeaway
Volvo recomienda una talla común en un grupo. USWDS documenta una corrección para mantener la misma altura al envolver texto. [Volvo Cars](https://designsystem.volvocars.com/web/components/button/usage/) · [USWDS](https://designsystem.digital.gov/components/button-group/)

### Cited Findings
- En «Choosing a size» Volvo asigna el tamaño al espacio y densidad del contexto. En «Grouping» indica elegir el énfasis de cada acción por importancia. «Width» permite que cada botón mida lo que necesita su etiqueta. [Volvo Cars](https://designsystem.volvocars.com/web/components/button/usage/)
- USWDS identifica el grupo por defecto como opción para formularios con acción principal y alternativa. Su ejemplo Back/Continue distingue contorno y relleno. Su historial describe igualar alturas incluso con texto en varias líneas. [USWDS](https://designsystem.digital.gov/components/button-group/)

### Inferences
- Entre las muestras disponibles, V3 (50/50, contorno y relleno) sigue de forma más directa estas convenciones para componentes equivalentes. El valor 50 procede del CTA del proyecto.

### Gaps
- Estas guías documentan decisiones de diseño. No aportan una observación de usuarios del Directorio comparando V2 y V3 ni estiman diferencias de error, preferencia o tiempo.

## ¿Qué fundamento tiene centrar controles de distinta altura?

### Takeaway
El sistema de diseño de W3C contempla alineación vertical si un grupo contiene elementos dispares. [W3C Design System](https://design-system.w3.org/layouts/cluster.html)

### Cited Findings
- «Cluster» documenta el caso de alturas distintas. El ejemplo que activa esa alineación agrupa un botón, un párrafo y un enlace. [W3C Design System](https://design-system.w3.org/layouts/cluster.html)

### Inferences
- Para las cajas de 38 y 50 px, centrar equivale a desplazar el borde superior del control menor 6 px desde la posición inicial. Es un cálculo geométrico condicionado a mantener las alturas.

### Gaps
- El ejemplo de W3C carece de comparación experimental entre dos botones de formulario de distinta talla. Ninguna de estas fuentes prescribe 6 px o establece superioridad estética universal.
