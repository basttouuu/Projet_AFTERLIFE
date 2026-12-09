import { useEffect, useState } from 'react'
import { API_URL, getHealth, type HealthStatus } from './api/client'

type State =
  | { kind: 'loading' }
  | { kind: 'ok'; health: HealthStatus }
  | { kind: 'error'; message: string }

function App() {
  const [state, setState] = useState<State>({ kind: 'loading' })

  useEffect(() => {
    getHealth()
      .then((health) => setState({ kind: 'ok', health }))
      .catch((error: Error) => setState({ kind: 'error', message: error.message }))
  }, [])

  return (
    <main>
      <h1>L'Afterlife</h1>
      <p>Squelette client-serveur : cette page interroge l'API sur {API_URL}/health.</p>
      {state.kind === 'loading' && <p>Connexion à l'API…</p>}
      {state.kind === 'ok' && (
        <p>
          API : {state.health.status} · base de données : {state.health.database}
        </p>
      )}
      {state.kind === 'error' && <p>API injoignable ({state.message})</p>}
    </main>
  )
}

export default App
