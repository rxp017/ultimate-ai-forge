import React from 'react';
import { motion } from 'framer-motion';

const LedIndicator = ({ status = 'idle', label }) => {
  // status map: 'idle', 'loading', 'success', 'error'
  const colors = {
    idle: 'bg-gray-600 shadow-[inset_0_2px_4px_rgba(0,0,0,0.6)]',
    loading: 'bg-yellow-400 shadow-[0_0_15px_rgba(250,204,21,0.8),inset_0_2px_4px_rgba(255,255,255,0.4)]',
    success: 'bg-green-500 shadow-[0_0_15px_rgba(34,197,94,0.8),inset_0_2px_4px_rgba(255,255,255,0.4)]',
    error: 'bg-red-500 shadow-[0_0_15px_rgba(239,68,68,0.8),inset_0_2px_4px_rgba(255,255,255,0.4)]'
  };

  return (
    <div className="my-3 flex items-center gap-4">
      {/* The physical metal ring holding the LED */}
      <div className="flex h-5 w-5 items-center justify-center rounded-full border border-gray-800 bg-gray-900 shadow-[0_1px_1px_rgba(255,255,255,0.1)]">
        <motion.div
          animate={status === 'loading' ? { opacity: [0.3, 1, 0.3] } : { opacity: 1 }}
          transition={status === 'loading' ? { repeat: Infinity, duration: 0.8, ease: "easeInOut" } : {}}
          className={`h-2.5 w-2.5 rounded-full ${colors[status]}`}
        />
      </div>
      <span className="text-xs font-bold uppercase tracking-widest text-gray-400 drop-shadow-sm">
        {label}
      </span>
    </div>
  );
};

export default LedIndicator;