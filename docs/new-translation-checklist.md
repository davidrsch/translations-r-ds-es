# Lista para iniciar una traducción

Usa primero el formulario de nueva traducción en el repositorio central para
coordinar el alcance y evitar duplicar esfuerzos.

## Alcance y permisos

- [ ] Identificar el libro, sus autores, edición y repositorio upstream.
- [ ] Comprobar si ya existe una traducción al español u otro proyecto activo.
- [ ] Revisar la licencia, permisos de traducción, atribución y términos de
      contribución del libro original; registrar dudas antes de publicar.
- [ ] Definir público, variedad del español, alcance, mantenedores y revisores.
- [ ] Acordar cómo se reconocerá a traductores y colaboradores.

## Repositorio y contenido

- [ ] Elegir cómo conservar la relación con upstream. Si se necesita historial
      o sincronización Git, empieza desde la fuente apropiada y aplica el
      starter kit como archivos de apoyo; una plantilla GitHub crea un historial
      independiente.
- [ ] Crear `UPSTREAM.md` a partir de
      [`template/UPSTREAM.md.template`](../template/UPSTREAM.md.template) con
      URL, rama/edición y referencia revisada.
- [ ] Registrar la revisión de derechos usando
      [`template/RIGHTS.md.template`](../template/RIGHTS.md.template).
- [ ] Configurar `_quarto.yml` con `lang: es`, título, autores, URL del sitio,
      capítulos y descripción correctos.
- [ ] Definir un glosario inicial y documentar las decisiones terminológicas
      específicas del libro.
- [ ] Adaptar README, guía de contribución y licencias al proyecto original;
      no copiar cláusulas de otro libro sin revisarlas.

## Construcción y publicación

- [ ] Adaptar el workflow de publicación de
      [`template/.github/workflows/publish.yml.template`](../template/.github/workflows/publish.yml.template).
- [ ] Añadir dependencias de sistema, versión de R, paquetes, fuentes y locales
      requeridos por los ejemplos del libro.
- [ ] Renderizar el libro desde un entorno limpio y revisar enlaces, imágenes,
      metadatos sociales y ejemplos ejecutados.
- [ ] Generar y verificar el lockfile de acciones después de adaptar los
      workflows.
- [ ] Configurar GitHub Pages y comprobar el sitio publicado.
- [ ] Proteger `main`: exigir pull requests y el check `build`; bloquear
      force-pushes y eliminación de la rama. Las protecciones son ajustes de
      GitHub y deben configurarse en el repositorio nuevo.
- [ ] Añadir el libro al catálogo central cuando el repositorio y el sitio estén
      listos.
