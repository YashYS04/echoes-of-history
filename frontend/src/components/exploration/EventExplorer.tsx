'use client'

const events = [
  { actor: 'Senate', faction: 'Optimates', time: '44 BCE', text: 'Private meetings intensify before the Ides.' },
  { actor: 'Caesar', faction: 'Populares', time: '44 BCE', text: 'Reform language gains support among urban clients.' },
  { actor: 'Akbar', faction: 'Imperial Court', time: '1570s', text: 'Religious debates test the limits of imperial tolerance.' }
]

export default function EventExplorer() {
  return (
    <div className="space-y-3">
      {events.map((event) => (
        <div key={`${event.actor}-${event.text}`} className="rounded border border-museum-gold/20 bg-black/20 p-4">
          <div className="flex flex-wrap items-center gap-2 text-xs uppercase tracking-[0.18em] text-museum-marble/60">
            <span>{event.time}</span>
            <span>{event.actor}</span>
            <span>{event.faction}</span>
          </div>
          <p className="mt-2 text-sm text-museum-marble">{event.text}</p>
        </div>
      ))}
    </div>
  )
}
