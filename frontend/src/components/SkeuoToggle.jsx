import { motion } from 'framer-motion';

const SkeuoToggle = ({ isOn, onToggle, label }) => {
  return (
    <div className="flex flex-col items-center gap-2">
      <span className="text-xs font-bold uppercase tracking-widest text-gray-500">{label}</span>
      <div 
        onClick={onToggle}
        className="relative h-16 w-10 cursor-pointer rounded-full bg-gray-300 p-1 shadow-[inset_0px_4px_8px_rgba(0,0,0,0.2)]"
      >
        <motion.div
          animate={{ y: isOn ? 0 : 28 }}
          transition={{ type: "spring", stiffness: 500, damping: 30 }}
          className={`h-8 w-8 rounded-full border-2 ${isOn ? 'bg-green-500 border-green-400' : 'bg-gray-400 border-gray-300'} 
            shadow-[0px_4px_4px_rgba(0,0,0,0.3),_inset_0px_2px_2px_rgba(255,255,255,0.5)]`}
        />
      </div>
    </div>
  );
};

export default SkeuoToggle;