import React from 'react';

const GlassPanel = ({ children, title }) => {
  return (
    <div className="relative overflow-hidden rounded-2xl border border-white/20 bg-white/10 p-6 shadow-[0_8px_32px_0_rgba(31,38,135,0.37)] backdrop-blur-xl">
      {/* Subtle glare effect on the top edge */}
      <div className="absolute left-0 top-0 h-[1px] w-full bg-gradient-to-r from-transparent via-white/50 to-transparent" />
      
      {title && (
        <h3 className="mb-4 text-sm font-extrabold uppercase tracking-widest text-white/80 drop-shadow-md">
          {title}
        </h3>
      )}
      
      <div className="relative z-10 text-gray-100">
        {children}
      </div>
    </div>
  );
};

export default GlassPanel;