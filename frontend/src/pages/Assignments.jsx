import { useEffect, useState } from 'react'
import api from '../services/api'

function Assignments() {
  const [assignments, setAssignments] = useState([])

  useEffect(() => {
    api.get('/assignments/')
      .then((response) => setAssignments(response.data))
      .catch((error) => console.error('Error fetching assignments:', error))
  }, [])

  return (
    <div className="bg-white rounded-xl shadow p-6">
      <h1 className="text-2xl font-bold mb-4">Assignments</h1>

      {assignments.length === 0 ? (
        <p className="text-slate-500">No assignments found.</p>
      ) : (
        <ul className="space-y-2">
          {assignments.map((assignment) => (
            <li key={assignment.id} className="border rounded-lg p-3">
              Teacher ID: {assignment.teacher_id} | Subject ID: {assignment.subject_id}
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}

export default Assignments