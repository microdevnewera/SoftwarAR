# SoftWar AR · Alfa 5.4

Gioca in realtà aumentata contro le orde di droni o sfida gli amici in una stanza privata. SOLO funziona senza server.

**[Scarica l’Alfa 5.4](https://github.com/microdevnewera/SoftwarAR/releases/tag/v1.0.0-alpha.5.4)** · [Novità e limiti](ALFA.md) · [Armeria e perk](ARMI.md) · [Registrazione iPhone](REGISTRAZIONE-IOS.md) · [Server locali](Server/README.md)

## Come ottenere l’app

### Android

[Scarica l’APK](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-AR.apk) e installalo sul telefono.

### iPhone · Richiesta di firma Ad Hoc

Per provare SoftWar AR su iPhone serve una **build firmata Ad Hoc** che comprenda il tuo dispositivo. L’IPA di sviluppo nella release non si installa direttamente da GitHub.

**[Scarica il modulo per richiedere la firma Ad Hoc](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/Richiesta-iPhone.html)**

1. Apri il file HTML sul Mac in Safari o Chrome. Il modulo ti guida nella ricerca dell’UDID del tuo iPhone.
2. Compila i campi, premi **Cifra e prepara l’email** e invia la bozza. Non inserire l’UDID nelle issue di GitHub.
3. Attendi la conferma. Se approva la richiesta, l’organizzatore registra l’UDID presso Apple, lo include nel profilo Ad Hoc e ti invia le istruzioni per la versione firmata.

Hai già un invito privato o non hai un Mac? Consulta la [guida per iPhone](REGISTRAZIONE-IOS.md).

## Mirino e suoni dei cannoni

Il mirino è una piccola **X rossa** al centro dello schermo, sia in presa normale sia in mira. Resta uguale quando colpisci. Ogni cannone ha un attacco e una ricarica diversi. Il suono di conferma del colpo è più discreto.

[Ascolta la demo di 12 secondi](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-demo.wav) · [Scarica i 27 effetti in WAV](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-effetti.zip) · [Confronta gli spari della 5.3 e della 5.4](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-confronto.wav)

La demo presenta **Falco lunare**, **Aculeo**, **Asso di spade** e **Ultima parola**, in quest’ordine. Nel confronto senti due spari per ogni arma, prima la 5.3 e poi la 5.4. I suoni sono stati sintetizzati per SoftWar AR. Ogni arma ha effetti dedicati per estrazione, sparo, fine caricatore e ricarica. I segnali dei perk aiutano a riconoscere una carica o un colpo potenziato senza distogliere lo sguardo dal bersaglio.

In SOLO anche Android applica gli effetti dei quattro perk. Leggi [come attivarli](ARMI.md).

## Droni corazzati in SOLO

Dalla terza orda cerca il drone blu con le due piastre frontali. Lo scudo azzurro lampeggia prima di aprirsi. Aspetta che le piastre si separino e che la lente diventi arancione. Il colpo consuma munizioni anche quando lo scudo lo respinge.

## Armeria

[Scarica tutti e quattro i cannoni](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/Armeria-SoftWar-5.4.zip) · [Danni e perk](ARMI.md)

| Arma | Presa normale | In mira |
| :---: | :---: | :---: |
| <img src="Preview/Armeria/Ultima-parola-profilo.png" alt="Profilo · Ultima parola" width="235"> <br>**Ultima parola**<br>8 colpi · 225 colpi/min | <img src="Preview/Armeria/Ultima-parola-presa.png" alt="Presa normale · Ultima parola" width="235"> | <img src="Preview/Armeria/Ultima-parola-mira.png" alt="In mira · Ultima parola" width="235"> |
| <img src="Preview/Armeria/Falco-lunare-profilo.png" alt="Profilo · Falco lunare" width="235"> <br>**Falco lunare**<br>8 colpi · 140 colpi/min | <img src="Preview/Falco-normale.png" alt="Presa normale · Falco lunare" width="235"> | <img src="Preview/Falco-mira-Alfa5.png" alt="In mira · Falco lunare" width="235"> |
| <img src="Preview/Armeria/Aculeo-profilo.png" alt="Profilo · Aculeo" width="235"> <br>**Aculeo**<br>20 colpi · 140 colpi/min | <img src="Preview/Armeria/Aculeo-presa.png" alt="Presa normale · Aculeo" width="235"> | <img src="Preview/Armeria/Aculeo-mira.png" alt="In mira · Aculeo" width="235"> |
| <img src="Preview/Armeria/Asso-di-spade-profilo.png" alt="Profilo · Asso di spade" width="235"> <br>**Asso di spade**<br>13 colpi · 140 colpi/min | <img src="Preview/Armeria/Asso-di-spade-presa.png" alt="Presa normale · Asso di spade" width="235"> | <img src="Preview/Armeria/Asso-di-spade-mira.png" alt="In mira · Asso di spade" width="235"> |

Le immagini mostrano le quattro varianti da collezione. Ultima parola usa il modello *Hand Cannon Draft* di radka.t. In PvP il profilo standard ha 16 colpi, fino allo sblocco dell’armeria sul server dedicato.

Lo ZIP contiene i quattro modelli USDZ dell’IPA, le dodici immagini PNG dell’APK, il catalogo e i crediti. Per verificare i file usa [le impronte SHA-256](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SHA256SUMS.txt).

## Menu sui telefoni

| iPhone 16 Pro | Xiaomi 11 Lite 5G NE |
| :---: | :---: |
| <img src="Preview/iOS-menu.png" width="275" alt="Menu SOLO su iPhone"> | <img src="Preview/Android-menu.png" width="275" alt="Menu SOLO su Xiaomi"> |

## Per giocare

1. Per accedere ai file privati accetta l’invito al repository e accedi a GitHub.
2. Autorizza la fotocamera. In **SOLO** scegli il numero iniziale dei droni e l’incremento. Premi Avvia, ruota il telefono e inquadra una zona illuminata con dettagli visibili.
3. Per ricaricare tocca il caricatore verticale a destra oppure **Ricarica**. I segmenti chiari rappresentano i colpi rimasti. A ogni fine orda puoi scegliere cure o scudo.
4. Per il multiplayer scegli lo stesso server e la stessa modalità degli amici. Inserisci l’IPv4 privato comunicato dall’host. Chi crea la stanza condivide il codice alfanumerico di quattro caratteri. Per una prima prova fra iOS e Android scegliete un duello FFA.

## Server locali

[Windows x64](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-Windows-x64.zip) · [Mac Apple Silicon](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-macOS-arm64.zip) · [Raspberry Pi](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-Raspberry.zip) · [Raspberry con Home Assistant](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-Raspberry-HomeAssistant.zip)

Per le partite usa UDP 42770 su LAN o Tailscale privata. Non inoltrare la porta sul router. L’host mobile opzionale offre Ultima parola standard. Il server dedicato gestisce lo sblocco dell’armeria e le impostazioni di partita. Consulta la [guida all’avvio](Server/README.md).

## Crediti

Anteprime renderizzate dai modelli 3D • CC BY 4.0
https://creativecommons.org/licenses/by/4.0/

Hawkmoon — Zaraś Piotr
https://skfb.ly/oDVry

Destiny2 Thorn of Dredgen Yor 荆棘 — DopamineWarlock
https://skfb.ly/oFZEy

Ace of Spades – Darkest Wish — DopamineWarlock
https://sketchfab.com/3d-models/ace-of-spades-darkest-wishdestiny24k2a-a6378ca3dd184b90b06e4177f9115aa5

XYZ Coursework – Hand Cannon Draft — radka.t
https://sketchfab.com/3d-models/xyz-coursework-hand-cannon-draft-bdebc830eab546bdb87c5026d02dfbfd

I nomi nel gioco sono localizzati. I modelli sono stati convertiti e adattati per la visualizzazione in prima persona.
