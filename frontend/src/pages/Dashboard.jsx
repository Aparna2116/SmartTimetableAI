function Dashboard() {
  return (
    <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
      <div className="bg-white rounded-xl shadow p-6">
        <h3 className="text-slate-500 text-sm">Teachers</h3>
        <p className="text-3xl font-bold text-blue-700 mt-2">0</p>
      </div>

      <div className="bg-white rounded-xl shadow p-6">
        <h3 className="text-slate-500 text-sm">Subjects</h3>
        <p className="text-3xl font-bold text-green-700 mt-2">0</p>
      </div>

      <div className="bg-white rounded-xl shadow p-6">
        <h3 className="text-slate-500 text-sm">Assignments</h3>
        <p className="text-3xl font-bold text-purple-700 mt-2">0</p>
      </div>

      <div className="bg-white rounded-xl shadow p-6">
        <h3 className="text-slate-500 text-sm">Generated Timetables</h3>
        <p className="text-3xl font-bold text-orange-700 mt-2">0</p>
      </div>
    </div>
  )
}

export default Dashboard