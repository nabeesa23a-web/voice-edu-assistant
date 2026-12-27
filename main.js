const { app, BrowserWindow, ipcMain } = require('electron')
const { spawn } = require('child_process')
const path = require('path')
const os = require('os')
const fs = require('fs')

app.commandLine.appendSwitch('js-flags', '--max-old-space-size=256')

let mainWindow
let pythonProcess

function findPython() {
    const username = os.userInfo().username
    const paths = [
        `C:\\Users\\${username}\\AppData\\Local\\Programs\\Python\\Python313\\python.exe`,
        `C:\\Users\\${username}\\AppData\\Local\\Programs\\Python\\Python312\\python.exe`,
        `C:\\Users\\${username}\\AppData\\Local\\Programs\\Python\\Python311\\python.exe`,
        `C:\\Users\\${username}\\AppData\\Local\\Programs\\Python\\Python310\\python.exe`,
        'C:\\Python313\\python.exe',
        'C:\\Python312\\python.exe',
        'C:\\Python311\\python.exe',
        'python'
    ]
    for (const p of paths) {
        if (p === 'python') return p
        if (fs.existsSync(p)) return p
    }
    return 'python'
}

function startPython() {
    const pythonPath = findPython()
    console.log(`Using Python: ${pythonPath}`)

    const scriptPath = app.isPackaged
        ? path.join(process.resourcesPath, 'python', 'voice_engine.py')
        : path.join(__dirname, 'python', 'voice_engine.py')

    const cwd = app.isPackaged
        ? process.resourcesPath
        : __dirname

    console.log(`Script: ${scriptPath}`)
    console.log(`CWD: ${cwd}`)

    pythonProcess = spawn(pythonPath, [scriptPath], { cwd })

    pythonProcess.stdout.on('data', (data) => {
        const message = data.toString().trim()
        console.log(`Python: ${message}`)
        if (mainWindow) {
            mainWindow.webContents.send('python-message', message)
        }
    })

    pythonProcess.stderr.on('data', (data) => {
        console.log(`Python error: ${data}`)
    })

    pythonProcess.on('close', (code) => {
        console.log(`Python stopped: ${code}`)
        if (mainWindow) {
            mainWindow.webContents.send('python-message', 'ASSISTANT: Goodbye!')
        }
    })
}

function createWindow() {
    mainWindow = new BrowserWindow({
        width: 800,
        height: 600,
        fullscreen: false,
        webPreferences: {
            nodeIntegration: true,
            contextIsolation: false
        },
        title: 'Voice Learning Assistant',
        backgroundColor: '#1a1a2e'
    })

    mainWindow.loadFile(
        app.isPackaged
            ? path.join(__dirname, 'index.html')
            : 'index.html'
    )

    mainWindow.on('closed', () => {
        if (pythonProcess) pythonProcess.kill()
        mainWindow = null
    })
}

app.whenReady().then(() => {
    createWindow()
    startPython()
})

app.on('window-all-closed', () => {
    if (pythonProcess) pythonProcess.kill()
    app.quit()
})
