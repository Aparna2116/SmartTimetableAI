import { useState } from 'react'
import api from '../services/api'

function Timetable() {
  const [timetable, setTimetable] = useState(null)
  const [loading, setLoading] = useState(false)

  const generateTimetable = () => {
    setLoading(true)

    api.get('/timetable/generate')
      .then((response) => {
        console.log(response.data)
        setTimetable(response.data)
      })
      .catch((error) => {
        console.error('Error generating timetable:', error)
        alert(error.message)
      })
      .finally(() => {
        setLoading(false)
      })
  }

  return (
    <div className="bg-white rounded-xl shadow p-6">
      <div className="flex justify-between items-center mb-4">
        <h1 className="text-2xl font-bold">Timetable</h1>

        <button
          onClick={generateTimetable}
          className="bg-blue-700 text-white px-4 py-2 rounded-lg hover:bg-blue-800"
        >
          {loading ? 'Generating...' : 'Generate Timetable'}
        </button>
      </div>

      {timetable ? (
        <div className="overflow-x-auto">
          <table className="w-full border border-slate-300 text-sm">
            <thead className="bg-blue-900 text-white">
              <tr>
                <th className="border p-2">Day</th>
                <th className="border p-2">Period 1</th>
                <th className="border p-2">Period 2</th>
                <th className="border p-2">Period 3</th>
                <th className="border p-2">Period 4</th>
                <th className="border p-2">Period 5</th>
                <th className="border p-2">Period 6</th>
              </tr>
            </thead>

            <tbody>
              {Object.entries(timetable.timetable).map(([day, periods]) => (
                <tr key={day}>
                  <td className="border p-2 font-semibold bg-slate-100">
                    {day}
                  </td>

                  {periods.map((item) => (
                    <td key={item.period} className="border p-2 align-top">
                      <p className="font-medium">{item.subject}</p>
                      <p className="text-xs text-slate-500">{item.time}</p>
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : (
        <p className="text-slate-500">No timetable generated yet.</p>
      )}
    </div>
  )
}

export default Timetable