import Link from 'next/link';

export default function Home() {
  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <header className="max-w-6xl mx-auto flex items-center justify-between mb-8">
        <div className="flex items-center gap-3">
          <img src="/images/logo.png" alt="logo" className="h-10 w-10" />
          <h1 className="text-2xl font-bold">AI AR/VR Marketing Generator</h1>
        </div>
        <nav>
          <Link href="/product_demo"><a className="px-4 py-2 bg-blue-600 text-white rounded">Open Demo Page</a></Link>
        </nav>
      </header>

      <main className="max-w-6xl mx-auto">
        <section className="bg-white shadow rounded p-6">
          <h2 className="text-xl font-semibold mb-2">Status</h2>
          <p className="text-gray-600">This frontend contains the generated page runtime (Viewer, AR support, Interaction hooks).</p>
        </section>
      </main>
    </div>
  )
}
