import { NavLink, Outlet } from 'react-router-dom'

function MainLayout() {
  return (
    <div className="min-h-screen bg-slate-100 flex">
      <aside className="w-64 bg-blue-900 text-white p-6">
        <h2 className="text-2xl font-bold mb-8">SmartTimetable AI</h2>

        <nav className="space-y-4">
          <NavLink to="/" className="block font-medium">Dashboard</NavLink>
          <NavLink to="/teachers" className="block font-medium">Teachers</NavLink>
          <NavLink to="/subjects" className="block font-medium">Subjects</NavLink>
          <NavLink to="/assignments" className="block font-medium">Assignments</NavLink>
          <NavLink to="/timetable" className="block font-medium">Timetable</NavLink>
        </nav>
      </aside>

      <main className="flex-1">
        <header className="bg-white shadow px-6 py-4">
          <h1 className="text-xl font-semibold text-slate-800">
            Dashboard
          </h1>
        </header>

        <section className="p-6">
          <Outlet />
        </section>
      </main>
    </div>
  )
}

export default MainLayout