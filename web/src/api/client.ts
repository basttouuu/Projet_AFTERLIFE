// Seul point d'accès à l'API : l'interface ne parle qu'à elle (FT-5).
// L'URL vient de VITE_API_URL, fixée au moment du build (FT-8).
export const API_URL = (import.meta.env.VITE_API_URL ?? 'http://localhost:8000').replace(/\/$/, '')

export async function apiGet<T>(path: string): Promise<T> {
  const response = await fetch(`${API_URL}${path}`)
  if (!response.ok) {
    throw new Error(`${response.status} ${response.statusText}`)
  }
  return (await response.json()) as T
}

export type HealthStatus = {
  status: string
  database: string
}

export const getHealth = () => apiGet<HealthStatus>('/health')
