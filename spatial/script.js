const videoElement = document.getElementsByClassName('input_video')[0];
const reticle = document.getElementById('cursor-reticle');
const dwellCircle = document.querySelector('.dwell-circle');
const mainCard = document.getElementById('main-card');
const sidebar = document.getElementById('spatial-sidebar');
const gestureStatus = document.getElementById('gesture-status');
const jarvisStatus = document.getElementById('jarvis-status');
const coreTitle = document.getElementById('core-title');
const coreDesc = document.getElementById('core-desc');

// Canvas Setup
const canvas = document.getElementById('spatial-canvas');
const ctx = canvas.getContext('2d');

function resizeCanvas() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
}
resizeCanvas();
window.addEventListener('resize', resizeCanvas);

// --- PRECISION TRACKING ENGINE VARIABLES ---
let targetX = window.innerWidth / 2;
let targetY = window.innerHeight / 2;
let currentX = targetX;
let currentY = targetY;
let lastDrawX = null;
let lastDrawY = null;

// Deadzone & Adaptive LERP Parameters
const DEADZONE_THRESHOLD = 1.8; // Ignore micro-tremors under 1.8px
const MIN_LERP = 0.08; // Max precision during slow hovering
const MAX_LERP = 0.45; // Low latency during rapid hand sweeps

// Velocity Tracking
let lastRawX = targetX;
let lastRawY = targetY;
let handVelocity = 0;

// Drawing & Tool State
let activeTool = 'pen'; // 'pen' | 'eraser'
let activeColor = '#38bdf8';
let brushSize = 4;

// Multi-Window System State
let currentWindow = 'canvas'; // Prepared for multi-window expansion

// Dwell Selection Engine
let dwellStartTime = null;
const DWELL_DURATION = 1000;
let isDwellTriggered = false;
let currentHoveredElement = null;

// --- DYNAMIC ADAPTIVE LERP ENGINE ---
function animateCursor() {
    // 1. Calculate raw movement delta
    const deltaX = targetX - currentX;
    const deltaY = targetY - currentY;
    const distance = Math.hypot(deltaX, deltaY);

    // 2. Apply Deadzone Filter (Freeze tiny jitter when hand is hovering)
    if (distance > DEADZONE_THRESHOLD) {
        // 3. Compute dynamic LERP factor based on velocity
        // Fast movement = higher factor (responsive), Slow movement = lower factor (ultra-smooth)
        const velocityRatio = Math.min(distance / 150, 1.0);
        const dynamicFactor = MIN_LERP + (MAX_LERP - MIN_LERP) * Math.pow(velocityRatio, 2);

        currentX += deltaX * dynamicFactor;
        currentY += deltaY * dynamicFactor;
    }

    // Update DOM position
    reticle.style.left = `${currentX}px`;
    reticle.style.top = `${currentY}px`;

    requestAnimationFrame(animateCursor);
}
animateCursor();

// --- JARVIS VOICE SYNTHESIS ---
function speakJARVIS(text) {
    if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.rate = 1.05;
        utterance.pitch = 0.95; // Slightly lower pitch tuned for JARVIS
        window.speechSynthesis.speak(utterance);
    }
}

// Set active drawing color
function setDrawingColor(hexColor) {
    activeColor = hexColor;
    activeTool = 'pen';
    reticle.style.boxShadow = `0 0 20px ${hexColor}`;

    document.querySelectorAll('.color-swatch').forEach(swatch => {
        if (swatch.dataset.color === hexColor) {
            swatch.classList.add('active');
            swatch.style.boxShadow = `0 0 10px ${hexColor}`;
        } else {
            swatch.classList.remove('active');
            swatch.style.boxShadow = 'none';
        }
    });

    document.getElementById('tool-pen').classList.add('active');
    document.getElementById('tool-eraser').classList.remove('active');
}

// --- PRELOADED PROCEDURAL DRAWINGS ---
function drawArcReactor() {
    ctx.save();
    ctx.globalCompositeOperation = 'source-over';

    // Draw centered on canvas or slightly offset from core card
    const centerX = window.innerWidth * 0.75;
    const centerY = window.innerHeight * 0.5;
    const baseRadius = 110;

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // 1. Outer Glow Ring
    ctx.beginPath();
    ctx.arc(centerX, centerY, baseRadius + 20, 0, Math.PI * 2);
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.2)';
    ctx.lineWidth = 12;
    ctx.shadowBlur = 25;
    ctx.shadowColor = '#38bdf8';
    ctx.stroke();

    // 2. Outer Segmented Ring
    ctx.beginPath();
    ctx.arc(centerX, centerY, baseRadius, 0, Math.PI * 2);
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 6;
    ctx.shadowBlur = 15;
    ctx.shadowColor = '#38bdf8';
    ctx.stroke();

    // 3. Segment Ticks around the ring (10 Nodes)
    const numNodes = 10;
    for (let i = 0; i < numNodes; i++) {
        const angle = (i * 2 * Math.PI) / numNodes;
        const x1 = centerX + Math.cos(angle) * (baseRadius - 18);
        const y1 = centerY + Math.sin(angle) * (baseRadius - 18);
        const x2 = centerX + Math.cos(angle) * (baseRadius + 8);
        const y2 = centerY + Math.sin(angle) * (baseRadius + 8);

        ctx.beginPath();
        ctx.moveTo(x1, y1);
        ctx.lineTo(x2, y2);
        ctx.strokeStyle = '#ffffff';
        ctx.lineWidth = 4;
        ctx.shadowBlur = 10;
        ctx.shadowColor = '#38bdf8';
        ctx.stroke();
    }

    // 4. Inner Ring
    ctx.beginPath();
    ctx.arc(centerX, centerY, baseRadius - 35, 0, Math.PI * 2);
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 4;
    ctx.stroke();

    // 5. Core Triangle Structure
    ctx.beginPath();
    for (let i = 0; i < 3; i++) {
        const angle = (i * 2 * Math.PI) / 3 - Math.PI / 2;
        const x = centerX + Math.cos(angle) * (baseRadius - 45);
        const y = centerY + Math.sin(angle) * (baseRadius - 45);
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
    }
    ctx.closePath();
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 3;
    ctx.shadowBlur = 12;
    ctx.shadowColor = '#38bdf8';
    ctx.stroke();

    // 6. Glowing Central Core
    const gradient = ctx.createRadialGradient(centerX, centerY, 5, centerX, centerY, 30);
    gradient.addColorStop(0, '#ffffff');
    gradient.addColorStop(0.5, '#38bdf8');
    gradient.addColorStop(1, 'rgba(56, 189, 248, 0)');

    ctx.beginPath();
    ctx.arc(centerX, centerY, 30, 0, Math.PI * 2);
    ctx.fillStyle = gradient;
    ctx.fill();

    ctx.restore();
}

// --- UPDATED HAND TRACKING CALLBACK ---
function onResults(results) {
    if (results.multiHandLandmarks && results.multiHandLandmarks.length > 0) {
        const landmarks = results.multiHandLandmarks[0];

        // Landmark 8: Index Tip | Landmark 5: Index MCP (Knuckle) | Landmark 0: Wrist
        const indexTip = landmarks[8];
        const indexKnuckle = landmarks[5];

        // Mirror X axis naturally
        const rawX = (1 - indexTip.x) * window.innerWidth;
        const rawY = indexTip.y * window.innerHeight;

        // Calculate velocity for LERP scaling
        handVelocity = Math.hypot(rawX - lastRawX, rawY - lastRawY);
        lastRawX = rawX;
        lastRawY = rawY;

        // Target updating
        targetX = rawX;
        targetY = rawY;

        // Pinch Detection with Distance Normalization (Landmark 4 to 8 vs Hand Scale)
        const thumbTip = landmarks[4];
        const wrist = landmarks[0];
        const handScale = Math.hypot(indexKnuckle.x - wrist.x, indexKnuckle.y - wrist.y);
        const rawPinchDist = Math.hypot(indexTip.x - thumbTip.x, indexTip.y - thumbTip.y);

        // Normalized Pinch Ratio (Works at any distance from webcam)
        const normalizedPinch = rawPinchDist / (handScale || 1.0);

        // SIDEBAR HOVER EXPANSION LOGIC
        if (currentX < 140) {
            sidebar.classList.add('expanded');
        } else if (currentX > 220) {
            sidebar.classList.remove('expanded');
        }

        // PINCH GESTURE: Zoom
        if (normalizedPinch < 0.28) {
            gestureStatus.innerText = "PINCHED (INTERACT)";
            if (!mainCard.classList.contains('zoomed')) {
                mainCard.classList.add('zoomed');
                speakJARVIS("View expanded.");
            }
            resetDwell();
            lastDrawX = null;
            return;
        } else {
            mainCard.classList.remove('zoomed');
        }

        // STABILIZED AIR DRAWING LOGIC
        const isIndexExtended = indexTip.y < indexKnuckle.y;
        if (isIndexExtended && normalizedPinch >= 0.28 && currentX > 180 && currentWindow === 'canvas') {
            gestureStatus.innerText = activeTool === 'pen' ? "AIR DRAWING" : "ERASING";

            if (lastDrawX !== null && lastDrawY !== null) {
                ctx.beginPath();
                ctx.moveTo(lastDrawX, lastDrawY);
                ctx.lineTo(currentX, currentY);

                if (activeTool === 'pen') {
                    ctx.globalCompositeOperation = 'source-over';
                    ctx.strokeStyle = activeColor;
                    ctx.lineWidth = brushSize;
                    ctx.lineCap = 'round';
                    ctx.shadowBlur = 8;
                    ctx.shadowColor = activeColor;
                } else {
                    ctx.globalCompositeOperation = 'destination-out';
                    ctx.lineWidth = 24;
                    ctx.lineCap = 'round';
                }

                ctx.stroke();
            }
            lastDrawX = currentX;
            lastDrawY = currentY;
        } else {
            lastDrawX = null;
        }

        processSpatialDwell(currentX, currentY);

    } else {
        gestureStatus.innerText = "Searching for hand...";
        sidebar.classList.remove('expanded');
        resetDwell();
        lastDrawX = null;
    }
}

// --- UNIVERSAL SPATIAL DWELL ENGINE ---
function processSpatialDwell(x, y) {
    const targetElement = document.elementFromPoint(x, y);

    if (targetElement && (targetElement.closest('.spatial-btn') || targetElement.closest('.color-swatch') || targetElement.closest('.spatial-card'))) {
        const interactiveEl = targetElement.closest('.spatial-btn') || targetElement.closest('.color-swatch') || targetElement.closest('.spatial-card');

        if (currentHoveredElement !== interactiveEl) {
            currentHoveredElement = interactiveEl;
            dwellStartTime = Date.now();
            isDwellTriggered = false;
        }

        const elapsed = Date.now() - dwellStartTime;
        const progress = Math.min((elapsed / DWELL_DURATION) * 100, 100);
        dwellCircle.setAttribute('stroke-dasharray', `${progress}, 100`);

        if (progress >= 100 && !isDwellTriggered) {
            isDwellTriggered = true;
            executeDwellAction(interactiveEl);
        }
    } else {
        resetDwell();
    }
}

function executeDwellAction(element) {
    if (element.classList.contains('color-swatch')) {
        const selectedColor = element.dataset.color;
        setDrawingColor(selectedColor);
        speakJARVIS("Color updated.");
    } else if (element.id === 'tool-pen') {
        activeTool = 'pen';
        document.getElementById('tool-pen').classList.add('active');
        document.getElementById('tool-eraser').classList.remove('active');
        speakJARVIS("Pen active.");
    } else if (element.id === 'tool-eraser') {
        activeTool = 'eraser';
        document.getElementById('tool-eraser').classList.add('active');
        document.getElementById('tool-pen').classList.remove('active');
        speakJARVIS("Eraser active.");
    } else if (element.id === 'tool-clear') {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        speakJARVIS("Canvas cleared.");
    } else if (element.id === 'main-card') {
        coreTitle.innerText = "Target Inspected";
        coreDesc.innerText = "Spatial card focused via dwell timer hover.";
        speakJARVIS("Focus locked.");
    }
}

function resetDwell() {
    dwellStartTime = null;
    isDwellTriggered = false;
    currentHoveredElement = null;
    dwellCircle.setAttribute('stroke-dasharray', `0, 100`);
}

// MediaPipe Hands Initialization
const hands = new Hands({
    locateFile: (file) => `https://cdn.jsdelivr.net/npm/@mediapipe/hands/${file}`
});
hands.setOptions({ maxNumHands: 1, modelComplexity: 1, minDetectionConfidence: 0.6, minTrackingConfidence: 0.6 });
hands.onResults(onResults);

const videoElement = document.getElementsByClassName('input_video')[0] || document.createElement('video');

async function initializeIntegratedCamera() {
    try {
        // First request initial permission to reveal device labels
        const tempStream = await navigator.mediaDevices.getUserMedia({ video: true });

        // Enumerate all connected video input devices
        const devices = await navigator.mediaDevices.enumerateDevices();
        const videoDevices = devices.filter(device => device.kind === 'videoinput');

        // Stop temporary stream
        tempStream.getTracks().forEach(track => track.stop());

        // Find integrated camera by filtering out phone/virtual streams
        let targetDevice = videoDevices.find(device => {
            const label = device.label.toLowerCase();
            return (label.includes('integrated') || label.includes('built-in') || label.includes('webcam') || label.includes('hd camera'))
                   && !label.includes('phone')
                   && !label.includes('virtual');
        });

        // Fallback to first non-phone device if exact match isn't labeled "integrated"
        if (!targetDevice) {
            targetDevice = videoDevices.find(device => {
                const label = device.label.toLowerCase();
                return !label.includes('phone') && !label.includes('droidcam');
            }) || videoDevices[0];
        }

        console.log("Selected Camera:", targetDevice ? targetDevice.label : "Default");

        // Start video stream with selected integrated webcam constraint
        const constraints = {
            video: targetDevice ? { deviceId: { exact: targetDevice.deviceId } } : true
        };

        const stream = await navigator.mediaDevices.getUserMedia(constraints);
        videoElement.srcObject = stream;
        await videoElement.play();

        // Feed stream to MediaPipe
        async function sendFrames() {
            if (!videoElement.paused && !videoElement.ended) {
                await hands.send({ image: videoElement });
            }
            requestAnimationFrame(sendFrames);
        }
        sendFrames();

    } catch (err) {
        console.error("Error setting up integrated camera:", err);
    }
}

// Call on startup
initializeIntegratedCamera();

// --- EXPANDED JARVIS VOICE COMMAND SYSTEM ---
// Safe check: Disable browser WebSpeech inside QtWebEngine to prevent Chromium IPC crashes
const isQtWebEngine = navigator.userAgent.includes("QtWebEngine");

if (!isQtWebEngine && ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window)) {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    const recognition = new SpeechRecognition();
    recognition.continuous = true;
    recognition.interimResults = false;
    recognition.lang = 'en-US';

    recognition.onstart = () => { jarvisStatus.innerText = "Listening..."; };

    recognition.onresult = (event) => {
        const speechText = event.results[event.results.length - 1][0].transcript.toLowerCase();
        console.log("Heard:", speechText);

        if (speechText.includes('jarvis')) {
            if (speechText.includes('arc reactor') || speechText.includes('reactor')) {
                drawArcReactor();
                coreTitle.innerText = "Arc Reactor Loaded";
                coreDesc.innerText = "Mark 85 energy core schematic rendered to canvas.";
                jarvisStatus.innerText = "Arc Reactor Drawn";
                speakJARVIS("Rendering Mark 85 Arc Reactor schematic.");
            } else if (speechText.includes('clear')) {
                ctx.clearRect(0, 0, canvas.width, canvas.height);
                jarvisStatus.innerText = "Canvas Cleared";
                speakJARVIS("Clearing spatial canvas.");
            } else if (speechText.includes('eraser') || speechText.includes('erase')) {
                activeTool = 'eraser';
                document.getElementById('tool-eraser').classList.add('active');
                document.getElementById('tool-pen').classList.remove('active');
                jarvisStatus.innerText = "Eraser Mode";
                speakJARVIS("Eraser mode activated.");
            } else if (speechText.includes('pen') || speechText.includes('draw')) {
                activeTool = 'pen';
                document.getElementById('tool-pen').classList.add('active');
                document.getElementById('tool-eraser').classList.remove('active');
                jarvisStatus.innerText = "Pen Mode";
                speakJARVIS("Pen mode activated.");
            } else if (speechText.includes('blue') || speechText.includes('cyan')) {
                setDrawingColor('#38bdf8');
                speakJARVIS("Color updated to cyan blue.");
            } else if (speechText.includes('green')) {
                setDrawingColor('#10b981');
                speakJARVIS("Color updated to emerald green.");
            } else if (speechText.includes('red')) {
                setDrawingColor('#f43f5e');
                speakJARVIS("Color updated to ruby red.");
            } else if (speechText.includes('purple')) {
                setDrawingColor('#a855f7');
                speakJARVIS("Color updated to purple.");
            } else if (speechText.includes('yellow') || speechText.includes('gold')) {
                setDrawingColor('#fbbf24');
                speakJARVIS("Color updated to gold.");
            } else if (speechText.includes('white')) {
                setDrawingColor('#ffffff');
                speakJARVIS("Color updated to white.");
            } else {
                jarvisStatus.innerText = "Command Acknowledged";
                speakJARVIS("Command acknowledged.");
            }
        }
    };

    recognition.onerror = () => { jarvisStatus.innerText = "Ready"; };

    try { recognition.start(); } catch(e) {}
} else if (isQtWebEngine) {
    jarvisStatus.innerText = "TITAN Core Active";
} else {
    jarvisStatus.innerText = "Not Supported";
}
