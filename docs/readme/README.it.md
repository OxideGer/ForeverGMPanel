<div align="center">

# ForeverGM Panel

**Esplora un luogo. Prepara uno scontro. Regala ai giocatori una storia da raccontare.**

![ForeverGM Panel – Un Game Master evoca un drago sopra una mappa del mondo](../../assets/forever-gm-panel.png)

<!-- languages:start -->
🌐 [English](../../README.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Español](README.es.md)<br>
**Italiano** · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)
<!-- languages:end -->

**WoW Forever** · **ForeverCore** · **11 pagine GM** · **12 localizzazioni**

[**Scarica Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-stable.zip) · [**Scarica Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-dev.zip)

[**📖 Wiki**](https://github.com/OxideGer/ForeverGMPanel/wiki/IT-Home) · [Installazione](#doc-installation) · [Prepara uno scontro](#doc-build-an-encounter) · [Assistenza ai giocatori](#doc-player-support) · [Gestione del server](#doc-server-management) · [Comandi](#doc-command-reference) · [Registro delle modifiche](../../ForeverGMPanel/CHANGELOG.txt)

</div>

Immagina che i tuoi giocatori arrivino a un incrocio familiare. Stasera una barricata sbarra la strada, una guardia grida un avvertimento e dall'altra parte li aspetta un drago.

Con **ForeverGM Panel** puoi esplorare l'incrocio, vedere la barricata a grandezza naturale e dare vita alla guardia da un'unica finestra di gioco. Se a metà evento un giocatore chiede aiuto, il suo personaggio, l'equipaggiamento e gli incantesimi sono a pochi clic di distanza.

Il pannello offre ai Game Master di **ForeverCore** un'interfaccia grafica per i comandi del server. Cerca per nome, esamina modelli 3D e passa il mouse sui controlli per leggere i comandi corrispondenti.

<a name="doc-choose-your-build"></a>
## Scegli la tua versione

| Versione | Cosa contiene |
| --- | --- |
| [**Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-stable) | La versione inclusa nel pacchetto del launcher di ForeverCore. Comprende tutte le 11 pagine, i cataloghi 3D, gli strumenti per le professioni e gli eventi mondiali. |
| [**Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-dev) | L'ultima versione di questo ramo. Migliora gli avvisi di conferma, legge la popolazione dei bot dal server e corregge l'invio di comandi da morti o in forma di fantasma. |

> [!IMPORTANT]
> **Il tuo server gestisce i permessi GM.** Il componente invia gli stessi comandi che potresti digitare a mano. Servono un server ForeverCore compatibile e un account autorizzato alle azioni desiderate. La pagina Bot usa PlayerbotV2.

<a name="doc-installation"></a>
## Installazione

1. Chiudi WoW e scarica **Stable** o **Dev** qui sopra.
2. Estrai lo ZIP. Apri la cartella del repository e copia la cartella **interna** `ForeverGMPanel` in `_forever_/Interface/AddOns/`. Se aggiorni, sostituisci la copia precedente.
3. Verifica che il file si trovi in `_forever_/Interface/AddOns/ForeverGMPanel/ForeverGMPanel.toc`.
4. Avvia il gioco, attiva **ForeverGM Panel** nell'elenco degli AddOn e digita **`/fgm`** o clicca sul pulsante della minimappa.

**È la prima volta?** Prova `/fgm objects` e cerca un elemento familiare. Trascina il modello per ruotarlo e usa la rotellina per lo zoom. Puoi esplorare il catalogo prima di piazzare qualcosa nel mondo.

<a name="doc-build-an-encounter"></a>
## Prepara uno scontro

### 🗺️ Trova il luogo ideale

Apri **Teletrasporto** per cercare i luoghi salvati sul server o raggiungere una capitale o zona Forever. Quando trovi un buon accesso al campo di battaglia, guarda nella direzione da cui arriveranno i giocatori e scegli **Salva qui**.

Il segnalibro personale memorizza mappa, coordinate **e orientamento**. Chiamalo *Ingresso all'incrocio* e potrai tornare allo stesso punto di osservazione dopo ogni modifica. Il segnalibro resta locale. Puoi anche inviare un giocatore a una destinazione del server quando è offline.

### 🏗️ Guarda la scena a grandezza naturale

Una barricata può sembrare perfetta nel visualizzatore ma bloccare tutta la strada. Con **Oggetti del mondo** controlli l'ingombro prima di salvarla.

1. Cerca un oggetto per nome, apri i preferiti o esplora gli oggetti vicini.
2. Posizionati dove vuoi l'elemento e scegli **Prova nel mondo (30 s)**.
3. Conferma l'anteprima e giraci intorno. La copia temporanea sparisce dopo 30 secondi.
4. Quando la posizione ti convince, piazza una copia salvata. Usa **Sposta qui** e i controlli di rotazione per rifinire la scena.

Puoi anche attivare un oggetto, elencarne le posizioni o rimuovere un esemplare. Nelle zone affollate controlla la selezione prima di modificarla.

### 🐉 Scegli i protagonisti

Apri **Creature**, cerca una guardia ed esamina il modello 3D in tempo reale. Salva i personaggi ricorrenti nei preferiti. Per vedere un PNG nel suo ambiente, **Vai lì** cerca una creatura corrispondente sulla mappa attuale e, se necessario, usa un punto di generazione salvato.

| Obiettivo | Controllo |
| --- | --- |
| Provare lo scontro | **Genera temporanea** crea una creatura provvisoria nella tua posizione. |
| Lasciare un custode permanente | **Genera qui (salvato)** crea un punto di generazione persistente. Verifica prima il modello nella conferma. |
| Avvisare i giocatori in arrivo | Seleziona la guardia e usa **Di'** o **Urla** per farle pronunciare una battuta. |
| Interpretare un ruolo | **Trasforma** cambia il tuo aspetto tramite un ID modello. **Annulla trasformazione** ripristina quello abituale. |

### 🎪 Porta una festa in città

Apri **Eventi** e scegli **Mostra eventi attivi** per scoprire cosa è già in corso. Cerca per nome o usa le scorciatoie per la **Fiera di Lunacupa**, la **gara di pesca** e le feste stagionali.

Esamina i dettagli prima di avviare o fermare l'evento. Entrambe le azioni chiedono conferma. Dopo una modifica, usa ancora **Mostra eventi attivi** per aggiornare l'elenco dal server.

**Un'idea per il primo evento:** salva un punto di pesca, prova qualche elemento sulla riva e affida l'annuncio iniziale a un PNG temporaneo. Poi controlla i dettagli della gara di pesca e decidi quando iniziare.

<a name="doc-player-support"></a>
## Assistenza ai giocatori

### 🛡️ Strumenti GM e Giocatori

Un giocatore è bloccato. Apri **Strumenti GM** per azioni rapide come sbloccare, smontare, resuscitare e riparare. Passa a **Giocatori** per esaminare in 3D il personaggio selezionato prima di intervenire.

- **Lavora dietro le quinte.** Gestisci modalità GM, visibilità, volo e distintivo in chat. Regola velocità e dimensione del personaggio con i cursori.
- **Indaga su un problema del personaggio.** Elenca le aure attive, esamina il bersaglio e usa i controlli per livello, oro e modifiche al personaggio.
- **Gestisci la moderazione.** Imposta durata e motivo quando imponi il silenzio o un ban.

In **Dev**, **Uccidi**, **Rimuovi aure**, **Azzera tempi di recupero** e **Rigenera** hanno una sezione dedicata, **Usa con cautela**. Un piccolo **!** indica i pulsanti che richiedono conferma.

### 🗡️ Oggetti · Trova il premio giusto

Cerca per nome sul server e filtra per qualità o tipo. Sfoglia armature, armi e cavalcature, poi prova armature e armi sul tuo personaggio nell'anteprima dal vivo.

Conserva i premi nei **Preferiti** e consulta gli oggetti dati di recente quando si presenta un altro vincitore. Consegna un oggetto a te stesso, al bersaglio o a un personaggio indicato per nome, spediscilo per posta o verifica chi lo possiede già.

### 📖 Incantesimi, talenti e professioni

Cerca nell'elenco degli incantesimi del server o sfoglia il grimorio di una classe. Scegli l'incantesimo, verifica il destinatario e conferma per insegnarlo a te o al bersaglio. Puoi anche cercare talenti. Imparare un incantesimo lascia invariati i punti talento.

**Stai provando una ricetta?** Apri **Incantesimi e talenti → Professioni** e seleziona te stesso, un giocatore o un bot. Puoi riprodurre un preciso livello di competenza senza far crescere un artigiano da zero.

| Controllo | Risultato |
| --- | --- |
| **Impara professione** | Inizia come Apprendista con competenza 1. |
| **Imposta livello** | Scegli un valore da 1 a 300. Prima vengono insegnati i gradi necessari. |
| **Max (300)** | Impara tutti i gradi fino ad Artigiano e raggiungi 300. |
| **Massimizza + tutte le ricette** | Aggiungi tutte le ricette della professione note al server. Non disponibile per raccolta e Pesca. |
| **Rimuovi professione** | Elimina professione, competenza e relative ricette apprese. |

Il pannello chiede conferma e ricontrolla il bersaglio prima di inviare un comando di professione.

<a name="doc-server-management"></a>
## Gestione del server

### 📣 Server · Coordina la manutenzione

Controlla informazioni e ticket, invia un annuncio e programma un riavvio o uno spegnimento ritardato. Se serve un altro minuto per finire lo scontro, **Annulla riavvio / spegnimento** ferma il conto alla rovescia. La stessa pagina offre i comandi di ricaricamento.

### 🤖 Bot · Gestisci la popolazione PlayerbotV2

Esamina i rapporti e controlla la popolazione del mondo. Puoi connettere o disconnettere tutti i bot, evocarli o impostarne insieme il livello. Verifica la portata di queste azioni prima di usarle in un reame popolato.

In **Dev**, aprendo **Bot** il pannello chiede al server il valore di **Popolazione del mondo**. Scegli **Config** per restituire il controllo ai file di configurazione del server.

### ⌨️ Console · Conserva i comandi più utili

Esegui un comando, consulta la cronologia o salvalo per la prossima sessione. Se ripeti gli stessi controlli prima di ogni evento, tienili in **Comandi salvati**.

<a name="doc-whats-new-in-dev"></a>
## Novità di Dev

| Versione | Cosa cambia |
| --- | --- |
| **1.3.2** | **Resuscita funziona anche in forma di fantasma.** Quando WoW blocca la chat normale dopo la morte, il pannello ti invia i comandi con un sussurro. Grazie a Karrz per la segnalazione e la correzione. |
| **1.3.1** | Popolazione dei bot comunicata dal server, pulsante **Config**, indicatori di conferma più chiari e sezione **Usa con cautela**. I comandi per gli eventi mondiali sono riuniti in **Eventi**. |
| **1.3.0 · Stable** | Introduce la pagina **Eventi** con scorciatoie per le feste, ricerca degli eventi attivi e conferma di avvio e arresto. |

[Leggi il registro completo delle modifiche](../../ForeverGMPanel/CHANGELOG.txt)

<a name="doc-command-reference"></a>
## Riferimento comandi

Apri direttamente una pagina aggiungendo il suo nome a `/fgm`.

| Allestimento del mondo | Assistenza ai giocatori | Amministrazione |
| --- | --- | --- |
| `/fgm teleport` | `/fgm gm` | `/fgm server` |
| `/fgm objects` | `/fgm player` | `/fgm bots` |
| `/fgm creatures` | `/fgm items` | `/fgm console` |
| `/fgm events` | `/fgm spells` | |

| Scorciatoia | Azione |
| --- | --- |
| `/fgm` o `/forevergm` | Mostra o nascondi il pannello |
| `/fgm settings` | Apri le impostazioni, disponibili anche con il clic destro sul pulsante della minimappa |
| `/fgm reset` | Ripristina la posizione della finestra e mostra il pannello |
| `/fgm minimap` | Mostra o nascondi il pulsante della minimappa |
| `/fgm lang de` | Passa al tedesco. Puoi sostituire il codice con uno di quelli sotto. |
| `/fgm help` | Mostra l'aiuto sui comandi |

**Preferisci una scorciatoia da tastiera?** Crea una macro con `/run ForeverGMPanel_Toggle()`, mettila su una barra delle azioni e associa un tasto alla casella.

<details>
<summary><strong>Lingue e impostazioni di gioco</strong></summary>

Scegli **Opzioni → AddOn → ForeverGM Panel** o usa `/fgm lang` seguito da uno di questi codici.

| Lingua | Codice | Lingua | Codice |
| --- | --- | --- | --- |
| English (US) | `en` | English (UK) | `gb` |
| Deutsch | `de` | Français | `fr` |
| Español | `es` | Español (México) | `mx` |
| Italiano | `it` | Português (Brasil) | `br` |
| Русский | `ru` | 한국어 | `ko` |
| 简体中文 | `cn` | 繁體中文 | `tw` |

</details>

<details>
<summary><strong>Perché un comando non è partito?</strong></summary>

- **La ricerca sembra vuota.** Le ricerche interrogano il server. Attendi l'arrivo dei risultati.
- **Un comando è apparso in chat durante il combattimento.** Controllalo e premi Invio per inviarlo.
- **Il comando è stato rifiutato.** Passa il mouse sul controllo per identificare il comando e verifica i permessi con l'amministratore del server.
- **I pulsanti non rispondono dopo la morte.** Dev 1.3.2 include la correzione per personaggi morti e fantasmi.

</details>

<details>
<summary><strong>Rami e versioni archiviate</strong></summary>

Il pannello è sviluppato nel modulo server PlayerbotV2. Le nuove versioni vengono copiate in questo repository.

- `ForeverGMPanel-dev` segue la versione di sviluppo più recente.
- `ForeverGMPanel-stable` segue la versione inclusa nel launcher.
- `ForeverGMPanel-beta/<version>` conserva singole versioni a partire dalla 1.3.0. Le modifiche precedenti sono documentate nel registro.

</details>

<a name="doc-guides-and-community"></a>
## Guide e community

[Guida inglese](../../ForeverGMPanel/README-EN.txt) · [Guida tedesca](../../ForeverGMPanel/README-DE.txt) · [Entra in Discord](https://discord.gg/QJBM6tR3E4)

Creato da **Tempritscher (OxideGer)** per la community di WoW Forever.

<a name="doc-copyright-and-license"></a>
## Copyright e licenza

Copyright (C) 2026 Tempritscher (OxideGer)

Distribuito secondo la [GNU General Public License, versione 2](../../LICENSE). Puoi usare, modificare e condividere il componente. Se lo distribuisci, con o senza modifiche, devi rispettare queste condizioni.

- Conserva gli avvisi di copyright e la licenza.
- Indica chiaramente le modifiche apportate.
- Rendi disponibile il codice sorgente completo con la stessa licenza.

Non è consentito presentare questo codice come proprio o inserirlo in un progetto a codice chiuso.

<!-- translated-from: d234cdb291f0eba0f2bba289b1e1b918e0e3fa2dc1e285db0eac17f74483b2b9 -->
