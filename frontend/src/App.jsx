import React, { useState } from 'react';
import axios from 'axios';
import SkeuoToggle from './components/SkeuoToggle';
import GlassPanel from './components/GlassPanel';
import LedIndicator from './components/LedIndicator';
import KeyVault from './components/KeyVault';

function App() {
  const [useClaude, setUseClaude] = useState(false); // Default off since it costs money
  const [pipelineStatus, setPipelineStatus] = useState('idle');
  const [idea, setIdea] = useState('');
  const [terminalLogs, setTerminalLogs] = useState(['> System ready. Awaiting authorization...']);
  
  // State to hold the user's API keys
  const [apiKeys, setApiKeys] = useState({
    gemini: '',
    anthropic: ''
  });

  const addLog = (msg) => setTerminalLogs(prev => [...prev, `> ${msg}`]);

  const handleGenerate = async () => {
    if (!idea.trim()) {
      addLog("ERROR: Project idea cannot be empty.");
      return;
    }
    
    // Fallback logic warning
    if (useClaude && !apiKeys.anthropic) {
      addLog("WARNING: Claude selected but no key provided. Falling back to Gemini Free Tier.");
      setUseClaude(false);
    }

    setPipelineStatus('loading');
    addLog("Initializing secure connection...");

    try {
      // Send the idea AND the user's keys to the backend
      const response = await axios.post('http://127.0.0.1:8000/api/generate', {
        idea: idea,
        tech_stack: "FastAPI and React",
        gemini_key: apiKeys.gemini,
        anthropic_key: apiKeys.anthropic,
        use_claude: useClaude && apiKeys.anthropic !== '' 
      }, { responseType: 'blob' });

      addLog("Phase 3: Virtual File System compiled.");

      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', 'ultimate-forge-project.zip');
      document.body.appendChild(link);
      link.click();
      link.parentNode.removeChild(link);

      addLog("SUCCESS: Project ZIP extracted.");
      setPipelineStatus('success');

    } catch (error) {
      addLog(`CRITICAL FAILURE: Pipeline aborted.`);
      setPipelineStatus('error');
    }
  };

  return (
    <div className="min-h-screen p-8">
      <div className="mx-auto max-w-5xl">
        <header className="mb-12 text-center">
          <h1 className="text-4xl font-black uppercase tracking-[0.2em] text-white drop-shadow-[0_0_15px_rgba(255,255,255,0.2)]">
            Ultimate AI Forge
          </h1>
        </header>

        <div className="grid grid-cols-1 gap-8 md:grid-cols-3">
          <div className="col-span-1 space-y-6">
            
            {/* The New Key Vault */}
            <KeyVault keys={apiKeys} setKeys={setApiKeys} />

            <GlassPanel title="AI Routing Matrix">
              <div className="flex justify-around py-4">
                <SkeuoToggle isOn={useClaude} onToggle={() => setUseClaude(!useClaude)} label="Use Claude" />
                <SkeuoToggle isOn={true} onToggle={() => {}} label="Gemini Fallback" />
              </div>
            </GlassPanel>

            <GlassPanel title="Pipeline Status">
              <div className="space-y-2 py-2">
                <LedIndicator status={pipelineStatus} label="1. Architect" />
                <LedIndicator status={pipelineStatus} label="2. Auditor" />
              </div>
            </GlassPanel>

            <button 
              onClick={handleGenerate}
              disabled={pipelineStatus === 'loading'}
              className="btn-skeuo w-full rounded-xl py-4 text-sm font-bold uppercase tracking-widest text-white hover:text-green-400 disabled:opacity-50"
            >
              Initialize Build Sequence
            </button>
          </div>

          <div className="col-span-1 md:col-span-2 space-y-6">
            <GlassPanel title="Project Parameters">
              <textarea 
                value={idea}
                onChange={(e) => setIdea(e.target.value)}
                placeholder="Describe your app architecture here..."
                className="relative z-50 h-32 w-full resize-none rounded-lg bg-[#0a0a0c] p-4 text-sm text-gray-200 shadow-[inset_0_4px_10px_rgba(0,0,0,0.8)] focus:outline-none focus:ring-1 focus:ring-green-500"
              />
            </GlassPanel>

            <GlassPanel title="Live Terminal Output">
              <div className="flex h-[200px] w-full flex-col overflow-y-auto rounded-lg bg-[#0a0a0c] p-4 font-mono text-sm shadow-[inset_0_4px_10px_rgba(0,0,0,0.8)]">
                {terminalLogs.map((log, i) => (
                  <p key={i} className={log.includes('ERROR') || log.includes('WARNING') ? 'text-yellow-500' : log.includes('SUCCESS') ? 'text-blue-400' : 'text-green-500'}>
                    {log}
                  </p>
                ))}
              </div>
            </GlassPanel>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;