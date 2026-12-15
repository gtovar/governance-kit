# Una altura común para dos acciones

Para «Nuevo socio» recomiendo **la tercera variante: dos botones de 50 px de alto, «Cancelar» con contorno y «Agregar socio» con relleno oscuro**. La segunda variante, con botones de 38 y 50 px centrados, resuelve el desnivel del diseño actual. La tercera tiene el respaldo profesional más directo para dos acciones agrupadas. Los 50 px provienen del botón principal de Spatial Glass. Sigue abierta la preferencia estética de quienes usan este directorio. [Comparación del modal](../.screen-trace/nuevo-socio/comparacion-acciones.html) · [Volvo Cars, uso de botones](https://designsystem.volvocars.com/web/components/button/usage/)

## El relleno expresa la acción principal

En el capítulo 6 de *Web Form Design*, Luke Wroblewski distingue la acción que completa el formulario de acciones secundarias como cancelar. Jenifer Tidwell recoge la misma idea en el patrón «Prominent Done Button» de *Designing Interfaces*. En el alta, el relleno oscuro y la etiqueta «Agregar socio» ya destacan la acción que guarda el registro. El contorno deja a «Cancelar» visible y en segundo plano. [Wroblewski, capítulo «Actions»](https://rosenfeldmedia.com/books/web-form-design/) · [Pregunta 8 de la editorial](https://rosenfeldmedia.com/books/web-form-design-frequently-asked-questions/) · [Tidwell, capítulo 5](https://www.oreilly.com/library/view/designing-interfaces/0596008031/ch05.html)

Wroblewski y Etre probaron seis diseños de formulario con 23 personas. Los participantes valoraron poder distinguir «Cancelar», aunque una versión con la acción secundaria gris requirió más fijaciones visuales que otra con botones de aspecto similar. La alineación que investigaron fue la posición del grupo bajo los campos. Quedó sin medir el efecto de cambiar la altura de los dos botones entre sí. [Estudio original](https://www.lukew.com/ff/571/primary-secondary-actions-in-web-forms)

## Dos botones pueden compartir altura y conservar su jerarquía

Volvo Cars recomienda usar la misma talla dentro de un grupo, elegir la apariencia según la importancia de cada acción y dejar que cada etiqueta determine el ancho. El sistema de diseño de Estados Unidos muestra un grupo de acciones de formulario con contorno y relleno, y documenta una corrección para conservar la misma altura incluso cuando el texto ocupa varias líneas. Esta convención encaja con la tercera variante. [Volvo Cars, «Choosing a size» y «Grouping»](https://designsystem.volvocars.com/web/components/button/usage/) · [USWDS, «Button group»](https://designsystem.digital.gov/components/button-group/)

## Los seis píxeles explican la segunda variante

Si se conservan los botones de 38 y 50 px, bajar «Cancelar» **(50 − 38) / 2 = 6 px** alinea los centros de sus cajas. Eso explica el ajuste anterior. La alineación óptica del texto también depende de la tipografía. El sistema de diseño de W3C sí contempla alinear verticalmente elementos de distinta altura, aunque su ejemplo combina un botón, un párrafo y un enlace. Su alcance es más general que el de la guía de botones agrupados. [W3C Design System, «Cluster»](https://design-system.w3.org/layouts/cluster.html)

## Conclusión

Elegir ambas alturas iguales permite definir una receta reutilizable para esta fila de botones. La decisión estética que queda es cuánto protagonismo recibe «Cancelar» con su contorno a 50 px. Las capturas permiten juzgarlo directamente. Para afirmar que una variante facilita el uso habría que comparar ambas con personas que completen y cancelen altas. [Segunda variante](../.screen-trace/nuevo-socio/pie-1440-1.png) · [Tercera variante](../.screen-trace/nuevo-socio/pie-1440-2.png)
