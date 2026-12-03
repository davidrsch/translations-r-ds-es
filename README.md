# R y Ciencia de Datos en Español

Proyecto colaborativo para hacer más accesibles en español los recursos de aprendizaje de R y ciencia de datos. Este repositorio sirve como catálogo y espacio de coordinación para asuntos que afectan a varias traducciones.

## Libros traducidos

| Libro | Repositorio de traducción | Sitio en español | Fuente |
| --- | --- | --- | --- |
| Programación Práctica con R | [hopr-es](https://github.com/davidrsch/hopr-es) | [Leer](https://davidrsch.github.io/hopr-es/) | [rstudio-education/hopr](https://github.com/rstudio-education/hopr) |
| R para la Ciencia de Datos (2.ª ed.) | [r4ds-es](https://github.com/davidrsch/r4ds-es) | [Leer](https://davidrsch.github.io/r4ds-es/) | [hadley/r4ds](https://github.com/hadley/r4ds) |
| Git y GitHub con R | [hggh4r-es](https://github.com/davidrsch/hggh4r-es) | [Leer](https://davidrsch.github.io/hggh4r-es/) | [jennybc/happy-git-with-r](https://github.com/jennybc/happy-git-with-r) |
| Modelado Ordenado con R | [tmwr-es](https://github.com/davidrsch/tmwr-es) | [Leer](https://davidrsch.github.io/tmwr-es/) | [tidymodels/TMwR](https://github.com/tidymodels/TMwR) |
| R Avanzado | [advr-es](https://github.com/davidrsch/advr-es) | [Leer](https://davidrsch.github.io/advr-es/) | [hadley/adv-r](https://github.com/hadley/adv-r) |
| Paquetes de R (2.ª ed.) | [rpkgs-es](https://github.com/davidrsch/rpkgs-es) | [Leer](https://davidrsch.github.io/rpkgs-es/) | [hadley/r-pkgs](https://github.com/hadley/r-pkgs) |
| ggplot2: Gráficos Elegantes para Análisis de Datos (3.ª ed.) | [ggplot2b-es](https://github.com/davidrsch/ggplot2b-es) | [Leer](https://davidrsch.github.io/ggplot2b-es/) | [hadley/ggplot2-book](https://github.com/hadley/ggplot2-book) |

Los sitios publicados no implican que cada traducción esté sincronizada con la versión más reciente de su fuente. Consulta el repositorio de cada libro para conocer su alcance, cambios recientes y cómo ayudar.

## Coordinación

- Usa el repositorio de cada libro para informar errores de traducción, problemas de renderizado o cambios propios de ese libro.
- Usa los [issues de este repositorio](https://github.com/davidrsch/translations-r-ds-es/issues) para asuntos compartidos, como políticas de traducción, herramientas, catálogo, automatización o propuestas de nuevas traducciones.
- Para corregir el contenido original, consulta primero el repositorio fuente correspondiente.

El formulario de [coordinación entre traducciones](https://github.com/davidrsch/translations-r-ds-es/issues/new?template=cross-repository.yml) ayuda a identificar los repositorios afectados. Para proponer un libro nuevo, usa el formulario de [nueva traducción](https://github.com/davidrsch/translations-r-ds-es/issues/new?template=new-translation.yml).

## Construcción y seguimiento

Los siete repositorios de libros tienen workflows de GitHub Actions para construir y publicar el libro, además de verificar el lockfile de acciones. En cada repositorio, las solicitudes de extracción deben pasar el check `build` antes de integrarse en `main`.

Este repositorio comprueba mensualmente los cambios en los archivos `.qmd` y `.Rmd` de las fuentes upstream. Si encuentra cambios, crea o actualiza un issue con los archivos afectados y enlaces para revisarlos. También se puede iniciar el workflow manualmente desde GitHub Actions. La comprobación no usa IA, no sincroniza forks ni modifica las traducciones; una persona decide si hace falta actualizar cada libro.

La lista de fuentes y los puntos de control están en `.github/upstream-repositories.json` y `.github/upstream-state.json`, respectivamente.

## Empezar o contribuir

- Para crear una traducción nueva, sigue la [lista de inicio](docs/new-translation-checklist.md) y revisa el [starter kit](template/README.md).
- Para contribuir a este catálogo o a la documentación del proyecto, consulta [CONTRIBUTING.md](CONTRIBUTING.md) y el [código de conducta](CODE_OF_CONDUCT.md).
- La guía de [prácticas de traducción](docs/translation-guide.md) ofrece recomendaciones comunes; cada libro puede tener requisitos propios.
