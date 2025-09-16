import streamlit as st
import streamlit.components.v1 as components

html_code = """
<div id="qr-container">
    <!-- QR 掃描歷史會顯示在這裡 -->
</div>
<video id="qr-video" width="300" height="200" autoplay muted></video>
<br>
<button id="start-scan">開始掃描</button>
<button id="stop-scan">停止掃描</button>
<button id="export-csv">下載 CSV</button>

<script src="https://unpkg.com/@zxing/library@latest"></script>
<script>
const video = document.getElementById("qr-video");
const container = document.getElementById("qr-container");

let codeReader = new ZXing.BrowserQRCodeReader();
let scanning = false;
let stream = null;
let history = [];  // 紀錄掃描歷史

// 開始掃描
document.getElementById("start-scan").addEventListener("click", async () => {
    if (scanning) return;
    scanning = true;

    try {
        stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment" } });
        video.srcObject = stream;

        codeReader.decodeFromVideoElement(video, (result, err) => {
            if (result) {
                addToHistory(result.text);
            }
        });
    } catch (err) {
        console.error("無法存取相機:", err);
        scanning = false;
    }
});

// 停止掃描
document.getElementById("stop-scan").addEventListener("click", () => {
    if (!scanning) return;

    if (stream) {
        stream.getTracks().forEach(track => track.stop());
        video.srcObject = null;
    }
    scanning = false;
});

// 新增掃描結果到歷史
function addToHistory(text) {
    if (!history.includes(text)) {
        history.push(text);
        renderHistory();
    }
}

// 顯示掃描歷史
function renderHistory() {
    container.innerHTML = "";
    history.forEach((item, index) => {
        const p = document.createElement("p");
        p.textContent = (index + 1) + ". " + item;
        container.appendChild(p);
    });
}

// 下載 CSV（檔名自動加日期時間）
document.getElementById("export-csv").addEventListener("click", () => {
    if (history.length === 0) {
        alert("沒有掃描紀錄可下載！");
        return;
    }
    const now = new Date();
    const timestamp = now.getFullYear() + "-" +
                      String(now.getMonth()+1).padStart(2,'0') + "-" +
