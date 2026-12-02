# Guía de traducción

Esta guía define un punto de partida común. Las instrucciones y decisiones
editoriales del proyecto de cada libro tienen prioridad cuando difieren.

## Antes de traducir

- Identifica la edición y la fuente exacta del libro: repositorio, rama o
  etiqueta y, cuando sea posible, el commit revisado.
- Revisa la licencia, los permisos y las condiciones de contribución del
  proyecto original. No presupongas que una licencia permite cualquier
  traducción o que los términos de un libro aplican a otro.
- Define el público y la variedad del español. Mantén esa decisión coherente y
  registra excepciones necesarias para un país, curso o audiencia.
- Acuerda cómo se atribuye el trabajo de autores, traductores, revisores y
  colaboradores.

## Criterios editoriales

- Conserva el significado, el alcance y las advertencias del original. No
  resuelvas ambigüedades técnicas inventando contenido; deja una nota o consulta
  a los mantenedores.
- Traduce la prosa, los títulos, las leyendas, los textos alternativos y las
  etiquetas de interfaz cuando corresponda.
- Conserva nombres de funciones, argumentos, paquetes, comandos, código y
  resultados que deban coincidir con R o con el software. Si un ejemplo requiere
  adaptación local, documenta el cambio.
- Usa un glosario para términos recurrentes. Si una decisión depende del libro,
  documéntala en ese repositorio en lugar de forzar una traducción uniforme.
- Comprueba enlaces, citas, referencias, ejemplos y el texto alternativo de las
  imágenes después de editar.

## Herramientas automáticas y revisión

La traducción automática o la IA pueden servir como apoyo, siempre que su uso
sea compatible con las condiciones del material. La persona que propone el
cambio es responsable de revisar el sentido, la terminología, los nombres
propios y el formato; no presentes una salida automática como revisión humana.

Para un cambio de contenido, revisa el diff junto al original y, cuando sea
posible, pide una segunda lectura en español. Ejecuta el proceso de construcción
del libro y comprueba la salida generada, especialmente los ejemplos que
dependen de idioma, configuración regional, zona horaria o datos externos.

## Seguimiento de la fuente

Registra en cada repositorio de traducción la edición upstream, su URL y la
fecha o commit usado como referencia. Al revisar cambios upstream, anota qué
capítulos o archivos cambiaron y si requieren traducción. Una comparación
automática puede ayudar a encontrar diferencias, pero sus resultados deben ser
verificados por una persona antes de modificar la traducción o publicar un
informe como definitivo.
