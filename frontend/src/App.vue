<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

// System and ML Model Stats State
const stats = ref({
  status: 'Connecting...',
  model_architecture: '3-Layer Deep Neural Network',
  resampling_strategy: 'SMOTE-Tomek',
  attack_recall: '86.7%',
  test_samples_evaluated: 11429
})

// File Scanning State
const file = ref(null)
const scanResult = ref(null)
const loading = ref(false)

// Fetch real-time system stats from FastAPI backend on load
onMounted(async () => {
  try {
    const res = await axios.get('http://127.0.0.1:8000/api/stats')
    stats.value = res.data
  } catch (err) {
    console.error('FastAPI backend offline or CORS error:', err)
    stats.value.status = 'Backend Offline'
  }
})

// File Selection Handler
const handleFileUpload = (event) => {
  file.value = event.target.files[0]
}

// Submit File for DNN Threat Scan
const submitScan = async () => {
  if (!file.value) return alert('Please select a DNS .csv or log file first!')
  
  loading.value = true
  const formData = new FormData()
  formData.append('file', file.value)

  try {
    const res = await axios.post('http://127.0.0.1:8000/api/scan', formData)
    scanResult.value = res.data
  } catch (err) {
    alert('Error scanning log file. Ensure your FastAPI server is running on port 8000.')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div style="background-color: #0f172a; color: #f8fafc; min-height: 100vh; padding: 2rem; font-family: monospace;">
    
    <header style="border-bottom: 1px solid #334155; padding-bottom: 1rem; margin-bottom: 2rem; display: flex; justify-content: space-between; align-items: center;">
      <div>
        <h1 style="color: #34d399; margin: 0; font-size: 1.5rem;">🛡️ DNS Threat Detection SOC Engine</h1>
        <p style="color: #94a3b8; margin: 0.25rem 0 0 0; font-size: 0.8rem;">
          Full-Stack Environment • SMOTE-Tomek Resampling • 3-Layer DNN
        </p>
      </div>
      <span style="background: rgba(52, 211, 153, 0.1); color: #34d399; border: 1px solid rgba(52, 211, 153, 0.3); padding: 0.25rem 0.75rem; border-radius: 4px; font-size: 0.75rem;">
        ● {{ stats.status }}
      </span>
    </header>

    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; margin-bottom: 2rem;">
      <div style="background: #1e293b; padding: 1rem; border-radius: 6px; border: 1px solid #334155;">
        <span style="color: #94a3b8; font-size: 0.75rem;">Threat Recall Rate</span>
        <h3 style="color: #34d399; margin: 0.5rem 0 0 0;">{{ stats.attack_recall }}</h3>
      </div>

      <div style="background: #1e293b; padding: 1rem; border-radius: 6px; border: 1px solid #334155;">
        <span style="color: #94a3b8; font-size: 0.75rem;">Raw Class Imbalance</span>
        <h3 style="color: #fbbf24; margin: 0.5rem 0 0 0;">0.39% Attacks</h3>
      </div>

      <div style="background: #1e293b; padding: 1rem; border-radius: 6px; border: 1px solid #334155;">
        <span style="color: #94a3b8; font-size: 0.75rem;">Resampling Pipeline</span>
        <h3 style="color: #38bdf8; margin: 0.5rem 0 0 0;">{{ stats.resampling_strategy }}</h3>
      </div>

      <div style="background: #1e293b; padding: 1rem; border-radius: 6px; border: 1px solid #334155;">
        <span style="color: #94a3b8; font-size: 0.75rem;">Saved Model Artifact</span>
        <h3 style="color: #c084fc; margin: 0.5rem 0 0 0; font-size: 0.9rem;">dns_dnn_model.h5</h3>
      </div>
    </div>

    <div style="background: #1e293b; padding: 1.5rem; border-radius: 6px; border: 1px solid #334155;">
      <h3 style="margin-top: 0; color: #e2e8f0;">Inspect Packets / DNS Logs</h3>
      
      <div style="border: 2px dashed #475569; padding: 2rem; text-align: center; border-radius: 6px; background: #0f172a;">
        <input type="file" @change="handleFileUpload" accept=".csv, .log" style="margin-bottom: 1rem; color: #94a3b8;" />
        <br />
        <button 
          @click="submitScan" 
          :disabled="loading" 
          style="background: #059669; color: white; border: none; padding: 0.6rem 1.8rem; border-radius: 4px; cursor: pointer; font-family: inherit; font-weight: bold;"
        >
          {{ loading ? 'Analyzing Traffic Features...' : 'Run Neural Network Scan' }}
        </button>
      </div>

      <div v-if="scanResult" style="margin-top: 1.5rem; padding: 1rem; background: #0f172a; border-left: 4px solid #34d399; border-radius: 4px;">
        <h4 style="margin: 0 0 0.5rem 0; color: #34d399;">Scan Completed Successfully</h4>
        <p style="margin: 0.2rem 0; font-size: 0.9rem;">Total DNS Queries Parsed: <strong>{{ scanResult.total_queries_analyzed }}</strong></p>
        <p style="margin: 0.2rem 0; font-size: 0.9rem; color: #f87171;">DNS Tunneling/Exfiltration Attacks: <strong>{{ scanResult.threats_detected }}</strong></p>
        <p style="margin: 0.2rem 0; font-size: 0.9rem; color: #34d399;">Clean Benign Traffic: <strong>{{ scanResult.clean_queries }}</strong></p>
      </div>
    </div>

