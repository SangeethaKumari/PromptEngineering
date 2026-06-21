// Pax Mundi - Frontend Application Logic

document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const btnStart = document.getElementById('btn-start');
    const btnReset = document.getElementById('btn-reset');
    const statusPulse = document.getElementById('status-pulse');
    const statusMessage = document.getElementById('status-message');
    const consoleBody = document.getElementById('console-body');
    const consoleTitle = document.getElementById('console-title');
    const feedBody = document.getElementById('feed-body');
    const chkAutoscroll = document.getElementById('chk-autoscroll');
    
    const cards = {
        Gandhi: document.getElementById('card-Gandhi'),
        Napoleon: document.getElementById('card-Napoleon'),
        Hannibal: document.getElementById('card-Hannibal')
    };
    
    const quotes = {
        Gandhi: document.getElementById('quote-Gandhi'),
        Napoleon: document.getElementById('quote-Napoleon'),
        Hannibal: document.getElementById('quote-Hannibal')
    };

    let eventSource = null;
    let currentFeedItem = null;
    let currentFeedBody = null;
    let activeSpeaker = null;

    // Reset default quotes
    const defaultQuotes = {
        Gandhi: '"Non-violence is the greatest force at the disposal of mankind."',
        Napoleon: '"Peace is only achieved when the strong unify and govern the weak."',
        Hannibal: '"Vigilance, strength, and defensive alliances preserve liberty and peace."'
    };

    // Initialize/Reset State
    function resetUI() {
        if (eventSource) {
            eventSource.close();
            eventSource = null;
        }

        // Reset buttons
        btnStart.disabled = false;
        btnReset.disabled = true;
        btnStart.innerHTML = `<svg class="icon" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg> Start Council`;

        // Reset status
        statusPulse.className = 'status-indicator idle';
        statusMessage.textContent = 'Ready to start the council';

        // Reset cards
        Object.keys(cards).forEach(key => {
            cards[key].classList.remove('speaking-active');
            quotes[key].textContent = defaultQuotes[key];
        });

        // Reset workspace
        consoleBody.innerHTML = `<div class="terminal-line placeholder-text">> Waiting for the debate to begin. Agent reasoning will stream here in real-time.</div>`;
        consoleTitle.textContent = 'Agent Thinking Console';
        feedBody.innerHTML = `<div class="system-message">Click "Start Council" to begin the historical simulation.</div>`;
        
        currentFeedItem = null;
        currentFeedBody = null;
        activeSpeaker = null;
    }

    // Append a terminal line to the console
    function appendConsoleLine(text, type = 'output') {
        // If it's a placeholder, clear it
        const placeholder = consoleBody.querySelector('.placeholder-text');
        if (placeholder) {
            consoleBody.removeChild(placeholder);
        }

        const line = document.createElement('div');
        line.className = `terminal-line ${type}`;
        line.textContent = text;
        consoleBody.appendChild(line);
        consoleBody.scrollTop = consoleBody.scrollHeight;
    }

    // Clear console text
    function clearConsole() {
        consoleBody.innerHTML = '';
    }

    // Set active speaking card
    function setActiveSpeaker(speaker) {
        activeSpeaker = speaker;
        Object.keys(cards).forEach(key => {
            if (key === speaker) {
                cards[key].classList.add('speaking-active');
            } else {
                cards[key].classList.remove('speaking-active');
            }
        });
    }

    // Create a new dialogue item in the debate feed
    function createFeedItem(speaker) {
        // If system message is present, clear it
        const systemMsg = feedBody.querySelector('.system-message');
        if (systemMsg) {
            feedBody.removeChild(systemMsg);
        }

        const item = document.createElement('div');
        item.className = `feed-item ${speaker}`;

        const header = document.createElement('div');
        header.className = 'feed-item-header';
        
        const timestamp = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' });
        header.innerHTML = `<span>${speaker}</span><span class="header-time">${timestamp}</span>`;
        
        const body = document.createElement('div');
        body.className = 'feed-item-body';
        body.innerHTML = ''; // Will stream text here

        item.appendChild(header);
        item.appendChild(body);
        feedBody.appendChild(item);

        if (chkAutoscroll.checked) {
            feedBody.scrollTop = feedBody.scrollHeight;
        }

        currentFeedItem = item;
        currentFeedBody = body;
    }

    // Start Debate Streaming
    function startDebate() {
        resetUI();

        btnStart.disabled = true;
        btnReset.disabled = false;
        btnStart.innerHTML = `<span class="status-indicator active" style="margin-right: 0.5rem;"></span> Streaming...`;
        
        statusPulse.className = 'status-indicator active';
        statusMessage.textContent = 'Establishing council connection...';

        appendConsoleLine('> Initializing council API connection...', 'system');

        // Create EventSource connection
        const streamUrl = `${window.location.origin}/api/debate/stream`;
        eventSource = new EventSource(streamUrl);

        eventSource.onopen = () => {
            statusMessage.textContent = 'Council session started';
            appendConsoleLine('> Connected successfully. Moderation session initiated.', 'system');
        };

        eventSource.onerror = (error) => {
            console.error('SSE Error:', error);
            statusPulse.className = 'status-indicator idle';
            statusMessage.textContent = 'Connection error';
            appendConsoleLine('> ERROR: Failed to stream debate events from server.', 'red');
            if (eventSource) {
                eventSource.close();
            }
            btnStart.disabled = false;
        };

        // Accumulate thought tokens for current speaker
        let currentThought = "";

        eventSource.onmessage = (event) => {
            try {
                const data = JSON.parse(event.data);
                const { event: evType, speaker, content } = data;

                if (evType === 'status') {
                    statusMessage.textContent = content;
                    appendConsoleLine(`> [System] ${content}`, 'system');
                    
                    // Highlight active character card
                    if (speaker && cards[speaker]) {
                        setActiveSpeaker(speaker);
                        consoleTitle.textContent = `Agent Thinking Console (${speaker})`;
                        clearConsole();
                        currentThought = "";
                    }
                } 
                else if (evType === 'thought') {
                    // Stream thoughts to console
                    currentThought += content;
                    consoleBody.innerHTML = `<div class="terminal-line output">${currentThought}</div>`;
                    consoleBody.scrollTop = consoleBody.scrollHeight;
                } 
                else if (evType === 'text') {
                    // Check if we need to create a feed item for this speaker
                    if (!currentFeedBody || activeSpeaker !== speaker) {
                        setActiveSpeaker(speaker);
                        createFeedItem(speaker);
                    }
                    
                    // Append text chunk to feed
                    currentFeedBody.textContent += content;
                    
                    // Keep card quote up to date
                    if (quotes[speaker]) {
                        quotes[speaker].textContent = `"${currentFeedBody.textContent}"`;
                    }

                    if (chkAutoscroll.checked) {
                        feedBody.scrollTop = feedBody.scrollHeight;
                    }
                } 
                else if (evType === 'turn_complete') {
                    // Finalize response in feed
                    if (currentFeedBody) {
                        currentFeedBody.textContent = content;
                    }
                    if (quotes[speaker]) {
                        quotes[speaker].textContent = `"${content}"`;
                    }
                    appendConsoleLine(`> [Console] ${speaker} completed speaking.`, 'system');
                    currentFeedBody = null;
                } 
                else if (evType === 'done') {
                    statusPulse.className = 'status-indicator idle';
                    statusMessage.textContent = 'Council adjourned';
                    appendConsoleLine('> Council successfully completed all rounds.', 'system');
                    
                    // Remove all active outlines
                    Object.keys(cards).forEach(key => cards[key].classList.remove('speaking-active'));
                    
                    eventSource.close();
                    btnStart.disabled = false;
                } 
                else if (evType === 'error') {
                    appendConsoleLine(`> ERROR from ${speaker}: ${content}`, 'red');
                    statusMessage.textContent = 'Council halted due to error';
                    statusPulse.className = 'status-indicator idle';
                    eventSource.close();
                    btnStart.disabled = false;
                }
            } catch (err) {
                console.error('Error parsing SSE data:', err);
            }
        };
    }

    // Event Listeners
    btnStart.addEventListener('click', startDebate);
    btnReset.addEventListener('click', resetUI);
});
