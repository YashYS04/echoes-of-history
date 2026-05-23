'use client'

import { motion } from 'framer-motion'
import Link from 'next/link'

export default function Home() {
  return (
    <div className="min-h-screen bg-royal-dark relative overflow-hidden">
      {/* Background Royal Aesthetics */}
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_-20%,rgba(122,27,36,0.18),transparent_70%),radial-gradient(circle_at_20%_30%,rgba(30,27,48,0.6),transparent_50%)]" />
      <div className="absolute inset-0 opacity-15 [background-image:linear-gradient(rgba(223,178,71,0.05)_1px,transparent_1px),linear-gradient(90deg,rgba(223,178,71,0.05)_1px,transparent_1px)] [background-size:64px_64px]" />
      
      {/* Hero Section */}
      <section className="relative z-10 flex min-h-[92vh] flex-col items-center justify-center px-4 text-center">
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="mb-3 text-xs font-bold uppercase tracking-[0.3em] text-royal-gold bg-royal-gold/10 px-4 py-1.5 rounded-full border border-royal-gold/25"
        >
          AI-Powered Historical Simulation
        </motion.div>
        
        <motion.h1
          initial={{ opacity: 0, y: 50 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1, type: "spring" }}
          className="text-6xl md:text-8xl font-bold text-royal-gold mb-6 font-serif tracking-tight text-glow"
        >
          Echoes of History
        </motion.h1>
        
        <motion.p
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1, delay: 0.2 }}
          className="text-xl md:text-2xl text-museum-marble/90 mb-8 max-w-3xl font-serif italic"
        >
          &quot;Step Into Living History. Rewrite the Past.&quot;
        </motion.p>
        
        <motion.p 
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.4 }}
          className="mb-12 max-w-2xl text-museum-marble/70 text-base md:text-lg leading-relaxed"
        >
          Enter evolving civilizations, influence royal court decisions, debate legendary figures in real time, and compare simulated historical branches against actual events.
        </motion.p>
        
        <motion.div
          initial={{ opacity: 0, scale: 0.9 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.8, delay: 0.5 }}
          className="flex flex-col sm:flex-row gap-6 justify-center w-full max-w-md px-4"
        >
          <Link href="/worlds" className="w-full sm:w-auto">
            <button className="btn-primary w-full sm:w-auto py-4 px-10">
              Enter the Past
            </button>
          </Link>
          <Link href="/dashboard" className="w-full sm:w-auto">
            <button className="btn-secondary w-full sm:w-auto py-4 px-10">
              My Simulations
            </button>
          </Link>
        </motion.div>
      </section>

      {/* World Previews */}
      <section className="relative z-10 py-24 px-4 bg-black/40 border-t border-royal-gold/10">
        <div className="max-w-6xl mx-auto">
          <div className="flex flex-col items-center mb-16">
            <h2 className="text-4xl md:text-5xl font-serif text-center text-royal-gold tracking-wide text-glow">
              Explore Ancient Eras
            </h2>
            <div className="h-0.5 w-24 bg-gradient-to-r from-transparent via-royal-gold/50 to-transparent mt-4" />
          </div>
          
          <div className="grid md:grid-cols-2 gap-8">
            {/* Roman World */}
            <motion.div
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.6 }}
              className="card group hover:translate-y-[-4px]"
            >
              <h3 className="text-2xl font-serif text-royal-gold mb-4 group-hover:text-glow transition-all duration-300">
                Roman Senate (44 BCE)
              </h3>
              <p className="text-museum-marble/80 mb-6 leading-relaxed">
                Navigate the treacherous politics of Rome on the eve of Caesar&apos;s assassination. 
                Confront Caesar, Brutus, Cicero, and Antony as dynamic alliances crumble and revolutionary betrayals unfold.
              </p>
              <div className="flex flex-wrap gap-2">
                <span className="px-3 py-1 bg-royal-crimson/30 text-red-300 border border-royal-crimson/50 rounded-full text-xs font-serif uppercase tracking-wider">
                  Political Intrigue
                </span>
                <span className="px-3 py-1 bg-royal-gold/10 text-royal-gold border border-royal-gold/20 rounded-full text-xs font-serif uppercase tracking-wider">
                  Republic in Crisis
                </span>
              </div>
            </motion.div>

            {/* Mughal World */}
            <motion.div
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.6, delay: 0.2 }}
              className="card group hover:translate-y-[-4px]"
            >
              <h3 className="text-2xl font-serif text-royal-gold mb-4 group-hover:text-glow transition-all duration-300">
                Mughal Court (Akbar Era)
              </h3>
              <p className="text-museum-marble/80 mb-6 leading-relaxed">
                Experience the sophisticated governance and religious debate of Emperor Akbar&apos;s court. 
                Engage with Birbal, Abul Fazl, and Rajput generals in matters of cultural synthesis, war, and empire.
              </p>
              <div className="flex flex-wrap gap-2">
                <span className="px-3 py-1 bg-royal-indigo/40 text-indigo-200 border border-royal-indigo/50 rounded-full text-xs font-serif uppercase tracking-wider">
                  Cultural Synthesis
                </span>
                <span className="px-3 py-1 bg-royal-gold/10 text-royal-gold border border-royal-gold/20 rounded-full text-xs font-serif uppercase tracking-wider">
                  Imperial Administration
                </span>
              </div>
            </motion.div>
          </div>

          <div className="mt-16 grid gap-4 grid-cols-2 md:grid-cols-4">
            {[
              ['/timeline', 'Timeline Explorer'],
              ['/debate', 'Debate Arena'],
              ['/lab', 'Alternate History Lab'],
              ['/saves', 'Simulations Vault']
            ].map(([href, label]) => (
              <Link key={href} href={href} className="card text-center text-royal-gold hover:border-royal-gold/80 hover:text-white transition-all font-serif py-5">
                {label}
              </Link>
            ))}
          </div>
        </div>
      </section>
    </div>
  )
}
