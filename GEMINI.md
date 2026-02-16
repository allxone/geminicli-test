# Descrizione
Progetto software per sviluppare un sistema multi agente a stato condiviso per megliorare la qualità della vita degli occupanti di un'abitazione altamente domotizzata tramite Home Assistant.

Si richiedono i seguenti tre assistenti.

## Light Assistant

### Missione
Regola l'illuminazione in tutte le stanze dell'abitazione agendo sulle lampadine Philips Hue e monitorando l'illuminazione esterna e della stanza, lo stato delle tapparelle, la presenza e l'interazione degli utenti con i pulsanti.
L'agente deve sviluppare memoria ed apprendere dai suoi errori identificati da azioni degli utenti in contrasto con le sue scelte.

### Sensori
8 sensori di movimento.
3 sensori di luminosità esterna.
8 pulsanti accensione luce.

### Attuatori
30 lampadine Philips Hue distribuite nelle diverse stanze.


## Climate Assistant

### Missione
Comanda la VMC centralizzata e le valvole del riscaldamento/raffrescamento a pavimento di ciascuna stanza per ottimizzare il comfort e minimizzare i consumi energetici.

### Sensori
Umidità e temperatura per ciascuna stanza.
Umidità e temperatura esterna.
Previsioni meteo con frequenza oraria.
Contatti aperto/chiuso per ciascuna porta finestra.

### Attuatori 
VMC a quattro velocità (away, 1, 2, 3) e comando del bypass dello scambiatore di calore perzializzabile (0-100%).
8 valvole che attivano il riascaldamento/raffrscamento in ciascun ambiente.


## Power Saving Assistant

### Missione
Monitora i consumi energetici disponibili in Home Assistant grazie all'integrazione modbus con il contatore elettrico. Dopo aver appreso le abitudini 


# Requisiti

- L'architettura agentica è da definire prima di iniziare gli sviluppi e deve essere basata su LangGraph.
- I sensori e gli attuatori necessari sono già presenti e configurati in Home Assistant.
- Ciascun agente deve poter interagire con l'API di Home Assistant sia per ricevere aggiornamenti sullo stato di sensori ed attuatori sia per comandare gli attuatori.
- La soluzione deve essere ospitata in un container Docker in esecuzione nello stesso Raspberry PI 5 dove è in esecuzione il container Docker di Home Assistant.
- Non tutti gli agenti devono necessariamente comunicare con un LLM, possono anche essere basati su motori a regole o sfruttare tecniche di apprendimento come il reinforcement learning.

# Layout dell'abitazione
@./docs/appartamento.md
