# GPverse Nexus — istruzioni per Claude

Il Nexus è il **raccoglitore unico** di tutte le app GPverse di Paolo (galimbertip): una sola app da installare su PC e telefono, da cui si aprono tutte le altre. Ha preso il posto di GPverse Arcade, che non si usa più.

- App online: https://galimbertip.github.io/nexus/ (GitHub Pages, ramo `main`, cartella root)
- Rispondi a Paolo in **italiano**.

## Regole GPverse (valgono per questa e per tutte le app di Paolo)

1. **Tema e marchio GPverse**, con la **firma** sia nel codice (in chiaro e criptata) sia nell'app.
2. **Versione V.major.minor.patch**. All'avvio, se la versione è cambiata, l'app mostra le novità.
3. **Leggera**: niente librerie se non servono davvero, niente immagini pesanti.
4. Quando si crea o si aggiunge una **nuova app**, **chiedi sempre a Paolo in quale categoria del Nexus metterla**, esistente o nuova. Le app si possono spostare di categoria.
5. Nel Nexus ogni app usa **la sua icona originale**, presa dal suo repo. **Non disegnarne di nuove**: chi non ha un'icona propria mostra il logo GPverse.

## Struttura

```
index.html            tutta l'app: stile, pagina, catalogo, logica (niente build, niente librerie)
sw.js                 service worker: offline; cancella solo le cache "gpverse-nexus-*"
manifest.webmanifest  installazione come app
icons/                icone del Nexus
icons/apps/<id>.webp  icone originali delle app, 96×96
tools/rilascio.py     porta il progetto a una nuova versione
CHANGELOG.md          cronologia versioni
```

Le parti principali di `index.html`, nell'ordine in cui compaiono nello script:

- `VERSION`, `SIG` (firma criptata), `CHANGELOG`: l'array che l'app mostra come «Novità»
- `APPS`: il catalogo (`id`, `name`, `cat`, `url`, `desc`, opzionale `repo` se il repo non è nel percorso dell'URL)
- `HAS_ICON`: id delle app che hanno un file in `icons/apps/`
- `DEF_CATS`: categorie e sottocategorie di partenza. Una sottocategoria ha `parent`; c'è un solo livello di annidamento
- `TAGS` e `KB`: il "cervello" dei **Consigli**. `TAGS` dice cosa fa ogni app, e da lì si trovano da sole le sovrapposizioni; `KB` contiene i legami noti, cioè app incluse in altre, complementari o doppioni
- stato utente `S` (categorie, spostamenti, app aggiunte, nascoste, preferite `fav`, consigli ignorati): salvato nel browser e portabile con «Esporta». Quando cambi la forma di `S`, alza `S.v` e aggiungi la migrazione in `clean()`
- **Note** (block notes idee/bug/suggerimenti per ogni app): sincronizzate nel file `note.json` del repo privato `galimbertip/nexus-dati`, tramite la GitHub Contents API con un token *fine-grained* che Paolo incolla su ogni dispositivo. L'unione avviene per `id` e vince la modifica più recente (`u`); le eliminazioni restano come segnaposto con `deleted:true`
- **App aggiornate** (led rosa): una sola chiamata a `api.github.com/users/galimbertip/repos`, al massimo ogni 30 minuti. Confronta `pushed_at` con l'ultima apertura dell'app

Le app si aprono in un iframe solo su `*.github.io`, cioè sulla stessa origine delle altre app; altrove si aprono in una finestra a parte.

## Fare una nuova versione

```bash
python3 tools/rilascio.py 2.4.0 "Novità 1" "Novità 2"
```

Lo script aggiorna VERSION, firma, changelog (in app e in CHANGELOG.md), README e la cache di `sw.js`. Poi:

1. controlla che lo script giri: estrai il blocco `<script>` principale ed esegui `node --check`;
2. prova la pagina in un browser, sia largo (PC) sia stretto (390 px, telefono);
3. fai il commit con un messaggio del tipo `GPverse Nexus V.x.y.z: cosa cambia`.

Schema: **major** = cambi grossi; **minor** = nuove app o funzioni; **patch** = correzioni.

## Aggiungere un'app al catalogo

1. Chiedi a Paolo la categoria (regola 4).
2. Aggiungi la voce in `APPS`, con URL `G+"NomeRepo/"`. Il percorso distingue maiuscole e minuscole: deve essere identico al nome del repo, per esempio `SIpario/`.
3. Se il repo ha un'icona (manifest, `<link rel="icon">`, `icons/`, `assets/icon.svg`), convertila in `icons/apps/<id>.webp` 96×96 e aggiungi l'id in `HAS_ICON`.
4. Aggiungi i `TAGS` dell'app ed eventuali legami in `KB`.
5. Fai una versione **minor**.

## Altre cose da sapere

- Esiste anche una copia del Nexus come artifact di Claude (slug `9bf29c28-6130-4d19-9a0c-9f1b0ddad5ce`). Lì le note e le categorie si sincronizzano con il database di Claude, e le app si aprono a parte. La versione di riferimento è quella su GitHub.
- Sipario (repo `SIpario`) ha preso il posto di AiutoRegistApp, Palcoscenico e Stage Planner.
- BenzinApp è già inclusa in GalleggiApp.
- Sacro Imperio gira sul PC di casa tramite un tunnel Cloudflare temporaneo: il suo link cambia ogni volta che il tunnel riparte.

## In sospeso (al 27/12/2026)

- Il README e INSTALLA.md di **Sipario** indicano ancora `galimbertip.github.io/SIpario-/`, con il trattino del vecchio nome del repo: vanno corretti in `SIpario/`.
- **CameraGrid** (gira sul PC di casa, porta 8080) e **CRMgestionale** (server Docker) non sono nel Nexus: serve da Paolo l'indirizzo con cui li apre.
- **lockeros**: è lavoro. Va chiesto a Paolo se lo vuole nel Nexus.
- **Senza icona propria nel loro repo**: Micro Rush, Sacro Imperio, D&D Alone, Mare Alto, Discoremix, Studio, PiazzettApp, CV.
- **Note sincronizzate**: Paolo deve creare il repo privato `nexus-dati` e il token, se non l'ha già fatto.
