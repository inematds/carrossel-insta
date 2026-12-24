# carrossel-insta

[![Carrossel Insta](guia/assets/banner-es.jpg)](https://inematds.github.io/carrossel-insta/guia/es/)

[Guía](https://inematds.github.io/carrossel-insta/guia/es/) · [English](README.en.md) · [Español](README.es.md) · [Playbook](PLAYBOOK.md)

## Qué es

**Quieres explicar una idea difícil y mantener la atención hasta el final.** Carrossel Insta es un kit gratuito que funciona en tu computadora y te ayuda con cuatro cosas:

- **el tema**: lo calificas con cinco puntajes y el kit te dice si vale la pena armar el carrusel;
- **las diapositivas**: de 2 a 10, siempre con título arriba, imagen en el centro y texto abajo;
- **la entrega**: imágenes para las redes, un PDF y una página para tu sitio, con la misma secuencia;
- **el resultado**: anotas las cifras de la publicación a las 24 horas y a los 7 días y las comparas.

Las imágenes y el texto son tuyos. El kit arma el carrusel, guarda la versión aprobada y organiza los archivos. Tú publicas.

🎬 Video: en producción; entra en la [guía](https://inematds.github.io/carrossel-insta/guia/es/#video) cuando se publique.

## Cuánto cuesta

La guía y el kit son gratuitos, y armar las diapositivas no cobra por uso. Si quieres ayuda de la IA, usas la suscripción que ya tienes de Claude Code o de Codex. Para publicar en las redes, necesitas una cuenta en Metricool: consulta el precio en el sitio oficial.

- **🧠 IA:** Propone tres temas con fuentes y puntajes y puede ejecutar los comandos por ti. Consume el límite de tu plan. Puedes hacer esta parte a mano.
- **⚙️ Programa, sin IA:** Suma los puntajes, arma las diapositivas, el PDF y la página, registra la aprobación, prepara el paquete y guarda los resultados. Funciona en tu computadora, sin gastar IA.
- **🔌 Servicio externo:** El kit no llama a ninguna API. Metricool lo usas tú, en su sitio, solo para las redes. Consulta el precio en el sitio oficial.

## Qué incluye el kit

Este kit te ayuda a convertir una idea difícil en un carrusel claro, con tus imágenes y tu texto, listo para las redes, en PDF y para tu sitio. Para eso, recibes lo siguiente:

**Qué hace el programa**

- **[Puntaje del tema](motor.py)**: suma los cinco puntajes que le das al tema y te dice si vale la pena armar el carrusel.
- **[Armado de diapositivas](motor.py)**: arma de 2 a 10 diapositivas con título arriba, imagen en el centro y texto abajo, y te avisa si el texto no cabe.
- **[Archivos de entrega](motor.py)**: genera imágenes para las redes, un PDF, una página para tu sitio y una vista previa con todas las diapositivas juntas.
- **[Aprobación de la versión](motor.py)**: registra quién aprobó la versión e impide preparar el paquete para las redes si el carrusel cambia después de la aprobación.
- **[Paquete para Metricool](motor.py)**: reúne las imágenes en orden y el texto de la publicación sin enlaces en un archivo comprimido que puedes abrir para armar el borrador.
- **[Historial de resultados](motor.py)**: guarda el enlace de la publicación y las cifras que anotas a las 24 horas y a los 7 días, y las compara por formato y por red.

**Qué incluye el kit**

- **[Guion de ejemplo](exemplos/roteiro.json)**: te muestra cómo completar el tema, el texto de la publicación y las diapositivas para que copies el ejemplo y lo adaptes con tu propio contenido.
- **[Tres imágenes de ejemplo](exemplos)**: ilustran el guion ficticio para que pruebes el armado del carrusel antes de usar tus propias imágenes.
- **[Playbook (en portugués)](PLAYBOOK.md)**: te guía desde una carpeta vacía hasta la primera prueba y te explica cómo medir los resultados y mejorar.
- **[Instrucciones listas para tu IA (en portugués)](PLAYBOOK.md)**: le pide a tu IA tres propuestas con fuentes y puntajes, y le indica que arme el carrusel solo con la propuesta que apruebes.
- **[Pruebas automáticas](tests/test_motor.py)**: comprueban que el armado, la aprobación, el paquete y el historial funcionen en tu computadora.

## Instalación técnica

Instala Python 3.10 o superior, Pillow y las fuentes DejaVu Sans y DejaVu Sans Bold. En Debian o Ubuntu, las fuentes vienen en el paquete `fonts-dejavu-core`. En otros sistemas, instala las fuentes DejaVu y verifica que Pillow pueda encontrarlas por nombre.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python motor.py montar exemplos/roteiro.json saida/demo --demonstracao
```

Abre `saida/demo/previa.jpg` para revisar la secuencia, `saida/demo/index.html` para navegar por las diapositivas y `saida/demo/carrossel.pdf` para ver el documento. El ejemplo es ficticio y no se puede exportar para su publicación.

## El proceso de principio a fin

| Paso | Comando / entrada | Quién |
|---|---|---|
| Elegir | Copia `exemplos/roteiro.json` y las imágenes a una carpeta propia. Indica el tema, por qué la gente lo compartiría, el texto de la publicación y las fuentes. `python motor.py avaliar ROTEIRO` suma las calificaciones en una escala del 1 al 5. | Editor o agente mediante una suscripción |
| Armar | `python motor.py montar ROTEIRO SAIDA` arma de 2 a 10 diapositivas cuando el tema obtiene al menos 19/25 en total y 3/5 en relevancia. | Motor |
| Revisar | Abre la vista previa y lee el texto de la publicación. `python motor.py aprovar SAIDA --responsavel NOME` registra la versión. Si haces cambios, arma el carrusel en otra carpeta y aprueba la nueva versión. | Editor |
| Exportar | `python motor.py metricool SAIDA entrega.zip --conta MARCA --rede instagram` genera los PNG ordenados, el texto de la publicación sin URL y un manifiesto del borrador. Extrae el ZIP y abre un borrador en el Planner de la marca indicada. | Motor y editor |
| Registrar | `python motor.py registrar SAIDA --link URL --banco historico.sqlite` guarda el enlace de la publicación una vez que está en línea. Agrega `--rede` para otro destino. | Editor |
| Aprender | `python motor.py medir ID 24h 1000 30 22 --banco historico.sqlite` recibe el alcance, la cantidad de veces que se compartió y la cantidad de veces que se guardó, en ese orden. Repite el comando para `7d` y ejecuta `python motor.py resumo --banco historico.sqlite` para comparar formatos por red social y período. | Editor y motor |

El ZIP **no es un formato de importación automática de Metricool**. Ábrelo y sigue el orden del manifiesto en el Planner. El motor vincula la publicación con un ID por red social en el historial. Si vuelves a ejecutar el comando con el mismo enlace y la misma versión, el registro queda igual. Los datos de los comandos de ejemplo son ilustrativos.

Al alojar el HTML, sube también la carpeta `visual/`. El PDF es un documento paginado con orientación vertical. Verifica el destino antes de publicar y ajusta la relación de aspecto si el canal lo requiere. El selector de formato califica el guion y sus métricas. Todos los formatos comparten el diseño solicitado.

## Dónde usarlo

- Instagram, Facebook o TikTok, según si la cuenta admite publicaciones con fotos en el Planner.
- LinkedIn, como documento PDF para enseñar un proceso o resumir un caso.
- Un sitio web o centro de ayuda, como secuencia en HTML.
- Una clase, un taller o una sesión de inducción, como material de apoyo en PDF o HTML.
- Un catálogo o una comparación de productos, con una imagen y una explicación por artículo.

## Verificación

```sh
python -m unittest discover -s tests -v
```

La prueba usa archivos locales y URL reservadas para ejemplos. Cubre los archivos generados, el bloqueo de la exportación del ejemplo para publicación, la aprobación, el paquete, la invalidación después de un cambio y el historial. El operador realiza el paso externo en el Planner.

## Hoja de ruta

1. Propuesta de tema y revisión verificables, con una fuente y una decisión sobre si producir el carrusel.
2. Paquete de borrador para Metricool y reutilización del mismo guion en PDF y HTML.
3. Historial de resultados para probar una hipótesis editorial por ronda.
4. Si necesitas programación integrada, implementa un adaptador solo después de validar la marca, los archivos multimedia, el estado y la deduplicación en una cuenta de prueba. Empieza por el [playbook](PLAYBOOK.md).
