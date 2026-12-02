# Starter kit para nuevas traducciones

Este directorio contiene archivos de inicio para un nuevo proyecto de
traducción. No es una copia completa de un libro ni una configuración lista
para publicar sin cambios.

## Uso

1. Revisa primero la [lista de inicio](../docs/new-translation-checklist.md) y
   confirma las condiciones de uso del libro original.
2. Elige cómo conservar la relación Git con el repositorio upstream. Si hace
   falta conservar ese historial, parte de la fuente apropiada y copia solo los
   archivos de este kit que necesites.
3. Copia cada archivo `.template` al nombre de destino quitando ese sufijo.
   Sustituye los marcadores `[...]` y adapta los capítulos, URLs, autores,
   licencias, dependencias, locales y destino de publicación.
4. Comprueba que `quarto render` funciona en un entorno limpio antes de activar
   la publicación.
5. Genera el lockfile de acciones con `gh actions-lock` después de editar los
   workflows.
6. Configura la protección de `main` en los ajustes de GitHub; esos ajustes no
   forman parte de los archivos del starter kit.

## Archivos

- [`README.template.md`](README.template.md): página de inicio del proyecto.
- [`CONTRIBUTING.md.template`](CONTRIBUTING.md.template): guía inicial para
  adaptar a los términos del libro.
- [`_quarto.yml.template`](_quarto.yml.template): metadatos básicos de un libro.
- [`UPSTREAM.md.template`](UPSTREAM.md.template): registro de la fuente y el
  estado de sincronización.
- [`RIGHTS.md.template`](RIGHTS.md.template): lista para registrar la revisión
  de permisos y atribuciones.
- [`.github/workflows/publish.yml.template`](.github/workflows/publish.yml.template):
  patrón de build y publicación.
- [`.github/workflows/verify-actions-lock.yml.template`](.github/workflows/verify-actions-lock.yml.template):
  verificación del lockfile de acciones.

Cada libro puede requerir un workflow distinto. Algunos necesitan renv, otros
dependencias del sistema, versiones específicas de R o locales adicionales.
Si el proyecto usa renv, sustituye `setup-r-dependencies` por la configuración
de `setup-renv` adecuada para ese libro. Adapta el patrón y conserva el job
`build` si vas a exigir ese check en la protección de rama.
