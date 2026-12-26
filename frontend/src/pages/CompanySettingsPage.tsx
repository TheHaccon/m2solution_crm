import { type FormEvent, useEffect, useState } from 'react'
import { Link } from 'react-router-dom'

import { api } from '../api'
import type { CompanySettings } from '../types'

const empty: CompanySettings = {
  name: '',
  address: '',
  phone: '',
  email: '',
  website: '',
}

export function CompanySettingsPage() {
  const [form, setForm] = useState<CompanySettings>(empty)
  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [saved, setSaved] = useState(false)

  useEffect(() => {
    api<CompanySettings>('/api/company-settings')
      .then(setForm)
      .catch((err: Error) => setError(err.message))
      .finally(() => setLoading(false))
  }, [])

  async function onSubmit(e: FormEvent) {
    e.preventDefault()
    setSaving(true)
    setError(null)
    setSaved(false)
    try {
      const updated = await api<CompanySettings>('/api/company-settings', {
        method: 'PATCH',
        body: JSON.stringify(form),
      })
      setForm(updated)
      setSaved(true)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Save failed')
    } finally {
      setSaving(false)
    }
  }

  if (loading) return <p className="text-ink/50">Loading…</p>

  return (
    <div className="max-w-xl">
      <p className="text-sm text-ink/50">Settings</p>
      <h1 className="mt-2 font-serif text-3xl">Company on invoices</h1>
      <p className="mt-2 text-sm text-ink/60">
        Defaults for new invoices. You can override them on each draft.{' '}
        <Link to="/invoices" className="text-ink underline-offset-2 hover:underline">
          Back to invoices
        </Link>
      </p>
      <form onSubmit={onSubmit} className="mt-6 space-y-4 rounded-2xl bg-paper p-6 shadow-sm">
        <label className="block text-sm font-medium">
          Company name
          <input
            className="mt-1 w-full rounded-lg border border-ink/15 px-3 py-2"
            value={form.name}
            onChange={(e) => setForm((f) => ({ ...f, name: e.target.value }))}
            required
          />
        </label>
        <label className="block text-sm font-medium">
          Address
          <textarea
            className="mt-1 w-full rounded-lg border border-ink/15 px-3 py-2"
            rows={3}
            value={form.address}
            onChange={(e) => setForm((f) => ({ ...f, address: e.target.value }))}
          />
        </label>
        <label className="block text-sm font-medium">
          Phone
          <input
            className="mt-1 w-full rounded-lg border border-ink/15 px-3 py-2"
            value={form.phone}
            onChange={(e) => setForm((f) => ({ ...f, phone: e.target.value }))}
          />
        </label>
        <label className="block text-sm font-medium">
          Email
          <input
            className="mt-1 w-full rounded-lg border border-ink/15 px-3 py-2"
            type="email"
            value={form.email}
            onChange={(e) => setForm((f) => ({ ...f, email: e.target.value }))}
          />
        </label>
        <label className="block text-sm font-medium">
          Website
          <input
            className="mt-1 w-full rounded-lg border border-ink/15 px-3 py-2"
            placeholder="www.example.com"
            value={form.website}
            onChange={(e) => setForm((f) => ({ ...f, website: e.target.value }))}
          />
        </label>
        {error ? <p className="text-sm text-rose-700">{error}</p> : null}
        {saved ? <p className="text-sm text-emerald-700">Saved.</p> : null}
        <button type="submit" disabled={saving} className="rounded-lg bg-ink px-4 py-2 text-sm font-medium text-cream disabled:opacity-60">
          {saving ? 'Saving…' : 'Save defaults'}
        </button>
      </form>
    </div>
  )
}