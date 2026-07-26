# Migrazione in progetto Codex

Data del confronto: 26 luglio 2026.

## Provenienza

- upstream: `https://github.com/Voljega/ExoDOSConverter`;
- baseline locale e `origin/master`: commit `4ed4af4` (`subst fix`);
- copia operativa confrontata:
  `/Users/andrea/Retro/Tools/ExoDOSConverter`;
- conversazione di riferimento:
  `Installazione eXoDOS su MacOS`,
  `69c99172-34bc-8384-b80c-84d3da21db80`.

La clonazione locale ha conservato tutta la storia upstream. Il branch
`macos-port` registra prima le modifiche trovate nella copia operativa e poi le
rifiniture necessarie per renderle pubblicabili.

## Confronto con la copia operativa

La copia operativa differiva dall'upstream in questi punti:

- `gamegenerator.py`: sostituzione del codec Windows-only `mbcs` con una lettura
  compatibile con macOS;
- `util.py`: disattivazione globale della verifica TLS per aggirare un
  certificato remoto scaduto;
- `conf/conf-exo.conf`: percorsi e opzioni personali;
- launcher: bit eseguibile perso a causa della collisione tra
  `ExoDOSConverter.sh` ed `exoDOSConverter.sh` su filesystem
  case-insensitive;
- `gamegenerator copia.py` e `util copia.py`: copie identiche ai rispettivi file
  upstream, non nuove revisioni.

I percorsi personali e le copie di backup non sono stati importati.

## Rifiniture applicate

- la lettura di `dosbox.bat` prova UTF-8 e ripiega su CP1252;
- la verifica TLS resta attiva per impostazione predefinita;
- il vecchio comportamento insicuro è disponibile soltanto impostando
  `EXODOS_ALLOW_INSECURE_TLS=1` ed emette un avviso;
- sul branch macOS rimane un solo launcher, con nome canonico e bit eseguibile;
- sono stati aggiunti test mirati per codec e scelta TLS.

## Configurazione privata

`conf/conf-exo.conf` nel progetto resta l'esempio upstream. Le impostazioni
operative vanno reinserite localmente e non pubblicate. Prima di un eventuale
push su GitHub è opportuno introdurre un file di configurazione locale ignorato
da Git oppure completare il supporto a una configurazione esterna.
