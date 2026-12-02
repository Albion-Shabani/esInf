**Studente:** Albion Shabani — matricola 408444
**Corso:** Ingegneria delle tecnologie informatiche, 2026

# Super Sprint

Rielaborazione in Python del classico gioco arcade **Super Sprint**: una corsa
automobilistica vista dall'alto, giocata contro un avversario controllato dal
computer. Progetto realizzato per il corso di Informatica
dell'Università di Parma.


---

## Avvio

Dalla cartella del progetto:

```bash
python main.py
```

Servono Python 3 e la libreria `pygame` (o `pygame-ce`); `lib/g2d.py` prova a
installarla da solo se manca. Il gioco va lanciato **dalla cartella del
progetto**, perché immagini e `config.txt` sono letti con percorsi relativi.

## Come si gioca

L'obiettivo è completare **3 giri** passando in ordine per tutti i checkpoint
della pista. Il prossimo checkpoint da raggiungere è indicato da un cerchio
rosso. Il gioco ha 7 mappe.

| Tasto            | Azione                                      |
|------------------|---------------------------------------------|
| ↑ Freccia su     | Accelera                                    |
| ↓ Freccia giù    | Frena                                       |
| ← → Frecce       | Sterza (ogni sterzata fa perdere velocità)  |
| Spazio           | Riprova la stessa mappa (a gara finita)     |
| N                | Passa alla mappa successiva (a gara finita) |

### Regole

- Se l'auto esce dall'asfalto, viene riportata **ferma** sull'ultimo
  checkpoint preso, rivolta verso il successivo.
- Sterzare fa perdere un po' di velocità: conviene rallentare in curva.
- Nei tunnel (mappe 5 e 7) l'auto passa sotto la strada soprastante.
- Ogni auto deve completare i 3 giri. La gara termina solo quando **entrambe**
  hanno finito i loro giri, in questi due casi:
  - il giocatore arriva per primo e l'avversario finisce dopo di lui;
  - l'avversario arriva per primo e il giocatore finisce per ultimo.

  In entrambi i casi nessuno dei due si ferma prima: tutti e due devono
  completare i giri. Solo a quel punto vince chi ha il tempo migliore e
  vengono mostrati i due tempi.

## Struttura del progetto

```
superSprint/
├── main.py            # punto di ingresso
├── game.py            # classe Game: logica di gara, HUD, ciclo di gioco
├── arena.py           # classe Arena: mappa, checkpoint, collisioni, tunnel
├── actor.py           # classe base Actor (posizione, velocità, angolo)
├── car.py             # Car: auto del giocatore
├── opponent.py        # Opponent: avversario che segue i waypoint
├── config.txt         # checkpoint di ciascuna mappa (una riga per mappa)
├── test_generale.py   # test unitari
├── image/             # sfondo delle mappe e spritesheet delle auto
└── lib/               # g2d e polar (forniti dal docente)
```

### Come funziona

- **`Actor`** è la classe base: ha posizione, velocità e un angolo discreto
  (32 orientamenti, uno ogni 11,25°) che serve anche a scegliere lo sprite.
- **`Car`** gestisce accelerazione, frenata, attrito e sterzo.
- **`Opponent`** segue la sequenza di checkpoint (waypoint) della pista,
  ruotando verso il prossimo e rallentando nelle curve. Conta i propri giri
  da solo.
- **`Arena`** carica la mappa scelta e legge i checkpoint da `config.txt`. Per
  capire se l'auto è su strada legge il **colore del pixel** dell'immagine di
  sfondo: l'asfalto è grigio, tutto il resto (erba, bordi) è fuori pista. Conta
  anche i giri del giocatore, aggiornati quando viene preso l'ultimo checkpoint.
- **`Game`** coordina la gara. Il metodo `tick`, chiamato a ogni frame da
  `g2d.main_loop`, disegna la mappa, muove le auto, controlla checkpoint e
  uscite di pista, calcola i tempi e disegna l'HUD e la schermata finale.
  `restart` e `next_map` ricreano la gara.

## Test

Dalla cartella del progetto:

```bash
python -m unittest -v
```

Sono presenti 34 test, divisi per classe in `test_generale.py`:

| Gruppo          | Cosa verifica                                                        |
|-----------------|----------------------------------------------------------------------|
| `TestAuto`      | accelerazione, velocità massima, sterzo, respawn                     |
| `TestArena`     | lettura dei checkpoint, strada/erba, avanzamento checkpoint, giri    |
| `TestAvversario`| partenza, movimento, completamento di un giro                        |
| `TestMappe`     | checkpoint e partenza su strada in **tutte** le 7 mappe              |
| `TestGame`      | stato iniziale, vittoria, fine gara, respawn, restart, cambio mappa  |

`TestGame` include un test di regressione (`test_non_vinci_stando_fermo`) che
controlla che il giocatore non possa finire la gara senza muoversi. I test di
`Game` aprono brevemente una finestra pygame, perché `tick` ha bisogno del
canvas.

## Limiti noti e possibili sviluppi

- Non c'è collisione tra le due auto.
- L'avversario segue i waypoint in linea retta e non controlla se è su asfalto:
  su alcune mappe può tagliare le curve o uscire di pista senza penalità.
- L'auto può ruotare anche da ferma (la velocità resta comunque a zero).
- La gara non si interrompe quando uno dei due arriva per primo: finisce solo quando entrambi hanno completato i giri.
- Possibili estensioni: più avversari, pausa, classifica dei tempi migliori.