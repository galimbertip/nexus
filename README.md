# GPverse Nexus

Il raccoglitore di tutte le app GPverse: un'unica app da installare su PC e telefono, da cui si aprono tutte le altre, divise in categorie.

**Versione attuale:** V.2.1.0 · App online: https://galimbertip.github.io/nexus/

> GPverse — Nexus — firmata GPverse

## Cosa fa

- **Vista divisa**: a sinistra l'albero categorie › sottocategorie › app, a destra l'app aperta dentro il Nexus (su telefono: menù hamburger e app a tutto schermo)
- **Consigli**: il "cervello" del Nexus segnala doppioni, app incluse in altre, app complementari, app poco usate e categorie da riordinare. La conoscenza sta in `TAGS` (cosa fa ogni app) e `KB` (legami noti) in `index.html`; con una chiave API Anthropic si può chiedere a Claude un'analisi in più

- Mostra tutte le app GPverse divise per categoria (Giochi, Teatro, Musica e feste, Video e creatività, Strumenti, Casa e benessere, Altro)
- Ricerca per nome e descrizione
- Ogni app si sposta di categoria dal tasto **⋯**
- **Categorie**: crea, rinomina, riordina, elimina (le app di una categoria eliminata vanno in «Senza categoria»)
- **+ Aggiungi app**: nome, link, descrizione e — sempre — la categoria, esistente o nuova
- **Esporta / Importa**: porta categorie e app aggiunte da un dispositivo all'altro con un codice da copiare
- All'avvio, se la versione è cambiata, mostra le novità
- Leggera: nessuna libreria, icone in CSS, le app non vengono caricate dentro il Nexus ma aperte nella loro pagina

Il Nexus sostituisce GPverse Arcade: i giochi sono direttamente nella categoria Giochi.

## Installare

- **PC (Chrome / Edge):** apri il link e premi **Installa** in alto, oppure l'icona di installazione nella barra degli indirizzi.
- **Android:** apri il link in Chrome → menu ⋮ → *Installa app*.
- **iPhone / iPad:** apri il link in Safari → Condividi → *Aggiungi alla schermata Home*.

## Pubblicare su GitHub Pages

Settings → Pages → *Deploy from a branch* → `main` / `(root)`.

## Aggiungere un'app al catalogo

In `index.html`:

1. aggiungi una voce nell'array `APPS` (`id`, `name`, `c` colore, `cat` categoria, `url`, `desc`) poi copia l'icona originale dell'app in `icons/apps/<id>.webp` (96×96) e aggiungi l'`id` in `HAS_ICON`; senza icona l'app mostra il logo GPverse;
2. se serve una nuova categoria, aggiungila in `DEF_CATS`;
3. alza `VERSION`, aggiungi la voce in `CHANGELOG` e in [CHANGELOG.md](CHANGELOG.md);
4. alza il nome `CACHE` in `sw.js` con la stessa versione.

## Struttura

```
index.html            app (pagina, catalogo, categorie, cronologia versioni)
manifest.webmanifest  dati per l'installazione come app
sw.js                 service worker (funzionamento offline)
icons/                icone del Nexus
icons/apps/           icone originali delle app
CHANGELOG.md          cronologia versioni
```
