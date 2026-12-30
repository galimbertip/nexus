# GPverse Nexus

Il raccoglitore di tutte le app GPverse: un'unica app da installare su PC e telefono, da cui si aprono tutte le altre, divise in categorie. Prende il posto di GPverse Arcade.

**Versione attuale:** V.2.4.0 · App online: https://galimbertip.github.io/nexus/

> GPverse — Nexus — firmata GPverse

## Cosa fa

- **Vista divisa**: a sinistra l'albero categorie › sottocategorie › app, a destra l'app aperta dentro il Nexus. La barra di sinistra si raccoglie in una striscia di icone e l'app può andare a schermo intero. Sul telefono il menù si apre con l'hamburger e l'app occupa tutto lo schermo.
- **Preferiti**: la stellina accanto a un'app la mette in cima al menù e in Home.
- **Categorie e sottocategorie**: si creano, si rinominano, si riordinano e si eliminano. Ogni app si sposta dal tasto **⋯** e si può nascondere senza perderla.
- **+ Aggiungi app**: nome, link, descrizione, icona e, sempre, la categoria, esistente o nuova.
- **Icone originali** di ogni app; quelle senza un'icona propria mostrano il logo GPverse.
- **Led rosa** sulle app aggiornate dall'ultima volta che le hai aperte.
- **Consigli**: il "cervello" del Nexus segnala doppioni, app incluse in altre, app complementari, app poco usate e categorie da riordinare. Con una chiave API Anthropic si può chiedere a Claude un'analisi in più.
- **Note**: block notes per ogni app, con idee, suggerimenti e bug, sincronizzato su tutti i dispositivi. **Copia per Claude** crea un unico testo da incollare in chat.
- **Esporta / Importa**: porta categorie e app aggiunte su un altro dispositivo.
- All'avvio, se la versione è cambiata, mostra le novità.
- Leggera: nessuna libreria e funziona anche offline.

## Note sincronizzate

Da fare una volta per dispositivo:

1. crea su GitHub un repo **privato** `nexus-dati`, anche vuoto;
2. crea un *fine-grained token* con accesso solo a `nexus-dati` e permesso **Contents: Read and write**;
3. nel Nexus, sezione Note, incolla il token e premi **Collega**.

Le note stanno in `nexus-dati/note.json`. Il token resta solo nel browser del dispositivo.

## Installare

- **PC (Chrome / Edge):** apri il link e premi **Installa** nella barra di sinistra, oppure l'icona di installazione nella barra degli indirizzi.
- **Android:** apri il link in Chrome → menu ⋮ → *Installa app*.
- **iPhone / iPad:** apri il link in Safari → Condividi → *Aggiungi alla schermata Home*.

## Pubblicare su GitHub Pages

Settings → Pages → *Deploy from a branch* → `main` / `(root)`.

## Sviluppo

Le istruzioni complete per lavorarci, anche con Claude Code, sono in [CLAUDE.md](CLAUDE.md). Per una nuova versione:

```bash
python3 tools/rilascio.py 2.4.0 "Novità 1" "Novità 2"
```

## Struttura

```
index.html            tutta l'app (pagina, catalogo, categorie, consigli, note)
manifest.webmanifest  dati per l'installazione come app
sw.js                 service worker (funzionamento offline)
icons/                icone del Nexus
icons/apps/           icone originali delle app
tools/rilascio.py     script per le nuove versioni
CLAUDE.md             istruzioni del progetto per Claude
CHANGELOG.md          cronologia versioni
```
