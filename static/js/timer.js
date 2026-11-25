/**
 * EduPulse AI - Interactive Pomodoro & Focus Audio Engine
 * Features Web Audio API chime synthesis, gentle ambient focus generator, and session logging.
 */

let timerInterval = null;
let currentMode = 'focus'; // focus, short, long
let totalSeconds = 25 * 60;
let remainingSeconds = 25 * 60;
let isRunning = false;

// Web Audio API Context
let audioCtx = null;
let ambientSource = null;
let ambientGain = null;
let isSoundPlaying = false;

function getAudioContext() {
    if (!audioCtx) {
        audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    }
    return audioCtx;
}

// Play pleasant synthesized harmonic chime when session ends
function playChime() {
    try {
        const ctx = getAudioContext();
        if (ctx.state === 'suspended') ctx.resume();

        const notes = [523.25, 659.25, 783.99, 1046.50]; // C5, E5, G5, C6
        notes.forEach((freq, index) => {
            const osc = ctx.createOscillator();
            const gain = ctx.createGain();
            osc.type = 'sine';
            osc.frequency.setValueAtTime(freq, ctx.currentTime + index * 0.12);

            gain.gain.setValueAtTime(0.2, ctx.currentTime + index * 0.12);
            gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + index * 0.12 + 1.2);

            osc.connect(gain);
            gain.connect(ctx.destination);

            osc.start(ctx.currentTime + index * 0.12);
            osc.stop(ctx.currentTime + index * 0.12 + 1.2);
        });
    } catch (e) {
        console.warn("Audio not allowed yet:", e);
    }
}

// Synthesized gentle white noise focus sound
function toggleAmbientSound() {
    const btn = document.getElementById('soundToggleBtn');
    const label = document.getElementById('soundLabel');

    if (isSoundPlaying) {
        if (ambientSource) {
            ambientSource.stop();
            ambientSource.disconnect();
            ambientSource = null;
        }
        isSoundPlaying = false;
        label.textContent = "White Noise: Off";
        btn.classList.remove('bg-brand-600', 'text-white');
        btn.classList.add('bg-slate-800', 'text-slate-300');
    } else {
        try {
            const ctx = getAudioContext();
            if (ctx.state === 'suspended') ctx.resume();

            const bufferSize = 2 * ctx.sampleRate;
            const noiseBuffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
            const output = noiseBuffer.getChannelData(0);
            for (let i = 0; i < bufferSize; i++) {
                output[i] = Math.random() * 2 - 1;
            }

            ambientSource = ctx.createBufferSource();
            ambientSource.buffer = noiseBuffer;
            ambientSource.loop = true;

            // Lowpass filter to make it soft like gentle rain/ocean
            const filter = ctx.createBiquadFilter();
            filter.type = 'lowpass';
            filter.frequency.setValueAtTime(800, ctx.currentTime);

            ambientGain = ctx.createGain();
            ambientGain.gain.setValueAtTime(0.03, ctx.currentTime); // gentle low volume

            ambientSource.connect(filter);
            filter.connect(ambientGain);
            ambientGain.connect(ctx.destination);

            ambientSource.start(0);
            isSoundPlaying = true;
            label.textContent = "White Noise: On 🎧";
            btn.classList.remove('bg-slate-800', 'text-slate-300');
            btn.classList.add('bg-brand-600', 'text-white');
        } catch (e) {
            console.error("Ambient sound error", e);
        }
    }
}

function updateDisplay() {
    const mins = Math.floor(remainingSeconds / 60);
    const secs = remainingSeconds % 60;
    const timeStr = `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    
    const displayEl = document.getElementById('timerDisplay');
    if (displayEl) {
        displayEl.textContent = timeStr;
    }

    // Update document title for background visibility
    document.title = `(${timeStr}) EduPulse AI Focus`;
}

function setTimerMode(mode, minutes) {
    if (isRunning) toggleTimer(); // pause if running

    currentMode = mode;
    totalSeconds = minutes * 60;
    remainingSeconds = totalSeconds;
    updateDisplay();

    // Update Mode Buttons UI
    const modes = ['Focus', 'Short', 'Long'];
    modes.forEach(m => {
        const btn = document.getElementById(`mode${m}`);
        if (btn) {
            btn.classList.remove('bg-emerald-600', 'text-white', 'shadow');
            btn.classList.add('text-slate-400');
        }
    });

    const activeBtn = document.getElementById(`mode${mode.charAt(0).toUpperCase() + mode.slice(1)}`);
    if (activeBtn) {
        activeBtn.classList.remove('text-slate-400');
        activeBtn.classList.add('bg-emerald-600', 'text-white', 'shadow');
    }

    const label = document.getElementById('timerStatusLabel');
    if (label) {
        label.textContent = mode === 'focus' ? 'Ready to Focus' : 'Break Time';
    }
}

function toggleTimer() {
    const toggleBtn = document.getElementById('timerToggleBtn');
    const btnText = document.getElementById('timerBtnText');
    const timerIcon = document.getElementById('timerIcon');
    const statusLabel = document.getElementById('timerStatusLabel');

    if (isRunning) {
        // Pause
        clearInterval(timerInterval);
        isRunning = false;
        btnText.textContent = "Resume Focus";
        timerIcon.className = "fa-solid fa-play";
        statusLabel.textContent = "Paused";
    } else {
        // Start
        getAudioContext(); // Ensure unlocked
        isRunning = true;
        btnText.textContent = "Pause";
        timerIcon.className = "fa-solid fa-pause";
        statusLabel.textContent = currentMode === 'focus' ? 'Focusing...' : 'Resting...';

        timerInterval = setInterval(() => {
            if (remainingSeconds > 0) {
                remainingSeconds--;
                updateDisplay();
            } else {
                clearInterval(timerInterval);
                isRunning = false;
                btnText.textContent = "Start Focus";
                timerIcon.className = "fa-solid fa-play";
                playChime();
                handleSessionComplete();
            }
        }, 1000);
    }
}

function resetTimer() {
    if (isRunning) toggleTimer();
    remainingSeconds = totalSeconds;
    updateDisplay();
    const statusLabel = document.getElementById('timerStatusLabel');
    if (statusLabel) {
        statusLabel.textContent = "Reset";
    }
}

async function handleSessionComplete() {
    const minsCompleted = Math.round(totalSeconds / 60);
    const subjectEl = document.getElementById('activeSessionSubject');
    const notesEl = document.getElementById('activeSessionNotes');

    const subject = subjectEl ? subjectEl.value : 'General Study';
    const notes = notesEl && notesEl.value.trim() ? notesEl.value.trim() : 'Focus sprint completed';

    showToast(`Great work! ${minsCompleted} minute focus block logged! 🎉`, 'success');

    // Automatically record to backend study logs
    try {
        const res = await fetch('/api/study/log', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                duration_minutes: minsCompleted,
                subject: subject,
                notes: notes
            })
        });
        const data = await res.json();
        if (data.success) {
            setTimeout(() => {
                window.location.reload();
            }, 1500);
        }
    } catch (err) {
        console.error("Error logging study session", err);
    }
}
