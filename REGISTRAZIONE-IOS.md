# SoftWar AR · Firma Ad Hoc per iPhone

**[Scarica il modulo per richiedere la firma Ad Hoc](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/Richiesta-iPhone.html)**

Per l’installazione Ad Hoc il profilo di distribuzione deve includere l’UDID del tuo iPhone. L’invito al repository permette di scaricare il modulo. L’IPA di sviluppo presente su GitHub è riservata ai dispositivi di sviluppo e non si installa con un tocco.

Se hai già ricevuto un invito personale, usa quel link. In alternativa [segui la procedura per Mac](#alternativa-senza-tailscale). Invia una sola richiesta. Dopo l’approvazione, l’organizzatore registra il dispositivo presso Apple e prepara una versione firmata Ad Hoc per gli iPhone ammessi. Attendi le istruzioni prima di procedere.

[Apple spiega come funziona il profilo Ad Hoc](https://developer.apple.com/help/account/provisioning-profiles/create-an-ad-hoc-provisioning-profile/).

## Invito privato dal Raspberry

L’organizzatore può generare un link personale monouso valido 24 ore. Aprilo con la connessione Tailscale autorizzata. Inserisci soprannome, email e UDID. In Finder seleziona l’iPhone e fai doppio clic sul modello sotto il nome per visualizzare l’UDID. Non serve la modalità sviluppatore per leggerlo.

Sul Raspberry il modulo riceve i dati via HTTPS e li cifra prima di accodarli. La coda conserva la richiesta per un massimo di 30 giorni. L’organizzatore deve configurare l’invio Gmail. La ricevuta del portale conferma l’accodamento, senza garantire la consegna o l’approvazione.

Il metodo opzionale con profilo iOS richiede una conferma nelle Impostazioni. È sperimentale, con compatibilità non ancora confermata su iOS 27.3. In caso di problemi usa Finder. Non disattivare le protezioni di iOS.

[Guida Apple agli identificativi](https://developer.apple.com/documentation/xcode/locating-device-identifiers) · [Guida Apple ai profili](https://support.apple.com/en-us/102400)

## Alternativa senza Tailscale

Il modulo guidato è disponibile come file privato da aprire sul Mac. Questa versione usa la tua app di posta e richiede conferma prima della spedizione.

1. [Scarica il modulo](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/Richiesta-iPhone.html) e aprilo in Safari o Chrome sul Mac. Usa solo il file originale fornito dall’organizzatore.
2. Segui le istruzioni nel modulo per copiare l’UDID dal Finder. Inserisci un soprannome, la tua email di risposta e l’UDID. Non inserire password o dati dell’account Apple.
3. Premi **Cifra e prepara l’email**. Controlla che il testo della bozza contenga solo il blocco che inizia con SWAR1. e premi **Invia**. Se non hai configurato Mail, il modulo mostra il codice da copiare nella webmail.

Il modulo cifra localmente i dati per l’organizzatore. L’indirizzo del mittente, quello del destinatario e l’oggetto della mail restano visibili ai gestori di posta. L’organizzatore deve approvare il dispositivo e registrare il suo identificativo presso Apple. L’invio non installa l’app.

Non pubblicare UDID, codici o schermate dei dati personali nelle issue. Se non hai un Mac chiedi assistenza all’organizzatore.
