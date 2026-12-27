const { ipcRenderer } = require('electron')

const micCircle = document.getElementById('micCircle')
const status = document.getElementById('status')
const messageBox = document.getElementById('messageBox')

// ── Listen for Python messages ─────────────────────────────
ipcRenderer.on('python-message', (event, message) => {
    console.log('Received:', message)

    if (message.startsWith('ASSISTANT:')) {
        const text = message.replace('ASSISTANT:', '').trim()
        showMessage(text, 'speaking')

    } else if (message.startsWith('STUDENT SAID:')) {
        const text = message.replace('STUDENT SAID:', '').trim()
        showStudentMessage(text)

    } else if (message.includes('Listening')) {
        setListening()

    } else if (message.includes('Processing')) {
        setProcessing()
    }
})

// ── UI update functions ────────────────────────────────────
function showMessage(text, mode) {
    messageBox.textContent = text
    status.textContent = 'Speaking...'
    micCircle.className = 'mic-circle speaking'

    // After speaking — go back to listening
    setTimeout(() => {
        setListening()
    }, text.length * 60)
}

function showStudentMessage(text) {
    status.textContent = 'You said: ' + text
    micCircle.className = 'mic-circle listening'
}

function setListening() {
    status.textContent = 'Listening...'
    micCircle.className = 'mic-circle listening'
    messageBox.textContent = 'Ask me anything!'
}

function setProcessing() {
    status.textContent = 'Processing...'
    micCircle.className = 'mic-circle'
    messageBox.textContent = 'Finding answer...'
}
