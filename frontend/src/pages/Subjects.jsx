import { useEffect, useState } from 'react'
import api from '../services/api'

function Subjects() {
  const [subjects, setSubjects] = useState([])

  useEffect(() => {
    api.get('/subjects/')
      .then((response) => setSubjects(response.data))
      .catch((error) => console.error('Error fetching subjects:', error))
  }, [])

  return (
    <div className="bg-white rounded-xl shadow p-6">
      <h1 className="text-2xl font-bold mb-4">Subjects</h1>

      {subjects.length === 0 ? (
        <p className="text-slate-500">No subjects found.</p>
      ) : (
        <ul className="space-y-2">
          {subjects.map((subject) => (
            <li key={subject.id} className="border rounded-lg p-3">
              {subject.name}
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}

export default Subjects