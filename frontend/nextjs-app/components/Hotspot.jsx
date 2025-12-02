export default function Hotspot({ label, onClick }) {
  return (
    <button onClick={onClick} className="w-full text-left p-2 hover:bg-gray-50 rounded">
      <div className="flex items-center justify-between">
        <span className="font-medium">{label}</span>
        <span className="text-sm text-gray-500">View</span>
      </div>
    </button>
  )
}
