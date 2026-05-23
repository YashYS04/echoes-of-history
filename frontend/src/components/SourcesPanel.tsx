'use client'

export default function SourcesPanel({ sources }: { sources: any[] }) {
  if (!sources.length) {
    return (
      <div className="card">
        <h2 className="mb-2 font-serif text-lg text-museum-gold">Sources</h2>
        <p className="text-sm text-museum-marble/70">No source snippets attached yet. The system will mark unsupported claims as simulation.</p>
      </div>
    )
  }

  return (
    <div className="card">
      <h2 className="mb-4 font-serif text-lg text-museum-gold">Sources</h2>
      <div className="space-y-3">
        {sources.map((source) => (
          <div key={source.id} className="rounded bg-black/20 p-3">
            <div className="text-sm text-museum-gold">{source.title}</div>
            <p className="mt-1 text-xs leading-relaxed text-museum-marble/70">{source.snippet}</p>
            <div className="mt-2 text-xs text-futuristic-blue">{source.citation}</div>
          </div>
        ))}
      </div>
    </div>
  )
}
