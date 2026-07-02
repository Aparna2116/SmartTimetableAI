import { useEffect, useState } from 'react'
import api from '../services/api'

function Teachers() {
  const [teachers, setTeachers] = useState([])

  useEffect(() => {
    api.get('/teachers/')
      .then((response) => {
        setTeachers(response.data)
      })
      .catch((error) => {
        console.error('Error fetching teachers:', error)
      })
  }, [])

  return (
    <div className="bg-white rounded-xl shadow p-6">
      <h1 className="text-2xl font-bold mb-4">Teachers</h1>

      {teachers.length === 0 ? (
        <p className="text-slate-500">No teachers found.</p>
      ) : (
        <ul className="space-y-2">
          {teachers.map((teacher) => (
            <li key={teacher.id} className="border rounded-lg p-3">
              {teacher.name}
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}

export default Teachers