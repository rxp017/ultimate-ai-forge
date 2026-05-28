import React from 'react';

const KeyVault = ({ keys, setKeys }) => {
  const handleChange = (provider, value) => {
    setKeys(prev => ({ ...prev, [provider]: value }));
  };

  return (
    <div className="space-y-4 rounded-xl border-2 border-gray-800 bg-[#121214] p-5 shadow-[inset_0_8px_16px_rgba(0,0,0,0.6)]">
      <h4 className="text-xs font-black uppercase tracking-[0.3em] text-gray-500">
        Security Authorization Vault
      </h4>
      
      <div className="space-y-3">
        {/* Gemini Input (The Free Fallback) */}
        <div className="relative">
          <label className="absolute -top-2 left-3 bg-[#121214] px-1 text-[10px] font-bold uppercase tracking-wider text-green-500">
            Gemini API (Free Tier)
          </label>
          <input
            type="password"
            value={keys.gemini}
            onChange={(e) => handleChange('gemini', e.target.value)}
            placeholder="AIzaSy..."
            className="w-full rounded-md border border-gray-700 bg-[#0a0a0c] px-4 py-3 text-sm text-green-400 font-mono placeholder-gray-600 shadow-[inset_0_2px_4px_rgba(0,0,0,0.5)] focus:border-green-500 focus:outline-none"
          />
        </div>

        {/* Anthropic Input (Premium) */}
        <div className="relative">
          <label className="absolute -top-2 left-3 bg-[#121214] px-1 text-[10px] font-bold uppercase tracking-wider text-yellow-500">
            Anthropic API (Premium)
          </label>
          <input
            type="password"
            value={keys.anthropic}
            onChange={(e) => handleChange('anthropic', e.target.value)}
            placeholder="sk-ant-..."
            className="w-full rounded-md border border-gray-700 bg-[#0a0a0c] px-4 py-3 text-sm text-yellow-400 font-mono placeholder-gray-600 shadow-[inset_0_2px_4px_rgba(0,0,0,0.5)] focus:border-yellow-500 focus:outline-none"
          />
        </div>
      </div>
      
      <p className="text-[10px] text-gray-500 italic">
        * Keys are stored securely in your browser's volatile memory and are never saved to our database.
      </p>
    </div>
  );
};

export default KeyVault;