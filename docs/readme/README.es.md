<div align="center">

# ForeverGM Panel

**Explora un lugar. Prepara un encuentro. Dales a tus jugadores una historia que contar.**

![ForeverGM Panel – Un maestro de juego invoca un dragón sobre un mapa del mundo](../../assets/forever-gm-panel.png)

<!-- languages:start -->
🌐 [English](../../README.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Français](README.fr.md) · **Español**<br>
[Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)
<!-- languages:end -->

**WoW Forever** · **ForeverCore** · **11 páginas de MJ** · **12 idiomas**

[**Descargar Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-stable.zip) · [**Descargar Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-dev.zip)

[**📖 Wiki**](https://github.com/OxideGer/ForeverGMPanel/wiki/ES-Home) · [Instalación](#doc-installation) · [Crear un encuentro](#doc-build-an-encounter) · [Atención a jugadores](#doc-player-support) · [Gestión del servidor](#doc-server-management) · [Comandos](#doc-command-reference) · [Cambios](../../ForeverGMPanel/CHANGELOG.txt)

</div>

Imagina que tus jugadores llegan a un cruce conocido. Esta noche hay una barricada en el camino, un guardia grita una advertencia y un dragón espera al otro lado.

Con **ForeverGM Panel** puedes explorar el cruce, probar la barricada a tamaño real y dar vida al guardia desde una sola ventana del juego. Si un jugador necesita ayuda en pleno evento, su personaje, su equipo y sus hechizos están a pocos clics.

El panel ofrece a los maestros de juego de **ForeverCore** una interfaz visual para los comandos del servidor. Busca por nombre, examina modelos 3D y pasa el cursor por los botones para ver sus comandos.

<a name="doc-choose-your-build"></a>
## Elige tu versión

| Versión | Contenido |
| --- | --- |
| [**Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-stable) | Versión incluida en el paquete del lanzador de ForeverCore. Incluye las 11 páginas, catálogos 3D, herramientas de profesiones y eventos del mundo. |
| [**Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-dev) | Última compilación de esta rama. Añade confirmaciones más claras, ajustes de población proporcionados por el servidor y una corrección para los comandos tras morir o en forma de fantasma. |

> [!IMPORTANT]
> **Tu servidor controla los permisos de MJ.** El complemento envía los mismos comandos que podrías escribir a mano. Necesitas un servidor ForeverCore compatible y una cuenta autorizada para cada acción. La página Bots usa PlayerbotV2.

<a name="doc-installation"></a>
## Instalación

1. Cierra WoW y descarga **Stable** o **Dev** desde arriba.
2. Extrae el ZIP. Abre la carpeta del repositorio y copia la carpeta **interior** `ForeverGMPanel` en `_forever_/Interface/AddOns/`. Si actualizas, sustituye la copia anterior.
3. Comprueba que el archivo esté en `_forever_/Interface/AddOns/ForeverGMPanel/ForeverGMPanel.toc`.
4. Inicia el juego, activa **ForeverGM Panel** en la lista de complementos y escribe **`/fgm`** o pulsa el botón del minimapa.

**¿Es tu primera visita?** Prueba `/fgm objects` y busca una decoración conocida. Arrastra el modelo para girarlo y usa la rueda del ratón para acercar la vista. Explora el catálogo antes de colocar nada en el mundo.

<a name="doc-build-an-encounter"></a>
## Crea un encuentro

### 🗺️ Encuentra el lugar perfecto

Abre **Teletransporte** para buscar entre las ubicaciones guardadas del servidor o viajar a una capital o zona Forever. Cuando encuentres una buena entrada, mira hacia donde llegarán los jugadores y elige **Guardar aquí**.

Tu marcador personal recuerda el mapa, las coordenadas **y la orientación**. Llámalo *Entrada del cruce* y podrás volver al mismo punto de vista tras cada cambio. El marcador es local. También puedes enviar a un jugador a una ubicación guardada del servidor, incluso si está desconectado.

### 🏗️ Contempla tu construcción a tamaño real

Una barricada puede parecer perfecta en el visor y bloquear todo el camino. **Objetos del mundo** te permite comprobar el espacio antes de guardarla.

1. Busca un elemento por nombre, abre tus favoritos o examina los objetos cercanos.
2. Sitúate donde quieras colocar la decoración y elige **Probar en el mundo (30 s)**.
3. Confirma la vista previa y rodea el objeto. La copia temporal desaparece tras 30 segundos.
4. Cuando te convenza la posición, coloca una copia permanente. Ajusta la escena con **Mover aquí** y los controles de giro.

También puedes activar un objeto, consultar sus puntos de aparición o eliminar una copia colocada. Verifica el ejemplar seleccionado antes de editar una zona concurrida.

### 🐉 Elige a tus protagonistas

Abre **Criaturas**, busca un guardia y comprueba su modelo 3D en vivo. Guarda los personajes recurrentes en favoritos. Para ver un PNJ en su entorno habitual, **Ir allí** busca una criatura coincidente en el mapa actual y luego recurre a un punto guardado.

| Situación | Control |
| --- | --- |
| Ensayar el encuentro | **Generar temporal** crea una criatura temporal en tu posición. |
| Mantener un guardián permanente | **Generar aquí (guardado)** crea una aparición persistente. Comprueba el modelo en la ventana de confirmación. |
| Avisar a quienes se acercan | Selecciona al guardia y usa **Decir** o **Gritar** para hablar en su nombre. |
| Interpretar un papel | **Transformar** cambia tu aspecto mediante un identificador visual. **Quitar transformación** recupera tu apariencia habitual. |

### 🎪 Lleva la fiesta a la ciudad

Abre **Eventos** y selecciona **Ver eventos activos** para ver los eventos activos. Busca por nombre o usa los atajos para **Feria de la Luna Negra**, el **concurso de pesca** y las fiestas de temporada.

Revisa los detalles antes de iniciar o detener el evento. Ambas acciones piden confirmación. Tras un cambio, usa **Ver eventos activos** para actualizar la lista desde el servidor.

**Una idea para tu primer evento** — guarda un punto de pesca, previsualiza algunas decoraciones en la orilla y encarga a un PNJ temporal el anuncio de apertura. Revisa los detalles del concurso de pesca y decide cuándo iniciarlo.

<a name="doc-player-support"></a>
## Atención a jugadores

### 🛡️ Herramientas de MJ y jugadores

Un jugador se ha atascado. Abre **Herramientas de MJ** para liberarlo, desmontarlo, resucitarlo o reparar su equipo. Cambia a **Jugadores** para inspeccionar en 3D al personaje seleccionado antes de modificarlo.

- **Trabaja entre bastidores.** Controla el modo MJ, la visibilidad, el vuelo y el distintivo del chat. Ajusta la velocidad de movimiento y el tamaño con los controles deslizantes.
- **Investiga un problema de personaje.** Consulta las auras activas, examina el objetivo y usa los controles disponibles de nivel, oro y personaje.
- **Modera.** Indica la duración y registra un motivo al silenciar o bloquear a alguien.

En **Dev**, los controles **Matar**, **Quitar auras**, **Reiniciar recargas** y **Reaparecer** tienen su propia sección **Usar con cuidado**. Un pequeño **!** marca los botones que piden confirmación.

### 🗡️ Objetos · Encuentra la recompensa perfecta

Busca por nombre en el servidor y filtra por calidad o tipo. Explora armaduras, armas y monturas y prueba armaduras y armas en tu personaje en la vista previa.

Guarda los premios en **favoritos** y revisa las entregas recientes cuando llegue el siguiente ganador. Entrega un objeto a tu personaje, a tu objetivo o a un personaje por nombre, envíalo por correo o averigua quién lo tiene.

### 📖 Hechizos, talentos y profesiones

Busca en la lista de hechizos del servidor o explora el libro de una clase. Selecciona un hechizo, comprueba el destinatario y confirma para enseñárselo a tu personaje o al objetivo. También puedes buscar talentos. Aprender un hechizo no cambia el reparto de puntos de talento.

**¿Estás probando una receta?** Abre **Hechizos y talentos → Profesiones** y selecciona tu personaje, un jugador o un bot. Puedes recrear un nivel de habilidad concreto sin formar a un artesano desde cero.

| Control | Resultado |
| --- | --- |
| **Aprender profesión** | Empezar como aprendiz con habilidad 1. |
| **Fijar nivel** | Elegir un valor de 1 a 300. Primero se aprenden los rangos necesarios. |
| **Máx. (300)** | Aprender todos los rangos hasta artesano y alcanzar habilidad 300. |
| **Maximizar + todas las recetas** | Añadir todas las recetas de la profesión conocidas por el servidor. No disponible para recolección ni pesca. |
| **Quitar profesión** | Eliminar la profesión, su habilidad y todas las recetas aprendidas de esa profesión. |

El panel pide confirmación y vuelve a comprobar al destinatario antes de enviar un comando de profesión.

<a name="doc-server-management"></a>
## Gestión del servidor

### 📣 Servidor · Coordina el mantenimiento

Consulta la información del servidor y las solicitudes, envía un anuncio y programa un reinicio o apagado con demora. Si el grupo necesita otro minuto para terminar, **Cancelar reinicio / apagado** interrumpe la cuenta atrás. Los controles de recarga están en la misma página.

### 🤖 Bots · Gestiona la población de PlayerbotV2

Revisa informes y controla la población del mundo. Los controles globales permiten conectar, desconectar, invocar o cambiar el nivel de todos los bots a la vez. Comprueba su alcance antes de usarlos en un reino poblado.

En **Dev**, al abrir **Bots** el panel consulta al servidor el ajuste actual de **POBLACIÓN DEL MUNDO**. Elige **Config** para devolver el control a los archivos de configuración del servidor.

### ⌨️ Consola · Conserva tus comandos más útiles

Ejecuta un comando directamente, vuelve al historial o guarda uno frecuente para la próxima sesión. Si repites las mismas comprobaciones antes de cada evento, guárdalas en **COMANDOS GUARDADOS**.

<a name="doc-whats-new-in-dev"></a>
## ¿Qué novedades trae Dev?

| Versión | Qué aporta |
| --- | --- |
| **1.3.2** | **La resurrección funciona en forma de fantasma.** Cuando WoW bloquea el habla normal tras morir, el panel envía comandos en un susurro a tu personaje. Gracias a Karrz por el aviso y la corrección. |
| **1.3.1** | Población de bots comunicada por el servidor, botón **Config**, avisos de confirmación más claros y sección **Usar con cuidado**. Los controles de eventos del mundo se agrupan en **Eventos**. |
| **1.3.0 · Stable** | Incorporó la página **Eventos** con atajos de fiestas, consulta de eventos activos y confirmación de inicio y parada. |

[Leer el registro de cambios completo](../../ForeverGMPanel/CHANGELOG.txt)

<a name="doc-command-reference"></a>
## Referencia de comandos

Añade el nombre de una página a `/fgm` para abrirla directamente.

| Construcción del mundo | Atención a jugadores | Administración |
| --- | --- | --- |
| `/fgm teleport` | `/fgm gm` | `/fgm server` |
| `/fgm objects` | `/fgm player` | `/fgm bots` |
| `/fgm creatures` | `/fgm items` | `/fgm console` |
| `/fgm events` | `/fgm spells` | |

| Atajo | Acción |
| --- | --- |
| `/fgm` o `/forevergm` | Mostrar u ocultar el panel |
| `/fgm settings` | Abrir los ajustes, también disponibles con clic derecho en el botón del minimapa |
| `/fgm reset` | Restablecer la posición de la ventana y mostrar el panel |
| `/fgm minimap` | Mostrar u ocultar el botón del minimapa |
| `/fgm lang de` | Cambiar al alemán. Sustituye el código por cualquiera de los siguientes. |
| `/fgm help` | Mostrar la ayuda de comandos |

**¿Prefieres una tecla?** Crea una macro con `/run ForeverGMPanel_Toggle()`, colócala en una barra de acciones y asigna una tecla a esa casilla.

<details>
<summary><strong>Idiomas y ajustes del juego</strong></summary>

Elige **Opciones → Complementos → ForeverGM Panel** o usa `/fgm lang` con uno de estos códigos.

| Idioma | Código | Idioma | Código |
| --- | --- | --- | --- |
| English (US) | `en` | English (UK) | `gb` |
| Deutsch | `de` | Français | `fr` |
| Español | `es` | Español (México) | `mx` |
| Italiano | `it` | Português (Brasil) | `br` |
| Русский | `ru` | 한국어 | `ko` |
| 简体中文 | `cn` | 繁體中文 | `tw` |

</details>

<details>
<summary><strong>¿Por qué no se ejecutó el comando?</strong></summary>

- **La búsqueda está vacía.** Las búsquedas consultan al servidor. Espera un poco a que lleguen los resultados.
- **Apareció un comando en el chat durante el combate.** Compruébalo y pulsa Intro para enviarlo.
- **El servidor rechazó el comando.** Pasa el cursor por el control para identificarlo y consulta los permisos de tu cuenta con el administrador.
- **Los botones dejaron de responder al morir.** Dev 1.3.2 incluye la corrección para personajes muertos y fantasmas.

</details>

<details>
<summary><strong>Ramas y versiones archivadas</strong></summary>

El panel se desarrolla en el módulo de servidor PlayerbotV2. Las versiones nuevas se copian a este repositorio.

- `ForeverGMPanel-dev` sigue la última compilación de desarrollo.
- `ForeverGMPanel-stable` sigue la versión incluida en el lanzador.
- `ForeverGMPanel-beta/<version>` conserva compilaciones individuales desde la 1.3.0. El registro documenta los cambios anteriores.

</details>

<a name="doc-guides-and-community"></a>
## Guías y comunidad

[Guía en inglés](../../ForeverGMPanel/README-EN.txt) · [Guía en alemán](../../ForeverGMPanel/README-DE.txt) · [Únete a Discord](https://discord.gg/QJBM6tR3E4)

Creado por **Tempritscher (OxideGer)** para la comunidad de WoW Forever.

<a name="doc-copyright-and-license"></a>
## Derechos de autor y licencia

Copyright (C) 2026 Tempritscher (OxideGer)

Distribuido bajo la [Licencia Pública General de GNU, versión 2](../../LICENSE). Puedes usar, modificar y compartir este complemento. Si lo distribuyes, con o sin cambios, debes

- conservar los avisos de derechos de autor y la licencia,
- indicar claramente qué has cambiado,
- ofrecer el código fuente completo bajo la misma licencia.

Está prohibido presentar este código como propio o incorporarlo a un proyecto de código cerrado.

<!-- translated-from: d234cdb291f0eba0f2bba289b1e1b918e0e3fa2dc1e285db0eac17f74483b2b9 -->
