import axios from 'axios'

const base = import.meta.env.VITE_API_BASE_URL
const client = axios.create({ baseURL: base })

export async function listRequests(params?: { name?: string; status?: string }) {
  const res = await client.get('/requests', { params })
  return res.data
}

export async function createRequest(payload: any) {
  const res = await client.post('/requests', payload)
  return res.data
}

export async function getRequest(id: number) {
  const res = await client.get(`/requests/${id}`)
  return res.data
}

export async function updateStatus(id: number, status: string) {
  const res = await client.patch(`/requests/${id}/status`, null, { params: { status } })
  return res.data
}
